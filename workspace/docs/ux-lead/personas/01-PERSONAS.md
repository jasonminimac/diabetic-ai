# User Personas — Diabetic AI

## Research Rationale

These personas are grounded in:
1. **Type 1 vs Type 2 distinctions** — Different insulin regimes, logging patterns, urgency
2. **Real pain points** — Compliance burden, pattern recognition, emotional load, decision fatigue
3. **Tech comfort** — Some users embrace CGMs; others manually log everything
4. **Life context** — Work schedules, social eating, exercise routines affect logging and insights

---

## Persona 1: Alex — Type 1, Insulin-Dependent, Tech-Forward

**Age:** 28 | **Profession:** Software engineer | **Diagnosis:** Type 1 for 12 years

### Context
- Uses Dexcom CGM (continuous glucose monitor)
- Insulin pump (Medtronic 780G)
- Logs ~5–10 food/insulin events per day
- Works from home; flexible schedule
- Exercises 4x/week (running, gym)
- **Pain Points:**
  - Overwhelmed by data noise — lots of readings, hard to extract patterns
  - Manual carb counting is tedious; often guesses
  - Wants to know: "Why did my 2 PM glucose spike yesterday when it didn't spike the day before?"
  - Afraid of hypoglycemia at night; over-corrects sometimes
  - Would love automated insights instead of manually reviewing his Dexcom app

### What Alex Needs
✓ Fast, frictionless logging (or auto-pull from CGM)
✓ Pattern detection: "High glucose after coffee? Stress-eating at 3 PM?"
✓ Confidence scores ("This pattern is 87% consistent")
✓ Pre-filled recommendations based on past behavior
✓ Sleep & activity context (did I exercise today? How much sleep did I get?)
✓ Accessibility: Dark mode, large text options (eye fatigue from screens)

### Motivation
"If I could understand what actually works for _my_ body, I'd feel in control instead of reactive."

---

## Persona 2: Maria — Type 2, Diet-Managed, Low Tech

**Age:** 52 | **Profession:** Teacher | **Diagnosis:** Type 2 for 6 years | **Insulin:** None (metformin + lifestyle)

### Context
- No CGM; only finger-stick tests 1–2x per day
- Manually logs food in paper journal (sometimes)
- Exercises 2–3x/week (walks, swimming)
- Busy job; limited time for health management
- Family history of diabetes complications (mother had kidney issues)
- **Pain Points:**
  - Resistant to tech adoption — finds apps overwhelming
  - Doesn't understand "1 unit of insulin" so won't use insulin-focused tools
  - Wants simple, approachable guidance: "What should I eat for lunch?"
  - Frustrated by generic diet advice — wants insights specific to her body
  - Worried about progression (will she need insulin eventually?)
  - Guilt around lapses (ate cake, didn't exercise)

### What Maria Needs
✓ Minimal friction logging (voice input? photo of meal?)
✓ Simple, non-judgmental insights ("You tend to feel better after walks")
✓ Education: Why certain foods affect her specifically
✓ Motivation, not guilt: "You've logged 15 days straight — great job"
✓ Large text, clear language (no medical jargon)
✓ Accessibility: High contrast, simple navigation

### Motivation
"I want to feel like I'm actually improving my health, not just taking pills and hoping."

---

## Persona 3: Jordan — Type 1, Newly Diagnosed, Overwhelmed

**Age:** 19 | **Profession:** College student | **Diagnosis:** Type 1, 3 months ago

### Context
- Recently switched to insulin pump; still learning
- Uses Freestyle Libre (flash glucose monitor, not continuous)
- Limited carb counting skills
- Irregular schedule (classes, parties, late nights)
- Shares housing with roommates; social pressure around food
- **Pain Points:**
  - Diagnosed too recently to understand his personal patterns yet
  - Feels isolated — doesn't know anyone else with Type 1
  - Carb counting is hard; often miscalculates
  - Social eating (dorm food, parties) feels risky
  - Wants quick wins and motivation, not complexity
  - Worried about future complications
  - Wants to know: "Is my baseline glucose actually improving?"

### What Jordan Needs
✓ Onboarding: Teach carb counting, insulin math in progressive steps
✓ Quick-log for chaotic situations (estimate meals, rapid re-entry)
✓ Social context awareness ("Going out? Check your supplies")
✓ Peer learning or community (even just success stories)
✓ Progress markers (A1C trend, 30-day glucose improvement)
✓ Accessibility: Mobile-first (uses phone, not laptop), simple IA

### Motivation
"I want to manage this well enough that it doesn't control my life, and feel confident I'm on the right track."

---

## Persona 4: Sandra — Type 2, Insulin-Dependent, Elderly

**Age:** 68 | **Profession:** Retired | **Diagnosis:** Type 2 for 15 years | **Insulin:** Basal-bolus (recently started)

### Context
- Recently transitioned to insulin after diet control failed
- No CGM (insurance doesn't cover)
- Manual glucose testing 3–4x/day (finger stick)
- Manually logs in paper notebook
- Limited smartphone experience; prefers simplicity
- Lives with adult child who helps with tech
- Multiple comorbidities (hypertension, arthritis)
- **Pain Points:**
  - Overwhelmed by insulin complexity (units, timing, interactions)
  - Concerned about hypoglycemia (lives alone sometimes)
  - Doesn't know if insulin is working; hard to detect patterns
  - Worried about medication costs and compliance
  - Vision issues affect reading small text
  - Doesn't trust tech with health data (privacy concerns)

### What Sandra Needs
✓ Large, high-contrast interface (AAA contrast)
✓ Voice input/output (reading, logging)
✓ Simple summaries ("Your glucose is trending better than last week")
✓ Safety: Hypoglycemia alerts and guidance
✓ Privacy assurance: Clear data handling, no selling to pharma
✓ Offline capability (sometimes no internet at home)
✓ Accessibility: Support for accessibility services (screen reader, Voice Control)

### Motivation
"I want to know my insulin is working without having to figure out numbers myself."

---

## Persona 5: Dev — Type 1, Athlete, Performance-Focused

**Age:** 35 | **Profession:** Fitness coach | **Diagnosis:** Type 1 for 20 years

### Context
- Dexcom CGM + Tandem pump
- Exercises 6x/week (runs, cycling, strength)
- Precise carb counter; uses scales, nutrition labels
- Wants to optimize performance around workouts
- **Pain Points:**
  - Exercise creates unpredictable glucose patterns (delayed hypo risk)
  - Wants to correlate glucose response to workout intensity
  - Manual correlation is tedious (spreadsheets, notes)
  - Worried about unexplained lows during/after intense exercise
  - Wants to teach clients about diabetes (personal experience)

### What Dev Needs
✓ Correlate exercise type/intensity with glucose outcomes
✓ Export data for coaching (anonymized trends)
✓ Confidence scores on "this exercise type causes lows"
✓ Predictive guidance: "Plan extra carbs for a 10K"
✓ Mobile-first; logging on the go between training sessions

### Motivation
"Diabetes is my reality, but I won't let it limit my performance. I want data to prove what works."

---

## Cross-Persona Insights

### Universal Needs (All Personas)
1. **Fast logging** — The longer it takes to log, the less people do it
2. **Pattern discovery** — Users want answers, not just data
3. **Actionable insights** — "What should I do differently?" not "Your glucose was high"
4. **Confidence scores** — Build trust by showing why you believe the recommendation
5. **Accessibility first** — Don't bolt on a11y; design for it from day 1

### Differentiated Needs
| Need | Alex | Maria | Jordan | Sandra | Dev |
|------|------|-------|--------|--------|-----|
| **CGM integration** | ✓ High | — | ✓ | — | ✓ High |
| **Manual logging** | ✓ Occasional | ✓ Primary | ✓ Primary | ✓ Primary | ✓ Occasional |
| **Insulin regime complexity** | ✓ High (pump) | — | ✓ Medium (new) | ✓ Medium (elderly) | ✓ High |
| **Simple UX** | — | ✓✓ | ✓ | ✓✓ | — |
| **Advanced analytics** | ✓✓ | — | — | — | ✓✓ |
| **Community/education** | — | ✓ | ✓✓ | ✓ | — |
| **Voice input** | — | ✓ | — | ✓✓ | — |
| **Accessibility (large text, contrast)** | ✓ | ✓ | — | ✓✓ | — |

---

## Research Sources & Validation

### Public Data Points
- **Dexcom reviews**: Users want automated insights, not just data
- **MyFitnessPal diabetes users**: Manual logging fatigue is real; many abandon apps after 2 weeks
- **Medtronic/Tandem communities**: Pump users crave pattern detection for pump tuning
- **Reddit r/diabetes**: New users (Jordan-type) overwhelmed; experienced users want advanced analytics
- **JDRF/ADA resources**: Patient education gaps exist; many self-manage without professional guidance

### Design Assumptions to Validate in Phase 1
1. ✓ Fast logging (< 10 seconds) increases compliance — **test with cardboard prototypes**
2. ✓ Confidence scores increase trust in recommendations — **A/B test in Phase 2**
3. ✓ Pattern discovery (vs. raw data) is more valuable — **measure user engagement**
4. ? Community features matter for Type 1 vs Type 2 — **Phase 2 user interviews**

---

## Next Steps for UX Team

1. **Validate with 2–3 real users** per persona (reach out to JDRF, local diabetes support groups)
2. **Scenario testing**: Run journey maps (below) with each persona
3. **Accessibility audit**: Have someone with low vision test Maria/Sandra flows
4. **Competitive analysis**: Map Dexcom, Contour, mySugr, Tidepool features against personas
5. **Data schema alignment**: Coordinate with MVP Engineer on schema design
