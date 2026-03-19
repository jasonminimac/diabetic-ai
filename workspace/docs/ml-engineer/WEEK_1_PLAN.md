# ML Engineer — Week 1 Plan
**Date:** 2026-03-18  
**Due:** 2026-03-22 (Friday)  
**Role:** ML Engineer, Diabetic AI  
**Phase:** 1 (Spike Detection + Pattern Recognition)

---

## 1. Spike Detection Algorithm Design

### 1.1 Problem Definition

**Input:**
- CGM glucose readings at 5-minute intervals
- Range: 40–400 mg/dL
- Timestamp: ISO 8601 with 5-min precision
- Missing data: May have gaps (sensor loss, deliberate pause)

**Output:**
- Spike event: `{ timestamp, magnitude_mg_dL, confidence_score ∈ [0, 1] }`
- Magnitude: Peak glucose value minus baseline (pre-spike) value
- Confidence: How certain we are this is a real spike, not noise/sensor artifact

**Target Performance:**
- F1 score: >0.80 on real Type 1 diabetes data
- Precision & recall balanced (avoid false positives & false negatives equally)

### 1.2 Definition of "Spike" (Operational)

A spike is a **rapid, sustained rise in glucose** that:
1. **Onset:** Glucose rises ≥15 mg/dL within 15 minutes (3 consecutive readings)
2. **Magnitude:** Peak value ≥150 mg/dL (clinical significance threshold for T1D)
3. **Duration:** Elevated ≥20 minutes before returning to baseline ±10 mg/dL
4. **Baseline:** Pre-spike glucose <130 mg/dL (distinguishes spikes from already-high glucoses)

**Rationale:**
- 15 mg/dL rise in 15 min is noticeable and actionable (not sensor noise ~5 mg/dL)
- 150 mg/dL threshold matches clinical "hyperglycemia" definition for T1D
- 20-minute minimum prevents micro-fluctuations from triggering false spikes
- Baseline requirement avoids labeling sustained high glucose as "spikes"

### 1.3 Algorithm Approach

**Primary Method: Adaptive Rate-of-Change (ROC) Detection**

```
Algorithm: Spike Detector (ROC + Threshold + Confidence Scoring)

Input: glucose_readings = [(t0, g0), (t1, g1), ..., (tn, gn)]

1. Preprocess:
   - Interpolate missing values (linear interpolation for gaps <30 min)
   - Discard readings >30 min apart (sensor loss, data corruption)
   
2. Compute Rate of Change (ROC):
   For each reading (ti, gi):
     roc[i] = (gi - gi-1) / 5_minutes
   // Units: mg/dL per minute
   
3. Detect Spike Onset:
   For each triplet (roc[i-1], roc[i], roc[i+1]):
     IF roc[i] ≥ 3.0 mg/dL/min AND roc[i-1] ≥ 2.0 AND roc[i+1] ≥ 2.0:
       candidate_spike_start = ti
       
4. Validate Magnitude & Duration:
   For each candidate spike_start:
     baseline = mean(g[i-6:i]) // average of 30 min before spike
     peak_value = max(g[spike_start : spike_start + 60_min])
     peak_time = argmax(...)
     magnitude = peak_value - baseline
     
     IF magnitude ≥ 15 AND peak_value ≥ 150 AND baseline ≤ 130:
       // Check duration: elevated ≥20 min post-peak
       recovery_time = first t where g[t] ≤ baseline + 10
       duration = recovery_time - spike_start
       
       IF duration ≥ 20:
         spike_valid = True
       ELSE:
         spike_valid = False (micro-spike, discard)
     ELSE:
       spike_valid = False
       
5. Confidence Scoring:
   confidence = sigmoid(0.5 * magnitude - 10)
   // Lower magnitude → confidence closer to 0.5 (uncertain)
   // Higher magnitude → confidence closer to 1.0 (certain)
   
   confidence *= (duration_factor) where:
     duration_factor = min(1.0, duration / 60_min)
     // Longer spikes = more confident (more sustained evidence)
   
   confidence *= (baseline_sharpness) where:
     baseline_std = std(g[i-12:i])
     baseline_sharpness = 1.0 - min(0.3, baseline_std / 20)
     // Stable baseline → more confident in spike detection
     
6. Return:
   spikes = [
     { timestamp, magnitude, confidence, peak_value, baseline, duration_min }
   ]
```

**Why ROC?**
- Captures **rate of change**, not absolute value (avoids false positives when glucose is already high)
- Robust to sensor noise (~5 mg/dL fluctuations)
- Interpretable: "3 mg/dL/min = rapid rise" is clinically meaningful
- No complex ML training needed initially (rule-based, reproducible)

**Threshold Justification:**
- 3 mg/dL/min ROC: ~15 mg/dL in 5 minutes (typical food spike onset)
- 2 mg/dL/min secondary threshold: Reduces false positives from brief noise
- 15 mg/dL magnitude: Minimum noticeable change (P<0.05 for sensor accuracy)
- 150 mg/dL absolute: Clinical hyperglycemia threshold for T1D

### 1.4 Alternative Approaches Considered

**CUSUM (Cumulative Sum Control Chart):**
- **Pros:** Sensitive to small sustained shifts; used in process control
- **Cons:** Requires tuning parameters (target mean, allowable error); less interpretable; slower to train confidence threshold
- **Decision:** Secondary candidate if ROC underperforms on pilot data

**Wavelet Analysis (Continuous Wavelet Transform):**
- **Pros:** Detects multi-scale patterns; good for noisy signals
- **Cons:** Computationally expensive; black-box confidence scoring; overfitting risk with small pilot datasets
- **Decision:** Revisit Phase 2 if better multi-pattern detection needed

**Statistical: Peak Detection (Savitzky-Golay Filter + Local Maxima):**
- **Pros:** Simple, fast, handles noise well
- **Cons:** Detects peaks, not *rapid rises* (misses slow ramps); doesn't capture onset time
- **Decision:** Use as complementary validation (does detected peak match statistical peak?)

### 1.5 Confidence Score Components

Confidence is **not a single metric**; it combines evidence:

```
confidence_spike = sigmoid(
  w1 * magnitude_factor +
  w2 * duration_factor +
  w3 * baseline_stability +
  w4 * roc_strength +
  bias
)

Where:
  magnitude_factor ∈ [0, 1]: (magnitude - 15) / 50, clamped
  duration_factor ∈ [0, 1]: min(1.0, duration / 60)
  baseline_stability ∈ [0, 1]: 1.0 - (baseline_std / 30), clamped
  roc_strength ∈ [0, 1]: (max_roc - 3.0) / 5.0, clamped
  
  Weights (tuned on pilot data):
    w1 = 0.4 (magnitude most important)
    w2 = 0.3 (duration provides evidence)
    w3 = 0.2 (baseline quality)
    w4 = 0.1 (ROC strength as tiebreaker)
```

**Interpretation:**
- 0.95–1.0: High confidence ("We are very sure this is a spike")
- 0.70–0.94: Medium confidence ("Likely a spike, worth surfacing")
- 0.50–0.69: Low confidence ("Possible spike, flag for review but mark as uncertain")
- <0.50: Discard (not a spike)

---

## 2. Pattern Recognition (Phase 1 Scope)

### 2.1 Goal

Discover **personal patterns** linking observable factors (food, activity, sleep, time-of-day) to glucose outcomes (spikes, lows, stability).

**Phase 1 scope:** Correlation analysis + rule discovery. No causal inference. No predictive models.

### 2.2 Pattern Categories

#### 2.2.1 Food Composition → Glucose Response

**Question:** Do certain foods consistently trigger spikes?

**Method:**
```
For each food_entry paired with insulin event and spike_event:
  
  If spike occurs 45–180 min post-meal:
    Correlate:
      food_carbs → spike_magnitude
      food_glycemic_index → spike_onset_speed
      food_fat + food_protein → spike_duration
    
    Use: Pearson correlation, linear regression
    
    Output: "Pasta (+40g carbs) → spike +60 mg/dL (confidence 0.87, n=12 events)"
```

**Feature Engineering:**
- Carb load (grams)
- Glycemic index (0–100)
- Carb/Protein ratio (rapid vs. sustained)
- Time-to-peak estimate (from historical data)
- Portion size (small/medium/large)

**Data Requirements:** ≥10 similar meals with logged carbs, insulin dose, and spike detection to establish pattern

#### 2.2.2 Activity → Glucose Impact

**Question:** Does exercise cause lows? How long after activity?

**Method:**
```
For each activity_entry and glucose readings 0–360 min post-activity:
  
  Correlate:
    activity_type → glucose_delta
    activity_duration → glucose_delta
    activity_intensity → glucose_delta
    time_since_activity → glucose_recovery_time
  
  Use: Segmented regression (pre-activity, during, post-activity windows)
  
  Output: "Vigorous cycling (45 min) → low (-50 mg/dL) 60–90 min after (confidence 0.72, n=8)"
```

**Feature Engineering:**
- Activity type (walking, cycling, sports, resistance training, etc.)
- Duration (minutes)
- Intensity (light, moderate, vigorous; from HR if available)
- Time of day (morning activity vs. evening)
- Insulin on board (recent bolus or basal?)

#### 2.2.3 Time-of-Day Patterns

**Question:** Is the user more prone to spikes at certain times?

**Method:**
```
For each spike_event:
  time_of_day = hour(spike_timestamp)
  
Group spikes by hour:
  spike_frequency_by_hour = [count(spikes | hour==h) for h in 0..23]
  
Chi-square test: Are spikes uniformly distributed, or clustered?
  If p < 0.05: Significant time-of-day effect
  
Output: "Spikes cluster 12:00–14:00 (lunch time) and 19:00–21:00 (dinner prep)"
```

#### 2.2.4 Sleep Quality & Duration → Overnight Glucose Stability

**Question:** Does poor sleep correlate with higher overnight glucose variance?

**Method:**
```
For each sleep_entry and overnight glucose readings (20:00–08:00):
  
  Correlate:
    sleep_duration → overnight_glucose_std
    sleep_quality_score → overnight_glucose_std
    sleep_restlessness → overnight_glucose_variability
  
  Use: Spearman correlation (rank-based, robust to outliers)
  
  Output: "Short sleep (<6h) correlates with +40% overnight glucose variance (r=-0.68, p=0.03)"
```

### 2.3 Pattern Output Format

**Rule Object (JSON):**
```json
{
  "ruleId": "rule_20260318_001",
  "ruleText": "Pasta (40g carbs) → spike +60 mg/dL, 90 min post-meal",
  "pattern": {
    "category": "food_glucose",
    "trigger": "pasta",
    "trigger_value": {"carbs_g": 40, "glycemic_index": 75},
    "outcome": "spike",
    "outcome_value": {"magnitude_mg_dL": 60, "onset_min": 45, "peak_min": 90}
  },
  "confidence": 0.87,
  "supporting_events": 12,
  "date_discovered": "2026-03-20T14:30:00Z",
  "active": true,
  "notes": "Consistent across 12 pasta meals; no confounders detected (fixed insulin dose, similar time of day)"
}
```

### 2.4 Data Requirements for Reliable Patterns

| Pattern Type | Min Events | Min Duration | Confidence Threshold |
|---|---|---|---|
| Food-glucose correlation | 10 similar meals | 2 weeks | r > 0.6 or p < 0.05 |
| Activity-glucose impact | 8 similar activities | 2 weeks | effect size >30 mg/dL |
| Time-of-day clustering | 20 spikes | 3 weeks | chi-square p < 0.05 |
| Sleep-glucose stability | 10 sleep entries | 3 weeks | correlation r > 0.4 |

**For pilot users:**
- Start: 1 user (Seb) × 2 weeks = ~4,000 glucose readings
- Target: 5 users × 2 weeks = ~20,000 readings
- Patterns only surfaced after min events reached

---

## 3. Validation Framework

### 3.1 Cross-Validation Strategy (Time-Series Aware)

**Problem:** Standard k-fold cross-validation breaks temporal order. Glucose readings are autocorrelated (tomorrow's glucose depends on today's). Random splits → overly optimistic metrics.

**Solution: Time-Series Cross-Validation (Walk-Forward)**

```
Dataset: 4 weeks of daily glucose (Seb's pilot data)

Split into training & validation by date (not random):

Fold 1:
  Train: Days 1–7
  Validate: Days 8–9
  
Fold 2:
  Train: Days 1–9
  Validate: Days 10–11
  
Fold 3:
  Train: Days 1–11
  Validate: Days 12–13
  
...repeat through Day 28

Rationale:
- Models trained on historical data only (no data leakage from future)
- Validation windows expand progressively (model gets more training data)
- Captures concept drift (algorithm performance as data volumes grow)
```

### 3.2 Performance Metrics

#### Spike Detection Metrics

```
Confusion Matrix:
  TP (True Positive): Spike detected & confirmed by ground truth
  FP (False Positive): Spike detected but manual review says false
  FN (False Negative): Spike missed (human labeled, algorithm missed)
  TN (True Negative): Correctly rejected non-spike
  
Precision = TP / (TP + FP)
  → How many detected spikes are real? Target: >0.90
  
Recall = TP / (TP + FN)
  → How many real spikes did we catch? Target: >0.75
  
F1 = 2 * (Precision * Recall) / (Precision + Recall)
  → Harmonic mean, single score. Target: >0.80
  
Threshold:
  If Precision = 0.90 & Recall = 0.75 → F1 = 0.82 ✅
  If Precision = 0.95 & Recall = 0.60 → F1 = 0.74 ❌ (too conservative)
  If Precision = 0.70 & Recall = 0.85 → F1 = 0.77 ❌ (too many false positives)
```

#### Pattern Recognition Metrics

```
Correlation Analysis:
  Pearson r: Strength of linear relationship [-1, 1]
    - Target: r > 0.6 (strong) or r < -0.6
    - p-value < 0.05 (statistical significance)
  
Effect Size (Cohen's d): Practical significance
    - Small: d = 0.2
    - Medium: d = 0.5
    - Large: d = 0.8
    - Target: d > 0.5 (medium effect, worth surfacing to user)

Rule Precision:
    - How often does "Pasta → spike" hold when the user eats pasta?
    - Target: >70% (rule only surfaces when >7 out of 10 times consistent)
```

### 3.3 Benchmarking: Gold Standard Labeling

**Ground Truth:** Manual spike identification by domain expert (Seb, founder with T1D)

**Process:**
1. Seb reviews 200 random glucose readings (from pilot data)
2. Labels each: "Is this the start of a spike? Yes/No"
3. ML Engineer compares algorithm's spike_start predictions vs. Seb's labels
4. Compute TP, FP, FN → Precision, Recall, F1

**Success Criteria:**
- F1 >0.80 on Seb's labeled data
- Precision >0.85 (user trusts alerts aren't noise)
- Recall >0.75 (user doesn't miss important spikes)

### 3.4 Data Sources & Availability

| Source | Format | Frequency | Status | Needed By |
|---|---|---|---|---|
| **Seb (Founder)** | Dexcom export (CSV) | 5-min readings | ✅ Available Week 1 | March 20 |
| **Pilot Users (2–4)** | Dexcom / Freestyle Libre | 5-min readings | 🔄 Recruiting this week | March 25 (Week 2 start) |
| **Synthetic Data** | Generated spikes (Python) | For algorithm testing | ⚠️ Optional | March 22 |
| **Public Benchmark** | T1D Diabetes Challenge (Kaggle?) | Anonymized glucose time-series | ⚠️ Research needed | Post-Week 1 |

**MVP Engineer Dependency:**
- Need API endpoint: `/glucose/export` or `/glucose/history` to fetch readings for ML training

---

## 4. Data Pipeline Architecture

### 4.1 High-Level Flow

```
┌───────────────────────────────────────────────────────────────┐
│                    DATA INGESTION LAYER                        │
│  - Dexcom API / Freestyle Libre API                            │
│  - Manual glucose entry (fallback)                             │
│  - 5-min interval validation                                   │
└─────────────────────────┬─────────────────────────────────────┘
                          │
                          ↓
┌───────────────────────────────────────────────────────────────┐
│                   DATA VALIDATION LAYER                        │
│  - Check: 40–400 mg/dL range                                   │
│  - Check: 5-min ±2 min timestamp intervals                     │
│  - Flag: Sensor errors, missing data                           │
│  - Interpolate: Short gaps (<30 min)                           │
│  - Discard: Corrupt readings (gap >30 min)                     │
└─────────────────────────┬─────────────────────────────────────┘
                          │
                          ↓
┌───────────────────────────────────────────────────────────────┐
│                 FEATURE EXTRACTION LAYER                       │
│  - Rate of Change (mg/dL/min)                                  │
│  - Baseline glucose (30-min moving avg)                        │
│  - Volatility (std dev in windows)                             │
│  - Paired features: (food_entry, insulin_event) → glucose lag │
└─────────────────────────┬─────────────────────────────────────┘
                          │
                          ↓
┌───────────────────────────────────────────────────────────────┐
│                   SPIKE DETECTION                              │
│  - ROC threshold crossing detection                            │
│  - Magnitude & duration validation                             │
│  - Confidence scoring                                          │
│  - Output: spike events (timestamp, magnitude, confidence)     │
└─────────────────────────┬─────────────────────────────────────┘
                          │
                          ↓
┌───────────────────────────────────────────────────────────────┐
│                 PATTERN RECOGNITION LAYER                      │
│  - Correlate: food_carbs ↔ spike_magnitude                     │
│  - Correlate: activity_type ↔ glucose_delta                   │
│  - Time-of-day clustering                                      │
│  - Sleep ↔ overnight glucose stability                         │
│  - Output: rules (JSON format)                                 │
└─────────────────────────┬─────────────────────────────────────┘
                          │
                          ↓
┌───────────────────────────────────────────────────────────────┐
│              INSIGHTS & RULE GENERATION                        │
│  - Rank rules by confidence & actionability                    │
│  - Filter duplicates                                           │
│  - Format for UX display ("High confidence", "Learning")       │
│  - Output: JSON rules ready for API consumption                │
└─────────────────────────┬─────────────────────────────────────┘
                          │
                          ↓
┌───────────────────────────────────────────────────────────────┐
│                   MVP ENGINEER API                             │
│  POST /api/v1/glucose/analyze                                  │
│  {                                                              │
│    userId, readings: [{ timestamp, value }],                   │
│    foodEvents, activityEvents, sleepEvents                     │
│  }                                                              │
│                                                                │
│  Response:                                                      │
│  {                                                              │
│    spikes: [{ timestamp, magnitude, confidence }],             │
│    rules: [{ ruleText, confidence, supporting_events }],       │
│    alerts: [{ type, severity, message }]                       │
│  }                                                              │
└───────────────────────────────────────────────────────────────┘
```

### 4.2 Real-Time vs. Batch Decision

**Phase 1 Recommendation: BATCH PROCESSING**

**Rationale:**
- Spike detection needs retrospective context (30-min baseline, post-spike recovery)
- Real-time processing would require buffering & async confidence updates
- Pilot cohort small enough (5 users) that 1–2 hour latency acceptable
- Simpler MVP (no WebSocket, no streaming, no eventual-consistency concerns)

**Batch Schedule:**
```
Every 30 minutes (or daily at 06:00):
  1. Fetch new glucose readings since last batch
  2. Run spike detection + pattern recognition
  3. Store results (spike events, rules) in DB
  4. Trigger API endpoint for insights feed
  5. Email/push alerts if high-severity spikes
```

**Phase 2 Candidate (Real-Time):**
- Switch to event-driven pipeline (Kafka / Pub-Sub)
- Stream glucose readings as they arrive from Dexcom
- Update spike confidence in real-time
- Push alerts within 5 minutes of spike onset

---

## 5. Model Registry & Reproducibility

### 5.1 Model Versioning Scheme

**Format:** `{model_name}_v{major}.{minor}_{date}`

Examples:
- `spike_detector_v1.0_20260318` — Initial ROC-based spike detector
- `spike_detector_v1.1_20260325` — Tuned thresholds after pilot data review
- `pattern_recognizer_v1.0_20260325` — Food-glucose correlation engine

**Metadata File** (`model_manifest.json`):
```json
{
  "model_id": "spike_detector_v1.0_20260318",
  "description": "ROC-based spike detection (moving average + threshold crossing)",
  "algorithm": "rate_of_change_detector",
  "training_data": {
    "user_ids": ["seb_founder_t1d"],
    "date_range": "2026-03-01 to 2026-03-18",
    "num_readings": 3456,
    "num_labeled_spikes": 42
  },
  "performance": {
    "precision": 0.92,
    "recall": 0.78,
    "f1": 0.84
  },
  "hyperparameters": {
    "roc_threshold_primary": 3.0,
    "roc_threshold_secondary": 2.0,
    "magnitude_threshold": 15,
    "absolute_glucose_threshold": 150,
    "baseline_duration_min": 30
  },
  "created_date": "2026-03-18T10:30:00Z",
  "created_by": "ml-engineer",
  "status": "active"
}
```

### 5.2 Model Storage & Retrieval

**Recommended: Git LFS (Large File Storage)**

```
repository/
  ├── models/
  │   ├── spike_detector_v1.0_20260318.pkl  (Git LFS pointer)
  │   ├── spike_detector_v1.0_20260318.json (metadata)
  │   ├── pattern_recognizer_v1.0_20260325.pkl
  │   └── pattern_recognizer_v1.0_20260325.json
  ├── notebooks/
  │   ├── spike_detector_training.ipynb
  │   └── pattern_discovery_analysis.ipynb
  └── src/
      ├── spike_detector.py (inference code)
      └── pattern_recognizer.py
```

**Alternative: S3 Bucket**
```
s3://diabetic-ai-ml/models/
  spike_detector_v1.0_20260318/
    spike_detector.pkl
    metadata.json
    training_log.txt
```

**Rationale:**
- Git LFS: Simpler setup, integrated with source control, audit trail via git history
- S3: Better for >100GB models, easier multi-region replication, CDN-friendly

**Decision:** Git LFS for Phase 1 (models stay <50MB). Switch to S3 if models exceed 1GB.

### 5.3 Re-training Pipeline

**Trigger:** Every Monday 06:00 UTC (weekly re-train)

```
Weekly Re-train Job:
  
  1. Fetch new data since last training
     - New glucose readings from all active users
     - New spike labels from human QA
     
  2. Combine with historical training data
     - Previous pilot data (Seb + users)
     - Synthetic validation set (for reproducibility)
     
  3. Train spike_detector_v1.X
     - Tune thresholds on new data
     - Cross-validate (walk-forward CV)
     - Compute metrics (precision, recall, F1)
     
  4. Compare to current production model
     - If new model F1 >= current_F1 - 0.02:
       Promote to staging
     - If new model F1 < current_F1 - 0.05:
       Log warning, keep current model, investigate
       
  5. Staging → Production (A/B test with 10% of users)
     - Run for 7 days
     - Monitor false positive rate, false negative rate
     - If metrics stable, roll out to 100% users
     
  6. Archive old model
     - Store in model registry
     - Document reason for replacement
```

### 5.4 Experiment Tracking

**Tool:** Simple CSV + Jupyter notebooks (Phase 1)

```
experiments.csv:
  
  date,model_id,algorithm,roc_threshold_primary,precision,recall,f1,training_dataset_size,notes
  2026-03-18,spike_detector_v1.0_20260318,roc_detector,3.0,0.92,0.78,0.84,3456,"Initial design"
  2026-03-20,spike_detector_v1.1_20260320,roc_detector,2.8,0.89,0.82,0.85,4100,"Tuned ROC threshold"
  2026-03-22,spike_detector_v1.1_cusum,cusum_detector,alpha=0.01,0.85,0.80,0.82,4100,"CUSUM alternative"
```

**Phase 2 Upgrade:** MLflow or Weights & Biases for full experiment tracking (metrics, hyperparameters, model artifacts, training logs).

---

## 6. Phase 1 Scope Lock

### 6.1 In-Scope (MVP, Week 8 shipping)

✅ **Spike Detection Algorithm**
- ROC-based detector (moving average + threshold crossing)
- Confidence scoring (multi-factor)
- F1 >0.80 target on real T1D data
- Output: JSON spike events for API

✅ **Correlation Analysis**
- Food composition → glucose response (Pearson correlation)
- Activity type → glucose impact (regression, time-lagged)
- Time-of-day patterns (chi-square test)
- Sleep quality → overnight glucose stability (Spearman correlation)

✅ **Pattern Discovery**
- Generate rules: "Pasta → spike", "Running → low 90 min later"
- Rank by confidence & actionability
- Output: JSON rules for UX display

✅ **Validation Framework**
- Time-series aware cross-validation (walk-forward)
- Precision, recall, F1 metrics for spike detection
- Correlation stats for patterns (p-value, effect size)
- Benchmarking vs. gold standard (Seb's manual labels)

✅ **Data Pipeline**
- Ingestion: Dexcom API → validated glucose readings
- Feature extraction: ROC, baseline, volatility
- Spike detection processing
- Pattern recognition batch job
- API output (JSON for MVP Engineer consumption)

✅ **Model Registry**
- Version tracking (name_v1.0_date)
- Metadata files (algorithm, hyperparameters, performance)
- Git LFS storage

### 6.2 Out-of-Scope (Phase 2+)

❌ **Predictive Models**
- LSTM time-series forecasting (1/2/4-hour glucose prediction)
- Prophet for seasonal decomposition
- Bayesian personalized insulin sensitivity estimation
- Reinforcement learning for regime optimization

**Rationale:** Phase 1 proves spike detection accuracy. Phase 2 builds predictive capability once we have validated detection + real pilot data.

❌ **Reinforcement Learning**
- Multi-armed bandit for meal/insulin regime suggestions
- Personalized daily schedule optimization

**Rationale:** Requires causal inference & large user cohort. Too complex for Week 1; revisit after 3-month pilot.

❌ **Comparative Cohort Analytics**
- "Users like you achieve best control with X approach"
- Anonymized benchmark comparisons

**Rationale:** Needs ≥50 anonymized users. Pilot starts with 5; expand Phase 3.

### 6.3 Hard Stop Rule

**If tempted to add:**
- LSTM, Prophet, or any time-series forecasting model
- Causal inference or A/B testing engine
- Recommendation system (other than rule-based)

**Action:** Flag immediately to floor CEO. Get explicit founder (Seb) approval before proceeding. Phases exist for a reason.

---

## 7. Training Data Strategy

### 7.1 Data Timeline & Volume

**Week 1 (Now):**
- Founder (Seb) data: 2–3 weeks of CGM history
  - Volume: ~4,000 glucose readings (5-min intervals)
  - Spikes: ~40–50 labeled (manual review)
  - Status: ✅ Available immediately

**Week 2–3 (Mar 25 – Apr 7):**
- Pilot recruitment: 2–4 volunteer users recruited this week
  - Volume: ~1,000 readings per user × 2 weeks = ~2,000–4,000 per pilot
  - Total: ~4,000–8,000 new readings
  - Spikes: ~200–300 across pilots

**Week 4+ (Post-April 7):**
- Goal: 5 users × 2 weeks data = ~20,000 total readings
- Enough for robust pattern discovery (food/activity correlations)

### 7.2 Synthetic Data Strategy

**Use Case:** Algorithm validation before pilot data arrives

**Approach:**
```
Generate 100 synthetic glucose profiles (5-min intervals, 7 days each):

1. Simulate baseline glucose
   - Overnight (22:00–07:00): ~110 mg/dL, ±10 variation
   - Daytime: ~130 mg/dL, ±20 variation
   
2. Simulate meal-driven spikes
   - 3 meals per day at random times
   - Each meal: 30–60g carbs
   - Spike: ROC 2.5–4.0 mg/dL/min, magnitude 40–80 mg/dL
   - Recovery: 60–120 min post-peak
   
3. Simulate activity-driven lows
   - 2–3 activity events per day
   - Lows: 60–120 min post-exercise, depth 30–50 mg/dL
   
4. Add sensor noise
   - ±5 mg/dL random variation per reading
   - Occasional missing readings (1–2% gap simulation)

5. Save as CSV: timestamp, glucose_value, simulated_spike_true|false
```

**Benefits:**
- Early algorithm testing (doesn't wait for pilot data)
- Reproducible test cases
- Controlled false positive/negative rates

**Limitations:**
- Synthetic spikes don't match real T1D physiology
- Won't catch domain-specific edge cases
- Use for unit testing only; validation on real data mandatory

### 7.3 Annotation Strategy: Human Ground Truth

**Who labels spikes?** Seb (founder, T1D patient)

**Process:**
1. Sample 200 random 30-min windows from Seb's 4-week history
2. For each window, Seb marks: "Start of spike? Yes/No"
3. ML Engineer compares algorithm predictions to Seb's labels
4. Compute confusion matrix → Precision, Recall, F1

**Why Seb?**
- Lived expertise in his own glucose patterns
- Can identify noise vs. real physiology
- Founder motivation to get this right

**Scaling to pilot users (Phase 2):**
- Pilot users label their own spikes (self-annotation)
- Simple UI: Show glucose chart, ask "Did you notice a spike here?"
- Aggregate multi-user labels to build larger ground truth dataset

---

## 8. Key Dependencies & Blockers

### 8.1 MVP Engineer (Hard Blocker)

**Needed:** API schema for data ingestion

**Spec Required by Friday March 22:**
```
POST /api/v1/glucose/analyze
{
  "userId": "seb_founder_t1d",
  "readings": [
    { "timestamp": "2026-03-18T08:00:00Z", "glucose_mg_dL": 95 },
    { "timestamp": "2026-03-18T08:05:00Z", "glucose_mg_dL": 98 },
    ...
  ],
  "foodEvents": [
    { "timestamp": "2026-03-18T12:00:00Z", "carbs_g": 45, "description": "pasta" }
  ],
  "activityEvents": [
    { "timestamp": "2026-03-18T17:00:00Z", "type": "cycling", "duration_min": 45 }
  ],
  "sleepEvents": [
    { "date": "2026-03-18", "duration_min": 420, "quality": "good" }
  ]
}

Response:
{
  "spikes": [
    { "timestamp": "2026-03-18T13:15:00Z", "magnitude_mg_dL": 67, "confidence": 0.94 }
  ],
  "rules": [
    { "ruleId": "r1", "ruleText": "Pasta causes spikes", "confidence": 0.87 }
  ],
  "alerts": [
    { "severity": "high", "message": "Spike detected—consider activity" }
  ]
}
```

**Status:** 🔲 Pending MVP Engineer design (due Fri 22nd)

**Impact:** Without schema, ML pipeline output format is guesswork. Code refactoring risk post-integration.

---

### 8.2 Dexcom API Access (Medium Blocker)

**Needed:** Dexcom OAuth credentials for CGM data fetching

**Status:** 🔄 MVP Engineer submitting Dexcom partnership request (Week 1)

**Plan B:** Use Seb's exported CSV data for Phase 1 (no live API yet)

**Timeline:** Dexcom approval typically 2–4 weeks. May slip to Week 3.

---

### 8.3 Pilot User Recruitment (Medium Blocker)

**Needed:** 2–4 volunteer pilot users recruited by end of Week 2

**Status:** 🔄 CEO launching recruitment outreach this week

**Data Volume Impact:**
- No pilots → Only Seb's data (~4K readings) → Limited pattern discovery
- 2–3 pilots → ~12K readings → Good spike detection validation, basic food patterns
- 5 pilots → ~20K readings → Robust correlation analysis, time-of-day patterns

**Mitigation:** Start algorithm work on Seb's data (Week 1–2), integrate pilot data as it arrives (Week 3+)

---

### 8.4 UX Lead: Confidence Score Display (Low Blocker)

**Needed:** How should algorithm confidence (0–1) be displayed in UI?

**Questions:**
- Show numerical score (0.95) or categorical ("High Confidence")?
- Thresholds for "High/Medium/Low" categories?
- How does confidence affect insights ranking?

**Recommendation:**
- Categorical display: "High (0.90–1.0)", "Medium (0.70–0.89)", "Low (0.50–0.69)"
- Sort insights by confidence descending
- Low-confidence insights labeled "Learning pattern—still validating"

**Status:** 🔄 Needs UX Lead feedback (not critical path)

---

## 9. Uncertainties & Open Questions

### 9.1 Algorithm Choice (Resolved This Week)

**Question:** ROC detector vs. CUSUM vs. Wavelet?

**Decision Process:**
1. Implement ROC detector (simple, interpretable, production-ready)
2. Test on Seb's data (manual spike labeling)
3. If F1 <0.75: Try CUSUM alternative
4. If still poor: Escalate to founder

**Expected Resolution:** Friday March 22 (after testing on Seb's data)

---

### 9.2 Training Data Volume (Resolved Week 2)

**Question:** How much real T1D data available initially?

**Current Status:**
- Seb: ✅ 4,000 readings (confirmed)
- Pilots: 🔄 2–4 users recruiting (outcome Wed 19th)

**Worst Case:** Only Seb's data (~4K readings)
- **Impact:** Spike detection F1 possibly <0.80; patterns unreliable with n=1
- **Mitigation:** Use synthetic data for testing; delay pattern discovery to Week 2 pilots

**Best Case:** 5 pilots × 2 weeks (~20K readings)
- **Impact:** Robust validation; confident pattern discovery
- **Expectation:** Phase 1 ships Week 8 with strong accuracy

---

### 9.3 Synthetic Data Necessity (To Decide Week 1)

**Question:** Should we generate synthetic spikes for testing?

**Arguments For:**
- Ready-made test cases (don't wait for pilot data)
- Controlled false positive/negative rates
- Unit testing before integration

**Arguments Against:**
- Synthetic ≠ real physiology (unrealistic patterns)
- Time investment (could code spike detector instead)
- Risk: Algorithm optimizes for synthetic, fails on real data

**Recommendation:** Generate basic synthetic profiles (3–5 hours work) for algorithm validation only. Real validation on Seb's data mandatory before pilot integration.

**Decision:** Yes, build synthetic data generator by Wed March 20.

---

### 9.4 Model Re-training Frequency (To Decide Week 2)

**Question:** How often to re-train models as pilot data arrives?

**Options:**
- Weekly (data stale <7 days; frequent model updates)
- Monthly (stable models; fewer production updates)
- As-needed (manual trigger when metrics drift)

**Recommendation (Phase 1):**
- Pilot phase: Weekly re-trains (rapid iteration, user feedback quick)
- Post-MVP (Week 8+): Bi-weekly or monthly (operations stability)

---

### 9.5 Real-Time vs. Batch Trade-offs (Resolved)

**Decision:** BATCH processing for Phase 1 (see Section 4.2)

**Rationale:**
- Spike detection needs 30–60 min post-meal context
- Real-time complicates MVP (async architecture, eventual consistency)
- Acceptable for pilot (5 users, 1–2 hour latency fine)

**Phase 2:** Evaluate real-time if users demand <15 min alert latency.

---

## 10. Week 1 Deliverables Checklist

By **Friday March 22, 17:00 GMT:**

- [ ] **WEEK_1_PLAN.md** (this document) — algorithm design, validation framework, data pipeline
- [ ] **spike_detector_design.py** — pseudocode + algorithm specification (shareable with MVP Eng)
- [ ] **data_pipeline_spec.md** — detailed pipeline architecture + I/O specs for MVP Engineer
- [ ] **synthetic_data_generator.py** — optional; generates test spike profiles for algorithm validation
- [ ] **experiment_tracking_template.csv** — template for logging algorithm experiments
- [ ] **DEPENDENCIES.md** — blockers list + escalation path (if any blocker unresolved)

---

## 11. Next Steps & Week 2 Preview

### Week 1 Complete (By Fri 22nd)
- ✅ Algorithm designed & pseudocoded
- ✅ Validation framework specified
- ✅ Data pipeline architecture defined
- ✅ Spike detector tested on Seb's data (goal: F1 >0.75)

### Week 2 (Mar 25 – Apr 1)
- 🔄 Implement spike_detector.py (production code)
- 🔄 Implement pattern_recognizer.py
- 🔄 Integrate with MVP Engineer's API schema
- 🔄 Pilot user data starts arriving (expect 2–4 users)
- 🔄 Re-baseline metrics on larger dataset

### Week 3–4 (Apr 1 – Apr 15)
- 🔄 Re-train models on pilot data
- 🔄 Validate F1 >0.80 on real multi-user data
- 🔄 Discover food/activity/sleep patterns (require min 10 events per pattern)
- 🔄 Generate insights rules (JSON) for UX display

### Week 5–8 (Apr 15 – May 13)
- 🔄 Polish algorithms (parameter tuning)
- 🔄 Build insights generation + ranking
- 🔄 Integrate with MVP Engineer API
- 🔄 Prepare Phase 2 kickoff (forecasting models, reinforcement learning)

---

## Appendix A: Algorithm Pseudocode

See `spike_detector_design.py` (separate file, shareable with MVP Engineer team).

## Appendix B: Data Schema (Collaboration with UX Lead)

See `data_schema_v1.md` (shared with MVP Engineer & UX Lead for database design).

## Appendix C: References & Reading

- **Time-Series Cross-Validation:**
  - Hyndman & Athanasopoulos (2021). Forecasting: Principles & Practice
  - Blog: "Evaluating Time-Series Forecasts" by Rob Hyndman
  
- **Spike Detection:**
  - Continuous Wavelet Transform (CWT) literature
  - CUSUM (Cumulative Sum Control Chart) applications
  
- **Diabetes Physiology:**
  - Glucose homeostasis basics (5-min CGM sampling rationale)
  - T1D insulin kinetics (lispro, glulisine, aspart typical onset times)
  
- **Related Work:**
  - Dexcom Clarity algorithm (proprietary, but public documentation available)
  - Tidepool Data Platform (open-source diabetes data standards)

---

**Document Status:** FINAL (Week 1 deliverable)  
**Authored by:** ML Engineer  
**Date:** 2026-03-18  
**Due:** 2026-03-22 (Friday EOD)  
**Next Review:** Reviewer sign-off before Week 2 kickoff
