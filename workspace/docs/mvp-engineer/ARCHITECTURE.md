# Phase 1 MVP Architecture — Diabetic AI

**Date:** 2026-03-17  
**Author:** MVP Engineer  
**Status:** Phase 1 Design  
**Scope:** Months 1–3 MVP deliverables

---

## 1. Architecture Overview

The MVP is built as a **three-tier system**:

```
┌─────────────────────────────────────────────┐
│       MOBILE APP (iOS/Android)              │
│  - Manual logging (insulin, food, etc.)     │
│  - Real-time glucose dashboard              │
│  - Basic insights & rules display           │
└──────────────┬──────────────────────────────┘
               │ HTTPS + OAuth 2.0 / JWT
               ↓
┌──────────────────────────────────────────────────────┐
│        BACKEND API (REST + WebSocket)                │
│  - User auth & profile management                    │
│  - Data ingestion (logging)                          │
│  - CGM sync orchestration                            │
│  - Real-time glucose updates (WebSocket)             │
│  - Basic spike detection                             │
│  - Insights service                                  │
└──────────┬───────────────────────────────────────────┘
           │ Prepared statements + encryption
           ↓
┌──────────────────────────────────────────────────────┐
│      DATA LAYER (PostgreSQL + TimescaleDB)           │
│  - User profiles                                     │
│  - Glucose readings (time-series)                    │
│  - Insulin, food, activity, sleep logs               │
│  - Personal rules                                    │
│  - Regime templates                                  │
└──────────────────────────────────────────────────────┘
```

### Design Principles

1. **Stateless API:** Each request is independent; session state in JWT token
2. **Real-time capable:** WebSocket support for live glucose updates
3. **Data validation at entry:** Sanity checks before storage (glucose range, insulin units, timestamps)
4. **Encrypted at rest:** Database encryption + column-level encryption for sensitive fields
5. **Audit trail:** All mutations logged with user ID and timestamp
6. **Scalable:** Prepared statements, connection pooling, time-series optimization

---

## 2. Tech Stack

### Mobile
- **Framework:** React Native (v0.75+)
  - **Why:** Single codebase for iOS + Android; faster MVP iteration
  - **Tradeoff:** Slightly slower performance than native; acceptable for Phase 1 (core logging is not computationally heavy)
  
- **State Management:** Redux Toolkit
- **UI Library:** React Native Paper (Material Design)
- **CGM Integration:** Dexcom API SDK (JavaScript wrapper)
- **Local Storage:** SQLite (for offline queue)
- **Networking:** Axios + retry logic
- **Testing:** Jest + React Native Testing Library

### Backend
- **Runtime:** Node.js v20+ (LTS)
- **Framework:** Express.js v4.18+
  - **Why:** Fast, minimal, mature; perfect for data APIs
  - **Alternative considered:** FastAPI (Python). Rejected because: slower startup, less library ecosystem for healthcare-specific integrations
  
- **Authentication:** Passport.js (JWT strategy)
- **Real-time:** ws (WebSocket library) or Socket.io
- **Database ORM:** Prisma (type-safe, auto-migrations)
- **Validation:** Zod (schema validation)
- **Logging:** Pino (structured JSON logging)
- **Testing:** Jest + Supertest
- **Rate Limiting:** express-rate-limit
- **CORS:** express-cors

### Database
- **Primary DB:** PostgreSQL 15+ (RDS or self-hosted)
- **Time-Series Extension:** TimescaleDB (hypertable for glucose readings)
  - **Why:** Compressed storage + vectorized queries; 10x faster than vanilla Postgres for time-series
  - **Cost:** Minimal overhead; huge query performance gain
  
- **Connection Pooling:** PgBouncer or Prisma connection pool
- **Backups:** AWS RDS automated backups (daily) + WAL archiving
- **Encryption:** RDS encryption at rest (AES-256); TLS for in-transit

### Infrastructure
- **Hosting:** AWS (free tier eligible for MVP)
  - **API:** EC2 t3.micro (or Fargate for containers)
  - **Database:** RDS PostgreSQL (db.t3.micro)
  - **Storage:** S3 (for exports, attachments)
  - **CDN:** CloudFront (for mobile assets)
  
- **Containerization:** Docker + Docker Compose (local dev)
- **CI/CD:** GitHub Actions (free; automated tests + deployments)
- **IaC:** Terraform (infrastructure as code; repeatable deployments)

### Security & Compliance
- **Secrets Management:** AWS Secrets Manager (or HashiCorp Vault for self-hosted)
- **HTTPS:** Let's Encrypt (free) + AWS ACM
- **API Keys:** Rotated every 90 days
- **Database Encryption:** AES-256 at rest; TLS in transit
- **Audit Logging:** CloudTrail (AWS) + application-level logs
- **GDPR Compliance:** Data export endpoint, deletion workflow, privacy policy

---

## 3. Data Models (Core)

### User Profile
```typescript
interface User {
  id: UUID;
  email: string; // unique
  passwordHash: string; // bcrypt
  createdAt: timestamp;
  updatedAt: timestamp;
  
  // Profile
  fullName: string;
  timezone: string; // e.g., "Europe/London"
  diabetesType: "type1" | "type2" | "gestational";
  
  // Settings
  targetGlucoseMin: number; // e.g., 80 mg/dL
  targetGlucoseMax: number; // e.g., 140 mg/dL
  insulinSensitivityFactor: float; // 1 unit insulin → X mg/dL drop (individualized)
  
  // CGM Integration
  cgmProvider: "dexcom" | "freestyle" | "medtronic" | "null";
  cgmAccessToken: string; // encrypted
  cgmLastSync: timestamp;
  
  // Data sharing consent
  allowResearchData: boolean;
  allowAnalytics: boolean;
  
  // Audit
  lastLoginAt: timestamp;
  ipWhitelist: string[]; // optional
}
```

### Glucose Reading (Time-Series)
```typescript
interface GlucoseReading {
  id: UUID;
  userId: UUID; // indexed
  timestamp: timestamp; // 5-min intervals typical
  value: number; // mg/dL, range 20–600
  source: "cgm" | "manual" | "estimated";
  
  // Metadata
  cgmDeviceId: string; // track which device reported it
  isCalibration: boolean; // Libre/Medtronic flags
  
  // Indexing for performance
  createdAt: timestamp;
}
```
Index: `(userId, timestamp DESC)` for fast 24h/7d queries

### Insulin Event
```typescript
interface InsulinEvent {
  id: UUID;
  userId: UUID;
  timestamp: timestamp;
  
  // Insulin details
  type: "rapid" | "short" | "intermediate" | "long" | "mixed"; // e.g., Novo, Humalog
  units: float; // 0–50 typically
  insulinName: string; // e.g., "NovoLog", "Lantus"
  
  // Context
  linkedFoodId: UUID | null; // relationship to meal
  notes: string;
  
  createdAt: timestamp;
  updatedAt: timestamp;
}
```

### Food Entry
```typescript
interface FoodEntry {
  id: UUID;
  userId: UUID;
  timestamp: timestamp;
  
  // Food details
  description: string; // e.g., "2 slices whole-wheat toast, 30g peanut butter"
  carbs: float; // grams
  protein: float;
  fat: float;
  
  // Nutrition properties
  glycemicIndex: float | null; // 0–100, optional
  glycemicLoad: float | null; // GI × carbs / 100
  
  // Context
  linkedInsulinId: UUID | null;
  linkedActivityId: UUID | null; // if before/after workout
  notes: string;
  
  createdAt: timestamp;
  updatedAt: timestamp;
}
```

### Activity Entry
```typescript
interface ActivityEntry {
  id: UUID;
  userId: UUID;
  timestamp: timestamp;
  
  // Activity details
  type: "walk" | "run" | "cycle" | "swim" | "gym" | "sport" | "other";
  durationMinutes: number;
  intensity: "light" | "moderate" | "vigorous";
  
  // Calories (if available)
  estimatedCaloriesBurned: float | null;
  
  // Notes
  notes: string;
  
  createdAt: timestamp;
  updatedAt: timestamp;
}
```

### Sleep Entry
```typescript
interface SleepEntry {
  id: UUID;
  userId: UUID;
  date: date; // YYYY-MM-DD, one per user per day
  
  // Sleep timing
  bedtimeUtc: timestamp;
  wakeTimeUtc: timestamp;
  durationMinutes: number; // calculated
  
  // Quality
  qualityScore: number; // 1–10
  restlessness: number | null; // 0–100, if available from wearable
  notes: string;
  
  createdAt: timestamp;
  updatedAt: timestamp;
}
```

### Personal Rule
```typescript
interface PersonalRule {
  id: UUID;
  userId: UUID;
  
  // Rule text
  ruleText: string; // e.g., "4g carbs + 20-min walk brings glucose down 40 mg/dL"
  
  // Metadata
  discoveredAt: timestamp;
  category: "food" | "activity" | "insulin" | "sleep" | "other";
  
  // Efficacy
  occurrenceCount: number; // how many times did we observe this pattern?
  accuracyPercent: float; // % of times it held true
  
  // Status
  isActive: boolean;
  userConfidence: number; // 1–10, user's subjective assessment
  
  createdAt: timestamp;
  updatedAt: timestamp;
}
```

### Regime
```typescript
interface Regime {
  id: UUID;
  userId: UUID;
  
  // Metadata
  name: string; // e.g., "Weekday Schedule", "High-Activity Regime"
  description: string;
  isActive: boolean;
  source: "ai_suggested" | "user_created" | "template";
  
  // Schedule (simplified for MVP)
  mealsPerDay: number; // 3, 4, 5, etc.
  mealTimings: string[]; // e.g., ["07:00", "12:30", "18:00"]
  
  // Insulin schedule
  insulinSchedule: {
    mealIndex: number;
    insulinRatio: float; // e.g., 1:10 (1 unit per 10 carbs)
    bolusType: "rapid" | "mixed";
  }[];
  
  // Activity recommendations
  recommendedActivities: string[];
  
  createdAt: timestamp;
  updatedAt: timestamp;
  aiSuggestionMeta?: {
    confidenceScore: float;
    reasonForSuggestion: string;
  };
}
```

---

## 4. API Endpoints (Core, MVP)

### Authentication
```
POST   /api/v1/auth/register
  Request: { email, password, fullName, timezone, diabetesType }
  Response: { userId, accessToken, refreshToken }
  
POST   /api/v1/auth/login
  Request: { email, password }
  Response: { userId, accessToken, refreshToken, user: User }
  
POST   /api/v1/auth/refresh
  Request: { refreshToken }
  Response: { accessToken }
  
POST   /api/v1/auth/logout
  Request: {}
  Response: { success: true }
```

### User Profile
```
GET    /api/v1/user/profile
  Auth: JWT
  Response: User
  
PATCH  /api/v1/user/profile
  Auth: JWT
  Request: { timezone?, targetGlucoseMin?, targetGlucoseMax?, ... }
  Response: User
  
DELETE /api/v1/user/account
  Auth: JWT
  Request: { confirmPassword }
  Response: { success: true, dataExportUrl? }
```

### Glucose Logging
```
POST   /api/v1/glucose
  Auth: JWT
  Request: { timestamp, value, source: "manual" | "cgm", notes? }
  Response: { id, timestamp, value, ... }
  
GET    /api/v1/glucose
  Auth: JWT
  Query: { startTime, endTime, limit=100 }
  Response: { readings: GlucoseReading[], count }
  
GET    /api/v1/glucose/stats
  Auth: JWT
  Query: { days=7 }
  Response: { 
    avgGlucose, 
    minGlucose, 
    maxGlucose, 
    timeInRange, 
    hypoCount, 
    hyperCount,
    glucoseStdDev
  }
```

### Insulin Logging
```
POST   /api/v1/insulin
  Auth: JWT
  Request: { timestamp, type, units, insulinName, linkedFoodId?, notes? }
  Response: InsulinEvent
  
GET    /api/v1/insulin
  Auth: JWT
  Query: { startTime, endTime, limit=100 }
  Response: { events: InsulinEvent[], count }
  
PATCH  /api/v1/insulin/{id}
  Auth: JWT
  Request: { units?, notes? }
  Response: InsulinEvent
  
DELETE /api/v1/insulin/{id}
  Auth: JWT
  Response: { success: true }
```

### Food Logging
```
POST   /api/v1/food
  Auth: JWT
  Request: { timestamp, description, carbs, protein?, fat?, glycemicIndex?, linkedInsulinId?, notes? }
  Response: FoodEntry
  
GET    /api/v1/food
  Auth: JWT
  Query: { startTime, endTime, limit=100 }
  Response: { entries: FoodEntry[], count }
```

### Activity Logging
```
POST   /api/v1/activity
  Auth: JWT
  Request: { timestamp, type, durationMinutes, intensity, notes? }
  Response: ActivityEntry
  
GET    /api/v1/activity
  Auth: JWT
  Query: { startTime, endTime, limit=100 }
  Response: { entries: ActivityEntry[], count }
```

### Sleep Logging
```
POST   /api/v1/sleep
  Auth: JWT
  Request: { date, bedtimeUtc, wakeTimeUtc, qualityScore, restlessness?, notes? }
  Response: SleepEntry
  
GET    /api/v1/sleep
  Auth: JWT
  Query: { startDate, endDate, limit=30 }
  Response: { entries: SleepEntry[], count }
```

### CGM Integration
```
POST   /api/v1/cgm/authorize
  Auth: JWT
  Request: { provider: "dexcom" | "freestyle", authCode }
  Response: { success: true, lastSync }
  
POST   /api/v1/cgm/sync
  Auth: JWT
  Request: {}
  Response: { success: true, readingsAdded: number, lastSync }
  
GET    /api/v1/cgm/status
  Auth: JWT
  Response: { provider, lastSync, isConnected }
```

### Insights & Rules
```
GET    /api/v1/insights/latest
  Auth: JWT
  Response: { 
    insights: [ 
      { 
        category: "spike" | "pattern" | "recommendation",
        text: string,
        confidence: float,
        linkedDataId?: UUID
      }
    ]
  }
  
GET    /api/v1/rules
  Auth: JWT
  Query: { category?, isActive=true }
  Response: { rules: PersonalRule[], count }
```

### Regime
```
POST   /api/v1/regime
  Auth: JWT
  Request: { name, description, mealsPerDay, mealTimings, insulinSchedule, ... }
  Response: Regime
  
GET    /api/v1/regime
  Auth: JWT
  Response: { regimes: Regime[], active: Regime }
  
PATCH  /api/v1/regime/{id}
  Auth: JWT
  Request: { isActive?, ... }
  Response: Regime
```

### WebSocket: Real-Time Glucose
```
WS     /ws/glucose/{userId}
  Auth: JWT (via query param or header)
  Subscribe to: glucose_update
  Message: { type: "glucose_update", reading: GlucoseReading, timestamp }
```

---

## 5. Data Security & Compliance

### Authentication & Authorization
- **Password:** bcrypt (10+ rounds) + salting
- **Tokens:** JWT (HS256 or RS256)
  - Access token: 15-min expiry
  - Refresh token: 30-day expiry, rotated on use
- **Rate limiting:** 10 requests/second per user (API key), 5/second per IP for auth endpoints
- **2FA (optional for Phase 1):** Can add TOTP later

### Data Encryption
- **In-flight:** TLS 1.3 (all endpoints)
- **At rest:** AES-256 encryption for sensitive fields (password, CGM tokens, insulin data)
- **Database:** RDS encryption enabled; separate encryption keys per user (optional advanced approach)

### GDPR Compliance
- **Data export:** `/api/v1/user/export` endpoint returns JSON dump of all user data
- **Data deletion:** User can request permanent deletion; anonymizes records after 30-day grace period
- **Privacy policy:** Published on website; updated per legal review
- **Breach notification:** Automatic email to user within 72 hours (if breach detected)

### Audit Trail
```typescript
interface AuditLog {
  id: UUID;
  userId: UUID;
  action: "create_glucose" | "update_insulin" | "delete_food" | "login" | ...;
  resourceType: "glucose" | "insulin" | "food" | ...;
  resourceId: UUID;
  changesSummary: JSON; // { before: {...}, after: {...} }
  ipAddress: string;
  timestamp: timestamp;
}
```

All mutations (POST, PATCH, DELETE) logged automatically. Retention: 7 years (healthcare best practice).

---

## 6. Scalability & Performance Considerations

### Database Optimization
- **Hypertable for glucose:** TimescaleDB hypertables on `glucose_reading` table (auto-partitioned by time + userId)
- **Indexes:**
  - `(userId, timestamp DESC)` for recent readings
  - `(userId, createdAt)` for audit queries
  - `(userId)` for profile lookups
- **Query:** 7-day glucose fetch for one user: <100ms (TimescaleDB vectorized query)

### API Performance
- **Connection pooling:** PgBouncer (max 100 connections)
- **Caching layer:** Redis (optional, Phase 2)
  - Cache user profile, settings, recent insights (5-min TTL)
  - Avoid excessive queries to DB
- **Prepared statements:** All queries via Prisma; prevents SQL injection
- **Request throttling:** 100 requests/min per authenticated user

### Monitoring & Observability
- **Logs:** Pino structured JSON → CloudWatch (AWS)
- **Metrics:** Prometheus (optional Phase 2)
- **Alerts:** CloudWatch alarms for error rate >5%, DB connection pool >80%
- **APM:** Datadog or Sentry (error tracking)

---

## 7. Deployment & DevOps

### Local Development
```bash
# Clone repo
git clone <repo>
cd diabetic-ai

# Environment setup
cp .env.example .env.local
# Edit .env.local: DB_URL, JWT_SECRET, DEXCOM_CLIENT_ID, etc.

# Start services
docker-compose up -d
# Postgres, API, Redis (optional)

# Run migrations
npm run migrate

# Start dev server
npm run dev
# API on http://localhost:3000
```

### Staging Environment (AWS)
- RDS PostgreSQL (db.t3.micro, multi-AZ failover disabled for cost)
- EC2 t3.micro with Node.js + nginx
- GitHub Actions: auto-deploy on merge to `staging` branch
- Backup: daily RDS snapshots

### Production Environment (Phase 2)
- RDS PostgreSQL (db.t3.small, multi-AZ failover enabled)
- ECS Fargate cluster (auto-scaling 1–3 tasks)
- ALB (Application Load Balancer)
- CDN: CloudFront for static assets
- Backup: hourly RDS snapshots + WAL archiving

---

## 8. Tech Stack Summary Table

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| **Mobile** | React Native | Fast MVP; iOS + Android parity |
| **Backend** | Node.js + Express | Minimal, fast, mature; great for APIs |
| **Database** | PostgreSQL + TimescaleDB | Reliable, time-series optimized, GDPR-friendly |
| **Auth** | Passport.js + JWT | Stateless, scalable, industry-standard |
| **ORM** | Prisma | Type-safe, auto-migrations, excellent DX |
| **Validation** | Zod | Runtime type-checking, API schema validation |
| **Logging** | Pino | Structured JSON; fast; CloudWatch-friendly |
| **Testing** | Jest | Fast, comprehensive, well-documented |
| **Hosting** | AWS (RDS + EC2/Fargate) | Scalable, cost-effective for MVP, HIPAA-eligible |
| **IaC** | Terraform | Repeatable infra; git-tracked; CloudFormation alternative |
| **CI/CD** | GitHub Actions | Free for public/private repos; integrated with GitHub |

---

## 9. Known Gaps & Phase 2 Improvements

1. **ML Pipeline:** Phase 1 uses simple rule-based spike detection. Phase 2 adds LSTM glucose forecasting, correlation analysis, regime optimization.
2. **Caching:** Phase 1 all queries hit DB. Phase 2 adds Redis caching for profiles, insights.
3. **WebSocket Scale:** Phase 1 single-server WebSocket. Phase 2 adds Redis pub/sub for multi-server broadcast.
4. **Mobile Offline:** Phase 1 basic SQLite queue. Phase 2 adds conflict-free sync, periodic background sync.
5. **Advanced CGM:** Phase 1 Dexcom only. Phase 2 adds Freestyle, Medtronic, Garmin.
6. **Wearables:** Phase 2 adds Apple Health, Oura ring integration for activity/sleep.
7. **Admin Dashboard:** Phase 2 adds user analytics, cohort analysis, support tools.
8. **Notifications:** Phase 1 none. Phase 2 adds push notifications (spike alerts, regime reminders).
9. **Data Backup & Recovery:** Phase 1 RDS automated backups. Phase 2 adds cross-region replication, disaster recovery plan.
10. **HIPAA/FDA:** Phase 1 strong disclaimers, GDPR-ready. Phase 2 pursues HIPAA BAA, FDA 510(k) pathway.

---

## 10. Decision Log

### Decision 1: React Native vs. Native Apps
**Chosen:** React Native  
**Why:** Single codebase for iOS + Android; faster time to market (critical for MVP)  
**Tradeoff:** Slightly slower runtime performance (not critical for logging app); harder to match native UI polish (acceptable for MVP)  
**Revisit:** Phase 2, if user feedback indicates performance bottleneck

### Decision 2: PostgreSQL + TimescaleDB vs. MongoDB / InfluxDB
**Chosen:** PostgreSQL + TimescaleDB  
**Why:** ACID compliance (data integrity for health); time-series optimized; cost-effective; easier integration with Prisma; GDPR audit trails (SQL)  
**Tradeoff:** Steeper learning curve for time-series queries vs. InfluxDB  
**Revisit:** Not needed; Postgres scales to billions of rows with proper indexing

### Decision 3: Node.js + Express vs. Python FastAPI
**Chosen:** Node.js + Express  
**Why:** Faster startup (Lambdas boot faster); more npm libraries for healthcare; better ecosystem for real-time APIs  
**Tradeoff:** Python has better ML library ecosystem (but ML is Phase 2, separate codebase OK)  
**Revisit:** If ML pipeline becomes bottleneck, can separate into Python service (microservice)

### Decision 4: JWT Tokens vs. Session-Based Auth
**Chosen:** JWT  
**Why:** Stateless; easier to scale; works well with mobile + API-first architecture  
**Tradeoff:** Can't revoke tokens instantly (mitigated by short expiry + refresh rotation)  
**Revisit:** If real-time logout becomes critical, add Redis blacklist (Phase 2)

---

## 11. Next Steps

1. ✅ **Architecture approved:** CEO reviews; any changes noted
2. **API detailed spec:** MVP Engineer drafts OpenAPI (Swagger) doc
3. **Database schema:** MVP Engineer creates Prisma schema + migrations
4. **Mobile scaffold:** MVP Engineer scaffolds React Native app
5. **Backend starter:** MVP Engineer scaffolds Express API with auth, basic endpoints
6. **DevOps setup:** MVP Engineer configures GitHub Actions + Terraform
7. **Team kickoff:** All agents review, ask questions, start assigned tasks

---

**Authored by:** MVP Engineer  
**Reviewed by:** (pending CEO)  
**Approved:** (pending)  
**Last Updated:** 2026-03-17
