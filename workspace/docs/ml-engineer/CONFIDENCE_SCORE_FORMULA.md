# Confidence Score Formula — Detailed Implementation

**Date:** 2026-03-19  
**Version:** 1.0  
**Purpose:** Precise specification for spike detection confidence scoring (multi-factor approach)

---

## Executive Summary

Confidence score reflects the algorithm's certainty that a detected glucose event is a **true physiological spike** (not sensor noise, artifact, or transient fluctuation).

**Output Range:** 0.0 – 1.0 (float)  
**Default Thresholds:**
- Display to user: ≥0.60 (60% confidence minimum)
- Causal attribution: ≥0.80 (80% confidence for "food caused spike")
- High confidence badge: ≥0.85 (85% confidence)

---

## Mathematical Formula

### Component 1: Rise Magnitude Score (Weight: 40%)

**Measures:** How large was the glucose rise from baseline to peak?

**Rationale:** Small rises (5–10 mg/dL) are often sensor noise. Large rises (>70 mg/dL) are almost always meaningful physiological events.

**Formula:**
```
rise_mg_dL = peak_glucose - baseline_glucose
rise_magnitude_score = min(rise_mg_dL / 150.0, 1.0)
```

**Normalization Factor:** 150 mg/dL
- A 150 mg/dL rise = 100% confidence (definitive spike)
- A 75 mg/dL rise = 50% confidence
- A 15 mg/dL rise = 10% confidence (likely noise)

**Examples:**
| Rise | Formula | Score | Interpretation |
|------|---------|-------|-----------------|
| 5 mg/dL | 5/150 | 0.03 | Sensor noise |
| 15 mg/dL | 15/150 | 0.10 | Minimal change |
| 30 mg/dL | 30/150 | 0.20 | Small rise |
| 75 mg/dL | 75/150 | 0.50 | Moderate rise |
| 120 mg/dL | min(120/150, 1.0) | 0.80 | Large rise |
| 150+ mg/dL | min(150+/150, 1.0) | 1.00 | Definitive spike |

---

### Component 2: Sustained Elevation Score (Weight: 30%)

**Measures:** Was the glucose elevated for multiple consecutive readings (not a single outlier)?

**Rationale:** 
- A single high reading = likely sensor artifact
- 3+ consecutive readings above baseline = real physiological event
- 8+ readings = sustained plateau (strong evidence)

**Formula:**
```
spike_readings = glucose_values[spike_start : spike_end]
baseline = glucose_values[spike_start]
elevation_margin = 5.0  # readings must be >baseline+5 to count as "elevated"

above_count = count(g > baseline + elevation_margin for g in spike_readings)
total_readings = len(spike_readings)

sustained_elevation_score = above_count / max(total_readings, 1)
```

**Interpretation:**
- 1/8 readings above → sustained_score = 0.125 (likely artifact)
- 3/8 readings above → sustained_score = 0.375 (weak evidence)
- 6/8 readings above → sustained_score = 0.75 (sustained spike)
- 8/8 readings above → sustained_score = 1.0 (full plateau)

**Examples:**
| Readings Above Baseline | Total Readings | Score | Interpretation |
|---|---|---|---|
| 1/10 | 10 | 0.10 | Outlier artifact |
| 3/10 | 10 | 0.30 | Weak/transient |
| 5/10 | 10 | 0.50 | Marginal |
| 8/10 | 10 | 0.80 | Strong evidence |
| 10/10 | 10 | 1.00 | Definitive plateau |

---

### Component 3: Peak Clarity Score (Weight: 30%)

**Measures:** Is there a clear, well-defined peak vs. noisy oscillations?

**Rationale:** 
- True spikes have a smooth rise-and-fall shape with a clear peak
- High variance near the peak suggests sensor noise, not a real spike
- Low variance = high confidence

**Formula:**
```
peak_window_size = 5  # ±2 readings around peak
peak_window_start = max(spike_start, peak_idx - 2)
peak_window_end = min(spike_end, peak_idx + 3)

peak_window_readings = glucose_values[peak_window_start : peak_window_end]
peak_variance = variance(peak_window_readings)

# Maximum acceptable variance (tuned)
MAX_ACCEPTABLE_VARIANCE = 200.0  # ~14 mg/dL std dev

peak_clarity_score = 1.0 - min(peak_variance / MAX_ACCEPTABLE_VARIANCE, 1.0)
```

**Interpretation:**
- variance = 5 → peak_clarity_score = 1.0 - (5/200) = 0.975 (very smooth peak)
- variance = 50 → peak_clarity_score = 1.0 - (50/200) = 0.75 (some noise)
- variance = 100 → peak_clarity_score = 1.0 - (100/200) = 0.50 (moderate noise)
- variance = 200 → peak_clarity_score = 1.0 - (200/200) = 0.00 (extremely noisy)
- variance = 500 → peak_clarity_score = max(0, 1.0 - (500/200)) = 0.0 (clamped at 0)

**Examples:**
| Peak Variance | Score | Interpretation |
|---|---|---|
| 0–20 | 0.90–1.00 | Extremely clean peak |
| 20–50 | 0.75–0.90 | Clean peak |
| 50–100 | 0.50–0.75 | Moderate noise |
| 100–200 | 0.00–0.50 | High noise |
| >200 | 0.0 | Unacceptably noisy |

---

## Final Confidence Score (Weighted Average)

**Formula:**
```
confidence = (
    0.40 * rise_magnitude_score +
    0.30 * sustained_elevation_score +
    0.30 * peak_clarity_score
)
```

**Weights Rationale:**
- **Rise Magnitude (40%):** Most important — separates noise from signal
- **Sustained Elevation (30%):** Confirms spike is not transient
- **Peak Clarity (30%):** Validates signal quality

**Result:** confidence ∈ [0.0, 1.0]

---

## Confidence Score Examples (Real Scenarios)

### Example 1: Clear Post-Meal Spike ✅

**Scenario:**
- Baseline: 95 mg/dL
- Peak: 180 mg/dL (85 min post-meal)
- Rise: 85 mg/dL
- Duration: 8 readings (40 min), all elevated
- Peak variance: 15

**Calculation:**
```
rise_score = 85 / 150 = 0.567
sustained_score = 8 / 8 = 1.0
clarity_score = 1.0 - (15 / 200) = 0.925

confidence = 0.40 * 0.567 + 0.30 * 1.0 + 0.30 * 0.925
           = 0.227 + 0.300 + 0.278
           = 0.805
```

**Verdict:** HIGH CONFIDENCE (0.805) ✅ — Safe for display & causal attribution

---

### Example 2: Sensor Artifact (Single Spike Reading)

**Scenario:**
- Baseline: 105 mg/dL
- Erroneous reading: 285 mg/dL (single spike)
- Next reading: 108 mg/dL (returns to normal)
- Rise: 180 mg/dL (large, but only 1 reading)
- Duration: 2 readings total, 1 elevated
- Peak variance: 360 (noisy spike)

**Calculation:**
```
rise_score = min(180 / 150, 1.0) = 1.0
sustained_score = 1 / 2 = 0.5 (only 1 of 2 readings above baseline)
clarity_score = 1.0 - min(360 / 200, 1.0) = 0.0 (clamped)

confidence = 0.40 * 1.0 + 0.30 * 0.5 + 0.30 * 0.0
           = 0.40 + 0.15 + 0.0
           = 0.55
```

**Verdict:** LOW CONFIDENCE (0.55) ❌ — Not surfaced; likely artifact

---

### Example 3: Gradual, Sustained Elevation (Dawn Effect)

**Scenario:**
- Baseline (22:00): 115 mg/dL
- Peak (07:30): 165 mg/dL
- Rise: 50 mg/dL (gradual overnight)
- Duration: 10 readings (50 min), 9 elevated
- Peak variance: 25

**Calculation:**
```
rise_score = 50 / 150 = 0.333
sustained_score = 9 / 10 = 0.9
clarity_score = 1.0 - (25 / 200) = 0.875

confidence = 0.40 * 0.333 + 0.30 * 0.9 + 0.30 * 0.875
           = 0.133 + 0.270 + 0.263
           = 0.666
```

**Verdict:** MODERATE CONFIDENCE (0.666) ⚠️ — Display with "Learning Pattern" label

---

### Example 4: Extreme Spike (Post-High Glycemic Index Food)

**Scenario:**
- Baseline: 88 mg/dL
- Peak: 245 mg/dL (40 min post-meal)
- Rise: 157 mg/dL (extreme)
- Duration: 12 readings (60 min), all elevated
- Peak variance: 8

**Calculation:**
```
rise_score = min(157 / 150, 1.0) = 1.0
sustained_score = 12 / 12 = 1.0
clarity_score = 1.0 - (8 / 200) = 0.96

confidence = 0.40 * 1.0 + 0.30 * 1.0 + 0.30 * 0.96
           = 0.40 + 0.30 + 0.288
           = 0.988
```

**Verdict:** VERY HIGH CONFIDENCE (0.988) ✅✅ — Safe for aggressive intervention recommendations

---

## Confidence Threshold Policy

### User Display Rules

| Confidence | Display | Label | Actionability |
|---|---|---|---|
| 0.85–1.0 | ✅ YES | "High Confidence" | Safe for recommendations |
| 0.70–0.84 | ✅ YES | "Moderate Confidence" | Informational, learning |
| 0.60–0.69 | ⚠️ MAYBE | "Low Confidence" | Data-gathering only |
| <0.60 | ❌ NO | (not shown) | Too uncertain |

### Causal Attribution Rules

**Food/Activity → Spike Attribution** (shown in Insights)

| Confidence | Attribution | Wording |
|---|---|---|
| ≥0.80 | Likely causal | "Pasta caused your spike (+70 mg/dL, 8 times)" |
| 0.70–0.79 | Possible causal | "Pasta may cause spikes (5 out of 8 meals)" |
| <0.70 | Not causal | (rule not surfaced) |

### Pattern Discovery Rules

**Correlation Analysis Threshold**

| Correlation (r) | Confidence | Pattern shown? |
|---|---|---|
| r > 0.7 | High | ✅ YES — "Strong pattern" |
| r = 0.5–0.7 | Moderate | ✅ YES — "Emerging pattern" |
| r = 0.3–0.5 | Weak | ⚠️ MAYBE — "Possible pattern" (low priority) |
| r < 0.3 | Very weak | ❌ NO — "Need more data" |

---

## Implementation Pseudocode

```python
def compute_confidence_score(glucose_readings, spike_start_idx, peak_idx, spike_end_idx):
    """
    Compute spike confidence score (0.0–1.0).
    
    Args:
        glucose_readings: list[float] — glucose values (mg/dL)
        spike_start_idx: int — index where spike begins
        peak_idx: int — index of peak glucose
        spike_end_idx: int — index where spike resolves
    
    Returns:
        confidence: float [0.0, 1.0]
        breakdown: dict — detailed component scores for user explanation
    """
    
    # === COMPONENT 1: Rise Magnitude Score ===
    baseline = glucose_readings[spike_start_idx]
    peak_glucose = glucose_readings[peak_idx]
    rise = peak_glucose - baseline
    
    rise_magnitude_score = min(rise / 150.0, 1.0)
    
    # === COMPONENT 2: Sustained Elevation Score ===
    spike_readings = glucose_readings[spike_start_idx:spike_end_idx + 1]
    elevation_margin = 5.0
    above_count = sum(1 for g in spike_readings if g > baseline + elevation_margin)
    total_count = len(spike_readings)
    
    sustained_elevation_score = above_count / max(total_count, 1)
    
    # === COMPONENT 3: Peak Clarity Score ===
    peak_window_start = max(spike_start_idx, peak_idx - 2)
    peak_window_end = min(spike_end_idx + 1, peak_idx + 3)
    peak_window = glucose_readings[peak_window_start:peak_window_end]
    
    if len(peak_window) > 1:
        peak_variance = variance(peak_window)
    else:
        peak_variance = 0.0
    
    max_acceptable_variance = 200.0
    peak_clarity_score = 1.0 - min(peak_variance / max_acceptable_variance, 1.0)
    
    # === WEIGHTED FINAL SCORE ===
    confidence = (
        0.40 * rise_magnitude_score +
        0.30 * sustained_elevation_score +
        0.30 * peak_clarity_score
    )
    
    # Clamp to [0, 1]
    confidence = max(0.0, min(confidence, 1.0))
    
    # Return score + breakdown
    breakdown = {
        "riseMagnitudeScore": round(rise_magnitude_score, 3),
        "sustainedElevationScore": round(sustained_elevation_score, 3),
        "peakClarityScore": round(peak_clarity_score, 3),
        "rise_mg_dL": round(rise, 1),
        "baseline_mg_dL": round(baseline, 1),
        "peak_mg_dL": round(peak_glucose, 1),
        "duration_readings": total_count,
        "peak_variance": round(peak_variance, 1)
    }
    
    return confidence, breakdown
```

---

## Tuning Parameters (Phase 1)

These can be adjusted if real-world performance differs:

| Parameter | Phase 1 Default | Tuning Range | Notes |
|---|---|---|---|
| `rise_normalization_factor` | 150 mg/dL | 100–200 | Lower = more sensitive to small rises |
| `elevation_margin` | 5 mg/dL | 3–10 | Minimum rise above baseline to count as "elevated" |
| `max_acceptable_variance` | 200 | 100–400 | Tolerance for peak noise |
| `weight_rise` | 0.40 | 0.30–0.50 | How much magnitude matters |
| `weight_sustained` | 0.30 | 0.20–0.40 | How much duration matters |
| `weight_clarity` | 0.30 | 0.20–0.40 | How much peak quality matters |
| `confidence_display_threshold` | 0.60 | 0.50–0.70 | Minimum to show to user |
| `confidence_causal_threshold` | 0.80 | 0.75–0.90 | Minimum for "food caused spike" |
| `confidence_high_badge_threshold` | 0.85 | 0.80–0.95 | Minimum for "High Confidence" badge |

**Tuning Strategy:**
1. Test ROC detector on Seb's data (Week 1–2)
2. If F1 <0.75: Adjust parameters iteratively
3. Validate on pilot data (Week 3+)
4. Document final tuned values in model manifest

---

## API Output Format

**Response JSON (included in spike object):**
```json
{
  "spikeId": "spike_uuid_123",
  "timestamp": "2026-03-19T12:35:00Z",
  "peakGlucose_mg_dL": 180.0,
  "baselineGlucose_mg_dL": 95.0,
  "rise_mg_dL": 85.0,
  "confidence": 0.805,
  "confidenceBreakdown": {
    "riseMagnitudeScore": 0.567,
    "sustainedElevationScore": 1.0,
    "peakClarityScore": 0.925
  },
  "confidenceLabel": "High Confidence",
  "spikeType": "post_meal",
  "duration_min": 40,
  "signals": {
    "rocSignal": true,
    "thresholdSignal": true,
    "baselineDeviation": true
  }
}
```

**UX Display (Suggested):**
```
Spike Detected at 12:35 PM
━━━━━━━━━━━━━━━━━━━━━━━━
Peak: 180 mg/dL (+85 from baseline)
Duration: 40 minutes
Status: ✅ High Confidence

Why confident?
• Large rise (+85 mg/dL) = ✓
• Sustained for 40 min = ✓
• Clean peak shape = ✓
```

---

## References & Related Docs

- `SPIKE_DETECTION.md` — Algorithm design & thresholds
- `WEEK_1_PLAN.md` — Confidence scoring requirements
- `SHARED-API-CONTRACT.md` — API field specifications

---

**Status:** READY FOR IMPLEMENTATION  
**Author:** ML Engineer  
**Date:** 2026-03-19  
**For:** MVP Engineer (implementation) + UX Lead (display design)
