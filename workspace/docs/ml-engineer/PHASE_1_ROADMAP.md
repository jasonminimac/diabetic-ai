# Phase 1 ML Implementation Roadmap

## Vision

By end of Phase 1 (3 weeks), deliver a working spike detection algorithm + correlation analysis + baseline predictive model, validated on synthetic and public data, ready for MVP integration and user testing.

---

## Timeline: Week 1 → Week 3

### Week 1: Algorithm Design & Spike Detection

**Goal:** Implement, test, and validate spike detector on synthetic data

#### Mon-Wed: Implementation (Days 1-3)
- [ ] **Day 1: Core Algorithm**
  - Implement `SpikeDetector` class (Python)
  - Three-signal approach (RoC, threshold, baseline)
  - Confidence scoring formula
  - Input: CGM readings + timestamps
  - Output: SpikeEvent objects

- [ ] **Day 2: Synthetic Data Generation**
  - Build `generate_synthetic_cgm_data()` function
  - Create 8 test cases (S1-S8, see VALIDATION_STRATEGY.md)
  - Single spike, multiple spikes, noise, gradual rise, stability
  - Target: 100+ test cases with known ground truth

- [ ] **Day 3: Evaluation Framework**
  - Implement `evaluate_detector()` function
  - Metrics: sensitivity, specificity, precision, F1, PPV
  - Visualization: time-series plots with spike annotations
  - Generate accuracy report

#### Thu-Fri: Validation & Tuning (Days 4-5)
- [ ] **Day 4: Synthetic Validation**
  - Run detector on S1-S8 test cases
  - Calculate metrics vs targets
  - Identify failures or parameter tuning needs
  - Target: F1 > 0.90, sensitivity > 90%

- [ ] **Day 5: Parameter Optimization**
  - Grid search over:
    - `min_roc_threshold`: [3, 5, 7, 10]
    - `confidence_threshold`: [0.4, 0.5, 0.6, 0.7, 0.8]
    - `hyperglycemia_threshold`: [130, 140, 150, 160]
  - Select best parameters (balanced profile)
  - Create tuning documentation
  - Status: **Synthetic validation DONE ✓**

**Deliverables:**
- [ ] `spike_detector.py` (algorithm + utilities)
- [ ] Synthetic test dataset (CSV format)
- [ ] Metrics report (F1, sensitivity, specificity)
- [ ] Parameter recommendation document
- [ ] Visualization (sample spike detection plot)

---

### Week 2: Real Data Validation & Correlation Analysis

**Goal:** Validate on public CGM data, start correlation analysis

#### Mon-Tue: Real Data Validation (Days 6-7)
- [ ] **Day 6: Data Collection**
  - Download public CGM datasets:
    - Kaggle Continuous Glucose Monitoring
    - OhioT1DM (if accessible)
    - GitHub open datasets
  - Preprocess & standardize (5-min intervals, mg/dL)
  - Create test set: ≥500 spikes from ≥10 users

- [ ] **Day 7: Real Data Testing**
  - Run detector on real data
  - Calculate metrics (target: F1 > 0.75)
  - Identify failure modes (false positives/negatives)
  - Analyze by user (any systematic bias?)
  - Status: **Real data validation DONE ✓**

#### Wed: Integration & Correlation Start (Days 8)
- [ ] **Day 8: Correlation Analysis Skeleton**
  - Design correlation matrix:
    - Food → spike (frequency, confidence)
    - Activity → glucose change
    - Sleep → glucose stability
  - Implement:
    - `compute_correlations()` function
    - Rule generation logic ("Pizza causes spike 80% of times")
  - Status: **Correlation ready for user data**

#### Thu-Fri: Predictive Baseline (Days 9-10)
- [ ] **Day 9: Moving Average Model**
  - Implement 30-min moving average baseline
  - Calculate:
    - Expected glucose trajectory
    - Deviation from baseline (used in spike detection)
  - Validation: RMSE < 15 mg/dL @ 30 min
  - Status: **Baseline model DONE ✓**

- [ ] **Day 10: Integration & Testing**
  - Run full pipeline (spike detection + baseline + correlation skeleton)
  - Edge case testing (noise, gaps, outliers)
  - Performance profiling (latency <5 min for spikes)
  - Status: **Week 2 DONE ✓**

**Deliverables:**
- [ ] Real data validation report (metrics, failure analysis)
- [ ] Correlation analysis module (skeleton)
- [ ] Baseline predictive model (parameters)
- [ ] Integration test results
- [ ] Updated parameter recommendations (for real data)

---

### Week 3: Insulin Sensitivity & Rule Generation + MVP Handoff

**Goal:** Complete Phase 1 with insulin sensitivity estimation, rule generation, and prepare for MVP integration

#### Mon: Insulin Sensitivity Estimation (Day 11)
- [ ] **Day 11: Bayesian Sensitivity Estimator**
  - Implement `estimate_insulin_sensitivity()` function
  - Approach:
    - Collect insulin dose + glucose response pairs
    - Adjust for meal/activity confounders
    - Bayesian estimate (mean + uncertainty)
  - Target: Estimate ±20% of true value (if ground truth available)
  - Status: **Insulin sensitivity DONE ✓**

#### Tue: Rule Generation & User Rules (Day 12)
- [ ] **Day 12: Rule Generation Engine**
  - Implement rule generation from correlations
  - Format: "Food X caused spike in 80% of cases (confidence: high)"
  - Generate ≥3 rules per user
  - Prioritize by confidence + actionability
  - Status: **Rule generation DONE ✓**

#### Wed-Thu: Testing & Documentation (Days 13-14)
- [ ] **Day 13: Validation & Testing**
  - Insulin sensitivity: stability test, plausibility check
  - Rules: expert review + user feedback (if available)
  - Edge case testing (low insulin events, sparse data)
  - Metrics: >70% user agreement on rules

- [ ] **Day 14: Documentation & Handoff**
  - Write ML architecture doc (assumptions, limitations, next steps)
  - Create API contract for MVP Engineer:
    ```
    POST /api/v1/ml/spikes
      Input: [glucose_readings, timestamps]
      Output: [spike_events]
    
    POST /api/v1/ml/insights
      Input: [spike_events, meals, activities, sleep]
      Output: { spikes, correlations, rules, forecast }
    ```
  - Prepare model registry (versioning, deployment)
  - Status: **Phase 1 COMPLETE ✓**

#### Fri: Final Review & Sign-Off (Day 15)
- [ ] **Day 15: Final Validation & Review**
  - Run full integration test (synthetic + real data)
  - Review with CEO/UX Lead
  - Sign-off on Phase 1 completion
  - Identify Phase 2 priorities (LSTM, adaptive baselines, advanced correlation)

**Deliverables:**
- [ ] Insulin sensitivity module + validation
- [ ] Rule generation engine + user test results
- [ ] Complete ML architecture documentation
- [ ] API contract for MVP Engineer
- [ ] Model registry setup (versioning, deployment guide)
- [ ] Phase 1 completion report

---

## Collaboration Model

### With MVP Engineer

**MVP Engineer owns:**
- Data ingestion (CGM API, meal logging, etc.)
- Database schema & queries
- Backend API endpoints
- Data validation pipeline

**ML Engineer provides:**
- Spike detection module (Python)
- Feature engineering utilities
- Correlation & prediction functions
- Model versioning & inference server

**Integration Points:**
```
MVP Backend
  ├─ [CGM Ingest] → [ML Pipeline] → [Spike Detection]
  ├─ [Meal Logs] → [Feature Engineering] → [Correlation Analysis]
  └─ [Activity Logs] → [Baseline Model] → [Predictions]
        ↓
  ML Insights API
        ↓
  UX Frontend
```

**Data Format Agreement:**
```python
# CGM readings (input to spike detector)
[
  {
    'timestamp': '2026-03-17T10:00:00Z',
    'glucose_mg_dl': 125.0,
    'sensor_id': 'dexcom-123',
    'is_valid': True
  },
  ...
]

# Spike events (output from spike detector)
[
  {
    'spike_id': 'uuid',
    'start_time': '2026-03-17T10:05:00Z',
    'peak_time': '2026-03-17T10:35:00Z',
    'end_time': '2026-03-17T11:05:00Z',
    'peak_glucose_mg_dl': 180.0,
    'rise_amount_mg_dl': 50.0,
    'confidence': 0.82,
    'detector_version': '1.0'
  },
  ...
]
```

**Weekly Sync:**
- [ ] Mon: Data schema alignment (discuss any changes)
- [ ] Wed: Integration checkpoint (API working? latencies OK?)
- [ ] Fri: Status update + blockers

---

### With UX Lead

**UX Lead owns:**
- UI/UX for insights display
- User testing & feedback collection
- Schema for meal/activity entry
- Personalization preferences (confidence thresholds, etc.)

**ML Engineer provides:**
- Data for insights visualization (spikes, correlations, predictions)
- Rule generation results (most actionable rules)
- Uncertainty quantification (confidence intervals)

**Integration Points:**
```
Insights API (from ML)
  ├─ GET /insights/daily?date=...
  │   ├─ spikes: [peak_time, peak_value, rise_amount, confidence]
  │   ├─ correlations: [food/activity → glucose_impact]
  │   └─ rules: [actionable_rule, confidence, num_instances]
  │
  ├─ GET /insights/food-correlations
  │   └─ {food: {confidence, spike_frequency, num_instances}}
  │
  └─ GET /insights/forecast?hours_ahead=...
      └─ {predicted_glucose, confidence_interval}

UX Frontend
  ├─ Spike timeline (when did spikes occur?)
  ├─ Correlation cards ("Pizza causes 80% spike rate")
  ├─ Glucose forecast (next 2-4 hours)
  └─ Personalized rules ("Reduce carbs after 6pm → lower nighttime spikes")
```

**User Testing:**
- [ ] MVP testing with 5-10 beta users
- [ ] Feedback: "Is this rule helpful? Accurate?"
- [ ] Iterate on rule confidence thresholds based on feedback

---

### With Data/Regulatory & Ops

**Data & UX Lead owns:**
- User schema, data governance
- GDPR/HIPAA compliance (if needed)
- Data retention policies

**Regulatory & Ops owns:**
- Model audit trails (versioning, change log)
- Monitoring & alerting in production
- Privacy-preserving analytics

**ML Engineer concerns:**
- Document all assumptions (e.g., "5-min CGM intervals", ">30 min history required")
- Flag data quality issues early ("Garbage in → garbage out")
- Provide inference endpoint that respects privacy (no raw CGM logging)

---

## Risk Mitigation

### Risk 1: Insufficient Data Quality
**Symptom:** Real data validation metrics much lower than synthetic  
**Prevention:**
- [ ] Define minimum data quality thresholds in Week 1
- [ ] Test on multiple public datasets (Kaggle, OhioT1DM)
- [ ] Flag data quality issues in validation report

**Mitigation:**
- Increase confidence threshold (fewer detections, higher precision)
- Develop user-specific models (Phase 2)

### Risk 2: Slow Algorithm Latency
**Symptom:** Spike detection >15 min latency  
**Prevention:**
- [ ] Profile code in Week 2
- [ ] Test on realistic data volumes (1000s of users)
- [ ] Use efficient data structures (circular buffers, etc.)

**Mitigation:**
- Vectorize with NumPy
- Use efficient algorithms (moving average not LSTM for Phase 1)

### Risk 3: False Positives / User Distrust
**Symptom:** >30% false positive rate on real data  
**Prevention:**
- [ ] Real data validation in Week 2
- [ ] Expert review of detected spikes
- [ ] User testing (does user agree with detection?)

**Mitigation:**
- Increase confidence threshold (trade-off recall for precision)
- Add context filters ("ignore spikes during sleep")

### Risk 4: Low Correlation Quality
**Symptom:** Rules not interpretable or user-actionable  
**Prevention:**
- [ ] Expert review in Week 3
- [ ] User feedback on rule usefulness
- [ ] Minimum confidence threshold for rule reporting

**Mitigation:**
- Increase data requirements (≥20 instances per rule)
- Use domain knowledge (known food-glucose relationships)

---

## Success Metrics (Phase 1 Sign-Off)

**Spike Detection:**
- [ ] F1 > 0.80 (synthetic), >0.75 (real)
- [ ] Zero crashes on edge cases
- [ ] Latency <5 min
- [ ] Documentation of assumptions & limitations

**Correlation Analysis:**
- [ ] ≥3 interpretable rules per user
- [ ] >60% user agreement on rules
- [ ] Clear confidence scores
- [ ] Rules are actionable

**Predictive Baseline:**
- [ ] RMSE <15 mg/dL @ 30 min
- [ ] Directional accuracy >70%
- [ ] No systematic bias

**Insulin Sensitivity:**
- [ ] Estimate plausibility (0.5-2.0 mg/dL per unit)
- [ ] Confidence quantification
- [ ] Graceful handling of sparse data

**Integration:**
- [ ] API contract signed with MVP Engineer
- [ ] MVP can call spike detection & get results <5 min
- [ ] No data loss or corruption
- [ ] Error handling + logging

**Documentation:**
- [ ] Complete ML architecture doc
- [ ] Validation report with metrics
- [ ] Data schema specification
- [ ] Phase 2 roadmap (LSTM, advanced correlation, etc.)

---

## Phase 2 Priorities (Post-MVP)

Once Phase 1 is validated in production (with real user data), Phase 2 will tackle:

1. **Adaptive Baselines**
   - Learn user-specific glucose ranges (e.g., "Your normal range is 90-130")
   - Time-of-day effects (dawn effect)
   - Day-of-week patterns

2. **Advanced Predictive Models**
   - LSTM for 1/2/4-hour forecasts
   - Prophet for trend analysis
   - Uncertainty quantification (Bayesian approaches)

3. **Deep Correlation Analysis**
   - Multi-factor causality (food + sleep + stress → spike)
   - Latent factor discovery (menstrual cycle, illness impact)
   - Cohort comparison ("How do I compare to similar users?")

4. **Personalized Regime Suggestions**
   - Rule-based recommendations ("Avoid pizza after 6pm")
   - AI-optimized meal/activity plans
   - Insulin dosing suggestions (with medical oversight)

5. **MLOps & Monitoring**
   - Continuous model evaluation (production metrics)
   - Data drift detection
   - A/B testing for rule variations
   - User feedback loop (rule ratings → retraining)

---

**Author:** ML Engineer  
**Created:** 2026-03-17  
**Last Updated:** 2026-03-17  
**Status:** Phase 1 Roadmap (Ready to Execute)
