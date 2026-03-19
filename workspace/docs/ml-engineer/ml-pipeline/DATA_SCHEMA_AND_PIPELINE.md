# ML Pipeline Schema & Architecture

## Overview

The ML pipeline orchestrates data ingestion, feature engineering, model training, and inference to generate personalized glucose insights.

**Phase 1 Scope:**
- Spike detection (real-time)
- Correlation analysis (exploratory)
- Baseline predictive model (moving average)
- Insulin sensitivity estimation (Bayesian)
- Rule generation (food → spike causality)

---

## 1. Data Schema

### 1.1 CGM Readings Table

```
cgm_readings:
  user_id: uuid
  timestamp: datetime (5-min interval)
  glucose_mg_dl: float [40, 400]  # Physiological range
  quality_score: float [0, 1]  # 1=high confidence, 0=sensor error
  sensor_id: string  # Track sensor/provider
  is_valid: bool  # False if interpolated or suspicious
```

**Assumptions:**
- ≥95% valid readings over rolling 7-day window
- 5-minute intervals (FreeStyle, Dexcom standard)
- Quality flags for missing/interpolated data

### 1.2 Meal Logs

```
meal_logs:
  user_id: uuid
  meal_id: uuid
  timestamp: datetime
  food_items: [
    {
      name: string
      estimated_carbs_g: float
      estimated_protein_g: float
      estimated_fat_g: float
      estimated_calories: float
      confidence: float [0, 1]  # User's confidence in log
    }
  ]
  notes: string (optional)
  photos: [url]
```

**Quality Expectations:**
- ≥10 meals logged per week (statistically useful)
- Timestamps accurate to ±15 minutes
- Carb estimates ±20% (users estimate, not perfect)

### 1.3 Activity Logs

```
activity_logs:
  user_id: uuid
  timestamp: datetime
  duration_min: float
  activity_type: enum [walk, run, strength, yoga, sports, other]
  intensity: enum [light, moderate, vigorous]
  heart_rate_avg: float (optional)
  calories_burned: float (optional, estimated)
```

### 1.4 Sleep Data

```
sleep_data:
  user_id: uuid
  date: date
  sleep_start: datetime
  sleep_end: datetime
  duration_min: float
  quality_score: float [0, 10]  # User subjective
  deep_sleep_min: float (optional)
  rem_sleep_min: float (optional)
```

### 1.5 Insulin & Medication

```
insulin_logs:
  user_id: uuid
  timestamp: datetime
  insulin_type: enum [rapid, short, long, NPH, basal, other]
  units_administered: float
  injection_site: string (optional)
  notes: string
```

### 1.6 Spike Detection Results (Output)

```
spike_events:
  user_id: uuid
  spike_id: uuid
  start_time: datetime
  peak_time: datetime
  end_time: datetime
  peak_glucose_mg_dl: float
  baseline_glucose_mg_dl: float
  rise_amount_mg_dl: float
  rise_duration_min: float
  confidence: float [0, 1]
  detector_version: string
  signals_triggered: {
    roc_signal: bool,
    threshold_signal: bool,
    baseline_signal: bool
  }
```

---

## 2. Feature Engineering Pipeline

### 2.1 Temporal Features

For each spike or time window:

| Feature | Formula | Use |
|---------|---------|-----|
| `hour_of_day` | `peak_time.hour` | Capture circadian patterns (dawn effect) |
| `day_of_week` | `peak_time.weekday()` | Weekend vs weekday patterns |
| `time_since_sleep` | Hours between wake-up and spike | Sleep carryover effects |
| `time_since_meal` | Minutes between meal and spike start | Post-meal spike attribution |
| `meal_to_spike_latency` | Minutes from food intake to peak | Insulin absorption dynamics |

### 2.2 Nutritional Features

For spikes following meals:

| Feature | Formula | Use |
|---------|---------|-----|
| `total_carbs_g` | Sum of carb estimates | Carb-glucose relationship |
| `carb_density` | carbs / meal_duration_min | Rate of carb intake |
| `protein_g` | Sum of protein | Modulates glucose response |
| `fat_g` | Sum of fat | Slows carb absorption |
| `glycemic_load` | carbs × estimated_GI | Predicts spike magnitude |
| `carb_to_protein_ratio` | carbs / (protein + 1) | Impacts glucose trajectory |

### 2.3 Activity Features

For spikes following/during activity:

| Feature | Formula | Use |
|---------|---------|-----|
| `time_since_activity` | Minutes since activity end | Glucose rebound timing |
| `activity_intensity` | Categorical [light, moderate, vigorous] | Impact magnitude |
| `activity_duration_min` | Duration of exercise | Duration effect |
| `activity_type` | Categorical [walk, run, strength, yoga, sports] | Type-specific response |

### 2.4 Physiological Features

| Feature | Formula | Use |
|---------|---------|-----|
| `baseline_glucose_1h_pre` | Mean glucose 1h before spike | User's baseline context |
| `glucose_variability_1h` | StdDev of glucose 1h pre-spike | Stability indicator |
| `previous_spike_duration` | Time since last spike | Recovery state |
| `stress_proxy` | HRV, sleep quality (if available) | Stress indicator |

### 2.5 User Context Features

| Feature | Formula | Use |
|---------|---------|-----|
| `insulin_units_admin` | Units from logs | Insulin dose-response |
| `time_since_insulin` | Minutes since last dose | Insulin action window |
| `menstrual_cycle_phase` | Days since last period (if available) | Hormonal effects |
| `illness_indicator` | Binary flag or symptom log | Sick-day adjustment |

---

## 3. Data Ingestion & Validation

### 3.1 Ingestion Flow

```
Raw CGM Data (Dexcom/FreeStyle API)
         ↓
  [Validate & Clean]
    - Check timestamp order
    - Flag outliers (>30 min gap, sensor errors)
    - Interpolate minor gaps (<15 min)
    ↓
Meal/Activity Logs (User Input)
         ↓
  [Parse & Standardize]
    - Normalize food names
    - Estimate missing macros (if needed)
    - Check timestamp consistency
    ↓
Clean Data Tables
         ↓
[Feature Engineering Pipeline]
         ↓
Feature Vectors
         ↓
[Models: Spike Detection, Correlation, Prediction]
         ↓
Insights & Recommendations
```

### 3.2 Quality Checks

| Check | Threshold | Action |
|-------|-----------|--------|
| **Data Completeness** | ≥80% valid readings in 24h | Flag gaps, interpolate if <15 min |
| **Timestamp Order** | All timestamps increasing | Reject out-of-order batches |
| **Outlier Glucose** | >3σ from rolling median | Mark as sensor error |
| **Meal Logging Rate** | ≥50 meals for analysis | Skip correlation until threshold |
| **Data Freshness** | ≤6h old | Use cached results if stale |

---

## 4. Model Training Pipeline

### 4.1 Spike Detection Training

**Input:** Historical CGM data + spike annotations  
**Output:** Tuned SpikeDetector parameters

```python
def train_spike_detector(cgm_data, ground_truth_spikes):
    """
    Tune spike detector on historical data.
    """
    # Grid search over parameters
    param_grid = {
        'min_roc_threshold': [3, 5, 7],
        'confidence_threshold': [0.5, 0.6, 0.7],
        'hyperglycemia_threshold': [130, 140, 150],
    }
    
    best_f1 = 0
    best_params = None
    
    for params in param_grid:
        detector = SpikeDetector(**params)
        detections = detector.detect(cgm_data, timestamps)
        metrics = evaluate_detector(detector, cgm_data, timestamps, ground_truth_spikes)
        
        if metrics['f1_score'] > best_f1:
            best_f1 = metrics['f1_score']
            best_params = params
    
    return SpikeDetector(**best_params)
```

### 4.2 Correlation Analysis Training

**Input:** Spike events + meal/activity/sleep logs  
**Output:** Correlation matrix + confidence scores

```python
def compute_correlations(spikes, meals, activities, sleep_logs):
    """
    Compute correlation between external factors and spikes.
    """
    results = {
        'food_correlations': {},  # Food item → spike frequency
        'activity_correlations': {},  # Activity type → spike reduction
        'sleep_correlations': {},  # Sleep duration/quality → glucose stability
    }
    
    for food_item in meals:
        spike_count_after_food = count_spikes_after(food_item, spikes, meals)
        meal_count = count_meals(food_item, meals)
        confidence = spike_count_after_food / max(meal_count, 1)
        
        if confidence > 0.6:  # Only report high-confidence correlations
            results['food_correlations'][food_item] = {
                'confidence': confidence,
                'num_instances': meal_count,
                'spike_frequency': spike_count_after_food / meal_count,
            }
    
    return results
```

### 4.3 Predictive Baseline Training

**Input:** Historical CGM data (7+ days)  
**Output:** Moving average model parameters

```python
def train_baseline_model(cgm_data, timestamps):
    """
    Train simple moving average baseline model.
    
    Phase 1: 30-min moving average
    Phase 2: Adaptive baseline with time-of-day + day-of-week context
    """
    window_size = 6  # 30 minutes (5-min intervals × 6)
    baseline_model = {
        'type': 'moving_average',
        'window_size': window_size,
        'version': '1.0',
    }
    
    return baseline_model
```

### 4.4 Insulin Sensitivity Estimation

**Input:** Insulin doses + glucose responses  
**Output:** Personalized sensitivity factor (mg/dL per unit insulin)

```python
def estimate_insulin_sensitivity(insulin_logs, cgm_data, meals):
    """
    Estimate personalized insulin sensitivity via Bayesian approach.
    
    Formula:
        Sensitivity = ΔGlucose / ΔInsulin
    
    Where ΔGlucose is isolated glucose change from insulin (adjusted for meals/activity).
    """
    # Collect insulin + glucose response pairs
    responses = []
    
    for insulin_event in insulin_logs:
        # Find glucose change in 2-4h window post-injection
        pre_glucose = get_baseline_glucose(cgm_data, insulin_event.timestamp)
        post_glucose = get_glucose_at_time(
            cgm_data, 
            insulin_event.timestamp + timedelta(hours=2)
        )
        
        glucose_change = post_glucose - pre_glucose
        insulin_units = insulin_event.units_administered
        
        # Adjust for meal effects (remove confounding)
        meal_impact = estimate_meal_glucose_impact(
            cgm_data, meals, insulin_event.timestamp, insulin_event.timestamp + timedelta(hours=2)
        )
        adjusted_glucose_change = glucose_change - meal_impact
        
        sensitivity = adjusted_glucose_change / insulin_units
        responses.append(sensitivity)
    
    # Bayesian estimate (mean + uncertainty)
    mean_sensitivity = np.mean(responses)
    std_sensitivity = np.std(responses)
    
    return {
        'mean': mean_sensitivity,
        'std': std_sensitivity,
        'num_samples': len(responses),
        'confidence': 'high' if len(responses) > 20 else 'low',
    }
```

---

## 5. Inference Pipeline

### 5.1 Real-Time Spike Detection

```
New CGM reading arrives (every 5 min)
         ↓
  [Add to rolling buffer]
    Keep last 30 readings (2.5 hours)
         ↓
  [Run SpikeDetector]
    Apply pre-trained parameters
         ↓
Spike detected?
  ├─ Yes: Create spike_event record
  │         ↓
  │   [Trigger Correlation Analysis]
  │   Look for meals/activities in past 30 min
  │         ↓
  │   Generate insight:
  │   "Likely caused by food X (78% confidence)"
  │         ↓
  │   Store event + insights
  │
  └─ No: Continue monitoring
```

### 5.2 Batch Insights (Daily/Weekly)

```
Collect 24h of spike events
         ↓
[Aggregate Statistics]
  - Total spikes
  - Average peak
  - Spike duration
  - Time-of-day patterns
         ↓
[Correlation Analysis]
  - Which foods most correlated?
  - Activity impact?
  - Sleep effect?
         ↓
[Personalized Recommendations]
  - "Avoid food X (causes spikes in 80% of cases)"
  - "20 min walk reduces post-meal spike by 40 mg/dL"
  - "Sleep improves glucose stability (correlation: 0.6)"
         ↓
Deliver insights to app/user
```

---

## 6. Model Registry & Versioning

### 6.1 Model Storage

```
/model-registry/
├── spike-detector/
│   ├── v1.0/
│   │   ├── detector.pkl  (serialized SpikeDetector)
│   │   ├── parameters.json  (config)
│   │   ├── metrics.json  (validation F1, etc.)
│   │   └── README.md
│   └── v1.1/
│       ├── detector.pkl
│       └── ...
├── baseline-model/
│   ├── v1.0/
│   │   ├── model.pkl
│   │   └── parameters.json
│   └── ...
└── correlation-rules/
    ├── v1.0/
    │   ├── rules.json  (food→spike rules)
    │   └── metrics.json
    └── ...
```

### 6.2 Metadata

Each model version includes:

```json
{
  "model_id": "spike-detector",
  "version": "1.0",
  "created_at": "2026-03-17T10:00:00Z",
  "created_by": "ml_engineer",
  "description": "Hybrid multi-signal spike detection",
  "parameters": {
    "min_roc_threshold": 5.0,
    "confidence_threshold": 0.6,
    "hyperglycemia_threshold": 140
  },
  "metrics": {
    "sensitivity": 0.88,
    "specificity": 0.92,
    "f1_score": 0.85,
    "validation_data_size": 10000,
    "validation_date": "2026-03-17"
  },
  "status": "production",
  "dependencies": []
}
```

---

## 7. Performance Monitoring

### 7.1 Real-Time Metrics

Monitor in production:

| Metric | Target | Alert |
|--------|--------|-------|
| **Detection Latency** | <5 min | >10 min |
| **False Positive Rate** | <20% | >30% |
| **Data Freshness** | <6h | >12h |
| **API Uptime** | >99.9% | <99% |
| **Model Staleness** | <30 days | >60 days |

### 7.2 User Feedback Loop

```
User receives insight
       ↓
   [React: helpful / not helpful]
       ↓
Feedback stored
       ↓
[Aggregate feedback]
  Calculate: helpful % per rule/food
       ↓
Retrain if helpful % < 50%
  OR if data distribution shifts
```

---

## 8. Integration Points

### 8.1 MVP Backend API

```
POST /api/v1/cgm/readings
  Body: { glucose_mg_dl, timestamp, sensor_id }
  Response: { spike_detected, spike_event, insights }

POST /api/v1/meals
  Body: { food_items, timestamp }
  Response: { meal_id, estimated_impact }

GET /api/v1/insights/daily?date=2026-03-17
  Response: { spikes, correlations, recommendations }
```

### 8.2 UX Lead Integration

```
UX Lead consumes insights from:
  • /insights/daily
  • /insights/food-correlations
  • /insights/activity-impact
  • /insights/sleep-correlation

UX Lead provides schema for:
  • Meal entry forms (carb estimation)
  • Activity logging
  • Sleep tracking
```

### 8.3 MVP Engineer Integration

```
MVP Engineer consumes:
  • SpikeDetector (Python module)
  • Baseline model (for predictions)
  • Correlation rules (for insights)

MVP Engineer provides:
  • CGM data ingestion
  • Data validation pipeline
  • Storage (PostgreSQL / Firestore)
  • API endpoints
```

---

## 9. Success Criteria (Phase 1)

- [ ] Spike detection: F1 > 0.80 on test data
- [ ] Correlation analysis: ≥3 interpretable food/activity rules per user
- [ ] Predictive baseline: RMSE < 15 mg/dL
- [ ] Insulin sensitivity: Estimate ±20% of true value (if ground truth available)
- [ ] Rule generation: >70% user-confirmed insights
- [ ] Pipeline latency: Spike detection <5 min, insights generation <1h

---

**Author:** ML Engineer  
**Created:** 2026-03-17  
**Status:** Phase 1 Architecture
