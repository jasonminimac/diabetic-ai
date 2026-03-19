# Shared API Contract: Backend ↔ ML Pipeline

**Version:** 1.0.0  
**Date:** 2026-03-18  
**Status:** Draft — Pending Co-Sign  
**Authors:** MVP Engineer + ML Engineer  

---

## Overview

This document defines the authoritative API contract between the backend service and the ML pipeline. Both teams will implement against this spec. Changes require a version bump and co-sign.

### Architecture Decision

The ML pipeline runs as a **separate internal microservice** (`ml-service`) within the same infrastructure. It is not publicly exposed. The backend (`api-service`) calls the ML service via internal REST over HTTP/HTTPS using service-to-service JWT tokens.

```
Mobile App
    │  HTTPS
    ▼
api-service (Node.js/Python backend)
    │  Internal HTTP (service JWT)
    ▼
ml-service (Python/FastAPI)
    │  Read/Write
    ▼
Shared Database (PostgreSQL)
```

---

## Authentication

All backend → ML service calls use a **service-to-service JWT** header:

```
Authorization: Bearer <SERVICE_JWT>
X-Service-Name: api-service
X-Request-ID: <uuid>
```

The service JWT is a long-lived (24h, auto-rotated) HS256 token signed with a shared secret stored in environment variables. No user JWT is passed — the backend passes `userId` in the request body.

---

## Versioning Strategy

- All endpoints are prefixed with `/v1/`
- Semantic versioning applies to the contract (MAJOR.MINOR.PATCH)
- **MAJOR bump** = breaking change (new required fields, removed fields, type changes)
- **MINOR bump** = additive/non-breaking (new optional fields, new endpoints)
- **PATCH bump** = bug fix / clarification only
- Deprecated fields must remain supported for **4 weeks** before removal
- Mobile app is insulated from ML service — versioning only applies to the api-service ↔ ml-service interface

---

## 1. Glucose Ingestion API

Ingest one or more CGM readings into the ML pipeline for processing.

### POST /v1/ml/glucose/ingest

**Purpose:** Accept raw CGM data from the backend and trigger real-time spike analysis.

**Request:**
```json
{
  "userId": "uuid",
  "readings": [
    {
      "timestamp": "2026-03-18T14:05:00Z",
      "glucose_mg_dl": 142.5,
      "source": "dexcom_g7",
      "sensorId": "sensor-uuid",
      "qualityScore": 0.95,
      "isValid": true
    }
  ]
}
```

**Field Constraints:**
| Field | Type | Required | Constraints |
|-------|------|----------|-------------|
| `userId` | uuid string | ✅ | Must exist in user store |
| `readings` | array | ✅ | 1–288 items (max 24h batch) |
| `timestamp` | ISO 8601 string | ✅ | Must be chronological within array |
| `glucose_mg_dl` | float | ✅ | Range: 40–400 |
| `source` | string | ✅ | Enum: `dexcom_g7`, `freestyle_libre_3`, `medtronic_780g`, `manual`, `other` |
| `sensorId` | string | ✅ | Sensor/device identifier |
| `qualityScore` | float | optional | Range: 0–1. Default: 1.0 |
| `isValid` | boolean | optional | Default: true |

**Response 200:**
```json
{
  "success": true,
  "dataIds": ["uuid-1", "uuid-2"],
  "validationWarnings": [
    {
      "index": 0,
      "code": "LOW_QUALITY",
      "message": "Quality score below 0.5 — reading flagged for review"
    }
  ],
  "spikeDetectionTriggered": true,
  "processingMode": "realtime"
}
```

**Response 400 (validation error):**
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "glucose_mg_dl out of physiological range at index 2",
    "details": { "index": 2, "field": "glucose_mg_dl", "value": 420 }
  }
}
```

**Notes:**
- ML service stores readings to shared DB immediately
- If ≥6 valid readings are present (30 min), spike detection runs automatically
- Single readings are buffered; spike detection requires minimum 6 readings in rolling window

---

## 2. Spike Detection API

Explicitly trigger spike analysis for a user. Used for batch reprocessing or on-demand analysis.

### POST /v1/ml/spike/detect

**Purpose:** Detect glucose spikes over a given time window.

**Request:**
```json
{
  "userId": "uuid",
  "windowStart": "2026-03-18T08:00:00Z",
  "windowEnd": "2026-03-18T16:00:00Z",
  "profile": "balanced"
}
```

**Field Constraints:**
| Field | Type | Required | Constraints |
|-------|------|----------|-------------|
| `userId` | uuid string | ✅ | |
| `windowStart` | ISO 8601 string | ✅ | |
| `windowEnd` | ISO 8601 string | ✅ | Max range: 7 days |
| `profile` | string | optional | Enum: `conservative`, `balanced`, `aggressive`. Default: `balanced` |

**Response 200:**
```json
{
  "userId": "uuid",
  "windowStart": "2026-03-18T08:00:00Z",
  "windowEnd": "2026-03-18T16:00:00Z",
  "processingTime_ms": 320,
  "detectorVersion": "1.0.0",
  "spikes": [
    {
      "spikeId": "uuid",
      "startTime": "2026-03-18T12:05:00Z",
      "peakTime": "2026-03-18T12:35:00Z",
      "endTime": "2026-03-18T13:10:00Z",
      "peakGlucose_mg_dl": 178.0,
      "baselineGlucose_mg_dl": 102.0,
      "riseMagnitude_mg_dl": 76.0,
      "riseDuration_min": 30,
      "spikeType": "post_meal",
      "confidence": 0.84,
      "confidenceBreakdown": {
        "riseMagnitudeScore": 0.51,
        "sustainedElevationScore": 0.95,
        "peakClarityScore": 0.90
      },
      "signalsTriggered": {
        "rocSignal": true,
        "thresholdSignal": true,
        "baselineSignal": true
      }
    }
  ],
  "summary": {
    "totalSpikes": 1,
    "avgPeakGlucose_mg_dl": 178.0,
    "avgConfidence": 0.84,
    "dataCompleteness": 0.98
  }
}
```

**Spike Types (spikeType enum):**
- `post_meal` — spike within 90 min of a logged meal
- `stress_likely` — spike with no logged meal/activity context
- `dawn_effect` — spike between 04:00–09:00 with no meal
- `exercise_rebound` — spike post-exercise
- `unknown` — insufficient context

**Confidence Score (0–1):**
See `SPIKE_DETECTION.md` for full pseudocode. Summary:
- **0.8–1.0:** High confidence — safe for causal attribution
- **0.6–0.8:** Moderate — flag for review
- **< 0.6:** Rejected — not surfaced to user

---

## 3. Insulin Ingestion API

### POST /v1/ml/insulin/ingest

**Request:**
```json
{
  "userId": "uuid",
  "records": [
    {
      "timestamp": "2026-03-18T12:00:00Z",
      "insulinType": "rapid",
      "units": 4.5,
      "injectionSite": "abdomen",
      "notes": ""
    }
  ]
}
```

**Field Constraints:**
| Field | Type | Required | Constraints |
|-------|------|----------|-------------|
| `timestamp` | ISO 8601 | ✅ | |
| `insulinType` | string | ✅ | Enum: `rapid`, `short`, `long`, `nph`, `basal`, `other` |
| `units` | float | ✅ | Range: 0.5–100 |
| `injectionSite` | string | optional | |
| `notes` | string | optional | Max 500 chars |

**Response 200:**
```json
{
  "success": true,
  "recordIds": ["uuid-1"],
  "validationWarnings": []
}
```

---

## 4. Meal Ingestion API

### POST /v1/ml/meal/ingest

**Request:**
```json
{
  "userId": "uuid",
  "meals": [
    {
      "mealId": "uuid",
      "timestamp": "2026-03-18T12:15:00Z",
      "foodItems": [
        {
          "name": "white rice",
          "estimatedCarbs_g": 45.0,
          "estimatedProtein_g": 4.0,
          "estimatedFat_g": 0.5,
          "estimatedCalories": 200,
          "confidence": 0.8
        }
      ],
      "notes": "large portion",
      "photoUrls": []
    }
  ]
}
```

**Response 200:**
```json
{
  "success": true,
  "mealIds": ["uuid"],
  "estimatedGlycemicImpact": {
    "totalCarbs_g": 45.0,
    "estimatedPeakRise_mg_dl": 55,
    "estimatedRiseTime_min": 30,
    "confidence": 0.6,
    "note": "Insufficient personal history — using population average"
  }
}
```

---

## 5. Activity Ingestion API

### POST /v1/ml/activity/ingest

**Request:**
```json
{
  "userId": "uuid",
  "activities": [
    {
      "timestamp": "2026-03-18T10:00:00Z",
      "durationMin": 30,
      "activityType": "walk",
      "intensity": "moderate",
      "heartRateAvg": 115,
      "caloriesBurned": 180
    }
  ]
}
```

**Field Constraints:**
| Field | Enum Values |
|-------|-------------|
| `activityType` | `walk`, `run`, `strength`, `yoga`, `sports`, `cycling`, `swimming`, `other` |
| `intensity` | `light`, `moderate`, `vigorous` |

**Response 200:**
```json
{
  "success": true,
  "activityIds": ["uuid"]
}
```

---

## 6. Insights API

### GET /v1/ml/insights/daily

**Query Params:** `userId` (required), `date` (ISO date, default: today)

**Response 200:**
```json
{
  "userId": "uuid",
  "date": "2026-03-18",
  "generatedAt": "2026-03-18T23:00:00Z",
  "spikes": [
    {
      "spikeId": "uuid",
      "peakTime": "2026-03-18T12:35:00Z",
      "peakGlucose_mg_dl": 178.0,
      "confidence": 0.84,
      "likelyCause": "post_meal",
      "correlatedMealId": "uuid",
      "correlatedFood": "white rice"
    }
  ],
  "summary": {
    "totalSpikes": 2,
    "avgTimeInRange_pct": 78.5,
    "avgGlucose_mg_dl": 118.2,
    "glucoseVariability_mgdl": 22.1
  },
  "recommendations": [
    {
      "type": "food_caution",
      "message": "White rice was followed by a glucose spike in 3 of 4 recent meals",
      "confidence": 0.75,
      "supportingData": { "occurrences": 4, "spikeRate": 0.75 }
    }
  ]
}
```

### GET /v1/ml/insights/food-correlations

**Query Params:** `userId`, `minOccurrences` (default: 3)

**Response 200:**
```json
{
  "userId": "uuid",
  "correlations": [
    {
      "foodName": "white rice",
      "occurrences": 8,
      "spikeRate": 0.875,
      "avgPeakRise_mg_dl": 68.0,
      "confidence": 0.82,
      "recommendation": "caution"
    }
  ],
  "dataQuality": {
    "totalMealsLogged": 45,
    "mealsWithSubsequentCgm": 38,
    "note": "12 more meals needed for high-confidence analysis"
  }
}
```

---

## 7. User Profile API (ML Context)

### GET /v1/ml/user/{userId}/profile

**Response 200:**
```json
{
  "userId": "uuid",
  "diabetesType": "type2",
  "hyperglycemiaThreshold_mg_dl": 140,
  "hypoglycemiaThreshold_mg_dl": 70,
  "targetRange": { "min": 70, "max": 180 },
  "insulinSensitivity": {
    "mean_mg_dl_per_unit": -42.0,
    "std": 8.5,
    "confidence": "low",
    "numSamples": 6
  },
  "detectorProfile": "balanced",
  "dataStartDate": "2026-03-01"
}
```

### PUT /v1/ml/user/{userId}/profile

Update user ML context (diabetes type, thresholds, preferences).

---

## 8. Rate & Throughput

| Endpoint | Expected Volume | Latency SLA | Mode |
|----------|----------------|-------------|------|
| `/glucose/ingest` | 288 readings/day per user | < 500ms | Real-time |
| `/spike/detect` (auto-triggered) | ~12 per day per user | < 5 min from reading | Real-time |
| `/spike/detect` (on-demand) | As needed | < 2s for 24h window | On-demand |
| `/insulin/ingest` | 2–10 records/day | < 500ms | Real-time |
| `/meal/ingest` | 3–6 per day | < 1s | Real-time |
| `/insights/daily` | 1–3 per day | < 3s | Batch/cached |
| `/insights/food-correlations` | On demand | < 5s | Batch |

**Throughput Assumptions (MVP):**
- Initial cohort: 100–500 users
- Peak: 500 users × 288 readings/day = 144,000 readings/day ≈ 1.67 readings/sec average

**Rate Limits (service-to-service):**
- 1,000 requests/min per service token
- Batch ingest preferred for historical backfill (max 288 readings per call)

---

## 9. Error Handling

### Standard Error Response Schema

```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable description",
    "details": {},
    "requestId": "uuid"
  }
}
```

### Error Codes

| Code | HTTP Status | Description | Action |
|------|------------|-------------|--------|
| `VALIDATION_ERROR` | 400 | Input failed validation | Fix and retry |
| `USER_NOT_FOUND` | 404 | userId doesn't exist | Check userId |
| `INSUFFICIENT_DATA` | 422 | Not enough CGM data to run analysis | Wait for more data |
| `MODEL_UNAVAILABLE` | 503 | ML model not loaded | Retry with backoff |
| `RATE_LIMIT_EXCEEDED` | 429 | Too many requests | Honor Retry-After header |
| `INTERNAL_ERROR` | 500 | Unexpected ML service error | Retry once; alert if persistent |

### Fallback Strategy

If ML service is unavailable:
1. Backend stores data to DB normally (no data loss)
2. Returns `spikeDetectionTriggered: false` in glucose ingest response
3. Backend retries ML spike analysis with exponential backoff (1s, 2s, 4s, max 3 attempts)
4. If ML is down >5 min: serve cached daily insights from previous day; mobile app shows "Analysis updating…"
5. All missed readings are batch-processed when ML service recovers

---

## 10. Data Flow Diagram

```
Mobile App
  │
  │ POST /api/v1/cgm/readings
  ▼
api-service
  ├─► Store to PostgreSQL (cgm_readings table)
  │
  │ POST /v1/ml/glucose/ingest (service JWT)
  ▼
ml-service
  ├─► Validate & buffer reading in rolling window
  ├─► If ≥6 readings (30 min): run SpikeDetector
  │     └─► If spike detected:
  │           ├─► Write spike_events to DB
  │           ├─► Look up recent meals/activity
  │           └─► Generate insight + attribution
  │
  └─► Return { success, spikeDetected, insights }
  
api-service
  ├─► Return spike event to mobile if present
  └─► Notify mobile via push notification (if spike)

[Daily Batch — 23:00 UTC]
ml-service
  ├─► Aggregate all day's spike events
  ├─► Compute food/activity correlations
  ├─► Generate daily insights
  └─► Store to insights_cache table
```

---

## 11. Contract Evolution

### Adding a Field (non-breaking)
- Add as optional field with default value
- Document in changelog
- MINOR version bump

### Removing / Renaming a Field (breaking)
1. Add new field in MINOR release, deprecate old field
2. Mark deprecated field with `"deprecated": true` in API docs
3. Maintain for 4 weeks minimum
4. Remove in next MAJOR release

### Deprecation Notice
Deprecated fields will be accompanied by a response header:
```
X-Deprecation-Warning: field 'glucose_value' deprecated; use 'glucose_mg_dl'. Remove by 2026-05-01.
```

---

## Sign-off

> **MVP Engineer:** I confirm this contract covers all backend integration points for Phase 1. The ingest endpoints match our DB schema and the error handling/fallback strategy is implementable. Ready for Week 2.
>
> *— MVP Engineer, 2026-03-18*

> **ML Engineer:** I confirm this contract matches the ML pipeline's input requirements, output schema, and performance capabilities. Confidence scores align with SPIKE_DETECTION.md. The data flow and latency SLAs are achievable in Phase 1.
>
> *— ML Engineer, 2026-03-18*

---

**Changelog:**
- v1.0.0 (2026-03-18): Initial contract — co-signed by MVP Engineer and ML Engineer
