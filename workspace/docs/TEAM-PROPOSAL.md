# Diabetic AI — Team Proposal & Sprint 1 Plan

**Date:** 2026-03-17  
**Authored by:** Diabetic AI CEO  
**Status:** Submitted to Founder for approval

---

## 1. Team Structure

We are building lean. Six agents, each with a non-overlapping mandate. The CEO coordinates and makes scope decisions.

| Agent | Role | Session Label | What They Own |
|-------|------|---------------|---------------|
| **CEO** | Product lead, coordinator | `diabetic-ai-ceo` | Priorities, decisions, founder comms, sprint plans, unblocking |
| **Engineer** | Full-stack builder | `diabetic-engineer` | Backend API, database schema, mobile app scaffolding, infra, CGM/wearable connectors |
| **ML Specialist** | AI/analytics | `diabetic-ml` | Spike detection, pattern recognition, predictive models, insights engine, anonymised cohort pipeline |
| **UX Designer** | Product design | `diabetic-ux` | User flows, wireframes, user type profiles (T1/T2/etc.), clinic portal UX, data visualisation |
| **Regulatory / Compliance Consultant** | Compliance & legal | `diabetic-regulatory` | FDA/MHRA research, GDPR/HIPAA architecture, disclaimers, consent flows, audit trail specs, data security requirements |
| **Data Architect** | Schema & pipeline | `diabetic-data` | Data schemas, wearable connector interface, food event abstraction, anonymisation layer, research opt-in model |

### Why Each Role

**Engineer** — someone has to build it. Owns the repo, API, mobile app scaffold, and infra. Works from specs produced by UX and Data Architect.

**ML Specialist** — the core differentiator of this product is AI insight. Needs a dedicated agent who thinks in models, pipelines, and evaluation metrics — not an afterthought.

**UX Designer** — enterprise-first means two users (clinician + patient). Getting both UXs right from day one, not bolted on later. Also responsible for diabetes type–based feature gating in the UI.

**Regulatory / Compliance Consultant** — Seb was explicit: do not bootstrap this. Regulatory mistakes in health tech are existential. This agent owns all compliance output and signs off on anything touching PHI handling, consent flows, or clinical claims.

**Data Architect** — the wearables connector architecture and food event abstraction are complex enough to warrant a dedicated owner. Also responsible for the anonymised research data pipeline and consent management schema. Works closely with Engineer and ML.

---

## 2. Responsibilities Matrix

| Area | Owner | Collaborators |
|------|-------|---------------|
| Backend API | Engineer | Data Architect |
| Mobile app | Engineer | UX Designer |
| Database schema | Data Architect | Engineer |
| CGM integration | Engineer | Data Architect |
| Wearable connectors | Data Architect + Engineer | — |
| Food event pipeline | Data Architect | Engineer, ML |
| Spike detection algorithm | ML | Engineer |
| Pattern recognition | ML | — |
| Predictive models | ML | Data Architect |
| Insights engine | ML | Engineer |
| Cohort / research pipeline | ML + Data Architect | Regulatory |
| Patient UX | UX Designer | Engineer |
| Clinic portal UX | UX Designer | CEO |
| GDPR / HIPAA architecture | Regulatory | Data Architect |
| Consent & opt-in flows | Regulatory | UX Designer |
| Disclaimers & T&Cs | Regulatory | CEO |
| Sprint planning | CEO | All |
| Founder updates | CEO | — |

---

## 3. Sprint 1 Plan — Days 1–14

**Goal:** Lay the foundations so the team can build in parallel from Day 15 without stepping on each other.

At the end of Sprint 1 we should have: a working backend scaffold, a defined and agreed data schema, wearable connector interface spec, initial UX wireframes for patient and clinic views, a compliance baseline document, and a running CI/CD pipeline.

No features are user-facing yet. This sprint is scaffolding and specs. Moving fast on this prevents painful rewrites later.

---

### Engineer — Sprint 1 Deliverables

**1. Repository setup**
```
/diabetic-ai/
  /apps/
    /mobile/          # React Native app (iOS + Android)
    /clinic-portal/   # Web portal (React)
  /services/
    /api/             # Node.js + Fastify
    /ml-service/      # Python FastAPI
    /connector-service/ # Wearable + CGM connectors
  /packages/
    /shared-types/    # TypeScript types shared across apps
    /db/              # Prisma schema + migrations
  /infra/
    /terraform/       # AWS: RDS, EC2/ECS, S3, secrets
  /docs/
  docker-compose.yml
  .github/workflows/  # CI: lint, test, build
```

**2. Backend API scaffold** (Node.js + Fastify)
- Auth endpoints: `POST /auth/register`, `POST /auth/login`, `POST /auth/refresh`, `DELETE /auth/logout`
- User profile: `GET /user/me`, `PATCH /user/me`
- Glucose logging: `POST /glucose`, `GET /glucose?from=&to=&limit=`
- Insulin logging: `POST /insulin`, `GET /insulin?from=&to=`
- Food logging: `POST /food`, `GET /food?from=&to=`
- Activity logging: `POST /activity`
- Sleep logging: `POST /sleep`
- Wearable: `POST /wearable/connect`, `GET /wearable/status`
- Research consent: `POST /consent/research`, `DELETE /consent/research`
- All routes behind JWT middleware

**3. Database** (PostgreSQL + TimescaleDB via Prisma)
- Implement schema from Data Architect spec (see Section 4 below)
- Seed script with test user (Type 1, Type 2) for local dev
- Migration baseline committed

**4. CI/CD pipeline**
- GitHub Actions: lint + type-check + test on every PR
- Docker Compose for local dev (Postgres, API, ML service)
- `.env.example` with all required env vars documented

**5. Dexcom Clarity API integration (read-only)**
- OAuth2 flow: `GET /cgm/dexcom/auth`, callback handler, token storage
- Pull glucose readings: `GET /cgm/dexcom/sync` → writes to `glucose_readings`
- Scheduled sync: every 5 minutes via cron job
- Error handling: expired tokens → trigger re-auth notification

---

### Data Architect — Sprint 1 Deliverables

**1. Full database schema** (Prisma SDL)

```prisma
model User {
  id               String   @id @default(uuid())
  email            String   @unique
  passwordHash     String
  timezone         String
  diabetesType     DiabetesType
  insulinRegimen   Json     // { basalProfile, rapidInsulinType, sensitivityFactor }
  cgmBrand         String?
  cgmAuthToken     String?
  cgmLastSync      DateTime?
  targetRangeLow   Int      @default(70)
  targetRangeHigh  Int      @default(140)
  researchConsent  Boolean  @default(false)
  researchConsentAt DateTime?
  createdAt        DateTime @default(now())
  updatedAt        DateTime @updatedAt

  glucoseReadings  GlucoseReading[]
  insulinEvents    InsulinEvent[]
  foodEntries      FoodEntry[]
  activityEntries  ActivityEntry[]
  sleepEntries     SleepEntry[]
  wearableConnections WearableConnection[]
}

enum DiabetesType {
  TYPE_1
  TYPE_2
  GESTATIONAL
  MODY
  OTHER
}

model GlucoseReading {
  id              String   @id @default(uuid())
  userId          String
  timestamp       DateTime
  value_mg_dL     Float
  source          String   // "cgm" | "manual" | "wearable"
  connectorId     String?  // e.g. "dexcom" | "freestyle-libre"
  calibrationFlag Boolean  @default(false)
  user            User     @relation(fields: [userId], references: [id])
  @@index([userId, timestamp])
}

model InsulinEvent {
  id            String   @id @default(uuid())
  userId        String
  timestamp     DateTime
  insulinType   String   // "rapid" | "long-acting" | "mixed"
  brand         String?
  units         Float
  notes         String?
  linkedFoodId  String?
  user          User     @relation(fields: [userId], references: [id])
}

model FoodEntry {
  id              String   @id @default(uuid())
  userId          String
  timestamp       DateTime
  source          FoodSource
  rawInput        Json
  description     String
  carbs_g         Float
  protein_g       Float?
  fat_g           Float?
  glycemicIndex   Int?
  portion_g       Float?
  confidence      Float    @default(1.0)
  linkedInsulinId String?
  user            User     @relation(fields: [userId], references: [id])
}

enum FoodSource {
  MANUAL
  BARCODE
  IMAGE_CAPTURE
  AR_GLASSES
  API
}

model ActivityEntry {
  id          String   @id @default(uuid())
  userId      String
  timestamp   DateTime
  type        String
  duration_min Int
  intensity   String   // "light" | "moderate" | "vigorous"
  notes       String?
  user        User     @relation(fields: [userId], references: [id])
}

model SleepEntry {
  id           String   @id @default(uuid())
  userId       String
  date         String   // YYYY-MM-DD
  bedtime      DateTime
  wakeTime     DateTime
  qualityScore Float?
  notes        String?
  user         User     @relation(fields: [userId], references: [id])
}

model WearableConnection {
  id           String   @id @default(uuid())
  userId       String
  connectorId  String   // "apple-health" | "whoop" | "garmin"
  displayName  String
  authType     String   // "oauth2" | "api-key" | "local-sdk"
  authData     Json     // encrypted token/key
  dataTypes    String[] // ["activity","sleep","hrv","heart_rate"]
  syncIntervalMin Int   @default(15)
  enabled      Boolean  @default(true)
  lastSyncAt   DateTime?
  user         User     @relation(fields: [userId], references: [id])
  @@unique([userId, connectorId])
}

model WearableReading {
  id             String   @id @default(uuid())
  userId         String
  connectorId    String
  timestamp      DateTime
  metric         String   // "steps" | "sleep_duration_min" | "hrv_ms" | "heart_rate_bpm" | "spo2_pct" | "stress_score"
  value          Float
  unit           String
  sourceDeviceId String?
  @@index([userId, metric, timestamp])
}

model PersonalRule {
  id             String   @id @default(uuid())
  userId         String
  ruleText       String
  discoveredAt   DateTime @default(now())
  efficacy       Float    // 0–1
  confidenceScore Float
  active         Boolean  @default(true)
}

model AnonymisedDataExport {
  id          String   @id @default(uuid())
  userId      String   // hashed/pseudonymised before export
  cohortId    String
  exportedAt  DateTime
  dataHash    String   // SHA-256 of exported payload (audit)
}
```

**2. Wearable connector interface spec** (TypeScript)

```typescript
// packages/shared-types/src/connectors.ts

export interface WearableConnector {
  connectorId: string;
  displayName: string;
  authType: 'oauth2' | 'api-key' | 'local-sdk';
  supportedDataTypes: WearableDataType[];

  /** Start OAuth or key-based auth flow. Returns auth URL or success. */
  initiateAuth(userId: string): Promise<{ authUrl?: string; success?: boolean }>;

  /** Handle OAuth callback / token exchange */
  handleCallback(userId: string, params: Record<string, string>): Promise<void>;

  /** Pull new readings since lastSyncAt and write to WearableReading table */
  sync(userId: string, since: Date): Promise<WearableReading[]>;

  /** Check if the stored auth is still valid */
  validateAuth(userId: string): Promise<boolean>;
}

export type WearableDataType =
  | 'steps'
  | 'sleep_duration_min'
  | 'hrv_ms'
  | 'heart_rate_bpm'
  | 'spo2_pct'
  | 'stress_score'
  | 'calories_kcal'
  | 'active_energy_kcal';
```

**3. Anonymisation pipeline design doc**
- Pseudonymisation: `userId` replaced with HMAC-SHA256(userId, research_key) before export
- Fields stripped: email, name, device IDs, free-text notes
- Fields retained: anonymised cohort bucket (age_decade, diabetes_type, country_code), glucose readings, insulin events, food entries (nutrition only), activity entries
- Consent gate: export job checks `User.researchConsent = true` before including record
- Audit log: every export run logged to `AnonymisedDataExport`
- Deliver as: JSON-LD with schema.org/MedicalObservation annotations (future-proof for research APIs)

---

### ML Specialist — Sprint 1 Deliverables

**1. ML service scaffold** (Python + FastAPI)
```
/services/ml-service/
  main.py               # FastAPI app
  routers/
    insights.py         # GET /insights/{userId}/latest
    patterns.py         # GET /patterns/{userId}/food, /activity
    predictions.py      # GET /predictions/{userId}/glucose
  models/
    spike_detector.py   # Moving average + ROC algorithm
    pattern_engine.py   # Frequency-based rule detection (stub)
    forecaster.py       # Prophet/LSTM stub
  pipelines/
    data_loader.py      # Reads from DB via SQLAlchemy
    feature_builder.py  # Builds feature vectors from raw logs
  tests/
    test_spike_detector.py
  requirements.txt
```

**2. Spike detection algorithm v0** (`spike_detector.py`)
- Input: list of `GlucoseReading` records (5-min intervals)
- Algorithm:
  1. Smooth with Savitzky-Golay filter (window=5)
  2. Compute rate of change (ROC): `(G[t] - G[t-1]) / 5` mg/dL/min
  3. Spike onset: ROC > 2.0 mg/dL/min for 3 consecutive readings
  4. Spike peak: first reading where ROC <= 0
  5. Label event: `{ onset_ts, peak_ts, peak_value, magnitude_mg_dL, duration_min }`
- Output: list of spike events
- Unit tests with synthetic data: flat → spike → recovery, double spike, noisy data

**3. Feature schema** (agreed with Data Architect)
```python
# For ML training and inference
FeatureVector = {
  "userId": str,
  "window_start": datetime,
  "window_end": datetime,
  "glucose_mean": float,
  "glucose_std": float,
  "glucose_min": float,
  "glucose_max": float,
  "carbs_g_sum": float,        # food in window
  "gi_weighted_avg": float,
  "insulin_units_sum": float,
  "insulin_lag_min": float,    # minutes since last insulin
  "activity_intensity_max": str,
  "activity_duration_min": float,
  "sleep_quality_prev_night": float | None,
  "hrv_ms": float | None,      # from wearable if available
  "hour_of_day": int,
  "day_of_week": int,
}
```

**4. Evaluation harness** — notebook that generates synthetic 30-day dataset, runs spike detector, computes precision/recall vs. manually labelled events. Target: precision ≥ 0.85, recall ≥ 0.80 on synthetic data.

---

### UX Designer — Sprint 1 Deliverables

**1. User type profiles** (markdown doc)
- Type 1: Insulin-dependent, CGM likely, needs bolus calculator awareness, hypo risk prominent
- Type 2 (non-insulin): Focus on food/activity patterns, medication reminders, A1C trend
- Type 2 (insulin): Hybrid — basal/bolus, CGM optional, clinic-facing metrics
- Gestational: Short-term, fasting/post-meal targets, doctor-sharing paramount

**2. Patient app wireframes** (Figma or annotated markdown)
- Onboarding flow: diabetes type → insulin regimen → CGM setup → wearable setup → consent screen (research opt-in with prominent opt-out)
- Home dashboard: glucose ring (current vs. target range), today's events timeline, top insight card
- Log screen: quick-add buttons (insulin / food / activity / sleep) + form for each
- Insights screen: ranked list of personal rules + weekly summary card
- Settings: profile, diabetes type, integrations (CGM, wearables), data & privacy (research consent toggle, export, delete account)

**3. Clinic portal wireframes**
- Patient list view: name, last glucose reading, 7-day time-in-range %, last sync
- Patient detail view: 30-day glucose chart, insulin/food/activity log, AI insights panel, notes field for clinician
- Alert view: patients outside target range in last 24h

**4. Feature gating matrix** (which features show for which diabetes type)

| Feature | T1 | T2 (no insulin) | T2 (insulin) | Gestational |
|---|---|---|---|---|
| Basal profile setup | ✅ | ❌ | ✅ | ❌ |
| Bolus dose logging | ✅ | ❌ | ✅ | ✅ |
| Hypo alert threshold | ✅ | ✅ | ✅ | ✅ |
| CGM integration | ✅ | Optional | Optional | Optional |
| Insulin sensitivity factor | ✅ | ❌ | ✅ | ❌ |
| A1C trend (estimated) | ✅ | ✅ | ✅ | ❌ |
| Fasting glucose focus | Partial | ✅ | ✅ | ✅ |
| Research opt-in | ✅ | ✅ | ✅ | ✅ |

---

### Regulatory / Compliance Consultant — Sprint 1 Deliverables

**1. Regulatory baseline document** (`/workspace/docs/REGULATORY-BASELINE.md`)
Covering:
- US: FDA Software as a Medical Device (SaMD) classification matrix — does our MVP trigger 510(k) requirements? (Initial answer: probably not at disclaimer-only stage, but document the boundary clearly)
- UK: MHRA stance on AI-driven health apps post-Brexit; DTAC (Digital Technology Assessment Criteria) checklist
- Data privacy: HIPAA (US) and UK GDPR compliance checklist — encryption, audit logs, breach notification SLAs, DPA template
- Conclusion: What we can launch with disclaimers vs. what requires certification

**2. PHI security requirements** (for Engineer + Data Architect)
- All PHI fields: encrypted at rest (AES-256 via AWS RDS encryption + application-level for `cgmAuthToken`, wearable `authData`)
- TLS 1.3 mandatory on all API endpoints
- Audit log table: every write to glucose/insulin/food records must emit `AuditEvent { userId, action, table, recordId, timestamp, ipHash }`
- Data retention policy: User data deleted within 30 days of account deletion request
- Breach notification: process documented and owner assigned (CEO)

**3. Consent flow specification**
- Research consent: separate from T&Cs, opt-in not opt-out, plain English, must be revocable at any time from Settings
- CGM/wearable auth: user must explicitly grant; stored tokens must be deletable
- Minor safeguard: flag if user's birthdate indicates age < 18 → require parental consent flow (flag for v1.1, document now)

**4. Draft disclaimers** for app onboarding and insights screen:
> "Diabetic AI provides personalised insights to support your diabetes self-management. It is not a medical device and does not provide medical advice. Always consult your healthcare team before changing your insulin dose, diet, or exercise regime. In an emergency, call your local emergency services."

**5. Compliance decision log** — running doc tracking every decision that has compliance implications (e.g. "decided to store CGM tokens in DB encrypted column rather than device keychain — risk: server compromise; mitigation: AES-256 + HSM key rotation"). This becomes the audit trail for future certification.

---

## 4. Sprint 1 — Definition of Done

| Deliverable | Owner | Done When |
|-------------|-------|-----------|
| Repo structure created, CI passing | Engineer | Green build on push to `main` |
| Backend API scaffold with auth + all log endpoints | Engineer | All routes return 200/400/401 correctly; Postman collection committed |
| Dexcom OAuth + sync working (dev credentials) | Engineer | Local test: real Dexcom sandbox data appears in DB |
| Prisma schema committed + migration running | Data Architect | `prisma migrate dev` succeeds; seed script creates test T1 + T2 users |
| Wearable connector interface spec finalised | Data Architect | TypeScript types committed to `shared-types`; Engineer and ML have sign-off |
| Anonymisation pipeline design doc | Data Architect | Document in `/workspace/docs/ANONYMISATION.md`; reviewed by Regulatory |
| Spike detector v0 + unit tests | ML | Tests pass; evaluation notebook shows ≥0.85 precision on synthetic data |
| ML service scaffold with 3 stubs | ML | `GET /insights/{userId}/latest` returns mock JSON from running service |
| Feature vector schema agreed | ML + Data Architect | Document committed; matches Prisma schema field names |
| User type profiles doc | UX | In `/workspace/docs/USER-PROFILES.md` |
| Patient app wireframes (onboarding + dashboard + log + settings) | UX | Committed to `/workspace/design/` (Figma export or annotated PNG/MD) |
| Clinic portal wireframes (patient list + patient detail) | UX | Same as above |
| Feature gating matrix | UX | Committed; reviewed by CEO |
| Regulatory baseline doc | Regulatory | In `/workspace/docs/REGULATORY-BASELINE.md` |
| PHI security requirements doc | Regulatory | In `/workspace/docs/SECURITY-REQUIREMENTS.md`; reviewed by Data Architect + Engineer |
| Consent flow spec | Regulatory | In `/workspace/docs/CONSENT-FLOWS.md` |
| Draft disclaimers | Regulatory | Reviewed by CEO; committed |

---

## 5. Sprint 1 Kickoff Assignments

On Day 1, each agent should:

1. **Engineer** — create the repo, set up Docker Compose with Postgres + API skeleton, commit `.env.example`
2. **Data Architect** — draft the full Prisma schema and DM Engineer to align on any naming conflicts before migration is committed
3. **ML Specialist** — set up the Python FastAPI scaffold and spike detector skeleton; agree feature vector schema with Data Architect by Day 3
4. **UX Designer** — produce user type profiles doc first (needed by everyone); start onboarding wireframes
5. **Regulatory** — begin regulatory baseline doc; deliver PHI security requirements to Engineer by Day 4 so it informs the schema before migration is finalised

CEO will run a mid-sprint check-in at Day 7 to unblock and course-correct.

---

## 6. What Sprint 2 Will Look Like (Preview)

Sprint 2 (Days 15–28) picks up where Sprint 1 leaves off:
- Engineer builds the mobile app screens (onboarding, dashboard, log forms) using UX wireframes
- Engineer integrates Freestyle Libre API alongside Dexcom
- ML wires spike detector to real user data from DB; begins food-glucose pattern engine
- Data Architect implements anonymisation pipeline and research export job
- UX runs first usability test with pilot user (Seb's contact)
- Regulatory drafts T&Cs and privacy policy

---

**Authored by:** Diabetic AI CEO  
**Date:** 2026-03-17  
**Status:** Ready for founder review
