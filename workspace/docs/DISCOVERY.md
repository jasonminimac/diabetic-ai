# Diabetic AI — Discovery & Architecture Document
**Date:** 2026-03-17  
**Authored by:** Diabetic AI CEO  
**Status:** Discovery Phase

---

## 🔑 Critical Context: Founder Domain Knowledge

**The founder (Seb) is a Type 1 diabetic** and will be Pilot User #1 for this product. This is a strategic advantage:
- **Lived Experience:** Seb has deep personal familiarity with T1D management, pain points, and workflows.
- **Direct Feedback:** All product decisions will be informed by someone who lives this daily.
- **Clinical Insight:** Seb can validate that our AI recommendations are safe, practical, and actually useful.

**See:** `FOUNDER-DECISIONS.md` for details on the founder's pilot user role and how this shapes product development.

---

## 1. Product Vision & Requirements

### Mission Statement
Build an AI-powered diabetes management platform that transforms reactive glucose management into proactive, data-driven self-care. The app learns from each user's individual physiology and habits to predict glucose responses, identify personal triggers, and recommend personalized daily regimes.

### User Perspective
A person with diabetes checks their glucose hundreds of times per month. Today, they see numbers. Tomorrow, with Diabetic AI, they see *patterns, insights, and a personal coach* who knows their body better than they know it themselves.

### Core Feature Set

**Data Ingestion & Tracking**
- **Insulin:** Type (rapid, long-acting, etc.), units, timing, manufacturer
- **Food:** Amount, carbs, glycaemic index, meal composition, prep time
- **Movement:** Type, duration, intensity, time of day
- **Sleep:** Duration, quality metrics, restlessness
- **Health Metrics:** Stress, illness, menstrual cycle phase, hydration, body metrics
- **Continuous Glucose Monitoring (CGM) Integration:** Real-time glucose readings from Dexcom, Freestyle Libre, Medtronic, Abbott

**Analytics & Pattern Recognition**
- Identifies glucose spikes: which foods, activities, or insulin combinations trigger them
- Identifies glucose lows: what corrects them fastest and most safely
- Discovers latent factors: stress-glucose correlation, sleep-glucose relationship, exercise timing sensitivity
- Generates personal "rules": "Your body responds fastest to 4g carbs + 20-min walk" or "Pasta causes delayed spikes—bolus 20 min early"

**AI-Driven Insights & Regime Planning**
- Personalized daily regime recommendations (meal timing, insulin schedules, activity suggestions)
- Predictive alerts: "Based on your breakfast, expect a spike in 1.5 hours—consider a 10-min walk now"
- Regime optimization: "You can safely shift dinner earlier if you adjust insulin by 15%"
- Comparative learning: "Users like you achieve best control with 3 meals + 2 snacks; you're averaging 4 meals—want to try consolidating?"

**User Interface**
- Mobile-first (iOS, Android)
- Simple entry: manual insulin/food logging, CGM sync, wearable integration
- Dashboard: 7-day/30-day glucose trends, insulin spend, regime adherence, insights
- Insights feed: Actionable recommendations based on recent patterns
- Regime planner: AI-assisted daily schedule suggestions

---

## 2. Technical Architecture

### High-Level System Diagram
```
┌─────────────────────────────────────────────────────────────────┐
│                        MOBILE APP                                 │
│  (iOS/Android) - Logging, Dashboard, Insights, Regime Planner    │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ↓
┌──────────────────────────────────────────────────────────────────┐
│                    BACKEND API LAYER                              │
│  (Auth, Validation, Real-time Sync, WebSocket for Alerts)        │
└──────────┬──────────────────────────────────────────┬────────────┘
           │                                          │
           ↓                                          ↓
┌──────────────────────────┐          ┌──────────────────────────┐
│    DATA INGESTION        │          │   DATA STORAGE LAYER     │
│  - CGM API Sync          │          │  - User Profiles         │
│  - Wearable Integration  │          │  - Glucose History       │
│  - Manual Entry          │          │  - Insulin Records       │
│  - Validation Pipeline   │          │  - Food/Activity Logs    │
└──────────┬───────────────┘          │  - Regimes & Settings    │
           │                          └──────────┬────────────────┘
           │                                     │
           └─────────────────┬───────────────────┘
                             ↓
                ┌────────────────────────────────┐
                │   ML/AI ANALYTICS LAYER        │
                │ - Spike Detection              │
                │ - Pattern Recognition          │
                │ - Predictive Modeling          │
                │ - Regime Optimization          │
                │ - Correlation Analysis         │
                └────────────┬───────────────────┘
                             │
                             ↓
                ┌────────────────────────────────┐
                │   INSIGHTS ENGINE              │
                │ - Rule Generation              │
                │ - Comparative Analytics        │
                │ - Recommendation Ranking       │
                │ - Notification/Alert Logic     │
                └────────────────────────────────┘
```

### Component Breakdown

#### 2.1 Mobile App Layer (iOS, Android)
- **Tech Stack:** React Native, Flutter, or separate native apps
- **Features:**
  - User authentication (biometric + password)
  - Quick-log widgets (insulin, food, activity, sleep)
  - Real-time glucose dashboard (sync from CGM API)
  - 7-day, 30-day, 90-day trend views
  - Insights feed (curated findings from AI)
  - Regime planner (AI suggestions + manual editing)
  - Settings: insulin types, CGM brand, wearable connections, dietary preferences
  - Offline support: queue logs, sync when online

#### 2.2 Data Ingestion Pipeline
- **CGM APIs:** Dexcom Clarity API, Freestyle LibreLink API, Medtronic care portal
- **Wearables:** Apple Health, Google Fit (for activity/sleep)
- **Manual Entry:** Timestamped logs with validation
- **Real-time Sync:** 5-minute glucose updates, webhook-driven
- **Data Validation:** Sanity checks (glucose 0–600 mg/dL, insulin 0–100 units/day, realistic timestamps)

#### 2.3 Data Storage & User Profile Structure
- **Database:** PostgreSQL + time-series extension (TimescaleDB) for glucose/metric history
- **User Profile:**
  ```
  User {
    id, email, auth_token, timezone
    diabetesType (Type 1, Type 2, Gestational)
    insulinRegimen {
      basalProfile: [{ time, units/hour }]
      rapidInsulinType: String (Novo, Humalog, Apidra, etc.)
      sensitivityFactor: Float (1 unit → X mg/dL drop)
    }
    cgmBrand, cgmAuthToken, cgmLastSync
    preferences {
      targetRange: [80, 140] mg/dL
      metricsToTrack: [...]
      notificationThresholds: {...}
    }
    createdAt, updatedAt
  }
  
  GlucoseReading {
    userId, timestamp, value_mg_dL, source (cgm|manual), calibrationFlag
  }
  
  InsulinEvent {
    userId, timestamp, type, units, notes, linkedFoodId
  }
  
  FoodEntry {
    userId, timestamp, description, carbs, glycemicIndex, portion, linkedInsulinEvent
  }
  
  ActivityEntry {
    userId, timestamp, type, duration_min, intensity (light|moderate|vigorous), notes
  }
  
  SleepEntry {
    userId, date, bedtime, wake_time, quality_score, notes
  }
  
  PersonalRule {
    userId, ruleText, discoveredDate, efficacy (% of times accurate), active_flag
  }
  
  Regime {
    userId, name, description, mealTiming, insulinSchedule, activitySuggestions, isActive
  }
  ```

#### 2.4 ML/AI Analytics Layer
- **Spike Detection:**
  - Algorithm: Moving average of glucose rate-of-change (ROC) + threshold crossing
  - Input: CGM glucose readings (5-min intervals)
  - Output: Labeled spike events with timestamps and magnitude
  
- **Pattern Recognition:**
  - Temporal patterns: Spikes at certain times (e.g., 2h post-lunch)
  - Food-glucose correlation: Regression analysis (food composition → glucose response)
  - Activity-glucose impact: Delayed lows after intense exercise
  - Stress/sleep factors: Correlation with nighttime glucose stability
  
- **Predictive Modeling:**
  - Time-series forecasting (LSTM, Prophet) to predict glucose in next 1, 2, 4 hours
  - Personalized insulin sensitivity: Bayesian estimation per user
  - Meal impact model: Learn individual carb-to-glucose response curve
  
- **Regime Optimization:**
  - Reinforcement learning / multi-armed bandit: Suggest insulin timing, meal composition, activity schedules that minimize glucose variance
  - A/B testing framework: Test user's willingness to try new regimes
  
- **Comparative Analytics:**
  - Anonymized cohort analysis: "Users with similar profiles achieve X control with Y approach"
  - Benchmarking: How is this user's glucose variance vs. similar users?

#### 2.5 Insights Engine
- **Rule Generation:**
  - Frequency-based: "X food + Y insulin → spike 15 times → high-confidence rule"
  - Novelty: "Discovered: Your glucose is more stable on 3 equal meals vs. 4 scattered meals"
  
- **Recommendation Ranking:**
  - Actionability score: Can the user feasibly change this?
  - Impact score: How much will this improve control?
  - Confidence score: How certain is the model?
  - Personalization: Filter recommendations for this user's constraints (allergies, schedule, preferences)
  
- **Notification Strategy:**
  - Predictive alerts: "Spike incoming in 90 min—recommend activity/insulin adjustment"
  - Milestone alerts: "First time your 7-day average <120 mg/dL—great work!"
  - Regime reminders: "Today's regime suggests lunch at noon—want a reminder?"
  - Weekly summary: Curated insights and suggested regime adjustments

#### 2.6 Backend & API
- **Tech Stack:** Node.js/Express, Python/FastAPI, or Go
- **Key Endpoints:**
  - Auth: `/auth/login`, `/auth/register`, `/auth/refresh`
  - CGM Sync: `/cgm/sync`, `/cgm/authorize` (OAuth redirects)
  - Data: `/glucose/log`, `/insulin/log`, `/food/log`, `/activity/log`, `/sleep/log`
  - Analytics: `/insights/latest`, `/patterns/food`, `/patterns/activity`, `/regime/suggest`
  - Admin: `/admin/user-lookup`, `/admin/audit-log`
  
- **Real-time Features:** WebSocket for live glucose updates, instant regime alerts
- **Rate Limiting:** Per-user API quotas to prevent abuse
- **Logging & Audit Trail:** All data modifications logged (compliance: GDPR right to audit)

---

## 3. Regulatory & Safety Considerations

This is **medical-adjacent health tech**. The product does not prescribe insulin or medical decisions, but it influences user behavior. Compliance is non-negotiable.

### Jurisdiction-Specific Requirements

| Jurisdiction | Regulatory Body | Key Requirements | Status |
|--------------|-----------------|------------------|--------|
| **UK/EU** | MHRA (CE marking), GDPR, MDR 2017/745 | Medical device classification required; data privacy by design; clinical validation | Research needed |
| **USA** | FDA (possibly 510k SaMD) | Pre-market notification if device; post-market surveillance | Research needed |
| **General** | HIPAA-equivalent | Encrypt PHI (protected health information); audit logs; breach notification | Required |

### Safety & Compliance Framework

**1. Disclaimer & Liability**
- Clear user agreement: App provides insights, not medical advice
- User retains full responsibility for insulin and medical decisions
- Alerts are suggestions, not commands
- Cannot override doctor's instructions

**2. Data Security**
- Encryption at rest (AES-256) and in transit (TLS 1.3)
- No sharing of glucose data without explicit consent
- GDPR compliance: Right to export, right to deletion, privacy policy
- Regular security audits and penetration testing

**3. Clinical Validation**
- Accuracy of spike detection: Compare algorithmic detections vs. manually-labeled gold standard
- Efficacy of recommendations: Randomized controlled trial (optional but ideal for credibility)
- User consent for research: Allow users to opt-in to anonymized data sharing for algorithm improvement

**4. Transparency**
- Users understand how insights are generated: "This pattern was identified from your last 50 meals"
- Confidence scores displayed: "High confidence (95%)" vs. "Low confidence (60%)"
- Explainability: Why is the app recommending this? (e.g., "Your glucose was <70 after this activity twice")

**5. Ongoing Monitoring**
- Post-launch: Track adverse events (wrong predictions, missed hypoglycemia alerts)
- Version updates: Changes to algorithms logged and communicated
- User feedback loop: Report mechanism for suspected issues

### Regulatory Pathway (Recommended)

1. **Phase 1 (MVP Launch):** No clinical device claims. Position as a "glucose logging and insights app" (not a medical device). Add strong disclaimers.
2. **Phase 2 (12-18 months):** Gather user feedback and real-world data. Conduct small pilot study for efficacy.
3. **Phase 3 (18-36 months):** Pursue FDA 510(k) SaMD pathway (if USA market critical) or CE marking (EU).

---

## 4. Agent Team Proposal

### Team Structure

I (the CEO) will coordinate the following agents, each with a clear mandate:

| Agent Name | Role | Key Responsibilities | Outputs | Session Label |
|------------|------|----------------------|---------|---------------|
| **MVP Engineer** | Lead Builder | Mobile app, backend API scaffolding, data pipeline, hosting infrastructure | Functional MVP with CGM integration, basic logging, dashboard | `diabetic-engineer` |
| **ML Engineer** | Analytics & AI | Spike detection, pattern discovery, predictive models, insights generation | Trained models, algorithm notebooks, ML pipeline code | `diabetic-ml` |
| **Data & UX Lead** | Product Design | User flows, data schema design, UI/UX mockups, feature prioritization | Figma designs, user journey docs, data model v1 | `diabetic-ux` |
| **Regulatory & Ops** | Compliance & Legal | GDPR/HIPAA/FDA research, data security architecture, terms of service, audit trails | Compliance roadmap, security specs, legal templates | `diabetic-ops` |

### Rationale

- **Lean but effective:** 4 agents cover the full stack (product, engineering, AI, compliance)
- **Clear boundaries:** No overlap; each owns a domain end-to-end
- **Sequential dependencies:** UX → Engineer → ML (designs inform code; code enables training)
- **CEO role:** Coordinate, unblock, make calls on scope and priorities

---

## 5. Recommended Build Sequence

### Phase 1: MVP (Months 1–3)
**Goal:** Prove core value with a real user or small cohort

**Deliverables:**
1. Mobile app with manual logging (insulin, food, activity, sleep)
2. CGM integration (at least Dexcom; API-first design for others later)
3. Backend API and PostgreSQL schema
4. Basic dashboard: 7-day glucose trend, insulin/food/activity history
5. Simple spike detection algorithm (moving average)
6. Basic personal rules: "Food X caused spike Y times → show as pattern"
7. GDPR-compliant terms of service and privacy policy
8. Security: Encrypted database, TLS, user authentication

**Tech Choices:**
- Mobile: React Native (faster time-to-market for iOS + Android)
- Backend: Node.js + Express (or Python FastAPI)
- Database: PostgreSQL + TimescaleDB
- Hosting: AWS (RDS for DB, EC2/Lambda for API, S3 for assets)

**Success Metric:** 1–3 pilot users log data for 2 weeks; app surfaces ≥1 accurate spike pattern per user

### Phase 2: Intelligence (Months 4–6)
**Goal:** Add ML-driven insights; validate algorithm accuracy

**Deliverables:**
1. Advanced spike detection (rate-of-change + confidence scoring)
2. Correlation analysis: food ↔ glucose, activity ↔ glucose, sleep ↔ glucose
3. Predictive glucose model (1/2/4-hour forecast)
4. Personalized insulin sensitivity estimation
5. Regime suggestion engine (based on user's past data)
6. Weekly insights email: curated patterns + recommendations
7. Explainability layer: "Why is the app recommending this?"
8. Alerting pipeline: WebSocket for real-time glucose updates

**Success Metric:** Pilot users report insights that match their lived experience; predictions accurate ≥75% of the time

### Phase 3: Scale & Refinement (Months 7–12)
**Goal:** Polish, expand to broader user base, prepare for regulatory pathway

**Deliverables:**
1. iOS/Android app store deployment (beta)
2. Multi-language support (at least EN, DE, ES)
3. Advanced wearable integration (Apple Health, Oura, Whoop)
4. Improved UI based on user feedback
5. Cohort analysis: "Users like you achieve best control with..."
6. Regime customization: Users can tweak AI suggestions
7. Data export (CSV, PDF for doctor sharing)
8. Regulatory documentation: FDA/MHRA readiness assessment

**Success Metric:** 100+ active users; NPS ≥50; <5% serious adverse events

### Phase 4: Regulatory & Scale (Months 13+)
**Goal:** Pursue formal certification; expand to global markets

**Deliverables:**
1. FDA 510(k) submission (if USA market critical)
2. CE marking (EU)
3. Expanded cohort studies (optional but ideal)
4. Professional integrations: API for doctor feedback
5. Marketplace: Partnerships with diabetes educators, nutritionists
6. Monetization: Freemium model, premium insights, insurance partnerships

---

## 6. Founder Decisions (2026-03-17)

All open questions resolved. Decisions recorded below.

| # | Topic | Decision |
|---|-------|----------|
| 1 | **Market** | Global. Launch in US and UK first. |
| 2 | **Target users** | All diabetic patients (Type 1, Type 2, insulin-using, gestational). UI/features differ per profile — show the right features per type. |
| 3 | **User acquisition order** | Clinic partnerships → insurance → direct-to-consumer |
| 4 | **Revenue model** | Enterprise first (clinics, insurers) → then subscription for individual self-managers |
| 5 | **Regulatory** | Launch with disclaimers. Pursue proper certification as product matures. **Bring in a healthcare compliance consultant — do not bootstrap this.** |
| 6 | **Budget** | None currently. Building lean, solo resource mode. |
| 7 | **Go-live target** | **12 weeks (locked timeline)** — Cautious MVP with real CGM data from day 1, new team, Phase 1 scope is clear. |
| 8 | **Pilot users** | Seb will connect us with volunteer users for early testing |
| 9 | **CGM + Insulin partnerships** | Yes — partner directly with Dexcom and Freestyle Libre; also insulin manufacturers. Build toward deep integrations, not just public APIs. |
| 10 | **Wearables** | Integrate Apple Watch, Apple Health, Whoop, Garmin, and others as they emerge. **Design the data ingestion layer to be extensible.** Monitor AR/smart glasses (e.g. Vision Pro successors) for food capture — food-via-camera input is a future target. |
| 11 | **Anonymised research data** | Yes — users may opt in to anonymised cohort studies. Opt-out must be easy and clearly presented. |

### Implications for Architecture

- **Professional portal required early** — enterprise-first means clinicians need a dashboard, not just a patient app. Factor into MVP scope.
- **Wearables connector architecture** — never hardcode Apple Health. Build a pluggable connector interface (`WearableConnector` base class) that Apple Health, Whoop, Garmin each implement.
- **Food capture extensibility** — the food entry pipeline must support future image/AR input sources alongside manual entry and barcode scan. Abstract the food event ingestion interface.
- **User profile must carry diabetes type** — drives feature gating, risk thresholds, and regime suggestions across the whole app.
- **Regulatory consultant** is a first-class team member, not an afterthought.
- **Opt-in research data flow** — anonymisation layer and consent management need to be built before first pilot.

### Updated Wearable Connector Schema

```
WearableConnector {
  connectorId: String        // "apple-health" | "whoop" | "garmin" | "google-fit"
  displayName: String
  authType: "oauth2" | "api-key" | "local-sdk"
  dataTypes: [
    "activity" | "sleep" | "heart_rate" | "hrv" | "spo2" | "stress"
  ]
  syncIntervalMin: Integer   // e.g. 15
  enabled: Boolean
}

WearableReading {
  userId, connectorId, timestamp
  metric: String             // "steps" | "sleep_duration_min" | "hrv_ms" | etc.
  value: Float
  unit: String
  sourceDeviceId: String
}
```

### Food Entry Abstraction

```
FoodEvent {
  userId, timestamp
  source: "manual" | "barcode" | "image_capture" | "ar_glasses" | "api"
  rawInput: JSON             // varies by source
  resolvedNutrition: {
    description: String
    carbs_g: Float
    protein_g: Float
    fat_g: Float
    glycemicIndex: Integer | null
    portion_g: Float
  }
  confidence: Float          // 0–1, lower for image/AR-inferred
}
```

---

## 7. Next Steps (Immediate Actions)

1. **CEO reviews and validates discovery:** Confirm product direction; adjust if needed
2. **Founder answers open questions:** Resolves market, regulatory, resource unknowns
3. **Recruit team:** Hire or activate MVP Engineer, ML Engineer, Data & UX Lead, Regulatory & Ops agents
4. **Kick-off planning:** CEOs from each agent's floor (or agents directly) attend sprint planning
5. **Phase 1 sprint begins:** 2-week sprints; weekly syncs; biweekly founder updates

---

## Summary

**Diabetic AI** is a health-tech product with real potential to improve lives. The market is underserved (most diabetes apps are dumb loggers), and personalization via ML is a genuine differentiator.

**The MVP** focuses on foundational trust: accurate glucose tracking, simple pattern detection, and early insights. We defer complexity (clinical validation, FDA certification, advanced ML) to later phases.

**The team** is lean and specialized. Clear responsibilities, no silos, CEO-led coordination.

**The risks** are regulatory and clinical validation. We mitigate via strong disclaimers, transparency, and an early regulatory pathway decision.

**The upside:** A product that diabetics actually use every day, that learns their body, and that makes their lives measurably better.

Let's build it.

---

**Authored by:** Diabetic AI CEO  
**Date:** 2026-03-17  
**Status:** Ready for founder review & team recruitment
