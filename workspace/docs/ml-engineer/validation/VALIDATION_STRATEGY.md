# ML Algorithm Validation Strategy

## Overview

Rigorous validation ensures Phase 1 models are safe, accurate, and ready for user testing. This document outlines testing strategies, metrics, and acceptance criteria for all Phase 1 deliverables.

---

## 1. Spike Detection Validation

### 1.1 Test Datasets

#### Phase 1A: Synthetic Data (Weeks 1-2)
**Purpose:** Validate algorithm on known ground truth with perfect accuracy

**Characteristics:**
- 24-hour traces with 5-min CGM intervals
- Programmatically injected spikes with known properties
- No noise, no sensor errors (clean baseline)
- 100+ test cases with varying spike parameters

**Test Cases:**

| Case | Scenario | Expected Result |
|------|----------|-----------------|
| **S1** | Single spike: 80 mg/dL rise in 90 min | Detect with confidence >0.85 |
| **S2** | Multiple spikes (3) at different times | Detect all 3, no merging |
| **S3** | Gradual rise: 60 mg/dL over 180 min | Detect with confidence >0.70 |
| **S4** | Small spike: 30 mg/dL in 60 min | Detect if confidence ≥0.6 |
| **S5** | Stable glucose (no spike) | No detection (0 false positives) |
| **S6** | Noise: ±10 mg/dL oscillations | Reject noise, don't flag as spike |
| **S7** | Plateau: High glucose sustained 4h | Detect initial spike, not plateau |
| **S8** | Back-to-back spikes (30 min apart) | Detect as 2 spikes |

**Metrics Target:**
- Sensitivity: >90%
- Specificity: >95%
- F1 Score: >0.90
- Precision: >85%

#### Phase 1B: Public Real Data (Week 3)
**Purpose:** Validate on real CGM from public datasets

**Available Datasets:**
1. **UCI Diabetes Dataset** (if CGM available)
   - Patient count: N/A (check availability)
   - Duration: Varies
2. **Kaggle Continuous Glucose Monitoring**
   - Link: kaggle.com/datasets/cgm-data
   - Patient count: 50-100
   - Duration: 7-30 days per patient
3. **GitHub Diabetes Datasets**
   - OhioT1DM (30 patients, 8 weeks each)
   - T1D Exchange (synthetic, 100 patients)

**Metrics Target (Real Data):**
- Sensitivity: >85% (lower than synthetic; real data has noise)
- Specificity: >80%
- Precision: >75% (more false positives expected)
- PPV (positive predictive value): >70%

### 1.2 Validation Metrics

| Metric | Definition | Formula | Target |
|--------|-----------|---------|--------|
| **Sensitivity (Recall)** | Ability to detect true spikes | TP / (TP + FN) | >85% |
| **Specificity** | Ability to reject non-spikes | TN / (TN + FP) | >80% |
| **Precision** | Confidence in detected spikes | TP / (TP + FP) | >75% |
| **F1 Score** | Harmonic mean of precision & recall | 2×(P×R)/(P+R) | >0.80 |
| **Positive Predictive Value (PPV)** | % of flagged spikes that are real | TP / (TP + FP) | >70% |
| **False Positive Rate** | % of non-spikes incorrectly flagged | FP / (FP + TN) | <20% |
| **Detection Latency** | Time from spike start to detection | min(peak_idx - start_idx) × 5 min | <15 min |

### 1.3 Acceptance Criteria

**Phase 1A (Synthetic):**
```
✓ PASS if:
  • Sensitivity ≥ 90%
  • Specificity ≥ 95%
  • F1 ≥ 0.90
  • Zero false positives on stable glucose
  • 100% detection latency < 15 min

✗ FAIL if:
  • Any metric misses target
  • Crashes on edge cases (noise, gaps)
  • Parameter tuning impossible to improve
```

**Phase 1B (Real Data):**
```
✓ PASS if:
  • Sensitivity ≥ 85%
  • Specificity ≥ 80%
  • Precision ≥ 75%
  • F1 ≥ 0.80
  • No systematic bias (false positives on certain populations)

⚠️ CONDITIONAL PASS if:
  • Metrics within 5% of targets
  • Clear path to improvement identified
  → Proceed to MVP, flag for Phase 1.5 tuning

✗ FAIL if:
  • Any metric <75% of target
  • Performance varies wildly across patients
```

---

## 2. Correlation Analysis Validation

### 2.1 Test Approach

**Ground Truth:** Manual annotation of spike causes by domain expert

```
Expert reviews 50 random spike events:
  • Identifies most likely cause (food, activity, stress, etc.)
  • Assigns confidence 0-100%
  
Algorithm predicts causes
  
Compare predictions vs annotations
  • Exact match: agreement on primary cause
  • Partial match: top 3 predictions include truth
  • Miss: algorithm failed to identify true cause
```

### 2.2 Validation Dataset

**Requirements:**
- ≥20 meals logged before spike
- ≥10 activity sessions logged
- ≥7 days of sleep data
- ≥30 spike events to analyze

**Sample size:** Minimum 5 users × 30 spikes = 150 annotated events

### 2.3 Metrics

| Metric | Definition | Target |
|--------|-----------|--------|
| **Accuracy (Exact Match)** | % predictions match expert | >60% |
| **Top-3 Accuracy** | % truth in top 3 predictions | >80% |
| **False Positive Rate** | % incorrect cause assignments | <20% |
| **Confidence Calibration** | Predicted confidence vs actual accuracy | ±10% |

### 2.4 Acceptance Criteria

```
✓ PASS if:
  • Accuracy ≥ 60% (expert agreement expected ~70-80%)
  • Top-3 accuracy ≥ 80%
  • False positives < 20%
  • ≥3 interpretable rules per user

⚠️ CONDITIONAL if:
  • Accuracy 55-60%
  → Increase training data, adjust confidence threshold
  
✗ FAIL if:
  • Accuracy < 50%
  • >30% false positives
  • No consistent rules identified
```

---

## 3. Predictive Baseline Model Validation

### 3.1 Test Approach

**Forecast Task:** Predict glucose 30 min / 60 min / 120 min into future

```
For each time point T:
  • Use glucose history up to T
  • Predict glucose at T + offset (30/60/120 min)
  • Calculate error: |predicted - actual|
  
Aggregate errors across test set
  • RMSE (root mean square error)
  • MAE (mean absolute error)
  • MAPE (mean absolute % error)
```

### 3.2 Metrics

| Metric | Formula | Target (30 min) | Target (60 min) | Target (120 min) |
|--------|---------|---|---|---|
| **RMSE** | √(mean(error²)) | <15 mg/dL | <20 mg/dL | <30 mg/dL |
| **MAE** | mean(\|error\|) | <12 mg/dL | <15 mg/dL | <25 mg/dL |
| **MAPE** | mean(\|error\| / actual) | <15% | <18% | <25% |
| **Directional Accuracy** | % correct up/down predictions | >70% | >65% | >60% |

### 3.3 Acceptance Criteria

**Phase 1 (Moving Average Baseline):**
```
✓ PASS if:
  • 30-min RMSE < 15 mg/dL
  • 60-min RMSE < 20 mg/dL
  • Directional accuracy > 70%
  • No systematic bias (errors not consistently +/-)

⚠️ CONDITIONAL if:
  • 30-min RMSE 15-18 mg/dL
  → Can use for alerts, not for insulin dosing

✗ FAIL if:
  • RMSE > 20 mg/dL for 30 min
  • Systematic bias > 10 mg/dL (model always over/under)
```

**Phase 2 (LSTM/Prophet):**
- Targets will be more stringent (RMSE < 12 mg/dL @ 30 min)

---

## 4. Insulin Sensitivity Validation

### 4.1 Ground Truth

**If available:** Compare Bayesian estimate vs known sensitivity factors from:
- Endocrinologist assessment (clinical ground truth)
- User's existing insulin pump settings (proxy)
- Insulin dose adjustment history (empirical adjustment)

**If not available:** 
- Validate estimate stability: repeated estimates should be consistent
- Validate biological plausibility: 0.5-2.0 mg/dL per unit (typical range)

### 4.2 Metrics

| Metric | Definition | Target |
|--------|-----------|--------|
| **Accuracy** | Estimate within ±20% of ground truth | >70% (if GT available) |
| **Stability** | Repeated estimates ±10% | >85% |
| **Plausibility** | 0.5 ≤ sensitivity ≤ 2.0 | 100% |
| **Confidence** | Uncertainty quantification (σ) | Reported alongside estimate |

### 4.3 Acceptance Criteria

```
✓ PASS if:
  • Stability > 85% (consistent estimates)
  • All estimates biologically plausible
  • Uncertainty properly quantified
  • Minimum 10 samples for confidence

⚠️ CONDITIONAL if:
  • <10 insulin events logged
  → Flag as "low confidence", recommend more data
  → Still report estimate with wide confidence interval

✗ FAIL if:
  • Non-plausible estimates (sensitivity <0.2 or >5.0)
  • Crashes on missing data
  • No uncertainty quantification
```

---

## 5. Rule Generation Validation

### 5.1 Test Approach

**User Testing:** Ask 5-10 beta users to review generated rules

```
1. System generates rules for user (e.g., "Pizza causes spike in 80% of cases")
2. User rates: helpful (1-5 scale), accurate (yes/no)
3. Aggregate feedback across users
4. Identify which rules drive user engagement
```

### 5.2 Metrics

| Metric | Definition | Target |
|--------|-----------|--------|
| **User Agreement** | % users agree rule is accurate | >70% |
| **Engagement** | % users act on rules (modify diet/activity) | >40% |
| **Rule Diversity** | # unique rules per user | ≥3 |
| **Confidence Coverage** | % rules with confidence >0.6 | >60% |

### 5.3 Acceptance Criteria

```
✓ PASS if:
  • ≥3 interpretable rules generated per user
  • User agreement > 70%
  • Rules are actionable (e.g., "avoid X", "do Y")

⚠️ CONDITIONAL if:
  • User agreement 60-70%
  → Refine rule confidence thresholds

✗ FAIL if:
  • <2 rules per user
  • User agreement < 60%
  • Rules not actionable
```

---

## 6. End-to-End Pipeline Validation

### 6.1 Integration Testing

**Scenario:** Simulate full user flow (CGM → spike detection → insights → user notification)

```
1. Inject 24h CGM data
2. Add 5 meals, 2 activities
3. Run full pipeline
4. Check outputs:
   ✓ Spikes detected correctly
   ✓ Correlations identified
   ✓ Insights generated
   ✓ No crashes or hangs
   ✓ Latency < 1h for insights
```

### 6.2 Performance Targets

| Component | Latency | Throughput |
|-----------|---------|-----------|
| **Spike Detection** | <5 min | 1 reading per 5 min |
| **Correlation Analysis** | <30 min | Batch daily |
| **Insights Generation** | <60 min | Batch daily |
| **API Response** | <2 sec | 100 req/sec |

### 6.3 Acceptance Criteria

```
✓ PASS if:
  • All components functional
  • Latencies within targets
  • No data loss or corruption
  • Graceful error handling (no crashes)

⚠️ CONDITIONAL if:
  • Latencies 10% over target
  → Optimize in Phase 2

✗ FAIL if:
  • Latencies >50% over target
  • Data loss or corruption
  • Unhandled exceptions
```

---

## 7. Edge Case Testing

### 7.1 Data Quality Issues

| Issue | Test Case | Expected Behavior |
|-------|-----------|------------------|
| **Missing readings** | 20% of CGM data missing | Gracefully skip, use available data |
| **Sensor errors** | 5 consecutive erroneous readings | Flag as sensor error, don't trigger spike |
| **Sparse logging** | <5 meals logged | Flag: "Not enough data for correlation" |
| **Inconsistent timestamps** | Gaps >30 min | Interpolate if <15 min, gap-fill algorithm |
| **Outlier spikes** | Glucose >400 mg/dL | Flag as likely sensor error |

### 7.2 Acceptance

```
✓ PASS if:
  • All edge cases handled gracefully
  • Error messages informative
  • Data integrity maintained
  • Fallback behavior documented

✗ FAIL if:
  • Crashes on edge cases
  • Silent data corruption
  • Misleading error messages
```

---

## 8. Validation Timeline

```
Week 1:
  [Mon-Wed] Implement spike detector
  [Thu-Fri] Synthetic validation (S1-S8 test cases)
  
Week 2:
  [Mon-Tue] Real data validation (Kaggle dataset)
  [Wed] Parameter tuning if needed
  [Thu-Fri] Integration testing + edge cases
  
Week 3:
  [Mon-Tue] Correlation analysis validation (expert annotation)
  [Wed] Predictive model validation
  [Thu] Insulin sensitivity validation
  [Fri] Final integration test + sign-off
```

---

## 9. Success Criteria Checklist

- [ ] Spike Detection: F1 > 0.80 (synthetic), >0.75 (real)
- [ ] Correlation Analysis: >60% accuracy, ≥3 rules/user
- [ ] Predictive Baseline: RMSE < 15 mg/dL @ 30 min
- [ ] Insulin Sensitivity: Confidence > 85%, biologically plausible
- [ ] Rule Generation: >70% user agreement, ≥3 rules/user
- [ ] Integration: All components functional, latencies within 20% of target
- [ ] Edge Cases: Handled gracefully, no data loss
- [ ] Documentation: Complete, assumptions/limitations clear

---

**Author:** ML Engineer  
**Created:** 2026-03-17  
**Status:** Phase 1 Validation Plan
