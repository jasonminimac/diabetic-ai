# ML Engineer — Week 1 Clarifications & Follow-Up

**Task ID:** TASK-ML-001-WEEK1-v2  
**Date:** 2026-03-19  
**Response to:** REVIEW-TASK-ML-001-WEEK1-2026-03-22 (PASS verdict)

---

## Executive Summary

The Reviewer issued **PASS** on the WEEK_1_PLAN with 4 critical clarifications needed before Week 2 implementation. This document provides detailed answers to each:

1. ✅ **Confidence Score Formula** — Detailed pseudocode + mathematical specification
2. ✅ **Spike Labeling Guide** — For Seb's manual ground truth validation
3. ✅ **A/B Testing Strategy** — Adjusted for small pilot cohort (5 users)
4. ✅ **Pattern Confidence Threshold** — Minimum display threshold defined

---

## 1. Confidence Score Formula ✅

**Deliverable:** `CONFIDENCE_SCORE_FORMULA.md` (separate detailed doc)

**Summary:**
- **3-component weighted score:**
  - Rise Magnitude (40%): (peak - baseline) / 150, clamped [0, 1]
  - Sustained Elevation (30%): % of readings above baseline + 5 mg/dL
  - Peak Clarity (30%): 1 - (peak_variance / 200), clamped [0, 1]

- **Final:** confidence = 0.40×rise + 0.30×sustained + 0.30×clarity

- **Implementation:** Full pseudocode provided for MVP Engineer

**Display Thresholds:**
- <0.60: Not shown (too uncertain)
- 0.60–0.70: "Low Confidence" (data gathering)
- 0.70–0.85: "Moderate Confidence" (informational)
- 0.85–1.0: "High Confidence" (safe for recommendations)

**Causal Attribution:**
- ≥0.80: "Pasta caused your spike" (safe attribution)
- 0.70–0.79: "Pasta may cause spikes" (probabilistic)
- <0.70: Pattern not surfaced (insufficient confidence)

---

## 2. Spike Labeling Guide ✅

**Deliverable:** `SEB_SPIKE_LABELING_GUIDE.md` (separate guide for Seb)

**Summary:**
- **Definition provided:** Rapid rise (≥15 mg/dL in 15 min), sustained (≥20 min), clinically significant (≥150 mg/dL)
- **Task:** Label ~200 random 30-min glucose windows as "Spike start? YES/NO"
- **Edge cases included:** Sensor errors, dawn effect, post-recovery windows
- **Honest labeling:** Based on Seb's lived experience, not algorithm expectations
- **Timeline:** Label Wed 20 – Fri 22; debrief Mon 25

**Why This Matters:**
- Ground truth prevents algorithm from optimizing on founder's biases
- Provides validation for ROC detector's 0.80 F1 target
- Defines operational "spike" for Phase 1

---

## 3. A/B Testing Strategy (Clarified) ✅

**Issue from Reviewer:** "With only 5 pilots total, is A/B testing (1 control, 1 treatment) statistically sound?"

**Revised Strategy (Phase 1):**

Instead of strict **A/B testing**, use **canary deployment + metrics monitoring**:

```
Model Promotion Pipeline (Phase 1):

1. New Model Training (Weekly, Monday 06:00 UTC)
   - Train on all available data (Seb + pilots)
   - Cross-validate (walk-forward CV)
   - Compute metrics: precision, recall, F1

2. Comparison vs. Current Production Model
   - If new F1 ≥ current_F1 - 0.02: proceed
   - If new F1 < current_F1 - 0.05: hold; investigate
   - Threshold = 0.02 to allow small degradation (data variance)

3. Canary Deployment (Instead of A/B test)
   - Deploy to 1 pilot user (smallest rollout) — day 1–2
   - Monitor: False positive rate, missed spikes, user complaints
   - If stable: Deploy to 25% pilots (1–2 users) — day 3–4
   - If stable: Deploy to 100% (all 5 pilots) — day 5–7
   - If degraded: Rollback to previous model; investigate

4. Metrics Monitored (Daily)
   - False positive rate (alerts that were wrong)
   - False negative rate (missed real spikes)
   - Mean confidence of detected spikes
   - User engagement (do pilots still use the app?)
   - Data quality (% invalid readings)

5. Decision Rule
   - If FPR increases >10% compared to baseline: HOLD or ROLLBACK
   - If FNR increases >5%: HOLD or ROLLBACK
   - If both stable: PROMOTE
   - Hold period: 7 days minimum (longer if pilots unavailable)
```

**Why This vs. A/B Test?**
- **Cohort too small:** 5 pilots ÷ 2 groups (A/B) = 2–3 per group (no statistical power)
- **Canary scales:** Start with 1 user, expand gradually as confidence grows
- **Faster feedback:** Don't wait 7 days for 2.5 users to report; each user's data matters
- **Operational simplicity:** No complex randomization; just sequential rollout

**Phase 2 (Post-MVP):** Upgrade to formal A/B testing when 20+ users available.

---

## 4. Pattern Confidence Threshold ✅

**Issue from Reviewer:** "If Phase 1 ships with very low confidence patterns (e.g., 'High confidence 45%'), users may not trust insights."

**Solution: Minimum Display Threshold**

```
Pattern Discovery & Display Rules (Phase 1):

Food Correlations (e.g., "Pasta → spike"):
  Data requirement: ≥10 similar meals over 2+ weeks
  Correlation threshold: Pearson r ≥0.60 OR p <0.05
  Effect size: Cohen's d ≥0.50 (medium, practically meaningful)
  Display rule:
    - If r ≥0.70 OR d ≥0.80: "Strong pattern — recommended" ✅
    - If r = 0.60–0.69 OR d = 0.50–0.79: "Emerging pattern — learning" ⚠️
    - If r <0.60: Don't surface (too uncertain)

Activity Correlations (e.g., "Running → low"):
  Data requirement: ≥8 similar activities over 2+ weeks
  Effect size (Cohen's d): ≥0.50
  Display rule:
    - If d ≥0.80: "Clear impact" ✅
    - If d = 0.50–0.79: "Possible impact" ⚠️
    - If d <0.50: Don't surface

Sleep → Glucose Stability:
  Data requirement: ≥10 sleep entries + 10 glucose profiles over 2+ weeks
  Correlation: Spearman r ≥0.40
  Display rule:
    - If r ≥0.60: "Clear correlation" ✅
    - If r = 0.40–0.59: "Possible correlation" ⚠️
    - If r <0.40: Don't surface

Time-of-Day Patterns:
  Data requirement: ≥20 spikes clustered over 3+ weeks
  Statistical test: Chi-square p <0.05
  Display rule:
    - If p <0.01: "Strong pattern" ✅
    - If p = 0.01–0.05: "Possible pattern" ⚠️
    - If p >0.05: Don't surface
```

**UX Display Examples:**

✅ **Strong Pattern:**
```
"🔥 Strong Pattern: Pasta consistently causes spikes
 Correlation: Very strong (r = 0.78)
 Evidence: 12 similar meals over 3 weeks
 Last occurrence: 3 days ago (+65 mg/dL)
 Recommendation: Consider pre-bolus or activity before pasta"
```

⚠️ **Emerging Pattern:**
```
"🤔 Learning Pattern: White rice may cause spikes
 Evidence: 6 meals, mixed results
 Next step: Test 4–5 more times to confirm
 Tip: Log exactly what you eat and measure glucose response"
```

❌ **Not Shown:**
```
"(Pattern has insufficient data — will surface once confirmed)"
```

---

## Phase 1 Data Volume: Risk & Mitigation

**Concern from Reviewer:** "Phase 1 data volume (5 users × 2 weeks = ~20K readings) may limit pattern confidence."

**Risk Scenarios:**

| Scenario | Data Available | Pattern Confidence | Recommendation |
|---|---|---|---|
| **Best Case** | 5 pilots × 2 weeks = 20K readings | High; ship full insights | Full insights in MVP |
| **Normal Case** | 3 pilots × 2 weeks = 12K readings | Moderate; selective patterns | Show "strong" + "emerging" patterns |
| **Worst Case** | Seb only × 2 weeks = 4K readings | Low; patterns unreliable | Spike detection only; no patterns |

**Mitigation Plan:**

1. **Week 1–2 (Seb data only):**
   - Test spike detector (validate F1 >0.75)
   - Collect 4K readings from Seb
   - Do NOT compute patterns yet (n=1 user)

2. **Week 3–4 (Pilots arriving):**
   - Integrate first pilot data (target: 2–4 users)
   - Recompute spikes on combined data
   - Attempt correlation analysis (if ≥2 pilots with 50+ spike events)

3. **Week 5–8 (Scaling data):**
   - All 5 pilots active (goal: 20K readings)
   - Robust pattern discovery (food, activity, sleep, time-of-day)
   - Only surface patterns meeting confidence thresholds above

4. **Phase 1 MVP Decision:**
   - **If 5 pilots ✅:** Ship with spike detection + patterns (both strong + emerging)
   - **If 2–3 pilots ⚠️:** Ship with spike detection + only "strong" patterns
   - **If only Seb ❌:** Ship with spike detection ONLY (no patterns; ship in Week 8 anyway)

**Rationale:** Better to ship Week 8 with strong spike detection + no patterns than weak patterns that erode user trust.

---

## Summary of Clarifications

| Item | Clarification | Deliverable | Status |
|---|---|---|---|
| **1. Confidence Formula** | 3-component weighted score (rise, sustained, clarity) | `CONFIDENCE_SCORE_FORMULA.md` | ✅ Done |
| **2. Labeling Guide** | Definition + examples for Seb to label 200 windows | `SEB_SPIKE_LABELING_GUIDE.md` | ✅ Done |
| **3. A/B Testing** | Canary deployment strategy for small cohort | This doc | ✅ Done |
| **4. Pattern Threshold** | Min confidence for display (r ≥0.60, d ≥0.50) | This doc | ✅ Done |

---

## Next Steps (Week 2)

### For Founder (Seb)
- [ ] Review `SEB_SPIKE_LABELING_GUIDE.md` (Wed 20)
- [ ] Label 200 random glucose windows (Wed 20 – Fri 22)
- [ ] Return labels to ML Engineer (Fri 22 EOD)

### For MVP Engineer
- [ ] Integrate `CONFIDENCE_SCORE_FORMULA.md` into spike detection API
- [ ] Implement confidence score computation (Week 2)
- [ ] Coordinate API schema finalization (with ML Engineer by Mon 25)

### For UX Lead
- [ ] Review confidence display recommendations (categorical "High/Medium/Low")
- [ ] Design insights UI for strong + emerging patterns
- [ ] Mock up pattern display (Week 2)

### For ML Engineer (Me)
- [ ] Test ROC spike detector on Seb's data (Mon 20 – Wed 22)
- [ ] Validate F1 >0.75 (success metric)
- [ ] Build synthetic data generator (optional, 3–5 hours) if approved
- [ ] Generate ground truth CSV (200 windows for Seb labeling) by Wed 20
- [ ] Integrate Seb's labels + compute algorithm confusion matrix (Mon 25)

### For CEO
- [ ] Confirm Seb will complete labeling by Fri 22 ← **CRITICAL**
- [ ] Approve synthetic data generator investment (3–5 hours) or defer to Week 3
- [ ] Clarify desired pattern display format (CEO + UX Lead decision)

---

## Risk Tracking

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| Seb unable to label 200 windows by Fri 22 | Low | HIGH (algorithm validation delayed) | Reduce to 100 windows; extend to Mon 25 |
| ROC detector F1 <0.75 on Seb's data | Medium | HIGH (rework algorithm) | CUSUM alternative documented; switch if needed |
| Pilot recruitment failure (only Seb data) | Medium | MEDIUM (no pattern discovery) | Still ship spike detection; defer patterns to Phase 2 |
| Synthetic data takes >5 hours to build | Low | LOW (delay nice-to-have) | Skip in Week 1; add in Week 3 if time |

---

## Approval Checklist

**Ready for Week 2 implementation if:**

- [ ] Founder confirms Seb can label 200 windows by Fri 22
- [ ] MVP Engineer commits to confidence score integration by Wed 25
- [ ] Synthetic data build approved or deferred
- [ ] Pattern display UI mockups requested from UX Lead

---

**Document Status:** READY FOR REVIEW  
**Author:** ML Engineer  
**Date:** 2026-03-19  
**Target Reviewer Sign-Off:** By Mon 25th for Week 2 kickoff

---

## Related Documents

- `WEEK_1_PLAN.md` — Original plan (approved PASS)
- `CONFIDENCE_SCORE_FORMULA.md` — Detailed confidence specification
- `SEB_SPIKE_LABELING_GUIDE.md` — Labeling instructions for ground truth
- `SPIKE_DETECTION.md` — Algorithm design (existing)
- `SHARED-API-CONTRACT.md` — API specification
