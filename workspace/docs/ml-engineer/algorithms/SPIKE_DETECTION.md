# Spike Detection Algorithm — Phase 1

## Overview

Glucose spikes are rapid rises in blood glucose, typically triggered by food intake, stress, or illness. Detecting spikes is foundational for understanding personal glucose patterns and generating actionable insights.

**Goal:** Identify spikes in real-time CGM data with high confidence, enabling causal attribution (e.g., "Pizza caused a 150 mg/dL spike").

---

## 1. Algorithm Design

### 1.1 Core Approach: Hybrid Multi-Signal Detection

We combine three complementary signals to maximize accuracy while minimizing false positives:

1. **Rate-of-Change (RoC)** — rapid glucose rise
2. **Absolute Threshold** — crossing into hyperglycemic range
3. **Baseline Deviation** — departure from expected trajectory

This hybrid approach is robust to:
- Sensor noise (small spikes ~5 mg/dL are ignored)
- Baseline shifts (e.g., user's "normal" range varies day-to-day)
- Physiological variability (normal meals cause different rise rates)

### 1.2 Input Data Assumptions

- **CGM Interval:** 5-minute readings (standard for Dexcom, FreeStyle, Medtronic)
- **Glucose Unit:** mg/dL (conversion available for mmol/L)
- **Data Quality:** ≥95% valid readings (missing/invalid flagged separately)
- **History Window:** ≥30 min of valid data before spike detection (to establish baseline)

### 1.3 Algorithm Parameters (Tunable)

| Parameter | Value | Rationale | Tuning |
|-----------|-------|-----------|--------|
| `min_roc_threshold` | 5 mg/dL per 5 min | Detects notable glucose rise; avoids noise | Adjust down for sensitivity, up for specificity |
| `sustained_duration` | 15 min (3 readings) | Confirms spike is not transient | Increase for stricter confirmation |
| `roc_window` | 5 readings (25 min) | Smooths instantaneous RoC | Increase for smoother baseline, decrease for responsiveness |
| `baseline_percentile` | 50th (median) | User's expected glucose level | Use 25th for conservative, 75th for aggressive |
| `max_realistic_roc` | 50 mg/dL per 5 min | Flags sensor errors (unrealistic physiology) | Adjust per sensor type |
| `confidence_threshold` | 0.6 (60%) | Minimum confidence to flag spike | Lower = more detections, higher = fewer false positives |

---

## 2. Algorithm Pseudocode

```python
def detect_spikes(glucose_readings, timestamps, parameters):
    """
    Detect glucose spikes in CGM data.
    
    Input:
      glucose_readings: list of glucose values (mg/dL)
      timestamps: list of timestamps (datetime)
      parameters: dict with tuning parameters (see 1.3)
    
    Output:
      spikes: list of spike events, each with:
        {
          'start_idx': index when spike begins,
          'peak_idx': index of peak glucose,
          'end_idx': index when spike resolves,
          'peak_value': glucose value at peak,
          'rise_amount': peak - baseline,
          'rise_duration': time from start to peak,
          'confidence': float [0, 1],
          'signals': {
            'roc_signal': bool (rate-of-change detected),
            'threshold_signal': bool (absolute level high),
            'baseline_signal': bool (deviation from baseline)
          }
        }
    """
    
    # Validation
    if len(glucose_readings) < parameters['min_history']:
        return []
    
    spikes = []
    i = 0
    in_spike = False
    spike_start = None
    
    while i < len(glucose_readings):
        current_glucose = glucose_readings[i]
        
        # === SIGNAL 1: Rate-of-Change ===
        if i >= parameters['roc_window']:
            historical_avg = mean(glucose_readings[i - parameters['roc_window']:i])
            roc = current_glucose - historical_avg
            roc_per_interval = roc / parameters['roc_window']
            
            roc_signal = roc_per_interval >= parameters['min_roc_threshold']
        else:
            roc_signal = False
        
        # === SIGNAL 2: Absolute Threshold ===
        # Define hyperglycemic range (user-configurable; default 140 mg/dL)
        threshold_signal = current_glucose >= parameters['hyperglycemia_threshold']
        
        # === SIGNAL 3: Baseline Deviation ===
        if i >= parameters['baseline_window']:
            baseline = percentile(glucose_readings[i - parameters['baseline_window']:i],
                                 parameters['baseline_percentile'])
            deviation_signal = (current_glucose - baseline) >= parameters['min_deviation']
        else:
            deviation_signal = False
        
        # === Spike Detection Logic ===
        combined_signal = (roc_signal and deviation_signal) or threshold_signal
        
        if combined_signal and not in_spike:
            # Spike starts
            in_spike = True
            spike_start = i
        
        elif combined_signal and in_spike:
            # Continue spike
            pass
        
        elif not combined_signal and in_spike:
            # Spike ends; confirm and record
            spike_end = i
            spike_peak_idx = argmax(glucose_readings[spike_start:spike_end])
            spike_peak_value = glucose_readings[spike_start + spike_peak_idx]
            
            # Confidence scoring (see 2.1)
            confidence = compute_confidence(
                glucose_readings, spike_start, spike_start + spike_peak_idx, spike_end, parameters
            )
            
            if confidence >= parameters['confidence_threshold']:
                spikes.append({
                    'start_idx': spike_start,
                    'peak_idx': spike_start + spike_peak_idx,
                    'end_idx': spike_end,
                    'peak_value': spike_peak_value,
                    'rise_amount': spike_peak_value - glucose_readings[spike_start],
                    'rise_duration': (timestamps[spike_start + spike_peak_idx] - 
                                     timestamps[spike_start]).total_seconds() / 60,
                    'confidence': confidence,
                    'signals': {
                        'roc_signal': roc_signal,
                        'threshold_signal': threshold_signal,
                        'baseline_signal': deviation_signal
                    }
                })
            
            in_spike = False
        
        i += 1
    
    return spikes


def compute_confidence(glucose_readings, start, peak, end, parameters):
    """
    Compute confidence score (0-1) for a detected spike.
    
    Confidence increases with:
    - Larger rise amount
    - Sustained elevation (multiple readings above threshold)
    - Clear peak (not plateau)
    """
    
    rise = glucose_readings[peak] - glucose_readings[start]
    duration = end - start
    
    # Normalize rise amount (70 mg/dL = 50% confidence, 150 mg/dL = 100%)
    rise_confidence = min(1.0, rise / 150.0)
    
    # Sustained elevation (check % of readings above baseline during spike)
    baseline = glucose_readings[start]
    above_baseline = sum(1 for g in glucose_readings[start:end] if g > baseline)
    sustain_confidence = above_baseline / max(1, (end - start))
    
    # Clear peak (lower variance around peak = higher confidence)
    peak_window = glucose_readings[max(start, peak - 2):min(end, peak + 3)]
    peak_variance = variance(peak_window)
    peak_confidence = 1.0 - min(1.0, peak_variance / 200.0)
    
    # Weighted average
    confidence = (0.4 * rise_confidence + 
                  0.3 * sustain_confidence + 
                  0.3 * peak_confidence)
    
    return confidence
```

### 2.1 Confidence Scoring

Confidence reflects the algorithm's certainty a detected event is a true spike, not noise or artifact.

**Output Range:** 0.0 – 1.0 (float)  
**Minimum threshold for surfacing to user:** 0.6  
**Minimum threshold for causal attribution:** 0.8

#### Confidence Score Pseudocode

```python
def compute_confidence(glucose_readings, start_idx, peak_idx, end_idx, parameters):
    """
    Compute a confidence score (0.0–1.0) that a detected glucose event is a true spike.

    Inputs:
      glucose_readings  : list[float] — full CGM time series (mg/dL)
      start_idx         : int — index where spike begins
      peak_idx          : int — index of maximum glucose during spike
      end_idx           : int — index where spike resolves
      parameters        : dict — algorithm config (see 1.3)

    Returns:
      confidence        : float [0.0, 1.0]
      breakdown         : dict — individual component scores for explainability

    Component 1 — Rise Magnitude Score (weight: 40%)
      What it measures: How large was the glucose rise?
      Rationale: Small rises (~5–10 mg/dL) are often noise; large rises (>70 mg/dL) are almost
                 always meaningful physiological events.
      Formula:
        rise = glucose_readings[peak_idx] - glucose_readings[start_idx]
        NORMALIZATION_FACTOR = 150.0  # 150 mg/dL rise → 100% confidence
        rise_score = min(rise / NORMALIZATION_FACTOR, 1.0)
      Examples:
        rise = 15 mg/dL → rise_score = 0.10  (likely noise)
        rise = 75 mg/dL → rise_score = 0.50
        rise = 150 mg/dL → rise_score = 1.00  (definitive spike)

    Component 2 — Sustained Elevation Score (weight: 30%)
      What it measures: Was the glucose elevated for multiple readings (not a single outlier)?
      Rationale: A single high reading is likely a sensor artifact.
                 3+ readings above baseline confirms a real physiological event.
      Formula:
        spike_readings = glucose_readings[start_idx:end_idx]
        baseline = glucose_readings[start_idx]
        ELEVATION_MARGIN = 5.0  # reading must be > baseline + 5 mg/dL to count
        above_count = count(g > baseline + ELEVATION_MARGIN for g in spike_readings)
        sustained_score = above_count / max(len(spike_readings), 1)
      Examples:
        1/8 readings above → sustained_score = 0.125  (likely artifact)
        6/8 readings above → sustained_score = 0.75   (sustained spike)
        8/8 readings above → sustained_score = 1.00   (full plateau)

    Component 3 — Peak Clarity Score (weight: 30%)
      What it measures: Is there a clear, well-defined peak vs noisy oscillations?
      Rationale: True spikes have a smooth rise-and-fall shape.
                 High variance near the peak suggests sensor noise, not a real spike.
      Formula:
        PEAK_WINDOW = 5  # ±2 readings around peak
        peak_window_start = max(start_idx, peak_idx - 2)
        peak_window_end = min(end_idx, peak_idx + 3)
        peak_readings = glucose_readings[peak_window_start:peak_window_end]
        peak_variance = variance(peak_readings)
        MAX_ACCEPTABLE_VARIANCE = 200.0  # Tunable; ~14 mg/dL std dev
        peak_clarity_score = 1.0 - min(peak_variance / MAX_ACCEPTABLE_VARIANCE, 1.0)
      Examples:
        variance = 5   → peak_clarity_score = 0.975  (very smooth peak)
        variance = 100 → peak_clarity_score = 0.50   (moderate noise)
        variance = 200 → peak_clarity_score = 0.00   (extremely noisy)

    Final Score (Weighted Average):
      confidence = (
          0.40 * rise_score +
          0.30 * sustained_score +
          0.30 * peak_clarity_score
      )
    """

    # --- Component 1: Rise Magnitude ---
    rise = glucose_readings[peak_idx] - glucose_readings[start_idx]
    rise_score = min(rise / 150.0, 1.0)

    # --- Component 2: Sustained Elevation ---
    spike_readings = glucose_readings[start_idx:end_idx]
    baseline = glucose_readings[start_idx]
    above_count = sum(1 for g in spike_readings if g > baseline + 5.0)
    sustained_score = above_count / max(len(spike_readings), 1)

    # --- Component 3: Peak Clarity ---
    peak_window = glucose_readings[max(start_idx, peak_idx - 2):min(end_idx, peak_idx + 3)]
    peak_variance = variance(peak_window) if len(peak_window) > 1 else 0.0
    peak_clarity_score = 1.0 - min(peak_variance / 200.0, 1.0)

    # --- Weighted Final Score ---
    confidence = (
        0.40 * rise_score +
        0.30 * sustained_score +
        0.30 * peak_clarity_score
    )

    breakdown = {
        "riseMagnitudeScore": round(rise_score, 3),
        "sustainedElevationScore": round(sustained_score, 3),
        "peakClarityScore": round(peak_clarity_score, 3)
    }

    return confidence, breakdown
```

#### Confidence Score Examples

| Scenario | Rise | Sustained | Peak Clarity | **Final Score** |
|----------|------|-----------|--------------|----------------|
| Clear post-meal spike (+120 mg/dL, 8 readings, smooth peak) | 0.80 | 1.00 | 0.97 | **0.91** ✅ High |
| Moderate spike (+60 mg/dL, 5/7 readings, some noise) | 0.40 | 0.71 | 0.75 | **0.58** ⚠️ Borderline |
| Sensor artifact (single reading +180 mg/dL, then normal) | 1.00 | 0.12 | 0.00 | **0.44** ❌ Rejected |
| Gradual rise (+40 mg/dL, all readings above, smooth) | 0.27 | 1.00 | 0.95 | **0.69** ✅ Moderate |
| Noise oscillation (±8 mg/dL, no sustained elevation) | 0.05 | 0.10 | 0.50 | **0.20** ❌ Rejected |

#### Low vs High Confidence

**Low confidence (< 0.6) when:**
- Rise is small (< 30 mg/dL) — may be normal variation
- Only 1–2 readings are elevated — likely sensor artifact
- High variance near peak — noisy sensor data
- Spike resolves within one 5-min interval

**High confidence (> 0.8) when:**
- Large rise (> 80 mg/dL)
- 5+ consecutive readings above baseline
- Smooth, well-defined peak with low variance
- Rise and fall pattern matches expected physiology (15–45 min rise)

**Scoring Components:**

| Component | Weight | Formula | Notes |
|-----------|--------|---------|-------|
| Rise Amount | 40% | min(rise / 150, 1.0) | 150 mg/dL rise = 100% confidence |
| Sustained Elevation | 30% | % readings above baseline + 5 mg/dL | Plateau > transient spike |
| Peak Clarity | 30% | 1 - min(peak_variance / 200, 1.0) | Clear peak > noisy peak |

**Interpretation:**
- **0.8–1.0:** High confidence spike, safe for causal analysis
- **0.6–0.8:** Moderate confidence, flag for review
- **< 0.6:** Rejected, not surfaced to user

---

## 3. Validation Strategy

### 3.1 Test Datasets

**Phase 1A (Synthetic):**
- Generate synthetic CGM traces with known spike characteristics
- Inject spikes at predefined times with controlled rise rates
- Validate algorithm recovers injected spikes with >90% recall

**Phase 1B (Public Real Data):**
- UCI Diabetes Dataset (if available with CGM)
- Kaggle: "Continuous Glucose Monitoring Data" datasets
- GitHub repos with open-source CGM samples

**Phase 1C (User Data, Later):**
- Collected during MVP testing (post-HIPAA compliance)

### 3.2 Metrics

| Metric | Formula | Target | Notes |
|--------|---------|--------|-------|
| **Sensitivity (Recall)** | TP / (TP + FN) | >85% | Avoid missing real spikes |
| **Specificity** | TN / (TN + FP) | >80% | Avoid false alarms |
| **Precision** | TP / (TP + FP) | >75% | Confidence in detected spikes |
| **F1 Score** | 2 × (Prec × Rec) / (Prec + Rec) | >0.80 | Balanced accuracy |
| **Latency** | Time from spike start to detection | <15 min | Real-time usability |
| **Positive Predictive Value (PPV)** | % of flagged spikes that are true | >70% | User trust |

### 3.3 Validation Workflow

```
1. Generate synthetic spikes (known ground truth)
   ↓
2. Run algorithm, extract detections
   ↓
3. Match detections to ground truth (within ±5 min tolerance)
   ↓
4. Compute metrics (sensitivity, specificity, F1)
   ↓
5. Analyze false positives / false negatives
   ↓
6. Tune parameters if needed
   ↓
7. Test on public real datasets
   ↓
8. Finalize threshold for production
```

### 3.4 Edge Cases to Test

1. **Sensor Noise:** Rapid ±5 mg/dL oscillations → should not trigger spike
2. **Gradual Rise:** Slow rise (e.g., 20 min) to 160 mg/dL → should detect, but with lower confidence
3. **Baseline Shift:** User's normal range shifts (e.g., dawn effect) → baseline should adapt
4. **Multiple Spikes:** Back-to-back spikes within 30 min → should detect both, not merge
5. **Partial Data:** 20% missing readings → algorithm should handle gracefully
6. **Outlier Sensor Reading:** Single erroneous 300 mg/dL followed by normal readings → should flag as sensor error
7. **Nocturnal Stability:** Stable glucose overnight (70-100 mg/dL) → no false spike detection

---

## 4. Implementation Roadmap

### Phase 1 (Weeks 1-2)
- [ ] Implement core algorithm in Python
- [ ] Generate synthetic test data
- [ ] Validate on synthetic spikes (target: >90% recall)
- [ ] Create visualization (time-series plot with spike annotations)

### Phase 1.5 (Weeks 2-3)
- [ ] Test on public real datasets (if available)
- [ ] Tune parameters based on real data
- [ ] Document assumptions and limitations

### Phase 2 (Later)
- [ ] Adaptive baselines (user learns their normal range)
- [ ] Time-of-day context (dawn effect, post-meal window)
- [ ] Sensor-specific tuning (Dexcom vs FreeStyle, etc.)
- [ ] Integration with correlation analysis (food → spike)

---

## 5. Assumptions & Limitations

### Assumptions
- **5-min CGM intervals:** Works best with standard frequency; adapt for 15-min intervals
- **≥30 min history:** Need baseline to detect deviation
- **≥50 meals logged:** Before running correlation analysis (food ↔ spike)
- **No sensor calibration errors:** Assume quality QC; flag suspicious outliers

### Known Limitations
- **Cannot detect slow rises:** If rise rate <5 mg/dL per 5 min, might be missed
- **No meal timing context (Phase 1):** Can't distinguish "expected post-meal spike" from "anomalous spike"
- **Assumes user's hyperglycemia threshold:** 140 mg/dL default; should be configurable per person
- **No context for false positives:** Stress, illness, medication might cause false flags (addressed in Phase 2)

---

## 6. Parameter Recommendation for Different User Profiles

### Conservative (Want to catch all spikes)
```python
{
    'min_roc_threshold': 3,
    'confidence_threshold': 0.5,
    'hyperglycemia_threshold': 130,
}
```

### Balanced (Default)
```python
{
    'min_roc_threshold': 5,
    'confidence_threshold': 0.6,
    'hyperglycemia_threshold': 140,
}
```

### Aggressive (Fewer false positives)
```python
{
    'min_roc_threshold': 7,
    'confidence_threshold': 0.75,
    'hyperglycemia_threshold': 160,
}
```

---

## 7. Next Steps

1. **Implement:** Write Python module (algorithms/spike_detector.py)
2. **Test:** Generate synthetic data and validate
3. **Visualize:** Create time-series plots with spike annotations
4. **Document:** Record metrics and assumptions for next engineer
5. **Integrate:** Hand off to MVP Engineer for backend integration

---

**Author:** ML Engineer  
**Created:** 2026-03-17  
**Status:** Design Phase — Ready for Implementation
