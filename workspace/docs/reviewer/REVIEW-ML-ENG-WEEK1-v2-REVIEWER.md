# REVIEW-ML-ENG-WEEK1-v2 — Clarifications Follow-Up Review

**Reviewed by:** Diabetic AI Reviewer  
**Date:** 2026-03-19  
**Task ID:** TASK-ML-001-WEEK1-v2  
**Submission File:** INBOX-ML-ENG-WEEK1-v2.md  
**Response to:** REVIEW-TASK-ML-001-WEEK1-2026-03-22 (PASS with clarifications)  
**Status:** ✅ **PASS**

---

## Review Summary

The ML Engineer has delivered **comprehensive, implementation-ready responses to all 4 critical clarifications** from the prior WEEK_1_PLAN review. The three new documents (confidence formula, labeling guide, clarifications consolidation) are substantive, mathematically sound, and clinically grounded. No new blockers introduced. **Ready for Week 2 implementation with one scheduling confirmation.**

**Overall Assessment:** HIGH CONFIDENCE - All clarifications adequate; formulas correct & implementable; thresholds reasonable; timeline feasible.

---

## Detailed Findings

### ✅ CLARIFICATION 1: Confidence Score Formula

**Requirement:** Detailed mathematical specification + pseudocode for MVP Engineer implementation

**Deliverable:** `CONFIDENCE_SCORE_FORMULA.md` (13KB)

**Verification:**

- ✅ **3-Component Weighted Model:**
  - Rise Magnitude (40%): `rise_mg_dL / 150.0`, clamped [0, 1]
  - Sustained Elevation (30%): `% readings above baseline + 5 mg/dL`
  - Peak Clarity (30%): `1 - (peak_variance / 200.0)`, clamped [0, 1]
  - **Final:** `confidence = 0.40×rise + 0.30×sustained + 0.30×clarity`

- ✅ **Mathematical Soundness:**
  - Normalization factors clinically justified: 150 mg/dL (typical meal spike amplitude), 200 variance (~14 mg/dL std dev for clean peak)
  - Weights balanced (no single factor dominates); allows tuning
  - Clamping prevents out-of-range values

- ✅ **Implementation-Ready Pseudocode:**
  - Full Python implementation provided
  - Variable names clear, logic transparent
  - Handles edge cases (single reading, empty windows)
  - Can be coded directly (no interpretation needed)

- ✅ **Practical Examples:**
  - Clear post-meal spike (0.805): High confidence ✅
  - Sensor artifact (0.55): Rejected ❌
  - Dawn effect (0.67): Moderate ⚠️
  - Extreme spike (0.99): Very high ✅✅
  - Examples show both numerator calculations and interpretation

- ✅ **Thresholds Defined & Justified:**
  - Display to user: ≥0.60 (conservative; prevents low-confidence noise)
  - Causal attribution: ≥0.80 (high bar for "food caused spike")
  - High confidence badge: ≥0.85
  - Rationale: Avoids eroding user trust with weak signals

- ✅ **Tuning Parameters:**
  - All 9 parameters documented with ranges (e.g., rise_normalization 100–200 mg/dL)
  - Default values justified
  - Clear indication of how each parameter affects sensitivity

- ✅ **API Output Format:**
  - JSON response structure specified
  - Includes confidence breakdown (rise, sustained, clarity scores)
  - UX display suggestion provided
  - Cross-references to API contract

**Assessment:** ✅ EXCELLENT. MVP Engineer can implement directly from pseudocode. Thresholds are conservative and prevent false confidence. Mathematical approach is sound.

**No Issues:** None identified. Specification is complete.

---

### ✅ CLARIFICATION 2: Spike Labeling Guide

**Requirement:** Standardized criteria for Seb's manual ground truth labeling (~200 glucose windows)

**Deliverable:** `SEB_SPIKE_LABELING_GUIDE.md` (7KB)

**Verification:**

- ✅ **Operational Definition (Spike):**
  - Rapid: ≥15 mg/dL rise in 15 minutes (~1 mg/dL/min ROC)
  - Sustained: ≥20 minutes at elevated level
  - Significant: ≥150 mg/dL (T1D hyperglycemia threshold)
  - **Alignment with ROC detector:** Matches expected spike onset (1 mg/dL/min is algorithm's design point) ✅

- ✅ **Decision Checklist (3 Questions):**
  - Q1: Rise ≥15 mg/dL in first 15 min? (rapid onset)
  - Q2: Reach ≥150 mg/dL during/after window? (clinically significant)
  - Q3: Stay elevated ≥20 min? (sustained, not transient)
  - **Clarity:** Clear yes/no logic; no ambiguity

- ✅ **Worked Examples (4 Real Scenarios):**
  1. **Clear Spike Start** ✅ — 60 mg/dL rise in 25 min (explanation: "you'd feel this rise")
  2. **Normal Variation** ❌ — ±2–4 mg/dL noise (explanation: "sensor noise")
  3. **Borderline Gradual Climb** ❌ — Slow rise (explanation: "1–2 mg/dL per min, not spike")
  4. **Post-Recovery** ❌ — Already at peak (explanation: "this is the end, not start")
  - **Quality:** Examples use realistic glucose patterns; decision is explicit for each

- ✅ **Edge Cases Covered:**
  - **Very Rapid Spike:** 90 mg/dL in 10 min → Label YES (flag possible sensor error)
  - **Overnight Dawn Effect:** Slow ~1 mg/dL/min rise → Label NO (not spike)
  - **Sensor Dropout + Recovery:** Missing data → Label NO (can't confirm)
  - **Assessment:** All three major edge cases addressed with rationale

- ✅ **Honest Labeling Principle:**
  - Encourages Seb to label based on lived experience ("if you remember eating..."), not algorithm expectations
  - Prevents labeling bias toward algorithm's assumptions
  - Acknowledges uncertainty ("mark as 'unsure'" if needed for later review)
  - **Clinical Grounding:** This prevents overfitting ground truth to system expectations

- ✅ **Process & Timeline:**
  - Download 200 random windows (Wed 20)
  - Label Wed 20 – Fri 22 (deadline)
  - Debrief Mon 25 (before Week 2 standup)
  - **Duration:** ~30–50 min estimated (realistic for 200 windows)
  - **Logistics:** Remote/digital labeling supported (Google Sheet provided)
  - **Success Metric:** "Seb completes 200 labels by Fri 22 EOD"

- ✅ **FAQ Section:**
  - Addresses "What if I don't remember?" → Check insulin logs, activity notes
  - Clarifies insulin-on-board confusion → Label based on what you see, not why
  - Confirms remote labeling available

**Assessment:** ✅ EXCELLENT. Guide is clear, practical, and prevents labeling bias. Definition aligns with algorithm expectations without over-constraining Seb's judgment.

**Minor Note:** Timeline is tight (Wed 20 send → Fri 22 deadline) but achievable. No risk identified.

---

### ✅ CLARIFICATION 3: A/B Testing Strategy (Canary Deployment)

**Requirement:** Adjusted model update strategy for small pilot cohort (5 users total)

**Deliverable:** `WEEK1_CLARIFICATIONS.md` (Section 3)

**Verification:**

- ✅ **Problem Acknowledged:**
  - Original A/B test requires 1 control + 1 treatment group
  - With 5 pilots: 2–3 users per group = insufficient statistical power
  - "A/B testing statistically unsound" — correctly identified

- ✅ **Alternative: Canary Deployment Pipeline:**
  - **Stage 1 (New Model Training, Weekly Mon 06:00):**
    - Train on all available data (Seb + pilots)
    - Walk-forward cross-validation
    - Compare new F1 vs. current production F1
    - **Decision rule:** If new_F1 ≥ current_F1 - 0.02: proceed; if <current_F1 - 0.05: hold
    - **Threshold rationale:** 0.02 tolerance allows variance; 0.05 threshold prevents significant regression

  - **Stage 2 (Canary Rollout, 7 Days Minimum):**
    - Day 1–2: Deploy to 1 pilot user (minimal rollout)
    - Monitor: FPR, FNR, user feedback, data quality
    - Day 3–4: If stable, deploy to 25% (1–2 pilots)
    - Day 5–7: If stable, deploy to 100% (all 5 pilots)
    - Day 8+: If degraded, rollback immediately

  - **Decision Thresholds:**
    - FPR increases >10%: HOLD or ROLLBACK
    - FNR increases >5%: HOLD or ROLLBACK
    - Both stable: PROMOTE
    - **Rationale:** Conservative (FPR >10% erodes trust; FNR >5% = safety risk for hypoglycemia)

- ✅ **Why Canary vs. A/B:**
  - Canary scales gradually: Start with 1 user's data, expand as confidence grows
  - Each pilot matters: Don't wait 7 days for n=2.5 per group
  - Faster feedback loop: Each day provides signal
  - Operationally simpler: No randomization needed
  - **Assessment:** Pragmatic alternative that acknowledges small cohort constraint

- ✅ **Phase 2 Upgrade Path:**
  - Explicitly noted: "Phase 2 (20+ users) upgrade to formal A/B testing"
  - Avoids lock-in to suboptimal strategy

- ⚠️ **Hold Period Assumption:**
  - Assumes pilots available for 7-day window
  - Document notes "flex based on pilot availability"
  - **Risk:** If pilots unavailable (travel, illness), hold period may compress. However, noted contingency acceptable.

**Assessment:** ✅ PASS. Canary deployment is operationally sound for small cohort. Metrics and thresholds are reasonable. Not statistically equivalent to A/B test, but appropriate given constraints.

**No Critical Issues:** Strategy is justified and implementable.

---

### ✅ CLARIFICATION 4: Pattern Display Threshold

**Requirement:** Define minimum confidence threshold for surfacing patterns in Phase 1 UI

**Deliverable:** `WEEK1_CLARIFICATIONS.md` (Section 4)

**Verification:**

- ✅ **Food Correlations:**
  - Data requirement: ≥10 similar meals over 2+ weeks
  - Threshold: Pearson r ≥0.60 OR p <0.05
  - Effect size: Cohen's d ≥0.50 (medium, practically meaningful)
  - Display rule: r ≥0.70 (strong) vs. 0.60–0.69 (emerging) vs. <0.60 (none)
  - **Rationale:** r ≥0.60 is standard for behavioral data; d ≥0.50 = clinically noticeable effect (~25 mg/dL difference)

- ✅ **Activity Correlations:**
  - Data requirement: ≥8 similar activities over 2+ weeks
  - Effect size: Cohen's d ≥0.50
  - Display rule: d ≥0.80 (clear) vs. 0.50–0.79 (possible) vs. <0.50 (none)
  - **Consistency:** Uses effect size (more appropriate for non-normal distributions)

- ✅ **Sleep → Glucose Stability:**
  - Data requirement: ≥10 sleep entries over 2+ weeks
  - Threshold: Spearman r ≥0.40 (rank-based, robust to outliers)
  - Display rule: r ≥0.60 (clear) vs. 0.40–0.59 (possible) vs. <0.40 (none)
  - **Note:** Lower threshold (0.40) appropriate for rank correlation; sleep data often non-normal

- ✅ **Time-of-Day Patterns:**
  - Data requirement: ≥20 spikes over 3+ weeks
  - Statistical test: Chi-square p <0.05
  - Display rule: p <0.01 (strong) vs. 0.01–0.05 (possible) vs. >0.05 (none)
  - **Rationale:** Chi-square appropriate for categorical (time-of-day) data

- ✅ **UX Display Examples:**
  - **Strong:** "🔥 Pasta consistently causes spikes (r=0.78, n=12 meals)" — Clear, data-driven, actionable
  - **Emerging:** "🤔 White rice may cause spikes (n=6; test 4–5 more)" — Educates user, encourages testing
  - **None:** "(Pattern has insufficient data)" — Transparent about uncertainty
  - **Assessment:** Examples are honest and non-manipulative

- ✅ **Data Volume Risk Scenarios:**
  - **Best case** (5 pilots, 20K readings): Ship full insights (spike + patterns)
  - **Normal** (3 pilots, 12K readings): Ship strong + emerging patterns only
  - **Worst** (Seb only, 4K readings): Spike detection only; no patterns
  - **Rationale:** Conservative approach prevents low-confidence patterns from eroding trust
  - **Assessment:** Realistic contingency; aligns with Phase 1 mandate (ship something, not perfection)

- ✅ **Tiered Display Philosophy:**
  - Three tiers (strong/emerging/none) prevent binary "show/don't show" decision
  - Emerging tier has educational value (encourages user data collection)
  - None tier is transparent about data insufficiency
  - **Assessment:** Balances transparency with usability

**Assessment:** ✅ PASS. Thresholds are statistically sound and clinically conservative. Tiered display prevents low-confidence patterns from damaging user trust. Data volume contingency is realistic.

**Minor Note:** Chi-square test for time-of-day is appropriate, but note assumes ≥5 expected frequency per cell (standard assumption). Should document this in analysis plan.

---

## Cross-Team Coordination Verification

#### ML Engineer ↔ MVP Engineer
- ✅ **Confidence formula** ready for integration (pseudocode + API output format)
- ✅ **Integration deadline** stated: "by Wed 25"
- ⚠️ **API schema finalization:** Mentioned but no explicit SHARED-API-CONTRACT file. However, CONFIDENCE_SCORE_FORMULA.md section 10 (API Output Format) provides sufficient detail to proceed. **Recommendation:** MVP Engineer should confirm with ML Engineer that JSON response structure is acceptable by Wed 25.

#### ML Engineer ↔ UX Lead
- ✅ **Pattern display format** specified (strong/emerging/none with examples)
- ✅ **Confidence display labels** provided (categorical "High/Medium/Low")
- ✅ **UI mockup suggestions** included
- ⚠️ **Design mockups:** Should be ready by Wed 25; UX Lead owns this task (not ML Eng)

#### ML Engineer ↔ Founder (Seb)
- ✅ **Labeling guide** clear and ready
- ✅ **Timeline explicit:** Send Wed 20, deadline Fri 22, debrief Mon 25
- ✅ **Critical dependency** flagged: "Seb confirms labeling availability by Fri 22 EOD"
- **Status:** Still pending Seb's confirmation (required before Wed 20)

#### ML Engineer ↔ CEO
- ✅ **Synthetic data decision** presented (3–5 hour optional build)
- ✅ **Phase 1 scope** maintained (spike + patterns only)
- ✅ **Risk escalation** plan included ("flag immediately" if blocker by Mon 25)

---

## Phase 1 Scope Verification

- ✅ Still spike detection only (no LSTM, Prophet, RL)
- ✅ Still 4 pattern types (food, activity, sleep, time-of-day) — no scope creep
- ✅ Explicitly noted: Phase 2 upgrade paths (formal A/B, cohort analytics)
- ✅ Hard-stop rule maintained

**Scope Lock:** VERIFIED ✅

---

## Timeline Feasibility Check

| Milestone | Date | Status | Risk |
|---|---|---|---|
| Send 200 windows to Seb | Wed 20 | On track | If Seb unavailable → move to Thu 21 |
| Seb labeling deadline | Fri 22 EOD | On track | **CRITICAL** — no buffer |
| Receive labels + validate F1 >0.75 | Fri 22–Sun 23 | On track | Tight window; starts analysis Fri evening |
| Debrief + integrate labels | Mon 25 | On track | **PRESSURE POINT** — 3 tasks on same day |
| Week 2 standup | Mon 25 afternoon | Ready | Assumes Mon 25 debrief completes by noon |

**Assessment:** Timeline is tight but feasible. Critical risk: Seb's labeling availability. Pressure point: Mon 25 (debrief + API finalization + Week 2 prep).

**Recommendation:** Start debrief Sunday evening (Mar 24) if possible; defer non-critical items to Tue 26.

---

## Quality Assurance Checklist

| Item | Status | Notes |
|---|---|---|
| All 4 clarifications addressed | ✅ | Comprehensive specs provided |
| Formulas correct & implementable | ✅ | Pseudocode ready; no ambiguities |
| Thresholds reasonable (clinically, mathematically) | ✅ | Conservative; grounded in T1D practice |
| Data volume risk acknowledged & mitigated | ✅ | Best/normal/worst scenarios documented |
| Phase 1 scope locked | ✅ | No scope creep; hard-stop rule maintained |
| Cross-team coordination clear | ✅ | Roles, deadlines, dependencies explicit |
| All 3 new docs exist & complete | ✅ | 13KB + 7KB + 11KB = substantive |
| No new blockers introduced | ✅ | Only soft dependencies (Seb, CEO decision) |
| Timeline feasible | ✅ | Tight but achievable with noted risks |

**Overall QA Result:** ✅ PASS

---

## Issues & Notes

### ✅ No Critical Issues

All clarifications are adequate. No blockers prevent Week 2 implementation.

### ⚠️ Soft Dependencies (Action Items for Others)

1. **Seb Labeling Confirmation** (CRITICAL)
   - **What:** Seb must confirm availability to label 200 windows
   - **When:** Required by EOD Wed 19 (tomorrow) to send windows on schedule
   - **Impact:** If not confirmed, move deadline to Thu 21 or defer labeling to Week 2 (delays validation)
   - **Responsibility:** CEO to confirm with Seb

2. **Synthetic Data Decision** (OPTIONAL but should resolve)
   - **What:** CEO to approve 3–5 hour investment or defer to Week 3
   - **When:** By EOD Wed 19 (tomorrow) for scheduling
   - **Impact:** If approved, ML Eng builds by Fri 22; if deferred, skip in Week 1
   - **Responsibility:** CEO

3. **API Schema Finalization** (MEDIUM)
   - **What:** MVP Engineer to review CONFIDENCE_SCORE_FORMULA.md Section 10 (API Output Format) and confirm JSON response structure is acceptable
   - **When:** By Wed 25
   - **Impact:** If changes needed, integrate by Wed 25 before Week 2
   - **Responsibility:** MVP Engineer + ML Engineer

4. **UX Display Mockups** (MEDIUM)
   - **What:** UX Lead to design insights UI for strong/emerging pattern tiers
   - **When:** By Wed 25 for Week 2 implementation
   - **Impact:** If delayed, use suggested formats from WEEK1_CLARIFICATIONS.md as placeholder
   - **Responsibility:** UX Lead

### ℹ️ Mon 25 Scheduling Pressure Point

Three items converge on Monday:
1. Debrief Seb's labels + compute confusion matrix
2. Finalize API schema with MVP Engineer
3. Prepare Week 2 standup

**Recommendation:** Stagger Mon–Tue:
- Mon 25 morning: Debrief Seb's labels
- Mon 25 afternoon: API schema review (async if possible)
- Tue 26: Week 2 prep + any remaining coordination

---

## Readiness Assessment

**Ready for Week 2 Implementation?** ✅ YES

**Conditions:**
1. Seb confirms labeling by EOD Wed 19
2. CEO makes synthetic data decision by EOD Wed 19
3. MVP Engineer confirms API structure by Wed 25 (can be async)
4. UX Lead begins mockups (can iterate during Week 2)

**No Critical Blockers:** All items have workarounds if delays occur.

---

## Verdict

# **✅ PASS**

**This submission is APPROVED.** All 4 critical clarifications are adequately addressed with comprehensive, mathematically sound, and clinically grounded specifications.

### ML Engineer has delivered:
- ✅ **Confidence Score Formula:** Implementation-ready pseudocode + examples + thresholds + tuning parameters
- ✅ **Spike Labeling Guide:** Operational definition + decision checklist + edge cases + timeline
- ✅ **A/B Testing Strategy:** Canary deployment justified + metrics defined + decision rules clear
- ✅ **Pattern Display Thresholds:** Minimum confidence rules + tiered display + data volume contingency

### Ready to proceed:
- ✅ Week 2 implementation kickoff (Monday)
- ✅ MVP Engineer can begin confidence score integration (Wed 25)
- ✅ ML Engineer can begin ROC validation on Seb's data (Wed 20)
- ✅ Cross-team coordination is clear (roles, deadlines, dependencies)

### Conditions for success:
- ✅ Seb confirms labeling availability (CEO to confirm by EOD Wed 19)
- ✅ CEO approves synthetic data or defers (decision needed by EOD Wed 19)
- ✅ MVP Engineer confirms API schema by Wed 25 (can be brief email)
- ✅ UX Lead begins mockups by Wed 25 (can iterate in Week 2)

---

## Reviewer Signature

**Verdict:** ✅ PASS  
**Date:** 2026-03-19  
**Reviewer:** Diabetic AI Reviewer  
**Next Action:** Submit to CEO for Week 2 coordination → Implementation begins Monday

---

## Notes for CEO/Founder

**ML Engineer has demonstrated:**
- Thorough problem-solving (canary deployment for small cohort)
- Mathematical rigor (confidence formula with tuning parameters)
- Practical risk management (best/normal/worst case scenarios)
- Clear communication (three substantive docs with worked examples)

**CEO action items (by EOD Wed 19):**
1. Confirm Seb's labeling availability (critical path)
2. Approve synthetic data build or defer (scheduling)
3. Notify MVP Engineer of API schema review deadline (Wed 25)

**Timeline is tight but achievable.** No critical blockers. Ready for Week 2 implementation Monday.

---

**END OF REVIEW**
