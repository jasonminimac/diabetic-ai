# API Specification — Diabetic AI MVP

**Date:** 2026-03-17  
**Version:** 1.0  
**Status:** Phase 1 Design  
**Base URL:** `https://api.diabetic-ai.com/api/v1` (production)

---

## Overview

This document specifies all REST endpoints for the Diabetic AI MVP backend. All endpoints require authentication except `/auth/register` and `/auth/login`.

### HTTP Conventions

- **Format:** JSON request/response bodies
- **Authentication:** Bearer token in `Authorization: Bearer <token>` header
- **Errors:** Standard HTTP status codes + `{ error, message, code }` body
- **Rate Limiting:** Headers: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`
- **Timestamps:** ISO 8601 UTC (e.g., `2026-03-17T13:44:00Z`)
- **Pagination:** `limit` and `offset` query params (default limit=50, max=200)

---

## Error Responses

All error responses follow this format:

```json
{
  "error": "BAD_REQUEST",
  "message": "Email is required",
  "code": 400,
  "timestamp": "2026-03-17T13:44:00Z"
}
```

Common error codes:
- `400 BAD_REQUEST` — Invalid input
- `401 UNAUTHORIZED` — Missing/invalid token
- `403 FORBIDDEN` — User lacks permission
- `404 NOT_FOUND` — Resource not found
- `409 CONFLICT` — Resource already exists (e.g., duplicate email)
- `429 TOO_MANY_REQUESTS` — Rate limit exceeded
- `500 INTERNAL_SERVER_ERROR` — Server error

---

## 1. Authentication Endpoints

### POST /auth/register

Create a new user account.

**Request**
```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!",
  "fullName": "John Doe",
  "timezone": "Europe/London",
  "diabetesType": "type1"
}
```

**Response** `201 Created`
```json
{
  "user": {
    "id": "uuid-1234",
    "email": "user@example.com",
    "fullName": "John Doe",
    "timezone": "Europe/London",
    "diabetesType": "type1",
    "targetGlucoseMin": 80,
    "targetGlucoseMax": 140,
    "insulinSensitivityFactor": 2.5,
    "createdAt": "2026-03-17T13:44:00Z"
  },
  "accessToken": "eyJhbGc...",
  "refreshToken": "eyJhbGc...",
  "expiresIn": 900
}
```

**Validation Rules**
- Email: valid format, unique, lowercase stored
- Password: ≥8 characters, ≥1 uppercase, ≥1 digit, ≥1 special char
- fullName: ≥2 characters
- timezone: valid IANA timezone (e.g., `Europe/London`, `America/New_York`)
- diabetesType: one of `type1`, `type2`, `gestational`

**Error Cases**
- `400` — Missing required field or invalid format
- `409` — Email already registered

---

### POST /auth/login

Authenticate user and return tokens.

**Request**
```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!"
}
```

**Response** `200 OK`
```json
{
  "user": {
    "id": "uuid-1234",
    "email": "user@example.com",
    "fullName": "John Doe",
    "diabetesType": "type1",
    "cgmProvider": "dexcom",
    "lastLoginAt": "2026-03-17T13:40:00Z"
  },
  "accessToken": "eyJhbGc...",
  "refreshToken": "eyJhbGc...",
  "expiresIn": 900
}
```

**Error Cases**
- `401` — Invalid email or password
- `400` — Missing email or password

---

### POST /auth/refresh

Refresh access token using refresh token.

**Request**
```json
{
  "refreshToken": "eyJhbGc..."
}
```

**Response** `200 OK`
```json
{
  "accessToken": "eyJhbGc...",
  "refreshToken": "eyJhbGc...",
  "expiresIn": 900
}
```

**Error Cases**
- `401` — Invalid or expired refresh token

---

### POST /auth/logout

Invalidate refresh token (optional; mainly for UI).

**Request**
```json
{
  "refreshToken": "eyJhbGc..."
}
```

**Response** `200 OK`
```json
{
  "success": true,
  "message": "Logged out successfully"
}
```

---

## 2. User Profile Endpoints

### GET /user/profile

Fetch authenticated user's profile.

**Request**
```
GET /user/profile
Authorization: Bearer <token>
```

**Response** `200 OK`
```json
{
  "id": "uuid-1234",
  "email": "user@example.com",
  "fullName": "John Doe",
  "timezone": "Europe/London",
  "diabetesType": "type1",
  "targetGlucoseMin": 80,
  "targetGlucoseMax": 140,
  "insulinSensitivityFactor": 2.5,
  "cgmProvider": "dexcom",
  "cgmLastSync": "2026-03-17T13:40:00Z",
  "allowResearchData": false,
  "allowAnalytics": true,
  "createdAt": "2026-03-17T10:00:00Z",
  "lastLoginAt": "2026-03-17T13:44:00Z"
}
```

**Error Cases**
- `401` — Unauthorized

---

### PATCH /user/profile

Update user profile (excluding email/password).

**Request**
```json
{
  "fullName": "John Smith",
  "timezone": "America/New_York",
  "targetGlucoseMin": 90,
  "targetGlucoseMax": 150,
  "insulinSensitivityFactor": 2.8,
  "allowResearchData": true
}
```

**Response** `200 OK`
```json
{
  "id": "uuid-1234",
  "fullName": "John Smith",
  "timezone": "America/New_York",
  "targetGlucoseMin": 90,
  "targetGlucoseMax": 150,
  "insulinSensitivityFactor": 2.8,
  "allowResearchData": true,
  "updatedAt": "2026-03-17T13:44:00Z"
}
```

**Validation Rules**
- All fields optional
- timezone: must be valid IANA timezone
- targetGlucoseMin/Max: 20–600
- insulinSensitivityFactor: 0.5–10

---

### PATCH /user/password

Change password.

**Request**
```json
{
  "currentPassword": "OldPassword123!",
  "newPassword": "NewPassword456!"
}
```

**Response** `200 OK`
```json
{
  "success": true,
  "message": "Password updated"
}
```

**Error Cases**
- `400` — currentPassword incorrect
- `422` — newPassword does not meet requirements

---

### POST /user/export

Initiate data export (GDPR compliance).

**Request**
```json
{
  "format": "json"
}
```

**Response** `202 Accepted`
```json
{
  "exportId": "uuid-export-1",
  "status": "queued",
  "estimatedCompletionTime": "2026-03-17T14:44:00Z",
  "downloadUrl": null
}
```

After ~5 minutes:
```json
{
  "exportId": "uuid-export-1",
  "status": "completed",
  "downloadUrl": "https://s3.aws.com/exports/uuid-export-1.json",
  "expiresAt": "2026-03-24T13:44:00Z"
}
```

**Notes**
- Export includes all user data (profile, glucose, insulin, food, activity, sleep, rules)
- Download URL valid for 7 days
- Data is encrypted in transit (HTTPS) and at rest (S3 encryption)

---

### DELETE /user/account

Permanently delete user account and all associated data.

**Request**
```json
{
  "password": "SecurePassword123!",
  "confirmDelete": true
}
```

**Response** `204 No Content` (or `200 OK` with message)
```json
{
  "success": true,
  "message": "Account scheduled for deletion",
  "gracePeriodDays": 30,
  "graceUntil": "2026-04-16T13:44:00Z"
}
```

**Notes**
- Deletion is soft (30-day grace period for recovery)
- After grace period, data is permanently anonymized
- User will receive confirmation email

---

## 3. Glucose Logging Endpoints

### POST /glucose

Log a manual glucose reading or add CGM reading (via API).

**Request**
```json
{
  "timestamp": "2026-03-17T13:44:00Z",
  "value": 145,
  "source": "manual",
  "notes": "Post-breakfast spike"
}
```

**Response** `201 Created`
```json
{
  "id": "reading-uuid-1",
  "userId": "user-uuid",
  "timestamp": "2026-03-17T13:44:00Z",
  "value": 145,
  "source": "manual",
  "notes": "Post-breakfast spike",
  "createdAt": "2026-03-17T13:44:00Z"
}
```

**Validation Rules**
- timestamp: ISO 8601, within last 24 hours (prevents future/stale entries)
- value: 20–600 mg/dL (sanity check)
- source: `manual` or `cgm`
- notes: optional, max 500 chars

**Error Cases**
- `400` — Missing timestamp/value or invalid range
- `409` — Reading within 5 minutes of existing reading (prevent duplicates)

---

### GET /glucose

Fetch glucose readings for user.

**Request**
```
GET /glucose?startTime=2026-03-10T00:00:00Z&endTime=2026-03-17T23:59:59Z&limit=500
Authorization: Bearer <token>
```

**Response** `200 OK`
```json
{
  "readings": [
    {
      "id": "reading-uuid-1",
      "timestamp": "2026-03-17T13:44:00Z",
      "value": 145,
      "source": "cgm",
      "notes": null
    },
    {
      "id": "reading-uuid-2",
      "timestamp": "2026-03-17T13:39:00Z",
      "value": 142,
      "source": "cgm",
      "notes": null
    }
  ],
  "count": 2,
  "limit": 500,
  "offset": 0
}
```

**Query Parameters**
- `startTime`: ISO 8601 (defaults to 24h ago)
- `endTime`: ISO 8601 (defaults to now)
- `limit`: 1–1000 (default 100)
- `offset`: 0+ (default 0)

**Note:** Results sorted by timestamp DESC (most recent first)

---

### GET /glucose/stats

Compute glucose statistics for a date range.

**Request**
```
GET /glucose/stats?days=7
Authorization: Bearer <token>
```

**Response** `200 OK`
```json
{
  "period": {
    "startDate": "2026-03-10",
    "endDate": "2026-03-17",
    "days": 7
  },
  "readings": {
    "count": 2016,
    "avgGlucose": 135.4,
    "minGlucose": 68,
    "maxGlucose": 312,
    "stdDeviation": 28.5,
    "medianGlucose": 133
  },
  "timeInRange": {
    "targetMin": 80,
    "targetMax": 140,
    "percent": 62.3,
    "minutes": 8964
  },
  "hypo": {
    "count": 3,
    "events": [
      {
        "timestamp": "2026-03-15T02:30:00Z",
        "minValue": 68,
        "duration": 45
      }
    ]
  },
  "hyper": {
    "count": 18,
    "events": [
      {
        "timestamp": "2026-03-12T14:00:00Z",
        "maxValue": 312,
        "duration": 120
      }
    ]
  }
}
```

**Query Parameters**
- `days`: 1–90 (default 7)
- `customStartDate`: ISO 8601 (overrides days)
- `customEndDate`: ISO 8601

**Notes**
- Hypo threshold: <80 mg/dL
- Hyper threshold: >180 mg/dL (can be customized per user in Phase 2)
- Time in range: between targetMin and targetMax (from user profile)

---

### GET /glucose/{id}

Fetch a single glucose reading.

**Request**
```
GET /glucose/reading-uuid-1
Authorization: Bearer <token>
```

**Response** `200 OK`
```json
{
  "id": "reading-uuid-1",
  "timestamp": "2026-03-17T13:44:00Z",
  "value": 145,
  "source": "cgm",
  "notes": null,
  "createdAt": "2026-03-17T13:44:00Z"
}
```

---

### DELETE /glucose/{id}

Delete a glucose reading.

**Request**
```
DELETE /glucose/reading-uuid-1
Authorization: Bearer <token>
```

**Response** `204 No Content`

**Error Cases**
- `404` — Reading not found
- `403` — User does not own reading

---

## 4. Insulin Logging Endpoints

### POST /insulin

Log an insulin event.

**Request**
```json
{
  "timestamp": "2026-03-17T13:44:00Z",
  "type": "rapid",
  "units": 8.5,
  "insulinName": "NovoLog",
  "linkedFoodId": "food-uuid-123",
  "notes": "Bolus for breakfast"
}
```

**Response** `201 Created`
```json
{
  "id": "insulin-uuid-1",
  "userId": "user-uuid",
  "timestamp": "2026-03-17T13:44:00Z",
  "type": "rapid",
  "units": 8.5,
  "insulinName": "NovoLog",
  "linkedFoodId": "food-uuid-123",
  "notes": "Bolus for breakfast",
  "createdAt": "2026-03-17T13:44:00Z"
}
```

**Validation Rules**
- timestamp: ISO 8601, within last 24 hours
- type: `rapid`, `short`, `intermediate`, `long`, `mixed`
- units: 0.5–50
- insulinName: max 100 chars
- linkedFoodId: optional, must belong to same user
- notes: optional, max 500 chars

---

### GET /insulin

Fetch insulin events.

**Request**
```
GET /insulin?startTime=2026-03-10T00:00:00Z&endTime=2026-03-17T23:59:59Z&limit=100
Authorization: Bearer <token>
```

**Response** `200 OK`
```json
{
  "events": [
    {
      "id": "insulin-uuid-1",
      "timestamp": "2026-03-17T13:44:00Z",
      "type": "rapid",
      "units": 8.5,
      "insulinName": "NovoLog",
      "linkedFoodId": "food-uuid-123",
      "notes": "Bolus for breakfast"
    }
  ],
  "count": 1,
  "totalUnits": 8.5
}
```

---

### PATCH /insulin/{id}

Update an insulin event (only units and notes).

**Request**
```json
{
  "units": 9.0,
  "notes": "Adjusted bolus"
}
```

**Response** `200 OK`
```json
{
  "id": "insulin-uuid-1",
  "units": 9.0,
  "notes": "Adjusted bolus",
  "updatedAt": "2026-03-17T13:45:00Z"
}
```

---

### DELETE /insulin/{id}

Delete an insulin event.

**Request**
```
DELETE /insulin/insulin-uuid-1
Authorization: Bearer <token>
```

**Response** `204 No Content`

---

## 5. Food Logging Endpoints

### POST /food

Log a food entry.

**Request**
```json
{
  "timestamp": "2026-03-17T13:00:00Z",
  "description": "2 slices whole-wheat toast with 30g peanut butter",
  "carbs": 42,
  "protein": 12,
  "fat": 16,
  "glycemicIndex": 65,
  "linkedInsulinId": "insulin-uuid-1",
  "notes": "Breakfast"
}
```

**Response** `201 Created`
```json
{
  "id": "food-uuid-1",
  "userId": "user-uuid",
  "timestamp": "2026-03-17T13:00:00Z",
  "description": "2 slices whole-wheat toast with 30g peanut butter",
  "carbs": 42,
  "protein": 12,
  "fat": 16,
  "glycemicIndex": 65,
  "linkedInsulinId": "insulin-uuid-1",
  "notes": "Breakfast",
  "createdAt": "2026-03-17T13:00:00Z"
}
```

**Validation Rules**
- timestamp: ISO 8601, within last 24 hours
- description: required, max 500 chars
- carbs: required, 0–500g
- protein/fat: optional, 0–500g each
- glycemicIndex: optional, 0–100
- linkedInsulinId: optional, must belong to same user
- notes: optional, max 500 chars

---

### GET /food

Fetch food entries.

**Request**
```
GET /food?startTime=2026-03-10T00:00:00Z&endTime=2026-03-17T23:59:59Z&limit=100
Authorization: Bearer <token>
```

**Response** `200 OK`
```json
{
  "entries": [
    {
      "id": "food-uuid-1",
      "timestamp": "2026-03-17T13:00:00Z",
      "description": "2 slices whole-wheat toast with 30g peanut butter",
      "carbs": 42,
      "protein": 12,
      "fat": 16,
      "glycemicIndex": 65,
      "linkedInsulinId": "insulin-uuid-1"
    }
  ],
  "count": 1,
  "totalCarbs": 42
}
```

---

### PATCH /food/{id}

Update a food entry.

**Request**
```json
{
  "carbs": 45,
  "notes": "Adjusted carb estimate"
}
```

**Response** `200 OK`
```json
{
  "id": "food-uuid-1",
  "carbs": 45,
  "updatedAt": "2026-03-17T13:45:00Z"
}
```

---

### DELETE /food/{id}

Delete a food entry.

**Request**
```
DELETE /food/food-uuid-1
Authorization: Bearer <token>
```

**Response** `204 No Content`

---

## 6. Activity Logging Endpoints

### POST /activity

Log an activity.

**Request**
```json
{
  "timestamp": "2026-03-17T14:00:00Z",
  "type": "walk",
  "durationMinutes": 30,
  "intensity": "moderate",
  "estimatedCaloriesBurned": 150,
  "notes": "Brisk walk after lunch"
}
```

**Response** `201 Created`
```json
{
  "id": "activity-uuid-1",
  "userId": "user-uuid",
  "timestamp": "2026-03-17T14:00:00Z",
  "type": "walk",
  "durationMinutes": 30,
  "intensity": "moderate",
  "estimatedCaloriesBurned": 150,
  "notes": "Brisk walk after lunch",
  "createdAt": "2026-03-17T14:00:00Z"
}
```

**Validation Rules**
- timestamp: ISO 8601, within last 24 hours
- type: `walk`, `run`, `cycle`, `swim`, `gym`, `sport`, `other`
- durationMinutes: 1–1440
- intensity: `light`, `moderate`, `vigorous`
- estimatedCaloriesBurned: optional, 0–5000
- notes: optional, max 500 chars

---

### GET /activity

Fetch activity entries.

**Request**
```
GET /activity?startTime=2026-03-10T00:00:00Z&endTime=2026-03-17T23:59:59Z&limit=100
Authorization: Bearer <token>
```

**Response** `200 OK`
```json
{
  "entries": [
    {
      "id": "activity-uuid-1",
      "timestamp": "2026-03-17T14:00:00Z",
      "type": "walk",
      "durationMinutes": 30,
      "intensity": "moderate",
      "estimatedCaloriesBurned": 150
    }
  ],
  "count": 1,
  "totalDurationMinutes": 30,
  "totalCaloriesBurned": 150
}
```

---

### PATCH /activity/{id}

Update an activity entry.

**Request**
```json
{
  "durationMinutes": 35,
  "notes": "Extended walk"
}
```

**Response** `200 OK`

---

### DELETE /activity/{id}

Delete an activity entry.

**Request**
```
DELETE /activity/activity-uuid-1
Authorization: Bearer <token>
```

**Response** `204 No Content`

---

## 7. Sleep Logging Endpoints

### POST /sleep

Log a sleep entry.

**Request**
```json
{
  "date": "2026-03-17",
  "bedtimeUtc": "2026-03-18T00:30:00Z",
  "wakeTimeUtc": "2026-03-18T08:15:00Z",
  "qualityScore": 8,
  "restlessness": 25,
  "notes": "Good sleep, minimal interruptions"
}
```

**Response** `201 Created`
```json
{
  "id": "sleep-uuid-1",
  "userId": "user-uuid",
  "date": "2026-03-17",
  "bedtimeUtc": "2026-03-18T00:30:00Z",
  "wakeTimeUtc": "2026-03-18T08:15:00Z",
  "durationMinutes": 465,
  "qualityScore": 8,
  "restlessness": 25,
  "notes": "Good sleep, minimal interruptions",
  "createdAt": "2026-03-17T13:44:00Z"
}
```

**Validation Rules**
- date: YYYY-MM-DD, one entry per user per day
- bedtimeUtc/wakeTimeUtc: ISO 8601
- qualityScore: 1–10
- restlessness: optional, 0–100
- notes: optional, max 500 chars

**Note:** durationMinutes calculated server-side

---

### GET /sleep

Fetch sleep entries.

**Request**
```
GET /sleep?startDate=2026-03-10&endDate=2026-03-17&limit=100
Authorization: Bearer <token>
```

**Response** `200 OK`
```json
{
  "entries": [
    {
      "id": "sleep-uuid-1",
      "date": "2026-03-17",
      "bedtimeUtc": "2026-03-18T00:30:00Z",
      "wakeTimeUtc": "2026-03-18T08:15:00Z",
      "durationMinutes": 465,
      "qualityScore": 8,
      "restlessness": 25,
      "notes": "Good sleep, minimal interruptions"
    }
  ],
  "count": 1,
  "avgDurationMinutes": 465,
  "avgQualityScore": 8
}
```

---

### PATCH /sleep/{id}

Update a sleep entry.

**Request**
```json
{
  "qualityScore": 7,
  "notes": "Some interruptions due to alarm"
}
```

**Response** `200 OK`

---

### DELETE /sleep/{id}

Delete a sleep entry.

**Request**
```
DELETE /sleep/sleep-uuid-1
Authorization: Bearer <token>
```

**Response** `204 No Content`

---

## 8. CGM Integration Endpoints

### POST /cgm/authorize

Authorize CGM provider (Dexcom, Freestyle, etc.).

**Request**
```json
{
  "provider": "dexcom",
  "authCode": "authorization_code_from_dexcom_oauth"
}
```

**Response** `200 OK`
```json
{
  "provider": "dexcom",
  "isConnected": true,
  "lastSync": null,
  "nextSyncIn": "~5 minutes",
  "message": "Dexcom connected successfully. First sync will occur automatically."
}
```

**Notes**
- Exchanges auth code for access token (done server-side)
- Stores encrypted access token in database
- Initiates first background sync

**Error Cases**
- `400` — Invalid auth code
- `409` — Provider already connected (must disconnect first)

---

### POST /cgm/sync

Manually trigger CGM sync.

**Request**
```json
{}
```

**Response** `202 Accepted`
```json
{
  "syncId": "sync-uuid-1",
  "status": "in_progress",
  "estimatedCompletionTime": "30 seconds"
}
```

Check status:
```
GET /cgm/sync/sync-uuid-1
Authorization: Bearer <token>
```

**Response**
```json
{
  "syncId": "sync-uuid-1",
  "status": "completed",
  "readingsAdded": 288,
  "readingsSkipped": 0,
  "lastReadingTime": "2026-03-17T13:44:00Z",
  "completedAt": "2026-03-17T13:45:00Z"
}
```

---

### GET /cgm/status

Fetch CGM connection status.

**Request**
```
GET /cgm/status
Authorization: Bearer <token>
```

**Response** `200 OK`
```json
{
  "provider": "dexcom",
  "isConnected": true,
  "lastSync": "2026-03-17T13:40:00Z",
  "nextAutoSync": "2026-03-17T13:45:00Z",
  "readingsToday": 288,
  "accessTokenExpiresAt": "2026-04-17T00:00:00Z"
}
```

---

### POST /cgm/disconnect

Disconnect CGM provider.

**Request**
```json
{
  "provider": "dexcom"
}
```

**Response** `200 OK`
```json
{
  "success": true,
  "message": "Dexcom disconnected",
  "historicalDataRetained": true
}
```

---

## 9. Insights Endpoints

### GET /insights/latest

Fetch latest insights for user.

**Request**
```
GET /insights/latest?limit=10
Authorization: Bearer <token>
```

**Response** `200 OK`
```json
{
  "insights": [
    {
      "id": "insight-uuid-1",
      "type": "spike_pattern",
      "category": "food",
      "title": "Pasta causes delayed spikes",
      "description": "You experienced glucose spikes 2–3 hours after eating pasta 6 times in the past month.",
      "confidence": 0.92,
      "actionable": true,
      "suggestedAction": "Consider bolusing 20 minutes earlier before pasta, or reduce portion size",
      "linkedDataId": "food-uuid-5",
      "discoveredAt": "2026-03-15T10:00:00Z",
      "rank": 1
    },
    {
      "id": "insight-uuid-2",
      "type": "pattern",
      "category": "activity",
      "title": "Evening walks improve overnight glucose",
      "description": "Your 7-day average after-dinner walks is 92 mg/dL, vs. 145 mg/dL on no-walk days.",
      "confidence": 0.78,
      "actionable": true,
      "suggestedAction": "Continue evening walks to stabilize overnight glucose",
      "discoveredAt": "2026-03-12T10:00:00Z",
      "rank": 2
    }
  ],
  "count": 2,
  "lastGeneratedAt": "2026-03-17T10:00:00Z"
}
```

**Query Parameters**
- `limit`: 1–50 (default 10)
- `category`: `food`, `activity`, `insulin`, `sleep`, `all` (default `all`)
- `includeArchived`: boolean (default false)

---

### GET /rules

Fetch personal rules discovered by the app.

**Request**
```
GET /rules?category=food&isActive=true
Authorization: Bearer <token>
```

**Response** `200 OK`
```json
{
  "rules": [
    {
      "id": "rule-uuid-1",
      "ruleText": "4g fast-acting carbs + 15-min walk brings glucose down 40 mg/dL",
      "category": "food",
      "occurrenceCount": 12,
      "accuracyPercent": 91,
      "isActive": true,
      "userConfidence": 9,
      "discoveredAt": "2026-03-10T08:00:00Z"
    }
  ],
  "count": 1
}
```

---

## 10. Regime Endpoints

### POST /regime

Create a new regime.

**Request**
```json
{
  "name": "Weekday High-Activity",
  "description": "For days with gym + extra walking",
  "mealsPerDay": 4,
  "mealTimings": ["07:00", "12:30", "15:30", "19:00"],
  "insulinSchedule": [
    {
      "mealIndex": 0,
      "insulinRatio": 10,
      "bolusType": "rapid"
    },
    {
      "mealIndex": 1,
      "insulinRatio": 12,
      "bolusType": "rapid"
    },
    {
      "mealIndex": 2,
      "insulinRatio": 10,
      "bolusType": "rapid"
    },
    {
      "mealIndex": 3,
      "insulinRatio": 11,
      "bolusType": "rapid"
    }
  ],
  "recommendedActivities": ["walk", "gym"],
  "isActive": false
}
```

**Response** `201 Created`
```json
{
  "id": "regime-uuid-1",
  "userId": "user-uuid",
  "name": "Weekday High-Activity",
  "description": "For days with gym + extra walking",
  "mealsPerDay": 4,
  "mealTimings": ["07:00", "12:30", "15:30", "19:00"],
  "insulinSchedule": [...],
  "recommendedActivities": ["walk", "gym"],
  "isActive": false,
  "source": "user_created",
  "createdAt": "2026-03-17T13:44:00Z"
}
```

---

### GET /regime

Fetch all regimes.

**Request**
```
GET /regime
Authorization: Bearer <token>
```

**Response** `200 OK`
```json
{
  "regimes": [
    {
      "id": "regime-uuid-1",
      "name": "Weekday High-Activity",
      "description": "For days with gym + extra walking",
      "mealsPerDay": 4,
      "mealTimings": ["07:00", "12:30", "15:30", "19:00"],
      "isActive": true,
      "source": "user_created"
    },
    {
      "id": "regime-uuid-2",
      "name": "Weekend Relaxed",
      "mealsPerDay": 3,
      "isActive": false,
      "source": "user_created"
    }
  ],
  "count": 2,
  "activeRegimeId": "regime-uuid-1"
}
```

---

### PATCH /regime/{id}

Update a regime.

**Request**
```json
{
  "name": "Weekday High-Activity (Updated)",
  "mealsPerDay": 4,
  "mealTimings": ["07:30", "13:00", "15:30", "19:30"],
  "isActive": true
}
```

**Response** `200 OK`

---

### DELETE /regime/{id}

Delete a regime.

**Request**
```
DELETE /regime/regime-uuid-1
Authorization: Bearer <token>
```

**Response** `204 No Content`

**Error Cases**
- `403` — Cannot delete active regime (must switch to another first)

---

## 11. Health Check & Monitoring

### GET /health

API health check.

**Request**
```
GET /health
```

**Response** `200 OK`
```json
{
  "status": "ok",
  "timestamp": "2026-03-17T13:44:00Z",
  "uptime": 86400,
  "database": "connected",
  "version": "1.0.0"
}
```

---

## 12. OpenAPI/Swagger

Full OpenAPI 3.0 specification available at:

```
GET /api/v1/openapi.json
```

Swagger UI available at:
```
GET /docs
```

ReDoc available at:
```
GET /redoc
```

---

## Implementation Notes

### Request/Response Latency Targets

| Endpoint | Target | Notes |
|----------|--------|-------|
| Auth (login) | <200ms | Includes password hashing |
| Glucose (create) | <50ms | Instant validation + storage |
| Glucose (fetch 7d) | <100ms | TimescaleDB vectorized query |
| Insights (fetch) | <500ms | Compute on-demand or cache |
| Stats (compute) | <1s | May do aggregation |

### Rate Limiting (MVP)

- **Per authenticated user:** 100 requests/minute
- **Per unauthenticated IP:** 10 requests/minute (auth endpoints only)
- **WebSocket connections:** 1 per user
- **Data upload:** 1MB/minute per user

### Pagination Defaults

- Default limit: 50
- Max limit: 1000
- Use cursor-based pagination for large datasets (Phase 2)

---

**Authored by:** MVP Engineer  
**Status:** Ready for implementation  
**Last Updated:** 2026-03-17
