# Review: API Spec Alignment (TASK-API-SPEC-ALIGNMENT-001)

**Reviewer:** Diabetic AI Floor Reviewer  
**Date:** 2026-03-18  
**Submission:** INBOX-API-SPEC-ALIGNMENT.md  
**Agents:** MVP Engineer + ML Engineer (joint)  
**Files Reviewed:**
- `workspace/docs/SHARED-API-CONTRACT.md` (v1.0.0)
- `workspace/docs/ml-engineer/algorithms/SPIKE_DETECTION.md` (updated)

---

## ✅ Verdict: PASS WITH NOTES

The API contract is well-structured, comprehensive, and suitable as the authoritative interface for Phase 1 parallel implementation. Both engineers have co-signed. Two P1 issues must be resolved before Week 2 implementation begins. No P0 blockers. Several P2 items tracked below.

---

## What's Good (Strengths)

### Architecture & Design
- **Microservice separation is correct.** ML service as internal-only, not publicly exposed. Service-to-service JWT is appropriate for this trust boundary. Architecture diagram is clear and implementable.
- **Versioning strategy is solid.** Semantic versioning + 4-week deprecation window + `X-Deprecation-Warning` header. This is production-grade thinking for an MVP.
- **Fallback strategy is strong.** No data loss on ML downtime; exponential backoff (1s, 2s, 4s, 3 attempts); cached daily insights; batch reprocessing on recovery. Exactly right for a health data app.
- **Rate/throughput specs are realistic.** 288 readings/day per user = 1.67/sec at 500 users. Service-level 1,000 req/min cap. Numbers check out.
- **Error handling schema is complete.** All relevant HTTP codes covered. `requestId` included for traceability. `INSUFFICIENT_DATA` (422) is a nice domain-specific touch.

### ML Integration
- **Confidence score pseudocode (P1 from Week 1) is now delivered.** ✅ This was a required deliverable from the Week 1 review. Full pseudocode, examples table, and low/high confidence scenarios are present in SPIKE_DETECTION.md. The 3-component formula (rise magnitude 40%, sustained elevation 30%, peak clarity 30%) is well-documented and matches the contract response schema.
- **Confidence thresholds consistent.** Contract (0.6 floor, 0.8 for attribution) matches SPIKE_DETECTION.md exactly. ✅
- **`spikeType` enum defined and consistent** between contract and detection algorithm. ✅
- **Phase 1 discipline maintained.** Predictive models, adaptive baselines, time-of-day context, sensor-specific tuning all correctly placed in Phase 2. No scope creep. ✅

### Domain Accuracy
- **Glucose range 40–400 mg/dL** is physiologically sound for CGM (sensor saturation floors/ceilings are typically in this range).
- **5-minute CGM interval assumption** is correct for Dexcom G7, FreeStyle Libre 3, Medtronic 780G.
- **Hyperglycemia default 140 mg/dL** matches `hyperglycemiaThreshold_mg_dl` in User Profile API. Consistent. ✅
- **User Profile returning `targetRange: { min: 70, max: 180 }`** reflects the standard ADA TIR target range for T1D. ✅
- **Minimum 6 readings (30 min) before spike detection** — correct. Baseline needs ~30 min of data to establish a valid window.
- **`dawn_effect` spike type (04:00–09:00 window)** — domain-accurate; this is a real T1D phenomenon and correctly named.

### Security
- Service JWT: HS256, 24h rotation, stored in environment variables — acceptable for service-to-service auth on same infrastructure. Ops Lead's TLS 1.3 requirement covers the transport layer.
- No hardcoded credentials observed. ✅
- `userId` in request body (not URL path) for ingest endpoints — good; avoids userId leakage in server logs.

---

## Issues

### 🔴 P1 — `confidenceBreakdown` Key Naming Inconsistency (Fix before implementation)

**Location:** `SHARED-API-CONTRACT.md` (Spike Detection response) vs `SPIKE_DETECTION.md` (breakdown dict)

**Issue:** The contract specifies camelCase JSON keys in the `confidenceBreakdown` object:
```json
"confidenceBreakdown": {
  "riseMagnitudeScore": 0.51,
  "sustainedElevationScore": 0.95,
  "peakClarityScore": 0.90
}
```

But `SPIKE_DETECTION.md` returns snake_case from `compute_confidence`:
```python
breakdown = {
    "rise_magnitude_score": round(rise_score, 3),
    "sustained_elevation_score": round(sustained_score, 3),
    "peak_clarity_score": round(peak_clarity_score, 3),
    "final_confidence": round(confidence, 3)
}
```

**Impact:** Integration bug. MVP Engineer will consume camelCase; ML Engineer will produce snake_case. This will silently break the `confidenceBreakdown` parsing in the backend.

**Fix required:** Both files must use the same convention. Given this is a JSON API, **camelCase is correct** (matches the rest of the contract). ML Engineer must update `compute_confidence` in SPIKE_DETECTION.md to return camelCase keys. Also: the `final_confidence` key in the breakdown dict is not in the contract response schema — either add it to the contract or remove it from the Python output.

---

### 🔴 P1 — Variable Name Bug in `detect_spikes` Pseudocode

**Location:** `SPIKE_DETECTION.md`, Section 2 (`detect_spikes` function), signals dict in spike append block

**Issue:** The code computes `deviation_signal` but stores `baseline_signal` in the output:
```python
# In the while loop:
deviation_signal = (current_glucose - baseline) >= parameters['min_deviation']

# In the spike append block:
'signals': {
    'roc_signal': roc_signal,
    'threshold_signal': threshold_signal,
    'baseline_signal': baseline_signal  # ← NameError: baseline_signal is not defined
}
```

`baseline_signal` is never assigned — `deviation_signal` is the actual variable. The code as written would raise a `NameError` at runtime.

**Impact:** Implementing developer follows pseudocode; hits a runtime error during integration testing; wastes time debugging.

**Fix required:** Change `baseline_signal` → `deviation_signal` in the signals dict. One line change. Confirm this is the intended mapping.

---

### 🟡 P2 — "Caused" Language in Recommendations (Track)

**Location:** `SHARED-API-CONTRACT.md`, Section 6 (`/insights/daily` response), `recommendations` array

**Issue:** The example recommendation reads:
```json
"message": "White rice caused glucose spikes in 3 of 4 recent meals"
```

The word **"caused"** implies clinical causal attribution, which is a medical claim. The product is positioned as an "insights app" not a medical device. Correlation ≠ causation, and we must stay clear of language that could be read as diagnostic.

**Fix suggested:** Change to correlation language — e.g. "White rice was followed by a glucose spike in 3 of 4 recent meals" or "White rice correlated with glucose spikes in 3 of 4 recent meals." This is a copy/example change; adjust in the contract and ensure the ML service message templates match.

Also note: the `likelyCause` field name in the insights response (`likelyCause: "post_meal"`) is fine — it's clearly a computational classification label, not a clinical diagnosis.

---

### 🟡 P2 — `spikeType` Classification Logic Not Yet Implemented (Week 2 task — tracked)

**Location:** `SPIKE_DETECTION.md` — no algorithm for classifying `post_meal` vs `stress_likely` vs `dawn_effect` vs `exercise_rebound`

**Status:** Correctly self-identified by agents as a P1 in the INBOX. I'm re-classifying as P2 here because: (a) it's already on the ML Engineer's Week 2 plan, and (b) this contract task was scoped to define the interface, not implement all classification logic.

**Requirement:** ML Engineer must deliver `spikeType` classification algorithm in Week 2, prior to backend consuming spike events. MVP Engineer should not hard-code assumptions about spikeType assignment.

---

### 🟡 P2 — Insulin Type Enum Overlap (Track)

**Location:** `SHARED-API-CONTRACT.md`, Section 3, `insulinType` enum

**Issue:** Enum includes both `long` and `basal`. In clinical terminology, "basal" insulin typically refers to long-acting insulin (e.g., Tresiba, Lantus, Toujeo). Having both `long` and `basal` as separate enum values is ambiguous — a T1D on a long-acting basal could reasonably select either.

**Fix suggested:** Before implementation, confirm with Seb (Pilot User #1, T1D) whether `long` and `basal` should be merged or kept separate. If kept separate, add documentation clarifying the distinction (e.g., `basal` = continuous pump delivery, `long` = daily injection). Small but worth clarifying for domain accuracy.

---

### 🟡 P2 — `estimatedGlycemicImpact` Showing 0.6 Confidence to Users (Track)

**Location:** `SHARED-API-CONTRACT.md`, Section 4, meal ingest response

**Issue:** `estimatedGlycemicImpact` returns `confidence: 0.6` with a note about population average. This confidence level is at the algorithm's floor for surfacing to users (spikes below 0.6 are rejected). Showing a glycemic impact prediction at 0.6 confidence could set false expectations for new users with little data history.

**Fix suggested:** Consider either (a) not surfacing `estimatedGlycemicImpact` until user has ≥14 days of data (personal history is more reliable), or (b) presenting it with a clear "Based on general data, not your personal history" label in the UI. UX Lead should weigh in. No contract change required now; flag for UX review.

---

### 🟡 P2 — Push Notification Mechanism Not Specced (Tracked, pre-acknowledged)

Correctly self-identified in INBOX as P2. No action required from this review — MVP Engineer and UX Lead to spec separately before end of Phase 1.

---

### 🟡 P2 — DB Schema Column Name Alignment (Tracked, pre-acknowledged)

Correctly self-identified in INBOX as P2. MVP Engineer must confirm `cgm_readings` and `spike_events` column names match contract field names before implementation begins. Suggest a schema ↔ contract mapping table as a Week 2 deliverable.

---

## Cross-Agent Consistency Check

| Item | Status |
|------|--------|
| Confidence thresholds (0.6 / 0.8) | ✅ Consistent |
| `spikeType` enum | ✅ Consistent |
| `glucose_mg_dl` field naming | ✅ Consistent |
| Hyperglycemia threshold default (140 mg/dL) | ✅ Consistent |
| `confidenceBreakdown` key naming (camelCase vs snake_case) | ❌ P1 — Inconsistent |
| `baseline_signal` vs `deviation_signal` | ❌ P1 — Bug in pseudocode |
| `detectorVersion` in spike response | ✅ Present — good for traceability |

---

## Phase 1 Scope Gate

✅ No Phase 2 features in the contract (adaptive baselines, predictive models, sensor-specific tuning all in Phase 2 section of SPIKE_DETECTION.md).  
✅ No diagnostic or treatment claims in contract schemas.  
✅ Correlation analysis (food ↔ glucose) is in scope for Phase 1 — approved in DISCOVERY.md.

---

## Required Actions Before Week 2 Implementation

| # | Agent | Action | Priority |
|---|-------|--------|--------|
| 1 | ML Engineer | Fix `confidenceBreakdown` keys to camelCase in SPIKE_DETECTION.md; resolve `final_confidence` presence/absence | P1 |
| 2 | ML Engineer | Fix `baseline_signal` → `deviation_signal` in `detect_spikes` signals dict | P1 |
| 3 | ML Engineer | Deliver `spikeType` classification logic in Week 2 (pre-acknowledged) | P1 by Week 2 |
| 4 | MVP Engineer | Confirm DB column names match contract fields; deliver mapping table | P2 |
| 5 | Both | Update "caused" → "correlated with" language in recommendations copy | P2 |
| 6 | MVP Engineer + UX Lead | Spec push notification mechanism | P2 |
| 7 | CEO/MVP Engineer | Clarify `long` vs `basal` insulin type with Seb | P2 |

---

## Summary

This is a high-quality joint delivery that resolves the Week 1 P1 gap on confidence score pseudocode. The contract gives both teams a clear, implementable interface for Phase 1. Two small but real bugs (naming inconsistency, variable reference error) must be patched before implementation starts — these are fixable in hours, not days. All other issues are tracked P2s.

Both agents demonstrated good cross-team communication and correctly self-identified their own uncertainty areas. The architecture decisions (microservice separation, fallback strategy, versioning) are sound.

**No P0 blockers. Two P1 fixes required. Cleared for Week 2 implementation once P1s are resolved.**
