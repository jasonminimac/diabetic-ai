# Diabetic AI — Complete Product Roadmap

**Version:** 1.0  
**Date:** 2026-03-17  
**Authored by:** Diabetic AI CEO  
**Status:** Pre-execution. Approved for team distribution.

---

## Table of Contents

1. [Vision & Success Criteria](#1-vision--success-criteria)
2. [Phase Overview](#2-phase-overview)
3. [Phase 1: Foundation (Weeks 1–6)](#3-phase-1-foundation-weeks-16)
4. [Phase 2: Core Product (Weeks 7–14)](#4-phase-2-core-product-weeks-714)
5. [Phase 3: Intelligence Layer (Weeks 15–22)](#5-phase-3-intelligence-layer-weeks-1522)
6. [Phase 4: Pilot & Hardening (Weeks 23–30)](#6-phase-4-pilot--hardening-weeks-2330)
7. [Phase 5: Enterprise & Scale (Weeks 31–52+)](#7-phase-5-enterprise--scale-weeks-3152)
8. [Technical Architecture Timeline](#8-technical-architecture-timeline)
9. [Regulatory & Compliance Timeline](#9-regulatory--compliance-timeline)
10. [Go-to-Market Plan](#10-go-to-market-plan)
11. [Risk Register](#11-risk-register)
12. [Full Sprint Table](#12-full-sprint-table)

---

## 1. Vision & Success Criteria

### Product Vision

Diabetic AI transforms reactive glucose management into proactive, personalised self-care. By ingesting every data signal a person with diabetes generates — glucose readings, insulin doses, food, exercise, sleep, stress — and applying machine learning to that individual's history, the platform surfaces insights that feel like having a doctor and a dietitian who have been watching your body for years.

The long-term north star: **a personalised metabolic intelligence layer that every diabetic uses every day, that clinicians trust, and that insurers will pay for.**

### What "Done" Looks Like at Each Milestone

| Milestone | Done When |
|-----------|-----------|
| **M1: Scaffold Complete** (Week 6) | Repo live, CI green, API serving data, schema migrated, all agent specs agreed, Dexcom OAuth working, compliance baseline documented |
| **M2: Functional App** (Week 14) | Patient app installed on a real device, manual logging works end-to-end, CGM data populates dashboard, basic spike detection running, clinic portal shows patient list |
| **M3: Intelligence Online** (Week 22) | Pattern engine surfacing ≥1 accurate personal rule per user per week, predictive glucose forecast running, insights feed populated, weekly summary email sending |
| **M4: Pilot Live** (Week 30) | 5–10 real pilot users active for ≥4 weeks, NPS ≥ 40, <2% serious data errors, regulatory baseline signed off, app store submission pending |
| **M5: Enterprise Beta** (Week 52) | 2+ clinic partnerships signed, clinic portal in active use, insurance conversations started, 100+ users, FDA/MHRA pre-submission filed |

### Success Metrics Per Phase

| Phase | Primary KPI | Secondary KPIs |
|-------|------------|----------------|
| Phase 1: Foundation | Sprint 1 DoD 100% complete | CI/CD green; zero critical security issues in schema |
| Phase 2: Core Product | App runs on real device with live CGM data | Dexcom + Libre both integrated; clinic portal renders patient list |
| Phase 3: Intelligence | ≥75% glucose forecast accuracy (1-hr horizon) | ≥1 personal rule/user/week; insights rated useful by pilot user |
| Phase 4: Pilot | NPS ≥ 40 across ≥5 pilot users | Churn <20%/month; <5 P1 bugs/week; regulatory audit passed |
| Phase 5: Enterprise | 2 clinic contracts signed | 100+ MAU; insurance meeting held; app store approved |

---

## 2. Phase Overview

```
PHASE 1: FOUNDATION          PHASE 2: CORE PRODUCT        PHASE 3: INTELLIGENCE
Weeks 1–6 (Sprints 1–3)      Weeks 7–14 (Sprints 4–7)     Weeks 15–22 (Sprints 8–11)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Scaffold, specs, schemas      App + API feature-complete    ML models live, insights feed,
compliance baseline           CGM + wearable connected      predictive alerts, cohort engine

PHASE 4: PILOT & HARDENING   PHASE 5: ENTERPRISE & SCALE
Weeks 23–30 (Sprints 12–15)  Weeks 31–52 (Sprints 16–26)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Real users, feedback loops,   Clinic partnerships, insurance
hardening, app store prep     go-to-market, regulatory cert
```

**Total to pilot-live: 30 weeks (~7 months)**  
**Total to enterprise beta: 52 weeks (1 year)**

---

## 3. Phase 1: Foundation (Weeks 1–6)

### Duration
3 sprints × 2 weeks = 6 weeks

### Objectives
- All agents have working environments and agreed specs
- Repo is live with CI/CD
- Database schema final and migrated
- Backend API scaffold serving all planned endpoints (stubs acceptable)
- Dexcom OAuth integration working end-to-end
- Wearable connector interface typed and agreed
- Compliance baseline documented; PHI security requirements written
- UX wireframes for patient app and clinic portal drafted
- ML service scaffold running; spike detector v0 implemented and tested

### Dependencies Before Phase 1 Can Start
- Team agents recruited and activated ✅ (per TEAM-PROPOSAL.md)
- Founder decisions locked ✅ (per DISCOVERY.md §6)
- GitHub org / repo access granted
- AWS account provisioned (or chosen cloud provider)
- Dexcom Sandbox developer credentials obtained

---

### Sprint 1 — Days 1–14 — "Scaffold & Specs"

**Theme:** Lay the foundations. No user-facing features yet. Speed over perfection.

**Owner: Engineer**
- [ ] Create monorepo structure (`/apps/mobile`, `/apps/clinic-portal`, `/services/api`, `/services/ml-service`, `/services/connector-service`, `/packages/shared-types`, `/packages/db`, `/infra/terraform`)
- [ ] Node.js + Fastify API scaffold with JWT middleware
- [ ] Auth endpoints: `POST /auth/register`, `POST /auth/login`, `POST /auth/refresh`, `DELETE /auth/logout`
- [ ] Stub endpoints for all log routes (glucose, insulin, food, activity, sleep, wearable)
- [ ] Docker Compose: Postgres + TimescaleDB + API + ML service
- [ ] GitHub Actions: lint + typecheck + test on every PR
- [ ] `.env.example` with all required vars documented
- [ ] Dexcom Clarity API OAuth2 flow: `GET /cgm/dexcom/auth`, callback handler, token storage
- [ ] Dexcom sync job: pull readings → write to `glucose_readings`

**Owner: Data Architect**
- [ ] Full Prisma schema (all models from TEAM-PROPOSAL.md §3)
- [ ] `prisma migrate dev` succeeds; seed script for T1 and T2 test users
- [ ] `WearableConnector` and `WearableReading` TypeScript interface in `shared-types`
- [ ] Anonymisation pipeline design doc at `/workspace/docs/ANONYMISATION.md`
- [ ] Align schema field names with ML feature vector schema (Day 3 sync with ML)

**Owner: ML Specialist**
- [ ] Python FastAPI scaffold (`/services/ml-service/`)
- [ ] `spike_detector.py` v0: Savitzky-Golay smooth → ROC → spike labelling
- [ ] Unit tests: flat baseline, spike, double-spike, noisy data (target: precision ≥ 0.85, recall ≥ 0.80)
- [ ] ML feature vector schema agreed with Data Architect
- [ ] Stub routes: `GET /insights/{userId}/latest`, `GET /patterns/{userId}/food`, `GET /predictions/{userId}/glucose`
- [ ] Synthetic 30-day evaluation notebook

**Owner: UX Designer**
- [ ] User type profiles doc: T1, T2 (no insulin), T2 (insulin), Gestational → `/workspace/docs/USER-PROFILES.md`
- [ ] Patient app wireframes: Onboarding, Home Dashboard, Log Screen, Insights, Settings → `/workspace/design/patient-app/`
- [ ] Clinic portal wireframes: Patient List, Patient Detail, Alerts → `/workspace/design/clinic-portal/`
- [ ] Feature gating matrix (diabetes type × feature) committed

**Owner: Regulatory**
- [ ] Regulatory baseline doc (FDA SaMD classification, MHRA DTAC, HIPAA/UK-GDPR checklist) → `/workspace/docs/REGULATORY-BASELINE.md`
- [ ] PHI security requirements → `/workspace/docs/SECURITY-REQUIREMENTS.md` (delivered to Engineer + Data Architect by Day 4)
- [ ] Consent flow specification → `/workspace/docs/CONSENT-FLOWS.md`
- [ ] Draft onboarding and insights-screen disclaimers → `/workspace/docs/DISCLAIMERS.md`
- [ ] Compliance decision log started → `/workspace/docs/COMPLIANCE-LOG.md`

**Done-When:** All items above checked. CI green on `main`. Dexcom sandbox data appears in local DB.

---

### Sprint 2 — Days 15–28 — "Data Flows"

**Theme:** Make data move. Get real data into the database through real interfaces.

**Owner: Engineer**
- [ ] Freestyle Libre API integration (`connector-service`) — OAuth2 + sync job (mirrors Dexcom structure)
- [ ] All log endpoints fully implemented (not stubs): validate input, write to DB, return 201
- [ ] Research consent endpoint: `POST /consent/research`, `DELETE /consent/research` (updates `User.researchConsent`)
- [ ] Audit log table + middleware: every write to glucose/insulin/food emits `AuditEvent`
- [ ] Rate limiting per-user (100 req/min)
- [ ] `GET /wearable/status` endpoint returning active connections
- [ ] Integration tests: test T1 user logs insulin + food + gets glucose readings back

**Owner: Data Architect**
- [ ] Anonymisation pipeline v0: cron job that exports consented users' data to anonymised JSON-LD
- [ ] HMAC pseudonymisation of userId in exports
- [ ] Field stripping (email, notes, device IDs)
- [ ] Audit log: `AnonymisedDataExport` record per run
- [ ] TimescaleDB hypertable for `GlucoseReading` (performance for time-range queries)
- [ ] DB indexing review: ensure all userId+timestamp indexes created

**Owner: ML Specialist**
- [ ] Wire spike detector to real DB data (via SQLAlchemy data_loader)
- [ ] Feature builder: `build_feature_vector(userId, window_start, window_end)` using Prisma schema fields
- [ ] Pattern engine stub v0: frequency-based food-glucose correlation (count food-then-spike sequences)
- [ ] `GET /patterns/{userId}/food` returns top-3 food-spike associations (based on spike detector output)

**Owner: UX Designer**
- [ ] Onboarding flow detailed (screen-by-screen): diabetes type selection → insulin regimen → CGM setup → wearable setup → consent screen
- [ ] Log screen detailed forms: insulin (type, units, brand, time, notes), food (description, carbs, GI, portion, link to insulin), activity, sleep
- [ ] Dashboard component specs: glucose ring, timeline, insight card
- [ ] First usability review with CEO (async: share wireframes, collect feedback)

**Owner: Regulatory**
- [ ] Draft Terms & Conditions v0 (plain English, covers: data use, no medical advice, liability, jurisdiction UK+US) → `/workspace/docs/TERMS-v0.md`
- [ ] Draft Privacy Policy v0 (GDPR + HIPAA aligned) → `/workspace/docs/PRIVACY-POLICY-v0.md`
- [ ] Minor safeguard protocol: document age-gating flow for <18 users (flag for v1.1, spec written now)
- [ ] Data breach response protocol → `/workspace/docs/BREACH-RESPONSE.md`

**Done-When:** Real Dexcom + Libre data flows into DB. All log endpoints return correct responses. Anonymisation job runs on test data. T&Cs and Privacy Policy drafted.

---

### Sprint 3 — Days 29–42 — "App Shell & Integration Hardening"

**Theme:** Put a UI on it. First time the app looks like an app.

**Owner: Engineer**
- [ ] React Native mobile app shell: navigation structure, auth screens (login/register), bottom tab bar (Home, Log, Insights, Settings)
- [ ] Onboarding flow screens implemented from UX wireframes
- [ ] Consent screen with Research opt-in — connected to `/consent/research` endpoint
- [ ] Home dashboard screen: static layout with placeholder data
- [ ] Settings screen: profile, diabetes type, integrations panel (CGM connections list)
- [ ] CGM connect flow (in-app Dexcom + Libre OAuth)
- [ ] API client library (typed, handles JWT refresh, error handling)

**Owner: Data Architect**
- [ ] Apple Health connector spec (iOS HealthKit bridge) — interface doc + data type mapping
- [ ] Garmin Connect API research doc: auth type, available data types, rate limits
- [ ] Whoop API research doc: same
- [ ] Connector registry: `connectors.registry.ts` lists all planned connectors with status (planned/partial/live)

**Owner: ML Specialist**
- [ ] Food-glucose lag analysis: for each food-spike pair, compute time-from-meal-to-spike-onset
- [ ] Activity-glucose impact: detect post-exercise glucose drops (ROC < -2 mg/dL/min within 2hr of activity)
- [ ] Correlation engine v0: Pearson correlation per user: sleep_quality ↔ morning_glucose_variance
- [ ] `GET /insights/{userId}/latest` returns real data: top spike patterns, food associations, activity impacts

**Owner: UX Designer**
- [ ] Insulin log: bolus dose calculator UX (T1/T2-insulin only) — enter carbs, get suggested dose based on sensitivity factor
- [ ] Insights screen: ranked rule cards (personal rules list), each with confidence badge and "why" expand
- [ ] Clinic portal: patient detail view with 30-day glucose chart component spec
- [ ] Design system basics: colour palette, typography, spacing tokens → `/workspace/design/design-system.md`

**Owner: Regulatory**
- [ ] Consent screen copy reviewed and approved (plain English, meets GDPR requirements)
- [ ] T&Cs v0 reviewed — legal language check for UK + US jurisdictions
- [ ] Privacy Policy v0 reviewed — data processing activities mapped
- [ ] Compliance decision log: document audit log design, anonymisation approach, token storage decisions

**Done-When:** App shell installs on iOS simulator. Onboarding + consent flow navigable. API client authenticated. Insights endpoint returns real data for test user with 30-day synthetic glucose history.

---

## 4. Phase 2: Core Product (Weeks 7–14)

### Duration
4 sprints × 2 weeks = 8 weeks

### Objectives
- Patient app feature-complete for MVP use case (log, view, basic insights)
- CGM data live on dashboard in real-time
- Clinic portal usable by a real clinician (patient list, patient detail, alerts)
- Wearable connectors: Apple Health live, Whoop and Garmin in progress
- Spike detection integrated into app notifications
- T&Cs and Privacy Policy published
- App ready for internal testing by real pilot users (Seb's contacts)

### Dependencies
- Phase 1 complete (scaffold, schema, specs all agreed)
- Freestyle Libre API dev credentials
- Apple developer account for HealthKit access
- Whoop developer account registered
- Pilot user contacts from Seb available

---

### Sprint 4 — Days 43–56 — "Dashboard & Live Data"

**Theme:** The app shows your glucose. For real.

**Owner: Engineer**
- [ ] Home dashboard: live glucose ring (current reading, time-in-range ring for today)
- [ ] 7-day glucose chart (Recharts or Victory Native)
- [ ] Real-time CGM sync: WebSocket connection to API → push new glucose readings to app
- [ ] Today's events timeline: chronological list of glucose, insulin, food, activity entries
- [ ] Insulin log screen: connected to `POST /insulin`
- [ ] Food log screen: manual entry form connected to `POST /food`
- [ ] Activity log screen: connected to `POST /activity`
- [ ] Sleep log screen: connected to `POST /sleep`
- [ ] Offline queue: log entries queued in AsyncStorage when offline, synced on reconnect

**Owner: Data Architect**
- [ ] TimescaleDB continuous aggregate for time-in-range: materialized view over `glucose_readings` (computed hourly)
- [ ] Apple Health HealthKit connector implementation (iOS only): steps, sleep, HRV, heart rate, active energy
- [ ] HealthKit permissions request flow (iOS health permissions UI)
- [ ] `WearableReading` bulk insert from Apple Health (last 7 days on first sync, incremental thereafter)

**Owner: ML Specialist**
- [ ] Wire predictive model stub: Prophet model trained on test user's 30-day glucose history → 4-hour forecast
- [ ] `GET /predictions/{userId}/glucose?horizon=1h|2h|4h` returns forecast with confidence interval
- [ ] Spike alert pre-computation: for each user, compute whether a spike is predicted in next 90 min → flag in DB
- [ ] `PersonalRule` auto-generation: if food-spike association seen ≥5 times → create/update rule in DB

**Owner: UX Designer**
- [ ] 30-day and 90-day trend view designs
- [ ] Notification design: predictive spike alert, milestone alert, weekly summary card
- [ ] Regime planner screen (MVP): day view with suggested meal/insulin/activity times, AI suggestions panel
- [ ] Accessibility audit of all screens designed so far (colour contrast, font sizes, tap targets)

**Owner: Regulatory**
- [ ] T&Cs v1 published to `/workspace/docs/TERMS-v1.md` (final, sign-off by CEO)
- [ ] Privacy Policy v1 published to `/workspace/docs/PRIVACY-POLICY-v1.md`
- [ ] Data Processing Agreement template (for clinic partnerships) → `/workspace/docs/DPA-TEMPLATE.md`
- [ ] Notification content review: ensure spike alerts are framed as suggestions, not commands (language review of all push notification copy)

**Done-When:** Real CGM data visible on dashboard. Log forms save to DB. Apple Health data syncing. Spike predictions running. T&Cs and Privacy Policy v1 finalised.

---

### Sprint 5 — Days 57–70 — "Insights & Clinic Portal"

**Theme:** The app tells you something useful. The clinic portal exists.

**Owner: Engineer**
- [ ] Insights screen: fetch `/insights/{userId}/latest`, render personal rules as cards
- [ ] Insight card component: rule text, confidence badge, "Why?" expand (shows supporting evidence: "Seen 8 times in last 30 days")
- [ ] Weekly summary notification (push + in-app)
- [ ] Clinic portal web app (React): patient list with last glucose, 7-day TIR%, last sync timestamp
- [ ] Clinic auth: separate `clinician` user role; JWT scoped to their patient cohort
- [ ] Patient detail view in clinic portal: 30-day glucose chart, insulin/food log table, AI insights panel

**Owner: Data Architect**
- [ ] Whoop API connector: OAuth2, pull recovery/strain/sleep/HRV data
- [ ] Garmin Connect API connector: OAuth1, pull steps/activity/sleep
- [ ] Connector health monitoring: log sync errors, expose `/wearable/status` with last-sync-at and error state
- [ ] Clinician access model: clinic users can read (not write) patient data; scoped by assigned patients list

**Owner: ML Specialist**
- [ ] Pattern engine v1: food-glucose lag personalisation (per-user average lag time per food category)
- [ ] Regime engine stub: suggest optimal meal times based on user's historical time-in-range by time-of-day
- [ ] `GET /regime/{userId}/suggest` returns day plan: suggested breakfast/lunch/dinner windows + activity suggestion
- [ ] Insights ranking: actionability × impact × confidence → top-5 insights per user

**Owner: UX Designer**
- [ ] Clinic portal: alert view (patients outside range in last 24h), clinician notes field on patient detail
- [ ] Data export screen (patient app): export 30-day report as PDF / CSV
- [ ] Regime planner: interactive day view — user can accept/reject AI suggestions, modify times
- [ ] Onboarding tutorial overlay (first-time user highlights for each screen)

**Owner: Regulatory**
- [ ] Clinician access audit requirements: every clinician read of patient data logged
- [ ] Clinician onboarding flow review: consent language for patients sharing data with clinic
- [ ] DTAC assessment checklist progress update (UK Digital Technology Assessment Criteria)
- [ ] FDA SaMD pre-determination: confirm disclaimer-only launch does not trigger 510(k) pre-market notification (formal written opinion, document in compliance log)

**Done-When:** Insights screen populated with real personal rules. Clinic portal accessible, shows patient list with live data. PDF export working. FDA/DTAC opinion documented.

---

### Sprint 6 — Days 71–84 — "Wearables, Alerts & Polish"

**Theme:** Everything connected. Notifications working. UX polished.

**Owner: Engineer**
- [ ] Push notifications: APNs (iOS) + FCM (Android) integration
- [ ] Predictive spike alert: when ML flags spike in 90 min → send push notification ("Your glucose may rise in ~90 min—consider a 10-minute walk or check your last meal")
- [ ] Hypo alert: when glucose predicted to drop below target → push notification
- [ ] Wearable connection UI: settings screen lists all connectors with status, connect/disconnect flow
- [ ] In-app Whoop + Garmin OAuth flows
- [ ] Apple Health on-device sync for Android: Google Fit connector (steps, sleep)
- [ ] Error states: handle CGM sync failure gracefully (banner, retry button)

**Owner: Data Architect**
- [ ] Google Fit connector (Android): steps, sleep, heart rate
- [ ] Wearable data quality checks: flag implausible values (HRV > 200ms, steps > 30k in 1hr)
- [ ] Research export v1: full pipeline live, consented users' anonymised data exportable
- [ ] `WearableReading` → feature builder integration: ML feature vector now includes HRV, sleep quality from wearables when available

**Owner: ML Specialist**
- [ ] LSTM forecaster v0: trained on synthetic 60-day multi-user dataset, replaces Prophet stub for users with >14 days of data
- [ ] Bayesian insulin sensitivity estimation: per-user ISF updated as new insulin+glucose pairs accumulate
- [ ] Cohort benchmarking stub: "Users with similar profile achieve X% TIR — you're at Y%"
- [ ] A/B testing framework stub: log when regime suggestion was shown vs. accepted/rejected

**Owner: UX Designer**
- [ ] Notification preference screen: which alerts user wants, quiet hours, frequency limits
- [ ] Milestone achievement screen: "First week with 70%+ TIR — great work" animation
- [ ] Empty states for all screens (no glucose data yet, no insights yet, etc.)
- [ ] App icon, splash screen, brand assets → `/workspace/design/brand/`

**Owner: Regulatory**
- [ ] Push notification language review: all alert copy reviewed, confirmed framed as suggestions
- [ ] Wearable data consent: does HealthKit/Whoop/Garmin integration require additional user disclosure? Document answer.
- [ ] Security penetration test plan: spec for pen test before pilot launch → `/workspace/docs/PENTEST-PLAN.md`

**Done-When:** Push alerts firing. All three wearable connectors (Apple Health, Whoop, Garmin) returning data. LSTM forecaster live for users with sufficient data. Research export pipeline live.

---

### Sprint 7 — Days 85–98 — "Pre-Pilot Hardening"

**Theme:** Make it solid. No surprises when real users arrive.

**Owner: Engineer**
- [ ] End-to-end test suite: full user journey (register → onboard → CGM connect → log → view insights → receive alert)
- [ ] Performance: API p95 latency < 200ms for all read endpoints
- [ ] Hosting: AWS production environment provisioned (RDS, ECS, CloudFront, S3, Secrets Manager)
- [ ] HTTPS everywhere, TLS 1.3, HSTS headers
- [ ] Database backup: automated daily snapshots, 30-day retention
- [ ] Monitoring: CloudWatch alarms for API error rate >1%, p99 latency >500ms

**Owner: Data Architect**
- [ ] DB encryption at rest confirmed (AWS RDS encryption enabled, `cgmAuthToken` + wearable `authData` encrypted at application layer with AES-256)
- [ ] Key rotation procedure documented
- [ ] Anonymisation pipeline: production run against staging data — verify no PII leaks
- [ ] Data deletion flow: `DELETE /user/me` → hard delete all PHI within 30 days (scheduler)

**Owner: ML Specialist**
- [ ] Model evaluation on real synthetic data: spike detector precision/recall, forecast RMSE report
- [ ] Insight quality review: manual review of 20 generated insights across test users — flag any hallucinated or dangerous recommendations
- [ ] Rate limiting on ML inference: queue requests, max 1 inference job per user per 5 min
- [ ] Fallback logic: if model has insufficient data (<7 days) → suppress predictions, show "Building your profile..." state

**Owner: UX Designer**
- [ ] Pilot user onboarding guide doc (how to set up the app, what to expect) → `/workspace/docs/PILOT-ONBOARDING.md`
- [ ] In-app feedback button: simple 1-5 star + free text → `POST /feedback`
- [ ] Bug report shortcut (shake to report) with screenshot attach
- [ ] Final UX review: accessibility pass, dark mode check, RTL readiness assessment

**Owner: Regulatory**
- [ ] Pen test: conduct basic security review (or schedule with external tester); document findings → `/workspace/docs/SECURITY-AUDIT-1.md`
- [ ] Pilot user consent form: separate from app T&Cs — acknowledges beta software, invites feedback, covers data use during pilot → `/workspace/docs/PILOT-CONSENT-FORM.md`
- [ ] Incident response runbook (what to do if user reports a wrong prediction or adverse experience) → `/workspace/docs/INCIDENT-RESPONSE.md`
- [ ] Compliance readiness sign-off for pilot launch: Regulatory signs `/workspace/docs/PILOT-COMPLIANCE-SIGN-OFF.md`

**Done-When:** Production environment live. All e2e tests green. Security audit complete. Pilot consent form drafted. Regulatory sign-off for pilot granted. App builds installable on real iOS + Android devices.

---

## 5. Phase 3: Intelligence Layer (Weeks 15–22)

### Duration
4 sprints × 2 weeks = 8 weeks

### Objectives
- ML models running on real user data from pilot cohort
- Pattern recognition catching personally meaningful insights
- Regime engine producing useful day plans
- Cohort analytics layer operational
- App polished based on first pilot feedback
- Comparative analytics live ("users like you")
- Clinic portal showing AI-driven risk flags

### Dependencies
- Pilot users active (≥2 weeks of real data)
- Feedback from Sprint 7 pilot onboarding
- Sufficient training data in DB

---

### Sprint 8 — Days 99–112 — "Pilot Launch"

**Theme:** Real users. Real data. Real feedback.

**Owner: Engineer**
- [ ] Pilot user invitations: invite flow with unique code → `POST /invite/redeem`
- [ ] Admin panel (internal): user lookup, audit log viewer, force-sync CGM, impersonate user (for support)
- [ ] Feedback endpoint `POST /feedback` → saved to DB + Slack/email alert to CEO
- [ ] App version pinning: pilot users locked to specific build until sprint review
- [ ] Crash reporting: Sentry integration (mobile + API)

**Owner: Data Architect**
- [ ] Pilot data pipeline: daily export of pilot user data for ML training (anonymised, consented)
- [ ] Data quality dashboard (internal): per-user data completeness (% hours with CGM data, % meals logged, days active)

**Owner: ML Specialist**
- [ ] First real-data model run: retrain spike detector + pattern engine on pilot user data
- [ ] Evaluate: review generated insights with CEO — which are accurate? which are noise?
- [ ] Food-glucose personalisation: per-user GI response curves (does this user's glucose respond faster to white rice vs. brown rice?)
- [ ] Insulin timing model: for each user, optimal pre-bolus window (minutes before meal) based on their ISF and carb absorption speed

**Owner: UX Designer**
- [ ] Pilot user interviews (async): structured questions → `/workspace/docs/PILOT-FEEDBACK-SPRINT8.md`
- [ ] Friction map: which screens have most drop-off? (From usage analytics)
- [ ] Iterate: top 3 UX issues from pilot → redesign proposals

**Owner: Regulatory**
- [ ] Adverse event log started: any pilot user who reports confusion from an alert or insight → logged in `/workspace/docs/ADVERSE-EVENTS.md`
- [ ] Weekly compliance check-in with CEO: review any incidents, update compliance log

**Done-When:** Pilot users active. First real-data ML run complete. Feedback collected. No unresolved P0 incidents.

---

### Sprint 9 — Days 113–126 — "Pattern Intelligence"

**Theme:** The app now knows your body.

**Owner: Engineer**
- [ ] Pattern detail screen: click a personal rule → see supporting evidence (chart of all events that generated this rule)
- [ ] Regime planner: interactive timeline, accept/modify AI suggestions, save as active regime
- [ ] Push: "Your regime for today" morning notification with day plan
- [ ] Insulin calculator screen (T1/T2-insulin): enter planned carbs → suggested dose based on ISF + current glucose
- [ ] 90-day trend view

**Owner: Data Architect**
- [ ] Cohort segmentation: anonymised user buckets (age_decade, diabetes_type, country, avg_TIR_band) for comparative analytics
- [ ] Cohort statistics: compute per-bucket: mean TIR%, mean HbA1c-estimate, most common patterns
- [ ] `GET /cohort/{userId}/benchmark` endpoint: returns user's percentile in their cohort for TIR, stability, pattern count

**Owner: ML Specialist**
- [ ] Comparative analytics engine: "Users in your profile bucket average X% TIR — you're at Y%"
- [ ] Stress-glucose correlation: if user has HRV data (Whoop/Garmin), detect HRV dip → glucose instability lag
- [ ] Pattern confidence decay: personal rules lose confidence if not confirmed in last 30 days → auto-deactivate stale rules
- [ ] Multi-factor spike attribution: regression to attribute spike magnitude to (food, insulin_timing, stress_proxy, sleep_quality)

**Owner: UX Designer**
- [ ] Cohort benchmarking card on dashboard: "You're in the top 30% of users like you for time-in-range"
- [ ] Pattern evidence screen (supporting the detail screen above)
- [ ] "Why this suggestion?" explainer panel on regime planner
- [ ] Sprint 8 UX fixes implemented

**Owner: Regulatory**
- [ ] Cohort analytics consent review: confirm anonymised cohort benchmarking complies with consent model (users consented to research opt-in, comparative benchmarking is covered — document the analysis)
- [ ] Explainability audit: review all "why" copy in ML explanations — confirm no language constitutes medical advice

**Done-When:** Pattern detail screen live. Cohort benchmarking surfaced in app. Stress-glucose correlation running on Whoop/Garmin users. Explainability audit passed.

---

### Sprint 10 — Days 127–140 — "Predictive Alerts & Regime Engine"

**Theme:** The app acts before problems happen.

**Owner: Engineer**
- [ ] Predictive alert delivery: spike alert and hypo alert push notifications with action suggestions (e.g. "10-min walk" or "4g fast carbs")
- [ ] Alert snooze: user can snooze an alert type for 24h
- [ ] Clinic portal: AI risk flags for patients (predicted hypo in next 2h → amber flag on patient list)
- [ ] Clinic portal: clinician notes saved per patient, timestamped
- [ ] Data export: PDF report for doctor sharing (30-day summary with charts, personal rules, regime adherence)

**Owner: Data Architect**
- [ ] Clinic cohort pipeline: aggregate TIR%, risk flags, adherence for all patients in a clinic's cohort → clinic dashboard feed
- [ ] Regime adherence tracking: compare user's actual meal/activity timing to active regime → compute adherence score

**Owner: ML Specialist**
- [ ] LSTM v1: full training on real multi-user data, per-user fine-tuning, RMSE target: <15 mg/dL at 1-hr horizon
- [ ] Regime optimisation engine v0: multi-armed bandit suggesting small regime variations → track glucose outcome
- [ ] Alert suppression logic: suppress spike alert if user already administered corrective action (detected from insulin log)

**Owner: UX Designer**
- [ ] Alert history screen: log of all past alerts, whether user acted on them, glucose outcome
- [ ] Regime adherence dashboard: weekly view of how closely user followed their regime, with outcome correlation
- [ ] Clinic portal: alert flags design, clinician note-taking UX

**Owner: Regulatory**
- [ ] Alert language final review: all predictive alert copy signed off (no imperative commands, always suggestions)
- [ ] Insulin calculator safeguards: confirm the calculator UI has disclaimer ("Suggested dose only — confirm with your care team")
- [ ] Clinic portal data access review: confirm clinician data access model meets HIPAA minimum necessary standard

**Done-When:** Predictive alerts live and firing accurately. Clinic portal shows risk flags. PDF export available. LSTM v1 RMSE ≤15 mg/dL.

---

### Sprint 11 — Days 141–154 — "Intelligence Hardening & App Store Prep"

**Theme:** Prove the intelligence works. Prepare to ship publicly.

**Owner: Engineer**
- [ ] App store assets: App Store screenshots (5+ for iOS), Google Play screenshots, feature graphic, app description copy
- [ ] App Store submission checklist completed (privacy nutrition labels, health category declaration)
- [ ] Deep link support: regime alert → opens regime planner at correct day
- [ ] React Native upgrade + dependency audit (no deprecated packages)
- [ ] Load test: simulate 100 concurrent users — API holds under load (p99 < 500ms)

**Owner: Data Architect**
- [ ] Data retention automation: scheduled job to purge deleted user data after 30 days
- [ ] Backup recovery test: restore DB from snapshot, verify data integrity
- [ ] Anonymisation pipeline v2: run against full pilot dataset, independent review by Regulatory

**Owner: ML Specialist**
- [ ] Model performance report: spike detector, LSTM, pattern engine — precision/recall/RMSE across all pilot users → `/workspace/docs/ML-PERFORMANCE-REPORT-1.md`
- [ ] Model versioning: tag current models as v1.0, store training metadata (data range, hyperparameters)
- [ ] Retraining pipeline: automated weekly retraining job on new data, deploy if performance improves

**Owner: UX Designer**
- [ ] Final usability session with pilot users: structured test of full journey
- [ ] App Store screenshots and preview video spec
- [ ] Dark mode QA pass
- [ ] Accessibility: VoiceOver (iOS) and TalkBack (Android) — all interactive elements labelled

**Owner: Regulatory**
- [ ] App Store health app review: Apple and Google health app policies reviewed — confirm compliance
- [ ] Privacy nutrition labels: iOS privacy manifest completed (data types collected, purposes, linked to identity)
- [ ] GDPR-compliant cookie/tracking policy: no third-party analytics without consent
- [ ] Pilot debrief: compliance retrospective — any incidents? any near-misses? update compliance log

**Done-When:** App store submission ready. ML performance report complete. Load test passed. Privacy nutrition labels filed. Retraining pipeline automated.

---

## 6. Phase 4: Pilot & Hardening (Weeks 23–30)

### Duration
4 sprints × 2 weeks = 8 weeks

### Objectives
- 5–10 real volunteer pilot users active for ≥4 weeks each
- NPS ≥ 40
- Feedback loops integrated into sprint planning
- App submitted to App Store and Google Play (beta track)
- Clinic portal shared with at least 1 clinic partner candidate
- Regulatory compliance for disclaimer-only launch confirmed
- Insurance conversations initiated (early, exploratory)

### Dependencies
- Phase 3 complete
- Pilot users connected by Seb
- App Store developer accounts active
- At least 1 clinic contact identified for portal demo

---

### Sprint 12 — Days 155–168 — "Expand Pilot & Iterate"

- Onboard pilot users 3–10 (from Seb's network)
- Each pilot user given Pilot Consent Form, onboarding guide, feedback channel
- Prioritise top 5 UX friction points from Sprint 11 pilot feedback → implement fixes
- ML: analyse first cohort's data → identify top 3 insight accuracy gaps → fix in model
- Regulatory: adverse event review from first pilot cohort
- Engineer: crash rate < 0.1% target; fix all Sentry P1/P2 issues

### Sprint 13 — Days 169–182 — "App Store Beta Submission"

- Submit to Apple TestFlight (beta) and Google Play Internal Test track
- Resolve any App Store rejection feedback
- Beta users group: pilot users + 5-10 additional from waitlist
- Clinic portal: schedule first demo with clinic partner candidate
- Regulatory: complete Apple privacy manifest and Google Data Safety section

### Sprint 14 — Days 183–196 — "Clinic Portal Demo & Partnership Prep"

- Clinic portal: implement any demo feedback (first impression of the portal with a real clinician)
- Enterprise pitch materials: one-pager on what Diabetic AI gives clinics (time-in-range visibility, AI risk flags, patient engagement metrics) → `/workspace/docs/CLINIC-PITCH.md`
- Insurance conversation starter: one-pager on outcomes data (pilot TIR improvement, engagement) for insurer discussions → `/workspace/docs/INSURANCE-BRIEF.md`
- Regulatory: Data Processing Agreement finalised for clinic partnerships
- ML: Regime adherence vs. glucose outcome correlation — first evidence that regime following improves outcomes

### Sprint 15 — Days 197–210 — "Pilot Completion & Launch Readiness"

- Pilot retrospective: structured NPS survey, feedback synthesis, key learnings doc → `/workspace/docs/PILOT-RETROSPECTIVE.md`
- Launch criteria assessment: is NPS ≥ 40? <2% serious data errors? Regulatory sign-off secured?
- App Store: submit for public review (if launch criteria met)
- Go/No-go decision: CEO + Founder review — proceed to Phase 5 or extend pilot?
- If go: activate waiting list, prepare launch comms

**Done-When (Phase 4 exit):** NPS ≥ 40. App Store public submission approved or pending review. At least 1 clinic demo completed. Regulatory sign-off for public launch. Insurance brief drafted.

---

## 7. Phase 5: Enterprise & Scale (Weeks 31–52+)

### Duration
Ongoing. Planning horizon: 22 weeks (Sprints 16–26).

### Objectives
- 2+ clinic partnerships signed (paid or pilot contract)
- 100+ monthly active users
- Insurance company presentation completed
- Additional CGM integrations (Medtronic, Abbott Libre 3)
- Multi-language support (EN, DE, ES baseline)
- FDA/MHRA pre-submission filing initiated
- Subscription monetisation model live
- Expanded ML (cohort research, academic partnerships)

---

### Sprint 16–17 (Weeks 31–34): "Public Launch & Acquisition"

- App live on App Store and Google Play (public)
- Launch waitlist activation: email sequence, referral mechanism
- Product Hunt / diabetes community launch (r/diabetes, JDRF forums)
- Clinic partnership negotiations: term sheets with 1–2 clinics
- Engineer: performance optimisation for 100+ concurrent users
- ML: automated model retraining running weekly on growing dataset

### Sprint 18–19 (Weeks 35–38): "Enterprise Hardening"

- Clinic portal v2: multi-clinic support (clinic admin creates/manages clinician accounts)
- SSO for clinic portal (SAML/OIDC for NHS/hospital SSO systems)
- Enterprise billing: clinic subscription tiers (per-patient/month)
- Regulatory: engage FDA consultant for pre-submission inquiry meeting (US market)
- Regulatory: MHRA DTAC assessment submission (UK market)
- Data Architect: multi-tenant data isolation for clinic cohorts

### Sprint 20–21 (Weeks 39–42): "Intelligence Expansion"

- Medtronic CGM API integration
- Abbott Freestyle Libre 3 API integration
- Garmin + Whoop direct partnership outreach (deeper integration beyond public API)
- ML: cohort research pipeline — export anonymised dataset for academic partner analysis
- ML: barcode food scanning (camera → barcode → nutrition database lookup)
- UX: food barcode scan flow (camera permission, barcode reader, nutrition confirmation screen)

### Sprint 22–23 (Weeks 43–46): "Multi-Language & Markets"

- German (DE) localisation
- Spanish (ES) localisation
- UK NHS data standards: SNOMED CT coding for food/activity entries (clinic interoperability)
- HL7 FHIR export endpoint: `/export/fhir/{userId}` — interoperability with EHR systems
- Regulatory: GDPR transfer impact assessment for non-EU users

### Sprint 24–25 (Weeks 47–50): "Monetisation & Insurance"

- In-app subscription: freemium (basic logging free) + premium (full AI insights, regime planner) — £9.99/mo or £79.99/yr
- Clinic subscription billing live
- Insurance meeting: present outcomes data (TIR improvement, regime adherence, engagement) to 2 target insurers
- Revenue reporting dashboard (internal)
- ML: personalised A1C estimation model (estimated HbA1c from CGM TIR via published conversion formula, with disclaimer)

### Sprint 26 (Weeks 51–52): "Year 1 Retrospective & Year 2 Plan"

- Year 1 metrics report: MAU, NPS, TIR improvement across cohort, clinic partnerships, revenue
- FDA pre-submission meeting completed (or scheduled)
- MHRA DTAC outcome received
- Year 2 roadmap drafted (AR food capture, Vision Pro pilot, advanced RL regime engine, clinical trial design)

---

## 8. Technical Architecture Timeline

### Component Build Order

| Component | Phase | Sprint | Notes |
|-----------|-------|--------|-------|
| Monorepo scaffold + CI/CD | Phase 1 | S1 | Unblocks everything |
| PostgreSQL + TimescaleDB schema | Phase 1 | S1 | Foundation for all data |
| Auth system (JWT + refresh) | Phase 1 | S1 | Prerequisite for all endpoints |
| Backend API (all log endpoints) | Phase 1 | S2 | Feature-complete stubs in S1 |
| Dexcom CGM integration | Phase 1 | S1 | First CGM source |
| Freestyle Libre integration | Phase 1 | S2 | Second CGM source |
| Medtronic CGM | Phase 5 | S20 | Lower priority, add in scale phase |
| Abbott Libre 3 | Phase 5 | S20 | Newer device, target Phase 5 |
| React Native mobile shell | Phase 1 | S3 | Navigation + auth screens |
| Patient app feature-complete | Phase 2 | S4–S5 | Dashboard, logs, insights |
| Apple Health connector | Phase 2 | S4 | iOS HealthKit bridge |
| Whoop connector | Phase 2 | S5 | OAuth2 |
| Garmin connector | Phase 2 | S5 | OAuth1 |
| Google Fit connector | Phase 2 | S6 | Android |
| Push notifications (APNs + FCM) | Phase 2 | S6 | Required for alerts |
| Clinic portal web app | Phase 2 | S5 | React, clinician role |
| ML service scaffold | Phase 1 | S1 | Python FastAPI |
| Spike detector v0 | Phase 1 | S1 | Moving average ROC |
| Pattern engine v0 (frequency) | Phase 1 | S2 | Food-spike frequency |
| Prophet forecaster (stub) | Phase 2 | S4 | Replaced by LSTM in S6 |
| LSTM v0 (synthetic data) | Phase 2 | S6 | Trained on synthetic 60-day data |
| LSTM v1 (real data) | Phase 3 | S10 | Real multi-user training |
| Cohort segmentation + benchmarking | Phase 3 | S9 | Anonymised buckets |
| Regime optimisation (bandit) | Phase 3 | S10 | Regime suggestion + tracking |
| Research export pipeline | Phase 2 | S6 | Anonymised data for research |
| Barcode food scanner | Phase 5 | S20 | Camera → nutrition DB |
| AR/image food capture | Future | Year 2+ | Vision Pro / camera ML |
| HL7 FHIR export | Phase 5 | S22 | EHR interoperability |
| Multi-language support | Phase 5 | S22 | DE + ES baseline |
| Subscription billing | Phase 5 | S24 | Stripe integration |
| SSO for clinic portal | Phase 5 | S18 | SAML/OIDC |

### Architecture Evolution Summary

```
Week 1–6 (Phase 1):     Scaffold only. API stubs. Schema. No user-facing UI.
Week 7–14 (Phase 2):    Full patient app. Live CGM data. Clinic portal. Basic ML.
Week 15–22 (Phase 3):   Intelligence layer live. Predictions. Regime engine. Cohort.
Week 23–30 (Phase 4):   Hardened. App Store. Real users. 5–10 pilot.
Week 31–52 (Phase 5):   Clinic contracts. 100+ users. FDA process. Subscription.
```

---

## 9. Regulatory & Compliance Timeline

### Overview

We launch with disclaimers (not as a medical device) and pursue formal certification as the product matures and evidence accumulates. This is the recommended FDA/MHRA pathway for new health tech companies without pre-existing clinical evidence.

### Compliance Milestones

| Week | Action | Owner | Output |
|------|--------|-------|--------|
| W1 | Regulatory baseline doc started | Regulatory | `/workspace/docs/REGULATORY-BASELINE.md` |
| W1–2 | PHI security requirements written | Regulatory | `/workspace/docs/SECURITY-REQUIREMENTS.md` |
| W1–2 | Consent flow spec written | Regulatory | `/workspace/docs/CONSENT-FLOWS.md` |
| W1–2 | Draft disclaimers written | Regulatory | `/workspace/docs/DISCLAIMERS.md` |
| W1–2 | Compliance decision log started | Regulatory | `/workspace/docs/COMPLIANCE-LOG.md` |
| W3–4 | T&Cs v0 drafted | Regulatory | `/workspace/docs/TERMS-v0.md` |
| W3–4 | Privacy Policy v0 drafted | Regulatory | `/workspace/docs/PRIVACY-POLICY-v0.md` |
| W3–4 | Data breach response protocol | Regulatory | `/workspace/docs/BREACH-RESPONSE.md` |
| W5–6 | Consent screen copy approved | Regulatory | Included in app build |
| W7–8 | T&Cs v1 + Privacy Policy v1 published | Regulatory | Final legal docs |
| W7–8 | Data Processing Agreement template | Regulatory | `/workspace/docs/DPA-TEMPLATE.md` |
| W9–10 | DTAC checklist started (UK) | Regulatory | Progress update doc |
| W9–10 | FDA SaMD pre-determination documented | Regulatory | `/workspace/docs/COMPLIANCE-LOG.md` |
| W11–12 | Pen test plan + execution | Regulatory + Engineer | `/workspace/docs/SECURITY-AUDIT-1.md` |
| W11–12 | Pilot consent form drafted | Regulatory | `/workspace/docs/PILOT-CONSENT-FORM.md` |
| W11–12 | Incident response runbook | Regulatory | `/workspace/docs/INCIDENT-RESPONSE.md` |
| W11–12 | **Regulatory pilot sign-off** (Gate 1) | Regulatory | `/workspace/docs/PILOT-COMPLIANCE-SIGN-OFF.md` |
| W13–14 | App Store privacy manifest (iOS) | Regulatory + Engineer | Submitted with build |
| W15–22 | Adverse events log maintained | Regulatory | Updated weekly during pilot |
| W15–22 | Alert language final review | Regulatory | Signed off in S10 |
| W23–30 | Pilot retrospective compliance review | Regulatory | Part of pilot debrief |
| W31–34 | **Regulatory public launch sign-off** (Gate 2) | Regulatory | Based on pilot outcome |
| W35–38 | **FDA pre-submission inquiry meeting** (US) | Regulatory + CEO | External FDA consultant engaged |
| W35–38 | **MHRA DTAC submission** (UK) | Regulatory | Formal submission |
| W47–52 | FDA pre-submission meeting result | Regulatory | Determines 510(k) pathway |
| Year 2 | FDA 510(k) / CE marking process begins | Regulatory | If clinical claims pursued |

### Regulatory Gates (Must Pass Before Each Launch)

| Gate | When | What must be true before proceeding |
|------|------|--------------------------------------|
| **Gate 1: Pilot Launch** | Week 12 | Regulatory sign-off, pen test complete, disclaimers in app, consent flows live, T&Cs published, no unresolved P0 security issues |
| **Gate 2: Public App Store Launch** | Week 30–31 | Pilot NPS ≥ 40, NPS adverse event rate < 2%, App Store privacy labels filed, DTAC assessment in progress, FDA SaMD determination documented |
| **Gate 3: Clinic Contract Signing** | Week 35+ | DPA template finalised, clinician data access audit log live, HIPAA minimum necessary compliance documented |
| **Gate 4: Formal Certification** | Year 2+ | Clinical evidence from pilot, FDA pre-sub meeting complete, regulatory consultant engaged full-time |

---

## 10. Go-to-Market Plan

### User Acquisition Sequence

Per founder decision: **Clinics → Insurance → Direct-to-Consumer**

This is not just a sequencing preference — it's a risk management strategy. Clinics provide credibility and a captive user base. Insurance is a distribution superpower. Direct-to-consumer follows once those validate the product.

---

### Clinic Partnerships

**What we need ready before approaching clinics:**
- Clinic portal that a clinician can actually use (Sprint 5+)
- PDF export for doctor sharing (Sprint 10)
- DPA template (Sprint 7–8)
- At least 4 weeks of pilot data showing TIR improvement
- An NDA and partnership framework

**Timeline:**

| Week | Action |
|------|--------|
| W9–10 | CEO compiles list of target clinic partners (diabetes specialist clinics, NHS trusts, US endocrinology practices) |
| W12–14 | First clinic portal demo (informal, with Seb's contact if available) |
| W15–22 | Build clinic pitch deck with pilot outcomes data |
| W25–28 | Formal outreach to 5–10 target clinics: "We have X pilot users, this is what the portal shows, here's the outcome data" |
| W31–34 | Clinic partnership term sheet negotiations |
| W35–38 | First clinic contracts signed (target: 2) |
| W39+ | Clinic users onboarded; patient referral from clinic to app |

**Clinic value proposition:**
- Time-in-range visibility for entire patient cohort from one dashboard
- AI risk flags: patients approaching dangerous glucose territory
- Saves clinician time: 30-day patient summary pre-generated before appointment
- Patient engagement: clinic-referred users have higher retention than organic downloads

---

### Insurance Conversations

**What we need ready before insurance talks:**
- Outcomes data: does using Diabetic AI improve TIR? By how much?
- Engagement data: daily active users, regime adherence rates
- Cost model: if TIR improves by X%, what's the reduction in HbA1c complications?
- A compliance-reviewed brief document

**Timeline:**

| Week | Action |
|------|--------|
| W20–22 | Compile outcomes data from pilot (TIR before/after, A1C estimates, engagement) |
| W23–26 | Draft insurance brief with outcomes data → `/workspace/docs/INSURANCE-BRIEF.md` |
| W30–34 | CEO makes first introductions to 2 target insurers (UK: AXA Health, Bupa; US: UnitedHealth, Aetna) |
| W43–48 | Formal insurance meeting with outcomes deck |
| Year 2 | Insurance pilot programme: insurer subsidises app for diabetic policyholders |

---

### Pilot Users

**Source:** Seb will connect us with volunteer users for early testing.

**Target:** 5–10 users for the initial pilot cohort.

**Pilot user selection criteria:**
- Mix of Type 1 and Type 2 (insulin-using)
- Active CGM users preferred (Dexcom or Libre) — better data quality
- Comfortable with technology / beta software
- Willing to give structured feedback
- At least 4 weeks availability

**Timeline:**

| Week | Pilot Phase | Users | What They Test |
|------|-------------|-------|----------------|
| W12–14 | Alpha (1–3 users) | 1–3 | Onboarding, CGM sync, basic logging |
| W15–22 | Closed Beta (5–10 users) | 5–10 | Full app + early intelligence layer |
| W23–30 | Extended Pilot | 5–10 for ≥4 weeks | Full product, feedback for hardening |
| W30+ | TestFlight / Play Beta | Up to 100 | App store beta before public |
| W31+ | Public launch | Unlimited | Full product live |

---

### Public Launch Criteria

Before flipping from pilot to public:

| Criterion | Target |
|-----------|--------|
| Pilot NPS | ≥ 40 |
| Crash-free rate | ≥ 99.9% |
| Serious adverse events | 0 (or all investigated + resolved) |
| App Store review | Approved (or no blocking issues) |
| Regulatory sign-off | Gate 2 passed |
| CGM integrations live | Dexcom + Libre (minimum) |
| ML insights quality | CEO review: ≥80% of generated insights rated "accurate or useful" in pilot feedback |
| Data security | Pen test passed, no unresolved high/critical findings |

---

## 11. Risk Register

### Risk 1: Regulatory Misclassification

**Description:** Our product gets classified as a medical device (SaMD) by FDA or MHRA despite disclaimer-only positioning. This triggers pre-market review requirements we cannot satisfy before launch.

**Likelihood:** Medium  
**Impact:** Critical (stops launch)

**Mitigation:**
- Regulatory agent documents FDA SaMD pre-determination in Sprint 5 (Gate 1)
- No clinical claims in app copy or marketing ("insights" not "diagnosis or treatment")
- Disclaimers on every insights screen and onboarding
- Engage FDA-registered consultant before US market push (Sprint 18)

**Contingency:**
- If FDA issues informal feedback that we're SaMD: pause US launch, redirect to UK market only while 510(k) process begins
- UK MHRA has more flexible pathway for wellness apps; may be able to continue there

---

### Risk 2: CGM API Access Revoked or Restricted

**Description:** Dexcom or Abbott changes their API access policy, removes sandbox access, or restricts third-party OAuth. This breaks core data flow.

**Likelihood:** Medium  
**Impact:** High (degrades core feature)

**Mitigation:**
- Design connector service so every CGM is a replaceable module (no hardcoding)
- Maintain manual entry as a fully functional fallback path
- Begin direct partnership conversations with Dexcom + Libre early (as per founder decision)
- Monitor API deprecation notices; subscribe to developer newsletters

**Contingency:**
- If one CGM revokes: shift users to manual logging or alternative CGM brand
- If both revoke: manual logging only until partnerships formalised; use as urgency lever for partnership negotiations

---

### Risk 3: ML Insight Quality Below Threshold

**Description:** Pattern engine and predictive models generate insights that are inaccurate, generic, or misleading. Pilot users lose trust.

**Likelihood:** Medium  
**Impact:** High (trust damage, NPS crash)

**Mitigation:**
- Spike detector has precision/recall targets (≥0.85 / ≥0.80) before pilot
- ML agent conducts manual review of 20 insights per pilot sprint before surfacing to users
- Confidence scoring suppresses low-confidence insights
- Minimum data threshold: no insights until 7+ days of data
- Fallback text: "We're still learning your patterns — check back in a few days"

**Contingency:**
- If NPS below 30 after Sprint 8 pilot: pause intelligence features, revert to simple spike detection + logging only while models retrained
- Engage external ML consultant for model review if in-house models chronically underperform

---

### Risk 4: Data Security Breach

**Description:** PHI (glucose readings, insulin data, user identity) is compromised via a database breach, API vulnerability, or token theft.

**Likelihood:** Low-Medium  
**Impact:** Catastrophic (legal liability, GDPR fines, product death)

**Mitigation:**
- AES-256 encryption at rest for all PHI
- TLS 1.3 mandatory
- Pen test before pilot launch (Gate 1)
- Audit logs for all PHI access
- No plain-text storage of CGM tokens (encrypted at application layer)
- AWS Secrets Manager for all credentials

**Contingency:**
- Breach response runbook in place before pilot (Sprint 7)
- GDPR: 72-hour notification to ICO; notify affected users within 30 days
- CEO takes public accountability; engage external security firm for forensic review
- Suspend affected services until patched

---

### Risk 5: Pilot User Dropout or Insufficient Feedback

**Description:** Pilot users disengage, fail to log consistently, or provide minimal structured feedback. We can't validate the ML or gather meaningful NPS data.

**Likelihood:** Medium  
**Impact:** Medium (delays validation, weakens confidence for public launch)

**Mitigation:**
- Pilot users pre-screened for willingness and availability
- Onboarding guide and dedicated feedback channel (Seb as shepherd)
- CEO does async check-in with each pilot user at Week 2 and Week 4
- Short structured survey (5 questions, 2 min) rather than open-ended feedback

**Contingency:**
- If fewer than 5 active pilots: expand outreach; Seb identified as connector
- If data quality low: offer supported sessions (CEO or Seb helps user configure CGM sync, logs first entries together)
- Extend pilot phase by 2 sprints if needed; do not rush to public launch

---

### Risk 6: Key Agent Unavailability

**Description:** An agent (Engineer, ML, Regulatory) is unable to complete their work for an extended period, blocking downstream phases.

**Likelihood:** Low  
**Impact:** High (direct path blocks)

**Mitigation:**
- All specs and designs documented in `/workspace/docs/` — knowledge is not in agent heads
- CEO can redirect workload across agents for short-term gaps
- Data Architect and Engineer have overlapping skills; ML and Data Architect overlap on data pipeline

**Contingency:**
- Spawn a replacement agent with relevant docs as context
- Prioritise the most-blocking work; defer non-critical features
- CEO escalates to Founder if timeline impact > 2 weeks

---

### Risk 7: App Store Rejection

**Description:** Apple or Google rejects the app due to health claims, privacy policy gaps, or medical device classification concerns.

**Likelihood:** Low-Medium  
**Impact:** Medium (delays public launch by weeks)

**Mitigation:**
- App Store policies reviewed by Regulatory in Sprint 11
- Privacy nutrition labels filed correctly
- No diagnostic or treatment claims in app copy
- "Health & Fitness" category, not "Medical"
- Test with TestFlight before public submission

**Contingency:**
- Respond to rejection within 48h with targeted fixes
- If rejected for device classification: update copy, remove any language that could be construed as clinical
- CEO escalates to App Store Review Board (formal appeal process) if rejection is unjustified

---

## 12. Full Sprint Table

| Sprint | Weeks | Theme | Key Deliverables | Owner Agents | Dependencies |
|--------|-------|-------|-----------------|--------------|--------------|
| **S1** | W1–2 | Scaffold & Specs | Monorepo, API scaffold + auth, Dexcom OAuth, Prisma schema + migrations, ML scaffold + spike detector v0, UX user profiles + wireframes, Regulatory baseline | All | Team recruited, AWS account, Dexcom sandbox creds |
| **S2** | W3–4 | Data Flows | Libre integration, all log endpoints live, audit log, anonymisation pipeline v0, T&Cs v0, Privacy Policy v0 | All | S1 complete, Libre dev credentials |
| **S3** | W5–6 | App Shell | RN mobile app shell + onboarding + consent screen, Apple Health connector spec, wearable registry, Activity-glucose impact model, CGM connect flow | Engineer, Data Arch, ML, UX, Reg | S2 complete |
| **S4** | W7–8 | Dashboard & Live Data | Live glucose dashboard, 7-day chart, real-time CGM sync, all log screens, TimescaleDB aggregates, Apple Health HealthKit connector, T&Cs v1 | Engineer, Data Arch, ML, UX, Reg | S3 complete, Apple dev account, HealthKit access |
| **S5** | W9–10 | Insights & Clinic Portal | Insights screen + personal rule cards, Clinic portal (patient list + detail), Whoop + Garmin connectors, Pattern engine v1, Regime suggestion stub | All | S4 complete, Whoop + Garmin dev accounts |
| **S6** | W11–12 | Wearables, Alerts & Polish | Push notifications, predictive spike + hypo alerts, Google Fit connector, LSTM v0, alert notification UX, brand assets, pen test plan | Engineer, Data Arch, ML, UX, Reg | S5 complete, APNs + FCM configured |
| **S7** | W13–14 | Pre-Pilot Hardening | E2E test suite, production AWS environment, DB encryption confirmed, load test, pilot consent form, incident runbook, Regulatory pilot sign-off (Gate 1) | All | S6 complete, pen test executed |
| **S8** | W15–16 | Pilot Launch | Pilot user invites, admin panel, crash reporting (Sentry), first real-data ML run, feedback collection | Engineer, Data Arch, ML, UX, Reg | Gate 1 passed, pilot users confirmed by Seb |
| **S9** | W17–18 | Pattern Intelligence | Pattern detail screen, regime planner interactive, cohort segmentation, comparative analytics engine, stress-glucose correlation | Engineer, Data Arch, ML, UX, Reg | S8 complete, ≥2 weeks pilot data |
| **S10** | W19–20 | Predictive Alerts & Regime | Predictive alert delivery, clinic risk flags, LSTM v1 (real data, RMSE ≤15), regime optimisation bandit, clinic portal clinician notes, PDF export | All | S9 complete, multi-user real training data |
| **S11** | W21–22 | Intelligence Hardening & App Store Prep | App Store assets, load test (100 concurrent), ML performance report v1, retraining pipeline, accessibility QA, iOS privacy manifest | All | S10 complete |
| **S12** | W23–24 | Expand Pilot & Iterate | Onboard pilot users 3–10, top 5 UX fixes from pilot feedback, insight accuracy improvements, adverse event review | Engineer, ML, UX, Reg | S11 complete, Seb provides additional pilot contacts |
| **S13** | W25–26 | App Store Beta Submission | Apple TestFlight + Google Play Internal Track submission, beta users group, clinic portal demo scheduled, App Store rejection handling | Engineer, Reg | S12 complete, App Store accounts |
| **S14** | W27–28 | Clinic Portal Demo & Partnership Prep | Clinic portal demo, clinic pitch deck, insurance brief v0, DPA finalised, regime adherence vs. outcome evidence | All | S13 complete, clinic contact identified |
| **S15** | W29–30 | Pilot Completion & Launch Readiness | NPS survey, pilot retrospective, launch criteria assessment, go/no-go decision, App Store public submission if go | All | S14 complete, NPS ≥ 40 |
| **S16–17** | W31–34 | Public Launch & Acquisition | App live, waitlist activation, Product Hunt launch, clinic partnership negotiations, performance optimisation | Engineer, ML, CEO | Gate 2 passed, App Store approved |
| **S18–19** | W35–38 | Enterprise Hardening | Multi-clinic portal, SSO (SAML/OIDC), enterprise billing, FDA pre-submission inquiry, MHRA DTAC submission, multi-tenant isolation | All | S17 complete, FDA consultant engaged |
| **S20–21** | W39–42 | Intelligence Expansion | Medtronic CGM, Abbott Libre 3, barcode food scanner, cohort research pipeline, direct partner outreach (Dexcom, Libre) | Engineer, Data Arch, ML | S19 complete |
| **S22–23** | W43–46 | Multi-Language & Markets | DE + ES localisation, SNOMED CT coding, HL7 FHIR export, GDPR transfer impact assessment | Engineer, Data Arch, Reg | S21 complete |
| **S24–25** | W47–50 | Monetisation & Insurance | Subscription billing (Stripe), clinic billing live, insurance meeting with outcomes deck, A1C estimation model | Engineer, ML, CEO, Reg | S23 complete, outcomes data ready |
| **S26** | W51–52 | Year 1 Retrospective & Year 2 Plan | Year 1 metrics report, FDA pre-sub meeting status, MHRA outcome, Year 2 roadmap drafted (AR food, Vision Pro, clinical trial design) | CEO | All prior sprints |

---

## Appendix A: Agent Ownership Summary

| Agent | Phase 1 Focus | Phase 2 Focus | Phase 3 Focus | Phase 4–5 Focus |
|-------|--------------|--------------|--------------|-----------------|
| **CEO** | Sprint planning, decisions, unblocking | Founder updates, scope calls | Pilot coordination | Clinic + insurance GTM |
| **Engineer** | Scaffold, API, Dexcom | App + CGM + push notifications | Production hardening | Scale, SSO, billing |
| **ML Specialist** | Spike detector, feature schema | Pattern engine, LSTM v0 | LSTM v1, cohort analytics | Research pipeline, A1C model |
| **UX Designer** | Wireframes, type profiles | App screens, clinic portal | Pilot UX iteration | Localisation, accessibility |
| **Regulatory** | Baseline docs, consent, disclaimers | T&Cs, Privacy Policy, pen test | Adverse events, app store | FDA/MHRA, DPA, insurance |
| **Data Architect** | Schema, connector interface, anonymisation | Apple Health, Whoop, Garmin | Cohort segmentation, retention | FHIR, multi-tenant, SNOMED |

---

## Appendix B: Definition of Done (Universal)

Across all sprints, a deliverable is "done" when:

1. **Code:** Merged to `main` with CI green (lint + typecheck + tests passing)
2. **Docs:** Committed to `/workspace/docs/` (not just in an agent's head)
3. **Reviewed:** At least one other agent has reviewed if cross-functional impact
4. **Tested:** Unit tested (code) or reviewed (documents)
5. **No P0 issues:** No known blocking bugs or unresolved security issues

---

*This roadmap is the authoritative plan. Changes require CEO sign-off and founder notification for scope changes affecting the go-live date.*

**Authored by:** Diabetic AI CEO  
**Date:** 2026-03-17  
**Version:** 1.0 — Pre-execution
