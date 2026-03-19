# Feature Specification & Product Roadmap

**Version:** 1.0  
**Status:** Phase 1 Ready (Awaiting engineering approval)  
**Last Updated:** 2026-03-17

---

## Phase 1 (MVP) — Launch (Weeks 1–12)

### Goal
Get a working app into hands of 5+ beta users. Validate core hypothesis: "Pattern insights increase engagement and user confidence."

### Definition of Done
- All Phase 1 screens functional (Dashboard, Log, Insights, Settings)
- Data flows end-to-end (logging → storage → ML pipeline → insights)
- ≥ 1 insight generated per user by Day 5
- App passes WCAG 2.1 AA accessibility audit
- 80%+ beta users report "Insights are useful"

---

## Phase 1 Features (Detailed User Stories)

### ACCOUNT & ONBOARDING

**US-001: Sign Up with Email**

```
As a new user
I want to sign up with email + password
So that I can create an account

Acceptance Criteria:
✓ Form: email, password, age, diagnosis type
✓ Email validation (RFC 5322)
✓ Password requirements: 8+ chars, 1 uppercase, 1 number
✓ OAuth option: "Sign up with Apple ID"
✓ Terms & Privacy checkboxes visible
✓ Signup completes in < 2 min
✓ User auto-logged-in post-signup
✓ Redirects to CGM onboarding

Task Dependencies:
- Backend: User authentication (email, password hashing)
- Frontend: Form validation, error messaging
```

**US-002: Configure Medical Profile**

```
As a new user
I want to set my insulin type, CGM brand, target glucose
So that the app understands my medical baseline

Acceptance Criteria:
✓ Dropdown: Insulin type (Humalog, NovoLog, etc.)
✓ Dropdown: CGM brand (Dexcom, Freestyle Libre, etc.)
✓ Text input: Daily basal insulin (units)
✓ Slider: Target glucose range (60–180 mg/dL)
✓ Option: "I use a pump — use my pump settings" (Phase 2)
✓ Can return to edit settings later
✓ Data saved to UserMedicalProfile

Task Dependencies:
- Backend: Medical profile schema + save endpoint
- Frontend: Form with dropdowns, slider, input fields
```

**US-003: CGM OAuth Authorization (Dexcom)**

```
As a Type 1 user with Dexcom
I want to securely authorize the app to access my CGM readings
So that my glucose data syncs automatically

Acceptance Criteria:
✓ "Authorize with Dexcom" button
✓ Opens Dexcom login in-app (webview)
✓ Requests permission: "Access glucose readings (last 30 days)"
✓ Redirects back to app on success
✓ Shows "✓ Connected" + "Last sync: 5 min ago"
✓ User can disconnect (revoke token)
✓ Token stored securely (encrypted at rest)
✓ If auth fails: fallback to manual entry (offer "I'll test manually")

Task Dependencies:
- Backend: Dexcom OAuth implementation, token storage, data sync scheduler
- Frontend: OAuth webview, status display, error handling
- DevOps: Store Dexcom API credentials securely

Deferred to Phase 2:
- Freestyle Libre OAuth
- Nightscout integration
- Medtronic/Tandem pump APIs
```

---

### LOGGING

**US-004: Quick-Log Food Entry**

```
As a user at mealtime
I want to quickly log food (< 15 sec)
So that I don't abandon logging due to friction

Acceptance Criteria:
✓ Tap "Log" button → opens Quick-Log Modal
✓ Text search: User enters "salmon with rice"
✓ System suggests carbs from database: "45g carbs"
✓ User confirms or adjusts (slider: Low/Medium/High)
✓ User sets carb confidence (Low/Medium/High)
✓ Optional: Add notes ("Ate too fast")
✓ Tap "Log Food" → saves to FoodEntry
✓ Toast confirmation: "✓ Logged at 12:45 PM"
✓ Modal closes

Task Dependencies:
- Backend: Food database (~50k items, basic nutrition), search API, FoodEntry save
- Frontend: Quick-log modal, search UI, carb adjustment slider, confidence picker
- Data: Nutrition database seed (USDA FoodData, MyFitnessPal API integration Phase 2)

Deferred to Phase 2:
- Barcode scanning (camera integration)
- Voice transcription ("I ate pizza")
- Photo recognition (ML model to identify meals)
- Detailed macros (protein, fat, fiber)
```

**US-005: Manual Glucose Entry**

```
As a user without CGM
I want to manually enter glucose readings
So that I can use the app with finger-stick testing

Acceptance Criteria:
✓ Quick-Log Modal, tab "Glucose"
✓ Number input: glucose value (mg/dL or mmol/L)
✓ Time picker: when was reading taken
✓ Optional: Meter type (for validation)
✓ Saves to GlucoseReading (source = "ManualMeter")
✓ Toast: "✓ Logged 125 mg/dL"

Task Dependencies:
- Backend: GlucoseReading save endpoint, unit conversion (mg/dL ↔ mmol/L)
- Frontend: Number input, time picker, modal tab
```

**US-006: Quick-Log Insulin**

```
As a user
I want to log insulin doses (or confirm pump-synced doses)
So that insights correlate food + insulin + glucose

Acceptance Criteria:
✓ Quick-Log Modal, tab "Insulin"
✓ Pre-filled insulin type (from medical profile)
✓ Number input: Dose (units)
✓ Radio: Bolus/Correction/Basal
✓ Link to meal: "Which meal was this for?"
✓ Optional: Notes ("Forgot dose, took it late")
✓ Saves to InsulinEvent
✓ Toast: "✓ Logged 6 units Humalog"

If pump synced:
✓ Dose pre-filled from pump
✓ User can confirm or adjust
✓ Marked as "From Pump" vs "Manual"

Task Dependencies:
- Backend: InsulinEvent save endpoint, pump sync (Dexcom API includes insulin if pump-integrated)
- Frontend: Modal tab, dropdowns, number input, pump status display
```

**US-007: Quick-Log Activity**

```
As a user
I want to log exercise
So that the app can correlate activity with glucose patterns

Acceptance Criteria:
✓ Quick-Log Modal, tab "Activity"
✓ Dropdown: Activity type (Running, Cycling, Gym, Walking, etc.)
✓ Number input: Duration (minutes)
✓ Dropdown: Intensity (Light, Moderate, Vigorous)
✓ Optional: Distance (km), location
✓ Optional: Notes ("Felt tired", "Very hot")
✓ Saves to ActivityEntry
✓ Toast: "✓ Logged 30 min running (Moderate)"

Task Dependencies:
- Backend: ActivityEntry save endpoint
- Frontend: Modal tab, dropdowns, inputs

Deferred to Phase 2:
- Wearable sync (Fitbit, Apple Watch)
- Auto-detection via phone sensors (accelerometer)
```

**US-008: Quick-Log Sleep**

```
As a user
I want to log sleep duration & quality
So that insights can correlate sleep with glucose control

Acceptance Criteria:
✓ Quick-Log Modal, tab "Sleep"
✓ Time picker: Bedtime
✓ Time picker: Wake time
✓ Calculated display: Duration (e.g., 8h 15min)
✓ Dropdown: Sleep quality (Poor, Fair, Good, Excellent)
✓ Optional: Notes ("Woke up 3x", "Had nightmares")
✓ Saves to SleepEntry
✓ Toast: "✓ Logged 8h 15min sleep (Good)"

Task Dependencies:
- Backend: SleepEntry save endpoint, duration calculation
- Frontend: Modal tab, time pickers, dropdown
```

---

### DASHBOARD & DATA VISUALIZATION

**US-009: Dashboard Overview**

```
As a user
I want to see my current glucose + 7-day trend at a glance
So that I understand my glucose control

Acceptance Criteria:
✓ Current glucose: Large display (48px), color-coded (green/yellow/red)
✓ Trend arrow: ↗️ Rising, ↑ Rapidly Rising, → Steady, etc.
✓ 7-day line chart: Glucose over time with target zone shaded
✓ Quick stats: In-range %, Average glucose, # of lows/highs
✓ Chart loads in < 1 second
✓ Tap current glucose → show last 3 readings + trend
✓ Tap chart → drill into detailed analytics (Phase 2)

Task Dependencies:
- Backend: Dashboard API endpoint (aggregated 7-day glucose data)
- Frontend: Chart library (Chart.js or D3), color logic, stats calculation
- Database: Efficient queries for 7-day glucose range

Deferred to Phase 2:
- 14-day, 30-day views
- Exportable reports
```

**US-010: Latest Insight Card**

```
As a user
I want to see my latest insight on the dashboard
So that I'm motivated to return to the app

Acceptance Criteria:
✓ Card shows: Insight headline + brief description
✓ Confidence score displayed (visual + text)
✓ Actionable suggestion ("Try X")
✓ [View Evidence] button → navigate to insights detail
✓ [I'll Try This] button → track user intention (Phase 2)
✓ If no insights yet: "We're analyzing your data — check back soon"
✓ Card updates daily as new insights are generated

Task Dependencies:
- Backend: Latest insight query, recommendation generation (ML)
- Frontend: Insight card component, CTA buttons, loading state
```

---

### INSIGHTS & PATTERN DISCOVERY

**US-011: Generate First Insight**

```
As the ML pipeline
I want to generate insights when user has 7+ days of data
So that users get actionable patterns

Acceptance Criteria:
✓ After 7 days: Run correlation analysis (food ↔ glucose, activity ↔ glucose, sleep ↔ glucose)
✓ Identify patterns with confidence ≥ 60%
✓ Store to Insight table with:
  - Pattern headline
  - Confidence score
  - Supporting events (5+ examples)
  - Recommended action
  - Rationale
✓ Only display insights with confidence ≥ 60%
✓ Send notification: "New insight available"

Task Dependencies:
- Backend: Insight generation job (daily or real-time)
- ML: Correlation analysis code, confidence scoring logic
- Database: Supporting events query

Sample Insights (Real Examples):
1. "High Glucose After Coffee" (82% confidence, 5/6 times)
2. "Better Control After Runs" (70% confidence, 5/6 times)
3. "Poor Sleep → High Morning Glucose" (68% confidence, 4/6 times)
```

**US-012: View Insight Details & Evidence**

```
As a user
I want to see the data supporting an insight
So that I trust the recommendation

Acceptance Criteria:
✓ Tap insight → detail page shows:
  - Full pattern description
  - Confidence score + visual bar
  - Evidence cards: 5+ supporting events with timestamps
  - Counter-examples: Times pattern didn't hold (if any)
  - Rationale: Why we think this pattern exists
✓ Each evidence card shows:
  - Date/time
  - Related event (food, activity, glucose reading)
  - Glucose response (before → peak → return to baseline)
  - Context (notes, stress level, etc.)
✓ Tap evidence card → show mini glucose graph around that time
✓ [View All Instances] → paginated list of all supporting events

Task Dependencies:
- Backend: Insight detail API, evidence query
- Frontend: Detail page, evidence card component, mini-graphs
```

**US-013: User Feedback on Insights**

```
As a user
I want to tell the app if an insight is accurate
So that it improves future recommendations

Acceptance Criteria:
✓ Insight detail page has checkboxes:
  - "This pattern is accurate"
  - "I don't think this is real"
  - "I already knew this"
  - Free-text notes: "Why?"
✓ Feedback submitted → logged to DB
✓ Feedback feeds back to ML for model retraining
✓ Insight confidence adjusted if user reports false positive

Task Dependencies:
- Backend: User feedback endpoint, feedback storage
- ML: Retraining pipeline (Phase 2 optimization)
```

---

### SETTINGS & CONFIGURATION

**US-014: Update Medical Settings**

```
As a user
I want to change my insulin type, target glucose, or CGM brand
So that the app stays in sync with my actual regime

Acceptance Criteria:
✓ Settings screen: Edit buttons for each field
✓ Change insulin type → dropdown
✓ Change target glucose range → slider
✓ Change CGM brand → dropdown + reauthorize if needed
✓ Changes saved immediately (no "Save" button)
✓ Confirmation: "Your settings have been updated"
✓ Old regimes archived (not deleted) for historical reference

Task Dependencies:
- Backend: Settings update endpoint, regime archiving
- Frontend: Edit form, toggles, dropdowns
```

**US-015: Notification Preferences**

```
As a user
I want to control when I receive alerts
So that I'm not overwhelmed with notifications

Acceptance Criteria:
✓ Settings screen, "Notifications" section:
  - High Glucose Alert (> 180): On/Off
  - Low Glucose Alert (< 70): On/Off
  - Logging Reminders: On/Off + time pickers
  - Insight Notifications: Real-time / Daily Digest / Weekly Digest
✓ Quiet Hours: From/To time (no alerts during sleep)
✓ Changes applied immediately
✓ Test notification button (Phase 2)

Task Dependencies:
- Backend: Notification preferences save endpoint, notification scheduler
- Frontend: Settings toggles, time pickers
```

**US-016: Data Privacy Settings**

```
As a user
I want control over my data
So that I'm confident my health information is protected

Acceptance Criteria:
✓ Settings screen, "Privacy & Data" section:
  - Data Retention: Dropdown (30, 90, 365 days)
  - Allow Analytics: On/Off (aggregate usage stats)
  - Share Anonymized Data: On/Off (opt-in research)
✓ Links to Privacy Policy + Terms of Service
✓ [Download My Data]: Generates CSV/JSON export
✓ [Delete Account]: Irreversible (confirm twice)

Task Dependencies:
- Backend: Privacy settings save, data export API, GDPR compliance
- Frontend: Settings toggles, legal document links
```

---

## Phase 2 (Enhancement) — Weeks 13–24

### Goal
Deepen insights with ML, add community features, expand integrations.

### Candidate Features
- [ ] Advanced ML: A1C prediction, hypo risk scoring
- [ ] Wearable sync: Fitbit, Apple Watch, Garmin
- [ ] Pump API integration: Medtronic, Tandem settings export
- [ ] Voice logging: Transcription + NLP
- [ ] Photo recognition: Meal identification via ML
- [ ] Community: Anonymous peer sharing, success stories
- [ ] Clinician dashboard: Share data with healthcare provider
- [ ] Payment integration: Premium tiers (Phase 2 or later)
- [ ] Apple HealthKit / Google Fit sync

### Deferred Phase 2 Stories
- US-017: A1C Prediction Model
- US-018: Hypoglycemia Risk Alerts
- US-019: Share Data with Clinician
- US-020: Community Success Stories Feed

---

## Phase 3 (Monetization & Scale) — Months 6–12

### Candidate Features
- [ ] Insurance billing integration (for premium users)
- [ ] Prescription syncing (pull insulin/medication from pharmacy)
- [ ] Telehealth integration (consult with diabetes educators)
- [ ] Advanced regime tuning: Auto-adjust basal rates
- [ ] International support: Multiple languages, units
- [ ] Offline mode: Log without internet, sync when available
- [ ] Smartwatch app: Log from wrist, glucose on watch face

---

## Feature Prioritization Matrix

| Feature | Priority | Phase | Rationale |
|---------|----------|-------|-----------|
| Sign-up, medical setup | P0 | 1 | Core onboarding |
| CGM OAuth (Dexcom) | P0 | 1 | 80% of target users |
| Quick-log (food, insulin, activity, sleep) | P0 | 1 | Core UX |
| Dashboard (glucose + stats) | P0 | 1 | Central hub |
| First insight generation | P0 | 1 | Value prop |
| Insights detail + evidence | P1 | 1 | Trust & engagement |
| Settings, notification preferences | P1 | 1 | Personalization |
| Manual glucose entry | P1 | 1 | Type 2 + backup |
| Barcode scanning | P2 | 2 | Convenience, not critical |
| Wearable sync | P2 | 2 | Nice-to-have |
| Community features | P2 | 2 | Engagement, not MVP |
| Advanced ML (A1C prediction) | P2 | 2 | Later differentiation |

---

## Success Metrics for Phase 1

### User Engagement
- **Retention (Day 7)**: > 60% of sign-ups
- **Retention (Day 30)**: > 40% of sign-ups
- **Logging Frequency**: Average 10+ logs/week (food + insulin + activity)
- **Dashboard Visits**: > 1x per day on average

### Product Quality
- **Insight Accuracy**: > 80% of insights marked "accurate" by users
- **Load Time (Dashboard)**: < 1 second (p95)
- **Crash Rate**: < 0.1% of sessions
- **App Store Rating**: > 4.0 stars (goal)

### Accessibility
- **WCAG 2.1 AA Compliance**: 100% of screens pass automated + manual audit
- **Screen Reader Support**: All primary flows work with VoiceOver/TalkBack
- **Large Text Support**: UI readable at 18px+ font

### Health Data
- **Data Completeness**: No orphaned records, referential integrity 100%
- **A1C Correlation**: User-reported A1C matches app predictions (Phase 2 validation)
- **Insight Correlation**: User actions after insights → glucose improvement (Phase 2 measurement)

---

## Known Constraints & Trade-Offs

### Phase 1 Constraints

**Insurance & Cost**
- NOT in Phase 1: We don't handle insurance, prescriptions, or payment
- Rationale: Adds legal/regulatory complexity; MVP is app-only
- Deferred to Phase 3

**Clinician Integration**
- NOT in Phase 1: No clinician dashboard or data sharing
- Rationale: Adds HIPAA/compliance complexity; MVP is consumer-only
- Deferred to Phase 2–3

**Advanced ML**
- NOT in Phase 1: No A1C prediction, hypo risk scoring
- Rationale: Need 100+ users + 6+ months of data to train reliably
- Deferred to Phase 2

**Offline Logging**
- NOT in Phase 1: App requires internet (logs auto-upload)
- Rationale: Sync complexity for MVP; most users have connectivity
- Deferred to Phase 2

**Multi-Language Support**
- NOT in Phase 1: English only
- Rationale: Scope; can add after beta validation
- Deferred to Phase 3

**Pump Settings Export**
- NOT in Phase 1: Medtronic/Tandem APIs not integrated
- Rationale: Complex, vendor-specific; manual settings OK for MVP
- Deferred to Phase 2

### Why These Constraints?

**MVP Philosophy**: Ship working core (logging + insights) → validate with users → expand.

Don't over-engineer for hypothetical features. Get real usage first.

---

## Acceptance Criteria for Phase 1 Release

### Technical
- [ ] All Phase 1 user stories implemented & tested
- [ ] Database migrations complete, no data loss issues
- [ ] API latency < 200ms (p95) for all endpoints
- [ ] Background job (ML insight generation) runs reliably
- [ ] Dexcom sync works end-to-end
- [ ] Backup & recovery tested (HIPAA requirement)

### Design & UX
- [ ] All screens match wireframes (Figma)
- [ ] Dark mode functional & tested
- [ ] Onboarding flow tested with 5+ new users (< 5 min to first log)
- [ ] Quick-log tested with 5+ users (< 15 sec per entry)

### Accessibility
- [ ] WCAG 2.1 AA audit passed
- [ ] Screen reader testing (VoiceOver on iOS, TalkBack on Android)
- [ ] Large text mode (18px+) tested
- [ ] Color contrast verified (AAA for critical elements)

### Data & Compliance
- [ ] HIPAA Business Associate Agreement in place
- [ ] Data encryption at rest + in transit
- [ ] User data export working (GDPR)
- [ ] Privacy Policy & Terms updated & live
- [ ] PII handling audit passed

### Marketing & Community
- [ ] Beta user cohort recruited (5–20 users)
- [ ] Feedback collection process (surveys, in-app feedback)
- [ ] Community guidelines drafted (if applicable)
- [ ] Support email / chatbot ready

---

## Next Steps for Implementation

1. **Sprint Planning**: Organize Phase 1 stories into 2-week sprints
2. **API Contracts**: MVP Engineer defines API schemas (endpoints above)
3. **Data Validation**: Define validation rules for each entity (schema doc)
4. **ML Pipeline**: ML Engineer defines insight generation algorithm + test cases
5. **Design Handoff**: Figma mockups created from wireframes (UX team)
6. **Accessibility Review**: Pre-implementation audit by accessibility specialist
7. **Beta Recruitment**: Identify 5–10 beta users per persona
8. **Testing Strategy**: Define QA test cases, user testing plan

---

## Sign-Off

**UX Lead**: [Approved for Phase 1 Implementation]  
**MVP Engineer**: [Pending Review]  
**ML Engineer**: [Pending Review]  
**CEO**: [Pending Review]

Date Approved: [TBD]
