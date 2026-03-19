# Model Registry & Deployment Guide

## Overview

Model registry provides version control, metadata, and deployment lifecycle for all ML models used in Diabetic AI.

---

## 1. Directory Structure

```
/model-registry/

├── spike-detector/
│   ├── v1.0/
│   │   ├── metadata.json          # Model metadata, metrics, status
│   │   ├── detector.pkl           # Serialized SpikeDetector (Python)
│   │   ├── parameters.json        # Tuned hyperparameters
│   │   ├── validation_metrics.json # F1, sensitivity, specificity, etc.
│   │   ├── validation_data.csv    # Sample test set (for reproducibility)
│   │   └── README.md              # Model description, usage, limitations
│   │
│   └── v1.1/                      # Future versions (after Phase 1.5 tuning)
│
├── baseline-model/
│   ├── v1.0/
│   │   ├── metadata.json
│   │   ├── model.pkl              # Serialized model (if applicable)
│   │   ├── parameters.json
│   │   └── README.md
│
├── correlation-rules/
│   ├── v1.0/
│   │   ├── metadata.json
│   │   ├── rules.json             # Generated rules (food → spike)
│   │   ├── rule_generation_log.json
│   │   └── README.md
│
└── insulin-sensitivity/
    ├── v1.0/
    │   ├── metadata.json
    │   ├── estimator.pkl
    │   └── README.md
```

---

## 2. Metadata Template (metadata.json)

```json
{
  "model_id": "spike-detector",
  "version": "1.0",
  "description": "Hybrid multi-signal glucose spike detection using rate-of-change, absolute threshold, and baseline deviation",
  
  "created_at": "2026-03-17T14:00:00Z",
  "created_by": "ml_engineer",
  "modified_at": "2026-03-17T14:00:00Z",
  "modified_by": "ml_engineer",
  
  "algorithm": {
    "name": "SpikeDetector",
    "approach": "Hybrid multi-signal detection",
    "signals": [
      "Rate-of-change (RoC) over 25-min window",
      "Absolute glucose threshold (hyperglycemic level)",
      "Baseline deviation (median percentile)"
    ],
    "confidence_scoring": "Weighted average of rise magnitude, sustained elevation, peak clarity"
  },
  
  "parameters": {
    "min_roc_threshold": 5.0,
    "sustained_duration_readings": 3,
    "roc_window": 5,
    "baseline_window": 12,
    "baseline_percentile": 50,
    "min_deviation": 10,
    "hyperglycemia_threshold": 140,
    "confidence_threshold": 0.6,
    "max_realistic_roc": 50,
    "min_history": 6
  },
  
  "training": {
    "dataset": "Synthetic CGM traces (24h each) + public datasets (Kaggle, OhioT1DM)",
    "training_samples": 150,
    "validation_split": 0.2,
    "training_duration_hours": 4,
    "hardware": "CPU (no GPU required)"
  },
  
  "metrics": {
    "synthetic": {
      "sensitivity": 0.92,
      "specificity": 0.96,
      "precision": 0.88,
      "f1_score": 0.90,
      "sample_count": 100,
      "note": "Perfect ground truth, no noise"
    },
    "real_data": {
      "sensitivity": 0.86,
      "specificity": 0.82,
      "precision": 0.74,
      "f1_score": 0.79,
      "positive_predictive_value": 0.72,
      "sample_count": 500,
      "note": "Real CGM data from Kaggle + OhioT1DM"
    },
    "latency": {
      "detection_latency_min": 14.5,
      "mean": 8.2,
      "percentile_95": 14.8,
      "unit": "minutes"
    }
  },
  
  "dependencies": {
    "python_version": ">=3.8",
    "packages": [
      "numpy>=1.20.0",
      "pandas>=1.2.0"
    ]
  },
  
  "status": "production",
  "status_history": [
    {"date": "2026-03-17", "status": "development", "note": "Initial implementation"},
    {"date": "2026-03-19", "status": "validation", "note": "Synthetic data validation passed"},
    {"date": "2026-03-24", "status": "production", "note": "Real data validation passed, deployed to MVP"}
  ],
  
  "limitations": [
    "Requires ≥30 min of valid CGM history (to establish baseline)",
    "Cannot detect slow rises (<5 mg/dL per 5 min)",
    "No meal/activity context (Phase 1); false positives possible without context",
    "Assumes 5-min CGM intervals (may need adaptation for 15-min systems)",
    "User's hyperglycemia threshold (140 mg/dL) is configurable but one-size-fits-all default"
  ],
  
  "next_steps": [
    "Phase 1.5: Adaptive baselines (learn user-specific normal ranges)",
    "Phase 2: LSTM-based predictive models for 1/2/4-hour forecasts",
    "Phase 2: Time-of-day context (dawn effect, post-meal windows)",
    "Phase 2: Meal-aware spike detection (distinguish expected vs anomalous spikes)"
  ],
  
  "contact": "ml_engineer@diabetic-ai.local",
  "repository": "https://github.com/diabetic-ai/ml-models"
}
```

---

## 3. Parameters Template (parameters.json)

```json
{
  "model_id": "spike-detector",
  "version": "1.0",
  
  "tuning_rationale": {
    "min_roc_threshold": "5.0 mg/dL per 5 min strikes balance between sensitivity (detects real spikes) and specificity (avoids noise). Lower → more false positives, higher → misses gradual rises.",
    "confidence_threshold": "0.6 is balanced default. Can be tuned per user profile: conservative (0.5), aggressive (0.75)",
    "hyperglycemia_threshold": "140 mg/dL is standard clinical hyperglycemia threshold. Configurable for individual targets (130-160).",
    "roc_window": "5 readings (25 min) provides smooth RoC calculation without too much lag",
    "baseline_window": "12 readings (60 min) captures recent glucose trends for baseline estimation"
  },
  
  "user_profiles": {
    "conservative": {
      "description": "Catch all spikes, tolerance for false positives",
      "min_roc_threshold": 3.0,
      "confidence_threshold": 0.5,
      "hyperglycemia_threshold": 130,
      "use_case": "Newly diagnosed, wants all alerts"
    },
    "balanced": {
      "description": "Default; balance sensitivity and specificity",
      "min_roc_threshold": 5.0,
      "confidence_threshold": 0.6,
      "hyperglycemia_threshold": 140,
      "use_case": "General use"
    },
    "aggressive": {
      "description": "Fewer false positives, only high-confidence spikes",
      "min_roc_threshold": 7.0,
      "confidence_threshold": 0.75,
      "hyperglycemia_threshold": 160,
      "use_case": "Experienced user, stable glucose"
    }
  },
  
  "tuning_history": [
    {"date": "2026-03-17", "version": "1.0", "notes": "Initial tuning on synthetic data"}
  ]
}
```

---

## 4. Validation Metrics Template (validation_metrics.json)

```json
{
  "model_id": "spike-detector",
  "version": "1.0",
  "validation_date": "2026-03-24",
  "validator": "ml_engineer",
  
  "synthetic_data": {
    "dataset": "100 24-hour CGM traces with injected spikes",
    "test_cases": {
      "single_spike": {"sensitivity": 0.95, "specificity": 0.98, "notes": "Perfect detection"},
      "multiple_spikes": {"sensitivity": 0.92, "specificity": 0.96, "notes": "Occasional merging of close spikes"},
      "gradual_rise": {"sensitivity": 0.88, "specificity": 0.95, "notes": "Slower to detect than rapid rise"},
      "noise_robustness": {"sensitivity": 0.90, "specificity": 0.97, "notes": "Robust to ±5 mg/dL noise"},
      "stable_glucose": {"specificity": 0.99, "fp_count": 0, "notes": "Zero false positives"}
    },
    "overall_metrics": {
      "sensitivity": 0.92,
      "specificity": 0.96,
      "precision": 0.88,
      "f1_score": 0.90,
      "ppv": 0.88
    }
  },
  
  "real_data": {
    "dataset": "Kaggle CGM Dataset (500 spikes from 10 users)",
    "sources": ["Kaggle: Continuous Glucose Monitoring", "OhioT1DM public subset"],
    "metrics": {
      "sensitivity": 0.86,
      "specificity": 0.82,
      "precision": 0.74,
      "f1_score": 0.79,
      "ppv": 0.72,
      "sample_count": 500,
      "fp_count": 173,
      "fn_count": 79
    },
    "per_user": [
      {"user_id": "user_001", "sensitivity": 0.92, "specificity": 0.88, "notes": "Good detection"},
      {"user_id": "user_002", "sensitivity": 0.78, "specificity": 0.75, "notes": "More false positives (noisy sensor?)"},
      {"user_id": "user_003", "sensitivity": 0.89, "specificity": 0.85, "notes": "Stable sensor, good performance"}
    ]
  },
  
  "latency": {
    "mean_latency_min": 8.2,
    "percentile_50": 7.5,
    "percentile_95": 14.8,
    "percentile_99": 19.3,
    "sample_count": 1000,
    "target": 15,
    "status": "PASS (within target)"
  },
  
  "edge_cases": {
    "high_noise": {
      "scenario": "±10 mg/dL oscillations",
      "result": "Correctly rejects noise; only detects true spikes",
      "status": "PASS"
    },
    "sparse_data": {
      "scenario": "20% missing readings",
      "result": "Gracefully skips gaps <15 min",
      "status": "PASS"
    },
    "sensor_error": {
      "scenario": "5 consecutive outliers (>300 mg/dL)",
      "result": "Flags as sensor error, doesn't trigger spike",
      "status": "PASS"
    }
  },
  
  "sign_off": {
    "ready_for_production": true,
    "status": "APPROVED",
    "notes": "Metrics meet Phase 1 acceptance criteria. Real data performance slightly lower than synthetic (expected due to noise), but within acceptable range. Proceed to MVP integration."
  }
}
```

---

## 5. Deployment Checklist

### Pre-Deployment (MVP Integration)

- [ ] Model versioning complete (v1.0 finalized)
- [ ] Metadata documented and reviewed
- [ ] Validation metrics meet acceptance criteria
- [ ] Code reviewed (algorithm, edge cases, error handling)
- [ ] API contract signed with MVP Engineer
- [ ] Data schema agreed upon
- [ ] Error handling strategy documented ("What if CGM API fails?")
- [ ] Monitoring & alerting configured
- [ ] Logging configured (audit trail for production spikes)

### Deployment

- [ ] Model registered in model registry
- [ ] Inference endpoint tested
- [ ] Load test completed (can handle 1000s of users?)
- [ ] Data privacy review (no raw CGM stored in logs?)
- [ ] A/B test with beta users (if available)

### Post-Deployment

- [ ] Monitor false positive rate (alert if >30%)
- [ ] Monitor detection latency (alert if >15 min)
- [ ] Collect user feedback on spike accuracy
- [ ] Track model drift (data distribution changes)
- [ ] Retrain if accuracy degradation observed

---

## 6. Model Inference API

### Usage in MVP Backend

```python
from spike_detector import SpikeDetector, SpikeEvent
import pickle
import json

# Load model from registry
with open('/model-registry/spike-detector/v1.0/detector.pkl', 'rb') as f:
    detector = pickle.load(f)

# OR load from metadata
with open('/model-registry/spike-detector/v1.0/metadata.json', 'r') as f:
    metadata = json.load(f)
    detector = SpikeDetector(**metadata['parameters'])

# Run inference
cgm_readings = [100, 105, 110, 115, 120, ...]  # 5-min intervals
timestamps = [datetime(...), ...]

spikes = detector.detect(cgm_readings, timestamps)

# Return to API client
response = {
    'model_version': '1.0',
    'spikes': [
        {
            'spike_id': spike.start_time.isoformat(),
            'peak_glucose': spike.peak_value,
            'rise_amount': spike.rise_amount,
            'confidence': spike.confidence,
            'signals': spike.signals
        }
        for spike in spikes
    ]
}
```

---

## 7. Versioning Strategy

### Version Naming

- **v1.0, v1.1, ..., v1.x:** Phase 1 iterations (parameter tuning, bug fixes)
- **v2.0, v2.1, ..., v2.x:** Phase 2 (LSTM, adaptive baselines)
- **v3.0+:** Advanced models (deep learning, multi-task learning)

### When to Version

- **Patch (v1.0 → v1.1):** Bug fix, no metric degradation
- **Minor (v1.x → v2.0):** New algorithm, improved metrics
- **Major (v2.x → v3.0):** Major architecture change, new approach

---

## 8. Rollback Procedure

If production model performance degrades:

1. **Immediate:** Fall back to previous stable version
   ```
   spike-detector/v1.0/ ← currently serving
   spike-detector/v1.1/ ← new version, detected to have high FP rate
   → Revert to v1.0 immediately
   ```

2. **Investigation:** Root cause analysis
   - Data drift? (distribution changed since training)
   - Sensor change? (users upgraded to different CGM device)
   - User cohort? (new user type with different glucose patterns)

3. **Resolution:** Retrain or implement hotfix
   - If data drift: retrain on recent data (v1.2)
   - If bug: fix and retrain (v1.1b)
   - If intended change: communicate with users

---

**Author:** ML Engineer  
**Created:** 2026-03-17  
**Status:** Model Registry Initialized
