# ML Engineering — Phase 1 Complete Index

**Floor:** Diabetic AI  
**Role:** ML Engineer (Analytics & Predictive AI Lead)  
**Status:** Phase 1 Documentation Complete (Ready to Build)  
**Created:** 2026-03-17  
**Last Updated:** 2026-03-17

---

## 📋 What's Here?

This is your ML engineering workspace for the Diabetic AI floor. All documentation, algorithms, validation strategies, and implementation guides are below.

---

## 🗂️ Directory Structure

```
/workspace/docs/ml-engineer/
├── algorithms/                      ← Core ML algorithms
│   ├── SPIKE_DETECTION.md          ← Spike detection design (pseudocode, validation)
│   └── spike_detector.py           ← Working Python implementation
│
├── notebooks/                       ← Jupyter notebooks for exploration & validation
│   └── 01_spike_detection_validation.ipynb  ← Synthetic data testing
│
├── ml-pipeline/                     ← Data pipeline & orchestration
│   └── DATA_SCHEMA_AND_PIPELINE.md  ← Data schema, feature engineering, training flow
│
├── validation/                      ← Testing & acceptance criteria
│   └── VALIDATION_STRATEGY.md       ← Metrics, test cases, success criteria
│
├── model-registry/                  ← Model versioning & deployment
│   └── REGISTRY_AND_DEPLOYMENT.md   ← Model metadata, inference API, rollback procedure
│
└── PHASE_1_ROADMAP.md               ← 3-week implementation plan + collaboration model
```

---

## 🎯 Quick Start

### For First-Time Setup
1. **Read:** `SOUL.md` + `FLOOR.md` (mission + team context)
2. **Read:** `PHASE_1_ROADMAP.md` (3-week execution plan)
3. **Read:** `algorithms/SPIKE_DETECTION.md` (algorithm design)
4. **Implement:** `algorithms/spike_detector.py` (start with pseudocode, iterate to working code)
5. **Test:** Run Jupyter notebook `notebooks/01_spike_detection_validation.ipynb`

### For Understanding the Full Picture
- **Spike Detection:** `algorithms/SPIKE_DETECTION.md` + `spike_detector.py`
- **Data Pipeline:** `ml-pipeline/DATA_SCHEMA_AND_PIPELINE.md`
- **Validation:** `validation/VALIDATION_STRATEGY.md`
- **Deployment:** `model-registry/REGISTRY_AND_DEPLOYMENT.md`

### For Implementation
- **Week 1:** Focus on `algorithms/` + `notebooks/` (build & validate spike detector)
- **Week 2:** Focus on `ml-pipeline/` (correlation analysis skeleton, predictive baseline)
- **Week 3:** Focus on `validation/` + `model-registry/` (testing, deployment prep)

---

## 📚 Document Overview

### 1. **SPIKE_DETECTION.md** (Algorithm Design)
**What:** Complete design of the spike detection algorithm  
**Contains:**
- Algorithm overview (hybrid multi-signal approach)
- Input/output specifications
- Parameter tuning guide
- Pseudocode + confidence scoring formula
- Validation strategy (synthetic + real data tests)
- Edge cases to test
- Implementation roadmap

**When to Read:** Before implementing `spike_detector.py`

**Key Takeaways:**
- 3 signals: Rate-of-Change + Absolute Threshold + Baseline Deviation
- Confidence scoring (40% rise magnitude, 30% sustained elevation, 30% peak clarity)
- Parameters: `min_roc_threshold` (5.0), `confidence_threshold` (0.6), `hyperglycemia_threshold` (140)
- Targets: Sensitivity >85%, Specificity >80%, F1 >0.80

---

### 2. **spike_detector.py** (Working Implementation)
**What:** Production-ready Python spike detection algorithm  
**Contains:**
- `SpikeDetector` class (main algorithm)
- `SpikeEvent` dataclass (output structure)
- Helper functions:
  - `generate_synthetic_cgm_data()` (test data generation)
  - `evaluate_detector()` (metrics calculation)
  - RoC signal, baseline signal, confidence scoring

**How to Use:**
```python
from spike_detector import SpikeDetector

detector = SpikeDetector()  # Uses default balanced parameters
spikes = detector.detect(glucose_readings, timestamps)

for spike in spikes:
    print(f"Spike at {spike.peak_time}: {spike.peak_value} mg/dL")
    print(f"Confidence: {spike.confidence:.0%}")
```

**When to Use:** After understanding algorithm design; use for validation tests

---

### 3. **01_spike_detection_validation.ipynb** (Jupyter Notebook)
**What:** End-to-end validation notebook for spike detection  
**Contains:**
- Setup (imports, random seed)
- Test 1: Single spike on 24h trace
- Test 2: Multiple spikes (3 spikes at different times)
- Test 3: Edge cases (noise, gradual rise, stability)
- Visualizations (time-series plots with spike annotations)
- Parameter tuning analysis
- Performance metrics + sign-off

**How to Run:**
```bash
cd notebooks/
jupyter notebook 01_spike_detection_validation.ipynb
```

**Expected Outputs:**
- Metrics reports (sensitivity, specificity, F1)
- Plots showing detected spikes overlaid on glucose traces
- Parameter tuning results

**When to Use:** After implementing `spike_detector.py`

---

### 4. **DATA_SCHEMA_AND_PIPELINE.md** (ML Pipeline Architecture)
**What:** Complete data pipeline design (schema → features → models → insights)  
**Contains:**
- Data schema for CGM, meals, activity, sleep, insulin
- Feature engineering (temporal, nutritional, activity, physiological)
- Data ingestion & validation workflow
- Model training pipeline (spike detection, correlation, baseline)
- Inference pipeline (real-time spikes, batch insights)
- Model registry structure
- Integration points (MVP Engineer, UX Lead)

**Key Sections:**
- **1. Data Schema:** Tables for CGM readings, meals, activity, sleep, insulin
- **2. Feature Engineering:** How to compute features for ML models
- **3. Data Ingestion:** Validation, cleaning, quality checks
- **4. Model Training:** Spike detector training, correlation analysis, baseline model
- **5. Inference Pipeline:** Real-time spike detection, daily insights generation
- **6. Model Registry:** Versioning, metadata, monitoring
- **7. Integration Points:** APIs for MVP Engineer, UX Lead

**When to Read:** During Week 2 (correlation analysis + predictive baseline)

---

### 5. **VALIDATION_STRATEGY.md** (Testing & Success Criteria)
**What:** Complete validation plan with test cases, metrics, and acceptance criteria  
**Contains:**
- Spike detection validation (synthetic tests S1-S8, real data validation)
- Correlation analysis validation (expert annotation, user testing)
- Predictive baseline validation (forecast accuracy metrics)
- Insulin sensitivity validation (stability, plausibility checks)
- Rule generation validation (user agreement tests)
- Integration testing (full pipeline end-to-end)
- Edge case testing (data quality issues, sensor errors)

**Key Metrics:**
- **Spike Detection:** Sensitivity >85%, Specificity >80%, F1 >0.80
- **Correlation Analysis:** Accuracy >60%, Top-3 accuracy >80%
- **Predictive Baseline:** RMSE <15 mg/dL @ 30 min
- **Integration:** Latency <5 min for spikes, <1h for insights

**When to Use:** Planning validation in Week 2-3; reference during testing

---

### 6. **REGISTRY_AND_DEPLOYMENT.md** (Model Versioning & MLOps)
**What:** Model registry structure, deployment checklist, inference API  
**Contains:**
- Directory structure for models (v1.0, v1.1, etc.)
- Metadata template (algorithm, parameters, metrics, status)
- Parameters template (tuning rationale, user profiles)
- Validation metrics template (synthetic + real data results)
- Deployment checklist (pre-, during, post-deployment)
- Model inference API (Python examples)
- Versioning strategy (when to bump versions)
- Rollback procedure (if production degrades)

**Key Templates:**
- `metadata.json` — Model description, algorithm, parameters, metrics, status
- `parameters.json` — Tuning rationale, user profiles (conservative/balanced/aggressive)
- `validation_metrics.json` — Test results, per-user performance, edge cases

**When to Use:** During Week 3 (finalizing models for deployment)

---

### 7. **PHASE_1_ROADMAP.md** (3-Week Implementation Plan)
**What:** Detailed 3-week execution plan + collaboration model  
**Contains:**
- Week-by-week breakdown (15 working days)
- Daily tasks & deliverables
- Collaboration model (MVP Engineer, UX Lead, ops)
- Risk mitigation strategies
- Success metrics & sign-off criteria
- Phase 2 priorities (LSTM, adaptive baselines)

**Timeline:**
- **Week 1:** Spike detector implementation + synthetic validation
- **Week 2:** Real data validation + correlation analysis skeleton + baseline model
- **Week 3:** Insulin sensitivity + rule generation + MVP handoff

**Collaboration Points:**
- **MVP Engineer:** Data ingestion, storage, API endpoints
- **UX Lead:** Insights visualization, user testing
- **Regulatory/Ops:** Data governance, privacy, model monitoring

**When to Use:** Start of Phase 1 (Week 1, Day 1)

---

## 🚀 Phase 1 Deliverables Checklist

### Week 1: Spike Detection
- [ ] `spike_detector.py` — Working Python implementation
- [ ] Synthetic test dataset (100+ test cases)
- [ ] Metrics report: F1 >0.90, sensitivity >90% (synthetic)
- [ ] Parameter recommendation document
- [ ] Visualization: sample spike detection plots

### Week 2: Real Data & Baseline
- [ ] Real data validation report (Kaggle + OhioT1DM)
- [ ] Correlation analysis skeleton (`compute_correlations()` function)
- [ ] Baseline predictive model (moving average, RMSE <15 mg/dL @ 30 min)
- [ ] Integration test results
- [ ] Updated parameter recommendations (for real data)

### Week 3: Insulin Sensitivity & Rules + MVP Prep
- [ ] Insulin sensitivity estimator (Bayesian, plausibility check)
- [ ] Rule generation engine (≥3 rules per user)
- [ ] Validation report (user agreement >70%)
- [ ] ML architecture documentation
- [ ] API contract signed with MVP Engineer
- [ ] Model registry initialized (v1.0 models registered)
- [ ] Phase 1 completion report + sign-off

---

## 🔗 Key Integration Points

### With MVP Engineer
```
Data Flow:
  CGM API → [MVP Backend] → [ML Pipeline] → Spike Detection
  Meal Logs → [Feature Engineering] → Correlation Analysis
  Activity Logs → [Baseline Model] → Predictions
  
API Contract:
  POST /api/v1/ml/spikes
    Input: { glucose_readings, timestamps }
    Output: { spike_events }
  
  GET /api/v1/ml/insights/daily
    Output: { spikes, correlations, rules, forecast }
```

### With UX Lead
```
Insights API:
  GET /insights/daily?date=...
    → Spike timeline, correlation cards, glucose forecast
  
  GET /insights/food-correlations
    → Food → glucose impact mapping
  
  GET /insights/rules
    → Actionable rules for user
```

### With Regulatory & Ops
- Document assumptions & limitations
- Flag data quality issues early
- Provide versioning & rollback procedures
- Enable privacy-preserving monitoring

---

## ⚠️ Critical Assumptions

All models assume:
1. **CGM Intervals:** 5-minute readings (adapt for 15-min systems)
2. **Data Quality:** ≥95% valid readings (flag <80%)
3. **History Window:** ≥30 min of valid data before spike detection
4. **User Context:** ≥50 meals logged before correlation analysis
5. **Time Zone:** Timestamps in consistent time zone (UTC preferred)
6. **Glucose Units:** mg/dL (conversion available for mmol/L)

**Garbage In → Garbage Out:** Poor data quality will degrade model performance. Flag issues early.

---

## 📊 Success Metrics (Phase 1 Sign-Off)

- [ ] **Spike Detection:** F1 >0.80 (synthetic), >0.75 (real)
- [ ] **Correlation Analysis:** ≥3 rules/user, >60% user agreement
- [ ] **Predictive Baseline:** RMSE <15 mg/dL @ 30 min
- [ ] **Insulin Sensitivity:** Estimates biologically plausible, stable
- [ ] **Integration:** MVP can call ML pipeline, results <5 min latency
- [ ] **Documentation:** Complete, assumptions clear, next steps documented
- [ ] **No Crashes:** Graceful error handling, edge cases tested

---

## 📞 Communication & Status

### Weekly Standup
- **Monday:** Data schema alignment with MVP Engineer
- **Wednesday:** Integration checkpoint (API working? latencies OK?)
- **Friday:** Status update + blockers

### Critical Decisions
- Document in `/decisions/` folder (shared with team)
- Flag data quality issues immediately
- Escalate if acceptance criteria at risk

---

## 🎓 Learning Resources

### For Understanding Diabetes & CGM
- ADA Standards of Care (glucose targets, spike definitions)
- CGM device manuals (Dexcom, FreeStyle, Medtronic)
- Papers on glucose variability & insulin dynamics

### For ML
- Time-series forecasting: Prophet, LSTM tutorials
- Bayesian estimation: PyMC3 examples
- Anomaly detection: LOF, isolation forests

### For Implementation
- NumPy: Vectorization best practices
- Pandas: Time-series handling
- Jupyter: Reproducible notebooks

---

## 🔄 Phase 2 Preview

After Phase 1 MVP launch and user feedback:

1. **Adaptive Baselines** — Learn user-specific glucose ranges
2. **Advanced Prediction** — LSTM for 1/2/4-hour forecasts
3. **Deep Correlation** — Multi-factor causality analysis
4. **Personalized Recommendations** — Regime suggestion engine
5. **MLOps** — Continuous monitoring, A/B testing, feedback loops

---

## ✅ Checklist for Getting Started

- [ ] Read `SOUL.md` + `FLOOR.md` (mission context)
- [ ] Read `PHASE_1_ROADMAP.md` (3-week plan)
- [ ] Read `algorithms/SPIKE_DETECTION.md` (algorithm design)
- [ ] Understand `spike_detector.py` structure
- [ ] Set up Python environment (NumPy, Pandas, Jupyter)
- [ ] Clone/download repo with algorithms & notebooks
- [ ] Run spike detection notebook locally
- [ ] Schedule kickoff meeting with MVP Engineer + UX Lead
- [ ] Start Week 1, Day 1

---

## 📝 How to Update This Index

As you progress through Phase 1:
- Update `PHASE_1_ROADMAP.md` with daily progress
- Add new algorithms/notebooks to this index
- Document decisions in `/decisions/`
- Update Phase 2 priorities as you learn

---

**Your Mission:** Build the analytics and AI core for personalized glucose management.

**Your Goal:** By end of Phase 1 (3 weeks), deliver working spike detection + correlation analysis + baseline prediction, validated on real data, ready for MVP.

**Your Support:** CEO coordinates team, MVP Engineer provides data infrastructure, UX Lead validates insights with users, Ops ensures compliance.

---

**Author:** ML Engineer  
**Created:** 2026-03-17  
**Status:** Phase 1 Framework Complete — Ready to Build
