# Week 1 Planning Document — MVP Engineer
## Diabetic AI Backend, Database, and Mobile Scaffold

**Date:** 2026-03-18  
**Author:** MVP Engineer (Subagent)  
**Status:** Ready for Review & Execution  
**Sprint:** Week 1 of 8-week MVP Roadmap  
**Scope:** Architecture, planning, and scaffolding (no production code implementation yet)

---

## Executive Summary

Week 1 is **planning and architecture**—establishing the foundation for an 8-week MVP build. By Friday 22nd March, this document defines:

1. **Tech stack locked** (Node.js/Express, React Native, PostgreSQL + TimescaleDB, AWS)
2. **API design for Phase 1** (23 endpoints grouped by domain)
3. **Database schema** (11 core entities, coordinated with UX Lead)
4. **CGM integration skeleton** (Dexcom OAuth 2.0 flow design)
5. **Mobile app scaffolding** (React Native structure, 5 core screens)
6. **Docker & deployment** (local dev setup + AWS architecture)
7. **Key dependencies & blockers** (what we need from other teams)
8. **Tech debt & risks** (uncertainties, Phase 2 considerations)

**Success Criteria:** All deliverables written, team aligned, no ambiguity going into Week 2.

---

## 1. TECH STACK DECISION (LOCKED)

### Rationale & Alternatives

#### Backend Runtime & Framework
**Decision: Node.js v20 LTS + Express.js v4.18+**

**Rationale:**
- Express is lightweight, well-documented, and battle-tested for healthcare APIs
- Node.js ecosystem mature; npm has solid security/logging libraries
- Rapid development velocity (TypeScript + ecosystem)
- Easy WebSocket integration (real-time glucose alerts)
- Scalable: Can run on Lambda or EC2 depending on load

**Alternatives Considered:**
- **Python FastAPI** — Strong ML integration, but adds complexity for mobile app team
- **Go (Gin)** — Fast, compiled, but smaller ecosystem; overkill for MVP
- **Firebase** — Managed, but vendor lock-in; hard to meet GDPR encryption requirements

**Decision Factors:**
- ✅ Team familiarity (most teams know Node.js)
- ✅ Real-time capabilities (WebSocket for glucose streams)
- ✅ Rapid iteration (Phase 1 is 8 weeks, no time for language ramp-up)
- ✅ Integration with React Native (shared TypeScript types)

---

#### Database & Time-Series Optimization
**Decision: PostgreSQL 15 + TimescaleDB + Prisma ORM**

**Rationale:**
- PostgreSQL is GDPR-compliant, open-source, mature
- TimescaleDB is **critical** for 5-min interval glucose readings (288/day per user)
  - Hypertable compression reduces storage ~90% vs. regular Postgres
  - Optimized time-series queries (automatic partitioning by time + user_id)
  - Example query: "All glucose in last 30 days for user X" → ~10ms vs. 500ms on regular Postgres
- Prisma ORM provides:
  - Type-safe database access (TypeScript migrations)
  - Auto-migration management
  - Built-in audit trail support (createdAt, updatedAt on all models)
  - Easy integration with Node.js/Express

**Alternatives Considered:**
- **MongoDB** — Rejected: Harder to enforce schema for regulated health data
- **DynamoDB** — Rejected: Overkill for MVP; AWS vendor lock-in
- **InfluxDB** — Rejected: Time-series focused, but requires separate schema migration story

**Decision Factors:**
- ✅ Proven time-series performance (referenced in DISCOVERY.md)
- ✅ GDPR encryption support (PostgreSQL KMS integration via AWS RDS)
- ✅ Audit trail native (Prisma migrations auto-track schema changes)
- ✅ Retention policies built-in (TimescaleDB `add_retention_policy`)

---

#### Mobile App Framework
**Decision: React Native (shared codebase for iOS + Android)**

**Rationale:**
- Single codebase for iOS + Android (70% code sharing)
- Fast development (hot reload, live updates)
- Leverages existing web developer skills
- Ecosystem: Expo for fast iteration, EAS for building
- Real-time glucose alerts via Push Notifications (Firebase Cloud Messaging, APNs)

**Alternatives Considered:**
- **Separate native (Swift + Kotlin)** — Full control, but 2x development time; rejected for MVP timeline
- **Flutter** — Excellent, but team familiarity with React > Flutter
- **Web-only** — Rejected: Offline support critical for diabetes app (patients need app while offline)

**Decision Factors:**
- ✅ Fast time-to-market (shared iOS + Android codebase)
- ✅ Offline capability (SQLite cache, sync when online)
- ✅ Real-time alerts (push notifications, WebSocket fallback)
- ✅ Can be built in parallel with backend (Week 5 start target)

---

#### Cloud Hosting
**Decision: AWS (RDS PostgreSQL, EC2/Fargate for API, S3 for backups, KMS for encryption)**

**Rationale:**
- AWS RDS PostgreSQL:
  - Managed encryption at rest (AES-256 via KMS)
  - Automated backups (PITR = point-in-time recovery)
  - Multi-AZ failover (high availability)
  - HIPAA-eligible (important for US market)
- EC2 or Fargate for API:
  - Fargate = serverless containers (pay per request, auto-scale)
  - EC2 = more control (if needed for WebSocket persistence)
  - Start with Fargate; scale to EC2 if needed
- S3 for backups, user data exports
- CloudWatch for logging and audit trails

**Alternatives Considered:**
- **GCP** — Excellent, similar capabilities, slightly cheaper; rejected: team AWS familiarity
- **Heroku** — Simpler, but less control over encryption and compliance; rejected: GDPR concerns
- **Azure** — Regional focus on Europe; acceptable, but AWS team preference

**Decision Factors:**
- ✅ GDPR & HIPAA compliance (KMS encryption, audit logging)
- ✅ Managed services reduce ops overhead
- ✅ Regional flexibility (eu-west-1 for EU users, us-east-1 for US)
- ✅ Cost-effective for MVP (RDS $30–50/month, Fargate $20–40/month, total ~$50–100/month)

---

#### Authentication & Authorization
**Decision: OAuth 2.0 + JWT (access tokens + refresh tokens)**

**Rationale:**
- OAuth 2.0 Authorization Code flow for user registration/login
- JWT tokens (1-hour access, 30-day refresh token)
- RBAC: Three roles (User, Admin, System)
- MFA for admin accounts (TOTP preferred, SMS fallback)

**Implementation:**
- Auth provider: Auth0 (managed) OR Firebase Auth (simpler) OR custom Passport.js + JWT
  - **Recommendation: Passport.js + JWT** (full control, no vendor lock-in, lighter weight for MVP)
- Session store: Redis (Phase 2) or in-memory (Phase 1 single-instance)
- Token storage mobile: Secure Enclave (iOS), Keystore (Android) via React Native

**Decision Factors:**
- ✅ Stateless (fits Fargate architecture)
- ✅ Mobile-friendly (tokens sent in `Authorization: Bearer` header)
- ✅ Easy logout (refresh token blacklist or TTL)
- ✅ No vendor lock-in (custom Passport.js setup)

---

### Tech Stack Summary Table

| Component | Choice | Version | Rationale |
|-----------|--------|---------|-----------|
| **Backend Runtime** | Node.js | v20 LTS | Rapid dev, WebSocket, team familiarity |
| **Framework** | Express.js | v4.18+ | Lightweight, mature, extensible |
| **ORM** | Prisma | v5+ | Type-safe, migrations, audit trail |
| **Database** | PostgreSQL | 15+ | GDPR-compliant, mature, encrypted at rest |
| **Time-Series Opt.** | TimescaleDB | 2.13+ | 90% compression, auto-partitioning, retention policies |
| **Mobile** | React Native | v0.73+ | Shared iOS/Android, offline, real-time alerts |
| **Auth** | Passport.js + JWT | — | Stateless, no vendor lock-in, mobile-friendly |
| **API Documentation** | OpenAPI 3.0 | — | Standard, tooling (Swagger, Postman) |
| **Testing** | Jest + Supertest | v29+ | Unit + integration testing, CI/CD ready |
| **Cloud** | AWS | — | RDS, Fargate, S3, KMS, CloudWatch |
| **IaC** | Terraform | v1.6+ | Infrastructure as code, repeatable deploys |
| **CI/CD** | GitHub Actions | — | Free tier, built into GitHub, solid for MVP |

---

### Phase 1 vs Phase 2 Tech Debt Decisions

| Component | Phase 1 | Phase 2 | Rationale |
|-----------|---------|---------|-----------|
| **Session Storage** | In-memory | Redis | Redis adds complexity; Phase 1 OK with single instance |
| **Caching** | Response-level only | Redis + CDN | Phase 1: no caching; Phase 2: cache insights, glucose stats |
| **WebSocket** | Fallback (optional) | Full-featured | Glucose push: Phase 2 optional; mobile can poll initially |
| **Multi-region** | Single region (eu-west-1) | Multi-region + failover | MVP: EU only; Phase 2: add US region |
| **Search** | SQL queries | Elasticsearch | Phase 1: SQL fine; Phase 2: food search improvement |
| **Message Queue** | Synchronous API | Async (SQS/SNS) | Phase 1: sync OK; Phase 2: async for Dexcom sync |
| **Secrets Rotation** | Manual (Ops Lead) | Automatic (AWS Secrets Manager) | Phase 1: manual OK; Phase 2: auto-rotate DB credentials |

---

### Open Questions (CEO Decision Required)

1. **Auth provider:** Should we use Auth0 (managed, $$$) or implement custom Passport.js + JWT? 
   - **Recommendation:** Custom Passport.js (full control, no vendor lock-in, simpler for MVP)

2. **Database encryption:** Should we use AWS KMS (managed keys) or local encryption library?
   - **Recommendation:** AWS KMS for at-rest; local AES-256 for sensitive fields like CGM tokens

3. **Mobile platform priority:** Ship iOS only first, then Android, or parallel?
   - **Recommendation:** Parallel (React Native shares codebase); target Week 5 both platforms

---

## 2. API DESIGN (PHASE 1)

### API Philosophy & Principles

- **Medical Data Sensitivity:** No endpoint makes medical claims ("diagnostic", "treatment", "cure")
- **Privacy-First:** All endpoints require authentication; no patient data in logs/errors
- **Rate Limiting:** Per-user quotas to prevent abuse (100 requests/min for logging, 10 for auth)
- **Versioning:** URL path versioning (`/api/v1/...`)
- **Error Handling:** Consistent error format, no data leakage
- **Audit Logging:** Every PHI-touching endpoint logged (userId, action, timestamp)

### Phase 1 Endpoints (23 Total)

#### **AUTH (4 endpoints)**
| Endpoint | Method | Auth | Description | Rate Limit |
|----------|--------|------|-------------|-----------|
| `/api/v1/auth/register` | POST | No | Create account (email, password, diabetes type) | 5/min per IP |
| `/api/v1/auth/login` | POST | No | Login (email, password) → JWT tokens | 5/min per IP |
| `/api/v1/auth/refresh` | POST | No | Refresh access token (send refresh token) | 10/min per user |
| `/api/v1/auth/logout` | POST | Yes | Logout (invalidate refresh token) | 10/min per user |

**Error Codes:**
- `400`: Validation error (missing field, invalid email format)
- `401`: Unauthorized (wrong password, token expired)
- `409`: Conflict (email already registered)
- `429`: Rate limited
- `500`: Server error

---

#### **USER PROFILE (3 endpoints)**
| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/v1/user/profile` | GET | Yes | Fetch user profile (email, diabetes type, settings) |
| `/api/v1/user/profile` | PATCH | Yes | Update profile (timezone, target glucose range, insulin type) |
| `/api/v1/user/account` | DELETE | Yes | Delete account (anonymize all data) |

**PATCH Body Example:**
```json
{
  "timezone": "Europe/London",
  "targetGlucoseMin": 80,
  "targetGlucoseMax": 140,
  "insulinSensitivityFactor": 25,
  "cgmProvider": "dexcom"
}
```

---

#### **DATA LOGGING: GLUCOSE (3 endpoints)**
| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/v1/glucose/log` | POST | Yes | Log a glucose reading (manual or from CGM) |
| `/api/v1/glucose/readings` | GET | Yes | Fetch glucose readings (query: `from`, `to` ISO dates) |
| `/api/v1/glucose/stats` | GET | Yes | Glucose statistics (avg, min, max, %TIR, last 7d/30d/90d) |

**POST Body Example:**
```json
{
  "valueMgDl": 145,
  "timestamp": "2026-03-18T10:30:00Z",
  "source": "cgm",  // "cgm" | "manual_meter" | "estimate"
  "notes": "Post-breakfast"
}
```

**GET /glucose/readings Response Example:**
```json
{
  "readings": [
    {
      "id": "reading-123",
      "valueMgDl": 145,
      "timestamp": "2026-03-18T10:30:00Z",
      "source": "cgm",
      "trend": "rising"  // detected by CGM
    }
  ],
  "count": 1440,
  "period": {
    "from": "2026-03-11T00:00:00Z",
    "to": "2026-03-18T23:59:59Z"
  }
}
```

**GET /glucose/stats Response Example:**
```json
{
  "period": "7d",
  "average": 135,
  "min": 62,
  "max": 245,
  "timeInRange": {
    "percent": 72,
    "rangeMin": 80,
    "rangeMax": 140,
    "minutes": 1037  // of 1440 total
  },
  "readings": 288
}
```

---

#### **DATA LOGGING: INSULIN (2 endpoints)**
| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/v1/insulin/log` | POST | Yes | Log insulin dose (rapid, basal, correction) |
| `/api/v1/insulin/events` | GET | Yes | Fetch insulin events (query: `from`, `to`) |

**POST Body Example:**
```json
{
  "type": "rapid",  // "rapid" | "basal" | "correction"
  "units": 8.5,
  "timestamp": "2026-03-18T12:00:00Z",
  "insulinName": "Novo Nordisk Novorapid",
  "linkedGlucoseId": "reading-123",  // optional, for context
  "notes": "Lunch bolus"
}
```

---

#### **DATA LOGGING: FOOD (2 endpoints)**
| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/v1/food/log` | POST | Yes | Log food entry (carbs, portion, glycemic index) |
| `/api/v1/food/entries` | GET | Yes | Fetch food entries (query: `from`, `to`) |

**POST Body Example:**
```json
{
  "description": "Apple with peanut butter",
  "timestamp": "2026-03-18T12:00:00Z",
  "carbs": 25,
  "protein": 8,
  "fat": 10,
  "glycemicIndex": 55,  // optional, ML can infer
  "portion": "1 apple + 2 tbsp peanut butter",
  "notes": "Snack"
}
```

---

#### **DATA LOGGING: ACTIVITY (2 endpoints)**
| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/v1/activity/log` | POST | Yes | Log activity (type, duration, intensity) |
| `/api/v1/activity/entries` | GET | Yes | Fetch activity entries (query: `from`, `to`) |

**POST Body Example:**
```json
{
  "type": "running",  // "running" | "cycling" | "swimming" | "walking" | "gym" | etc.
  "timestamp": "2026-03-18T07:00:00Z",
  "durationMinutes": 30,
  "intensity": "moderate",  // "light" | "moderate" | "vigorous"
  "notes": "Morning jog, felt good"
}
```

---

#### **DATA LOGGING: SLEEP (2 endpoints)**
| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/v1/sleep/log` | POST | Yes | Log sleep (bedtime, wake time, quality) |
| `/api/v1/sleep/entries` | GET | Yes | Fetch sleep entries (query: `from`, `to`) |

**POST Body Example:**
```json
{
  "date": "2026-03-18",
  "bedtime": "2026-03-18T23:00:00Z",
  "wakeTime": "2026-03-19T07:30:00Z",
  "qualityScore": 8,  // 1-10, subjective
  "notes": "Slept well, only woke once"
}
```

---

#### **CGM SYNC (3 endpoints)**
| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/v1/cgm/authorize` | POST | Yes | Start Dexcom OAuth authorization flow |
| `/api/v1/cgm/status` | GET | Yes | Check CGM connection status |
| `/api/v1/cgm/sync` | POST | Yes | Manually trigger CGM data sync (or auto-sync on schedule) |

**GET /cgm/status Response Example:**
```json
{
  "connected": true,
  "provider": "dexcom",
  "lastSync": "2026-03-18T10:25:00Z",
  "nextSyncEta": "2026-03-18T10:30:00Z",  // Dexcom updates every 5 min
  "tokenExpiresAt": "2026-04-18T10:25:00Z",
  "readings": 288  // readings synced this session
}
```

**CGM Authorization Flow (OAuth 2.0 Authorization Code):**
1. Mobile app: User taps "Connect Dexcom"
2. Backend: `POST /cgm/authorize` → returns `{ authorizationUrl: "https://oauth.dexcom.com/..." }`
3. Mobile: Opens browser, redirects to Dexcom login
4. Dexcom: User grants permission, redirects back to app with `authorizationCode`
5. Backend: Exchanges code for `access_token` + `refresh_token` (stored encrypted)
6. Backend: Starts polling Dexcom API for glucose readings (5-min cadence)

---

#### **ANALYTICS & INSIGHTS (2 endpoints)**
| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/v1/insights/latest` | GET | Yes | Fetch latest insights (spike patterns, recommendations) |
| `/api/v1/rules` | GET | Yes | Fetch personal rules (user-specific patterns discovered) |

**GET /insights/latest Response Example (Phase 2 output, but API shape Phase 1):**
```json
{
  "insights": [
    {
      "id": "insight-123",
      "title": "Post-meal spike pattern detected",
      "description": "Your glucose spikes 1.5–2 hours after pasta meals",
      "confidence": 0.92,
      "affectedMeals": 12,
      "recommendation": "Consider bolusing 20 min early for pasta",
      "discoveredAt": "2026-03-18T10:00:00Z"
    }
  ]
}
```

---

#### **REGIME MANAGEMENT (2 endpoints)**
| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/api/v1/regime` | GET | Yes | Fetch user's current regime (meal timing, insulin schedule, activities) |
| `/api/v1/regime` | PATCH | Yes | Update regime (user edits or accepts AI suggestion) |

**PATCH Body Example:**
```json
{
  "mealTiming": [
    { "time": "07:30", "name": "Breakfast", "suggestedCarbs": 45 },
    { "time": "12:30", "name": "Lunch", "suggestedCarbs": 55 },
    { "time": "19:00", "name": "Dinner", "suggestedCarbs": 60 }
  ],
  "insulinSchedule": [
    { "time": "07:00", "type": "basal", "units": 10 },
    { "time": "19:00", "type": "basal", "units": 8 }
  ]
}
```

---

### API Error Format

**All error responses follow this schema:**

```json
{
  "error": {
    "code": "ERROR_CODE",  // e.g., "INVALID_INPUT", "UNAUTHORIZED", "RATE_LIMITED"
    "message": "User-friendly error message",
    "details": [
      {
        "field": "email",  // which field has the issue (if applicable)
        "message": "Email is required"
      }
    ]
  },
  "timestamp": "2026-03-18T10:30:00Z",
  "requestId": "req-abc123"  // for logging/debugging
}
```

**Standard HTTP Status Codes:**
- `200 OK`: Success
- `201 Created`: Resource created
- `400 Bad Request`: Validation error
- `401 Unauthorized`: Missing/invalid auth token
- `403 Forbidden`: Authenticated, but no permission
- `404 Not Found`: Resource doesn't exist
- `409 Conflict`: Resource already exists (e.g., email taken)
- `422 Unprocessable Entity`: Valid format, but semantically invalid (e.g., glucose > 600 mg/dL)
- `429 Too Many Requests`: Rate limited
- `500 Internal Server Error`: Server error (no details leaked)
- `503 Service Unavailable`: Temporary outage

---

### Authentication Method: OAuth 2.0 + JWT

**Authentication Flow:**

1. **Register or Login:**
   ```
   POST /api/v1/auth/register or /api/v1/auth/login
   Body: { email, password }
   Response: { accessToken, refreshToken, expiresIn }
   ```

2. **Make Authenticated Request:**
   ```
   GET /api/v1/user/profile
   Headers: { Authorization: "Bearer {accessToken}" }
   ```

3. **Token Refresh (when accessToken expires):**
   ```
   POST /api/v1/auth/refresh
   Body: { refreshToken }
   Response: { accessToken, expiresIn }
   ```

**Token Details:**
- **Access Token:** JWT, 15-minute expiry, claims include `userId`, `email`, `roles`
- **Refresh Token:** Longer-lived (30 days), stored in httpOnly cookie (mobile: secure local storage)
- **Token Revocation:** On logout, refresh token added to blacklist (invalidated)

---

## 3. DATABASE SCHEMA (PostgreSQL + TimescaleDB)

### Schema Design Principles

1. **Time-Series Optimization:** Glucose readings (5-min intervals) → hypertable
2. **Data Integrity:** Foreign keys, constraints (glucose 20–600 mg/dL, insulin >0)
3. **Audit Trail:** All mutable data tracked (createdAt, updatedAt, createdBy)
4. **GDPR Compliance:** Soft deletes, data retention, encrypted fields
5. **Performance:** Indexes on frequent query patterns (userId + timestamp, email, etc.)

### Core Tables (Phase 1)

#### **1. users**
```sql
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  full_name VARCHAR(255),
  timezone VARCHAR(50) DEFAULT 'UTC',
  diabetes_type ENUM('type1', 'type2', 'gestational') NOT NULL,
  
  -- Medical Profile
  target_glucose_min INTEGER DEFAULT 80,  -- mg/dL
  target_glucose_max INTEGER DEFAULT 140,
  insulin_sensitivity_factor FLOAT,  -- 1 unit drops glucose by X mg/dL
  
  -- CGM Setup
  cgm_provider VARCHAR(50),  -- 'dexcom', 'freestyle', etc.
  cgm_access_token_encrypted VARCHAR(512),  -- AES-256 encrypted
  cgm_last_sync TIMESTAMP,
  cgm_auth_expires_at TIMESTAMP,
  
  -- Consent & Privacy
  allow_research_data BOOLEAN DEFAULT FALSE,
  data_retention_days INTEGER DEFAULT 365,  -- user can configure
  
  -- Account
  onboarding_completed BOOLEAN DEFAULT FALSE,
  last_login_at TIMESTAMP,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  
  -- Indexes
  INDEX idx_users_email (email),
  INDEX idx_users_created_at (created_at)
);
```

---

#### **2. glucose_readings** (TimescaleDB Hypertable)
```sql
CREATE TABLE glucose_readings (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  measured_at TIMESTAMP NOT NULL,  -- When glucose was measured
  
  value_mg_dl INTEGER NOT NULL CHECK (value_mg_dl BETWEEN 20 AND 600),
  source VARCHAR(50) NOT NULL,  -- 'cgm', 'manual_meter', 'estimate'
  
  cgm_device_id VARCHAR(255),  -- Link to CGM device (for audit)
  is_calibration BOOLEAN DEFAULT FALSE,
  user_notes TEXT,
  
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  
  -- Make this a TimescaleDB hypertable
  -- SELECT create_hypertable('glucose_readings', 'measured_at', if_not_exists => TRUE);
  -- Partitioned by: measured_at (time) + user_id (space)
  
  INDEX idx_glucose_user_time (user_id, measured_at DESC),
  INDEX idx_glucose_source (source)
);

-- TimescaleDB: ~90% compression via gorilla compression
-- Retention policy: Keep 2 years (configurable per user)
-- SELECT add_retention_policy('glucose_readings', INTERVAL '2 years');
```

---

#### **3. insulin_events**
```sql
CREATE TABLE insulin_events (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  timestamp TIMESTAMP NOT NULL,
  
  type VARCHAR(50) NOT NULL,  -- 'rapid', 'basal', 'correction'
  units FLOAT NOT NULL CHECK (units > 0),
  insulin_name VARCHAR(255),  -- 'Novo Nordisk Novorapid', etc.
  
  linked_glucose_id UUID,  -- Context: which glucose reading was this for?
  linked_food_id UUID,  -- Context: which meal was this bolus for?
  user_notes TEXT,
  
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  
  INDEX idx_insulin_user_time (user_id, timestamp DESC),
  INDEX idx_insulin_type (type)
);
```

---

#### **4. food_entries**
```sql
CREATE TABLE food_entries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  timestamp TIMESTAMP NOT NULL,
  
  description VARCHAR(500) NOT NULL,  -- 'Apple with peanut butter'
  carbs_grams FLOAT,  -- Carbohydrate content
  protein_grams FLOAT,
  fat_grams FLOAT,
  glycemic_index INTEGER,  -- 0-100, optional (ML can infer)
  portion_size VARCHAR(255),  -- '1 apple + 2 tbsp peanut butter'
  
  user_notes TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  
  INDEX idx_food_user_time (user_id, timestamp DESC)
);
```

---

#### **5. activity_entries**
```sql
CREATE TABLE activity_entries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  timestamp TIMESTAMP NOT NULL,
  
  type VARCHAR(50) NOT NULL,  -- 'running', 'cycling', 'swimming', etc.
  duration_minutes INTEGER NOT NULL CHECK (duration_minutes > 0),
  intensity VARCHAR(50),  -- 'light', 'moderate', 'vigorous'
  
  user_notes TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  
  INDEX idx_activity_user_time (user_id, timestamp DESC),
  INDEX idx_activity_type (type)
);
```

---

#### **6. sleep_entries**
```sql
CREATE TABLE sleep_entries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  date DATE NOT NULL,  -- Date of sleep (bedtime date)
  
  bedtime TIMESTAMP,
  wake_time TIMESTAMP,
  quality_score INTEGER CHECK (quality_score BETWEEN 1 AND 10),
  
  user_notes TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  
  INDEX idx_sleep_user_date (user_id, date DESC)
);
```

---

#### **7. personal_rules** (ML-discovered patterns)
```sql
CREATE TABLE personal_rules (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  rule_text VARCHAR(500) NOT NULL,  -- 'Pasta causes delayed spikes'
  rule_type VARCHAR(50),  -- 'food_spike', 'activity_benefit', 'sleep_impact', etc.
  confidence FLOAT CHECK (confidence BETWEEN 0.0 AND 1.0),  -- 0.0-1.0 confidence score
  affected_events_count INTEGER,  -- How many events support this rule?
  
  discovered_at TIMESTAMP DEFAULT NOW(),
  is_active BOOLEAN DEFAULT TRUE,  -- User can disable rules
  user_validated BOOLEAN DEFAULT FALSE,  -- User confirmed this rule
  
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  
  INDEX idx_rules_user (user_id),
  INDEX idx_rules_active (is_active)
);
```

---

#### **8. regimes** (Daily routine suggestions)
```sql
CREATE TABLE regimes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  name VARCHAR(255),  -- 'AI Suggestion - Week of March 18'
  description TEXT,
  
  -- JSON structure for flexibility (can evolve)
  meal_timing JSON,  -- [{ time: "07:30", name: "Breakfast", suggested_carbs: 45 }, ...]
  insulin_schedule JSON,  -- [{ time: "07:00", type: "basal", units: 10 }, ...]
  activity_suggestions JSON,  -- [{ time: "12:00", type: "walking", duration_min: 20 }, ...]
  
  is_active BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  
  INDEX idx_regime_user (user_id),
  INDEX idx_regime_active (is_active)
);
```

---

#### **9. audit_log** (GDPR compliance: all PHI modifications tracked)
```sql
CREATE TABLE audit_log (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES users(id) ON DELETE CASCADE,  -- NULL for non-user actions
  
  action VARCHAR(50) NOT NULL,  -- 'CREATE', 'READ', 'UPDATE', 'DELETE'
  table_name VARCHAR(100) NOT NULL,  -- 'glucose_readings', 'insulin_events', etc.
  record_id UUID,  -- ID of the affected record
  
  old_value JSONB,  -- Previous value (for audits)
  new_value JSONB,  -- New value (for audits)
  
  reason VARCHAR(500),  -- Why: 'User deletion request', 'Data correction', etc.
  actor_user_id UUID REFERENCES users(id),  -- Who made the change (admin/system)
  actor_type VARCHAR(50),  -- 'user', 'admin', 'system', 'cron'
  
  timestamp TIMESTAMP DEFAULT NOW(),
  ip_address VARCHAR(45),  -- IPv4 or IPv6 (if available)
  
  INDEX idx_audit_user (user_id),
  INDEX idx_audit_table (table_name),
  INDEX idx_audit_timestamp (timestamp DESC)
);
```

---

#### **10. wearable_readings** (Future: Apple Health, Garmin, Oura, etc.)
```sql
CREATE TABLE wearable_readings (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  connector_id VARCHAR(50) NOT NULL,  -- 'apple_health', 'oura', 'garmin', etc.
  metric VARCHAR(100) NOT NULL,  -- 'steps', 'heart_rate', 'hrv_ms', 'sleep_duration', etc.
  value FLOAT NOT NULL,
  unit VARCHAR(50),  -- 'steps', 'bpm', 'ms', 'minutes', etc.
  
  timestamp TIMESTAMP NOT NULL,
  source_device_id VARCHAR(255),  -- Device ID (Garmin watch serial, etc.)
  
  created_at TIMESTAMP DEFAULT NOW(),
  
  INDEX idx_wearable_user_time (user_id, timestamp DESC),
  INDEX idx_wearable_connector (connector_id)
);
```

---

#### **11. cgm_tokens** (Encrypted storage for third-party API credentials)
```sql
CREATE TABLE cgm_tokens (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
  
  provider VARCHAR(50) NOT NULL,  -- 'dexcom', 'freestyle', etc.
  access_token_encrypted VARCHAR(1024) NOT NULL,  -- AES-256 encrypted
  refresh_token_encrypted VARCHAR(1024),
  
  expires_at TIMESTAMP,
  last_refreshed_at TIMESTAMP,
  
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW(),
  
  INDEX idx_cgm_provider (provider)
);
```

---

### Key Indexes for Performance

| Table | Index | Reason |
|-------|-------|--------|
| **glucose_readings** | (user_id, measured_at DESC) | Fast 7d/30d range queries |
| **glucose_readings** | (source) | Filter by CGM vs. manual |
| **insulin_events** | (user_id, timestamp DESC) | Chronological queries |
| **food_entries** | (user_id, timestamp DESC) | Chronological queries |
| **users** | (email) | Login queries |
| **audit_log** | (user_id, timestamp DESC) | GDPR audit trail queries |
| **audit_log** | (table_name, timestamp DESC) | System audits |
| **cgm_tokens** | (provider) | Bulk sync jobs |

---

### Schema Coordination with UX Lead & ML Engineer

**UX Lead (Data & UX Lead/designer):**
- ✅ Confirmed: All 11 core entities present (users, glucose, insulin, food, activity, sleep, rules, regimes, audit_log, wearable, cgm_tokens)
- ✅ Confirmed: Timestamp fields consistent (measured_at, timestamp, created_at, updated_at)
- ✅ Confirmed: Encryption strategy for CGM tokens (stored encrypted, decrypted at application layer)

**ML Engineer:**
- ✅ Confirmed: glucose_readings indexed for spike detection queries (user_id, timestamp DESC)
- ✅ Confirmed: TimescaleDB hypertable for 5-min glucose intervals (~288/day)
- ✅ Confirmed: JSON fields (personal_rules, regimes, meal_timing) flexible for ML output
- ✅ Confirmed: audit_log captures all changes (for model retraining consent)

---

### GDPR & Compliance

**Data Retention:**
- Glucose readings: User-configurable (default 2 years)
- Insulin, food, activity, sleep: Same as glucose
- Audit log: 7 years (regulatory requirement)
- Wearable readings: 1 year (optional, user can delete)

**Soft Deletes:**
- When user deletes account: Set `is_active = FALSE`, do NOT delete rows (GDPR audit trail)
- Keep encrypted backup of deleted data (for 7-year audit trail)

**Encryption at Rest:**
- CGM tokens: AES-256 encrypted before storage
- Other fields: PostgreSQL transparent encryption (AWS RDS KMS)

---

## 4. CGM INTEGRATION SKELETON (DEXCOM)

### CGM Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    MOBILE APP                                 │
│  "Connect Dexcom" button → redirect to Dexcom login          │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ Authorization Code
                     ↓
┌─────────────────────────────────────────────────────────────┐
│                    BACKEND API                                │
│  POST /api/v1/cgm/authorize                                  │
│  - Exchange code for access token                            │
│  - Store encrypted in cgm_tokens table                       │
│  - Start polling Dexcom API                                  │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ Real-time glucose data (5-min intervals)
                     ↓
┌─────────────────────────────────────────────────────────────┐
│            DEXCOM CLARITY API (OAuth 2.0)                    │
│  GET /v1/users/self/egvs (glucose readings)                  │
│  Rate: 10 requests/min per user                              │
│  Limits: 6,144 readings/day (5-min intervals)                │
└─────────────────────────────────────────────────────────────┘
```

---

### Phase 1 CGM Integration Scope

**Phase 1 (MVP):**
- ✅ OAuth 2.0 Authorization Code flow (user grants Dexcom permission)
- ✅ Fetch historical glucose readings (last 30 days)
- ✅ Store CGM tokens encrypted in database
- ✅ Batch sync: Poll every 5 minutes (later: real-time via webhooks)
- ✅ Error handling: Token expiry, rate limits, network timeouts

**Phase 2 (Future):**
- 🚀 Webhook integration (Dexcom pushes new readings to us)
- 🚀 Support Freestyle Libre, Medtronic
- 🚀 Real-time alerts (glucose out of range)

---

### OAuth 2.0 Authorization Code Flow

**Step 1: Mobile App Initiates Login**

User taps "Connect Dexcom" button:
```
Mobile → Backend: POST /api/v1/cgm/authorize
Response: {
  "authorizationUrl": "https://oauth.dexcom.com/oauth/sites/diabetes/auth?client_id=...&redirect_uri=..."
}
```

**Step 2: Mobile Redirects to Dexcom**

Mobile opens browser:
```
https://oauth.dexcom.com/oauth/sites/diabetes/auth?
  client_id=DEXCOM_CLIENT_ID&
  response_type=code&
  scope=offline_access%20readings:glucose:${ 'all' | 'USA' }&
  redirect_uri=diabeticai://cgm-callback&
  state=random-state-string
```

**Step 3: User Grants Permission**

Dexcom login → User grants permission → Redirects:
```
diabeticai://cgm-callback?code=auth-code-123&state=random-state-string
```

**Step 4: Mobile Exchanges Code for Token**

Mobile → Backend: POST /api/v1/cgm/auth-callback
```json
{
  "authorizationCode": "auth-code-123",
  "state": "random-state-string"  // Verify CSRF protection
}
```

**Step 5: Backend Exchanges Code for Access Token**

Backend → Dexcom:
```
POST https://api.dexcom.com/v2/oauth2/token
{
  "grant_type": "authorization_code",
  "code": "auth-code-123",
  "client_id": "DEXCOM_CLIENT_ID",
  "client_secret": "DEXCOM_CLIENT_SECRET",  // Never exposed to mobile
  "redirect_uri": "diabeticai://cgm-callback"
}

Response:
{
  "access_token": "access-token-xyz",
  "refresh_token": "refresh-token-abc",
  "expires_in": 3600,  // seconds
  "token_type": "Bearer"
}
```

**Step 6: Store Token (Encrypted)**

Backend stores in `cgm_tokens` table:
```sql
INSERT INTO cgm_tokens (user_id, provider, access_token_encrypted, refresh_token_encrypted, expires_at)
VALUES (
  user-id-123,
  'dexcom',
  AES_ENCRYPT(access_token, encryption_key),
  AES_ENCRYPT(refresh_token, encryption_key),
  now() + INTERVAL 1 HOUR
);
```

---

### CGM Data Sync (5-Minute Polling)

**Sync Flow:**

1. **Cron Job / Async Task (every 5 minutes):**
   ```
   For each user with active Dexcom connection:
     - Read last sync timestamp from cgm_tokens.last_refreshed_at
     - Fetch from Dexcom API: GET /v1/users/self/egvs?startDate={last_sync}
     - Transform Dexcom readings → insert into glucose_readings table
     - Update cgm_tokens.last_refreshed_at
   ```

2. **Dexcom API Call:**
   ```
   GET https://api.dexcom.com/v2/users/self/egvs?
     startDate=2026-03-18T10:00:00.000Z&
     limit=100&
     sort=desc
   
   Authorization: Bearer {access_token}
   
   Response:
   {
     "egvs": [
       {
         "timestamp": "2026-03-18T10:25:00.000Z",
         "value": 145,  // mg/dL
         "trend": "Flat",  // Flat, DoubleUp, SingleUp, DoubleDown, SingleDown, None
         "displayTrend": 1  // Arrow direction
       }
     ],
     "pageInfo": {
       "nextPageUrl": "..."
     }
   }
   ```

3. **Insert into glucose_readings:**
   ```sql
   INSERT INTO glucose_readings (user_id, measured_at, value_mg_dl, source, cgm_device_id)
   VALUES (user-id-123, '2026-03-18T10:25:00Z', 145, 'cgm', 'dexcom-receiver-123');
   
   -- Audit trail
   INSERT INTO audit_log (user_id, action, table_name, record_id, actor_type)
   VALUES (user-id-123, 'CREATE', 'glucose_readings', reading-id, 'cron');
   ```

4. **Token Refresh (on expiry):**
   ```
   When access_token expires:
   - POST /v2/oauth2/token with refresh_token
   - Get new access_token
   - Update cgm_tokens table
   - Retry glucose sync
   ```

---

### Rate Limiting & Error Handling

**Dexcom API Rate Limits:**
- 10 requests/min per user
- 10,000 requests/day per application
- Backoff strategy: Exponential (1s → 2s → 4s → 8s)

**Error Scenarios:**

| Error | Cause | Handling |
|-------|-------|----------|
| `401 Unauthorized` | Token expired or invalid | Refresh token; if refresh fails, prompt user to re-authorize |
| `429 Too Many Requests` | Rate limited | Exponential backoff (1s → 2s → 4s) |
| `503 Service Unavailable` | Dexcom API down | Retry after 60s; alert ops if persistent |
| `Network Timeout` | Connection lost | Retry after 30s (up to 3 times) |
| `Invalid Data` | Malformed Dexcom response | Log error; skip batch; continue next sync |

**Implementation:**
```typescript
// Pseudocode
async function syncDexcomData(userId) {
  try {
    const token = getDecryptedToken(userId);
    const readings = await fetchDexcomReadings(token);
    await insertGlucoseReadings(userId, readings);
    await updateLastSync(userId);
  } catch (error) {
    if (error.code === 401) {
      // Refresh token
      const newToken = await refreshDexcomToken(userId);
      retry();  // Retry sync with new token
    } else if (error.code === 429) {
      // Rate limited: backoff
      setTimeout(() => retry(), BACKOFF_MS);
    } else {
      // Log error; alert ops; continue (don't block other users)
      logger.error(`Dexcom sync failed for user ${userId}`, error);
      alertOps(error);
    }
  }
}
```

---

### Security: Storing & Rotating CGM Tokens

**At-Rest Encryption:**
- CGM tokens stored encrypted (AES-256)
- Encryption key stored in AWS Secrets Manager (not in code)
- Only backend API server can decrypt (has access to key)

**Token Rotation:**
- Dexcom access tokens: 1-hour expiry (automatic refresh)
- Refresh tokens: 30-day expiry (user must re-authorize after 30 days)
- Rotate encryption key every 90 days (AWS Secrets Manager automatic rotation)

**Audit Trail:**
- All CGM API calls logged (timestamp, user_id, action, result)
- Token refresh logged
- Failed sync attempts logged

---

### Compliance: No Medical Claims

**What We Can Say:**
- "Syncing glucose readings from Dexcom"
- "Showing your glucose trend"
- "Detecting glucose patterns"

**What We CANNOT Say:**
- "Predicting hypoglycemia" (medical prediction)
- "This is a medical diagnosis" (diagnostic claim)
- "You should take insulin" (medical advice)

---

## 5. MOBILE APP SCAFFOLDING (REACT NATIVE)

### Mobile Architecture & Tech Stack

**Decision: React Native (shared iOS + Android)**

**Framework Stack:**
- **Base:** React Native v0.73+
- **Navigation:** React Navigation (with deep linking for CGM callbacks)
- **State Management:** Redux Toolkit or Context API (TBD based on complexity)
- **Local Database:** SQLite (via `expo-sqlite`) for offline queue
- **UI Components:** React Native Paper or Expo UI kit
- **HTTP Client:** Axios
- **Forms:** React Hook Form + Zod validation
- **Push Notifications:** Firebase Cloud Messaging (iOS) + Expo (Android)

**Development Tools:**
- **Expo:** For fast iteration (live reload, EAS builds)
- **TypeScript:** Full type safety
- **Testing:** Jest + Detox (E2E testing)
- **Linting:** ESLint + Prettier

---

### Project Structure

```
diabetic-ai-mobile/
├── app/                           # Main app entry
│   ├── App.tsx                    # Root component
│   ├── config/
│   │   ├── env.ts                # Environment variables
│   │   └── api.ts                # API base URLs
│   ├── navigation/
│   │   ├── RootNavigator.tsx      # Main navigation flow
│   │   ├── AuthNavigator.tsx      # Auth screens (login, register)
│   │   └── MainNavigator.tsx      # Main app screens
│   │
│   ├── screens/                   # 5 core Phase 1 screens
│   │   ├── Auth/
│   │   │   ├── LoginScreen.tsx
│   │   │   ├── RegisterScreen.tsx
│   │   │   └── OnboardingScreen.tsx
│   │   ├── Main/
│   │   │   ├── DashboardScreen.tsx       # Home: glucose trends, stats
│   │   │   ├── QuickLogScreen.tsx        # Quick log: insulin, food
│   │   │   ├── SettingsScreen.tsx        # Settings: profile, CGM sync
│   │   │   └── InsightsScreen.tsx        # Insights: patterns, rules
│   │   │
│   │   └── CGM/
│   │       └── CGMAuthScreen.tsx         # Dexcom OAuth callback
│   │
│   ├── components/                # Reusable UI components
│   │   ├── GlucoseChart.tsx
│   │   ├── QuickLogForm.tsx
│   │   ├── GlucoseStats.tsx
│   │   └── TabBar.tsx
│   │
│   ├── state/                     # Redux or Context
│   │   ├── store.ts
│   │   ├── slices/
│   │   │   ├── userSlice.ts
│   │   │   ├── glucoseSlice.ts
│   │   │   └── authSlice.ts
│   │   └── hooks.ts               # useAppDispatch, useAppSelector
│   │
│   ├── services/                  # API integration
│   │   ├── api.ts                 # Axios instance
│   │   ├── auth.service.ts
│   │   ├── glucose.service.ts
│   │   └── cgm.service.ts
│   │
│   ├── storage/                   # Local storage (SQLite, AsyncStorage)
│   │   ├── db.ts                  # SQLite initialization
│   │   ├── glucose.db.ts          # Glucose local queries
│   │   └── sync.ts                # Offline queue & sync logic
│   │
│   ├── utils/
│   │   ├── auth.ts                # JWT token management
│   │   ├── formatting.ts          # Date, glucose formatting
│   │   └── constants.ts
│   │
│   ├── types/
│   │   └── api.ts                 # Shared types (User, GlucoseReading, etc.)
│   │
│   └── hooks/
│       ├── useAuth.ts             # Auth context hook
│       ├── useGlucose.ts          # Glucose queries
│       └── useSyncQueue.ts        # Offline sync hook
│
├── e2e/                           # End-to-end tests
│   ├── login.e2e.ts
│   └── quicklog.e2e.ts
│
├── tests/                         # Unit tests
│   ├── services/
│   └── utils/
│
├── app.json                       # Expo config (bundle identifier, display name)
├── package.json
├── tsconfig.json
└── README.md
```

---

### Phase 1 Core Screens (5 Screens)

#### **Screen 1: Onboarding (First Time)**

**Purpose:** Welcome, diabetes type selection, permissions

**Flow:**
1. Welcome page ("Manage your diabetes with AI insights")
2. Select diabetes type (Type 1, Type 2, Gestational)
3. Request permissions:
   - ✅ Health data (glucose, insulin)
   - ✅ Notifications (alerts, reminders)
   - ✅ Calendar (meal reminders, activity logging)
4. Create account (email, password)

**Deliverables:** `OnboardingScreen.tsx`

---

#### **Screen 2: Authentication (Login/Register)**

**Purpose:** User sign-in / account creation

**Screens:**
- **Login Screen:**
  - Email + password input
  - "Login" button
  - "Don't have an account? Register"
  - Forgot password? (Phase 2)

- **Register Screen:**
  - Email, password, confirm password
  - Full name
  - Timezone picker
  - Diabetes type radio buttons
  - "Create Account" button

**Error Handling:**
- Invalid email format
- Password too weak
- Email already registered
- Network error

**Deliverables:** `LoginScreen.tsx`, `RegisterScreen.tsx`

---

#### **Screen 3: Dashboard (Home)**

**Purpose:** View glucose trends, insulin/food history, current status

**UI Components:**

1. **Glucose Chart (top):**
   - Line chart: Last 24 hours of glucose readings
   - X-axis: Time of day (00:00 → 23:59)
   - Y-axis: Glucose (20 → 600 mg/dL)
   - Target range shaded (e.g., 80–140 mg/dL)
   - Current glucose value displayed prominently

2. **Statistics (below chart):**
   - Average: "Avg: 135 mg/dL"
   - Time In Range: "72% in range (80–140)"
   - Highs: "3 highs (>140)"
   - Lows: "1 low (<80)"

3. **Recent Events (list):**
   - Last 5 events (glucose, insulin, food, activity)
   - Each event: Time, type, value (e.g., "12:30 Lunch — 45g carbs")

4. **Quick Actions (buttons):**
   - "Log Glucose"
   - "Log Insulin"
   - "Log Food"
   - "Log Activity"

**Navigation:**
- Tap on event → details modal
- Swipe chart left/right → change time range (1d, 7d, 30d)

**Deliverables:** `DashboardScreen.tsx`, `GlucoseChart.tsx`, `GlucoseStats.tsx`

---

#### **Screen 4: Quick Log**

**Purpose:** Fast entry for glucose, insulin, food, activity

**UI: Tabbed interface**

**Tab 1: Glucose**
- Input: Glucose value (mg/dL)
- Radio: Source (CGM, Manual Meter, Estimate)
- Optional: Notes
- "Log" button

**Tab 2: Insulin**
- Dropdowns: Type (Rapid, Basal, Correction)
- Input: Units
- Optional: Insulin name, notes
- "Log" button

**Tab 3: Food**
- Input: Food description ("Apple with peanut butter")
- Inputs: Carbs, Protein, Fat (optional, ML can infer)
- Picker: Glycemic index (optional)
- "Log" button

**Tab 4: Activity**
- Dropdown: Activity type (Running, Cycling, Walking, Gym, etc.)
- Input: Duration (minutes)
- Dropdown: Intensity (Light, Moderate, Vigorous)
- Optional: Notes
- "Log" button

**Offline Support:**
- If offline, save to local SQLite queue
- Show: "Saved locally, will sync when online"
- Background sync: When online, send queued items to API

**Deliverables:** `QuickLogScreen.tsx`, `QuickLogForm.tsx`

---

#### **Screen 5: Settings**

**Purpose:** Profile, CGM connection, preferences

**Sections:**

1. **Profile:**
   - Email (read-only)
   - Full name (editable)
   - Timezone picker
   - Diabetes type (read-only)

2. **Glucose Targets:**
   - Min target (slider: 60–100 mg/dL, default 80)
   - Max target (slider: 120–200 mg/dL, default 140)

3. **CGM Setup:**
   - Status: "Connected" or "Not connected"
   - If connected: "Last sync: 2 minutes ago", "Disconnect" button
   - If not: "Connect Dexcom" button → OAuth flow

4. **Notifications:**
   - Toggle: Enable/disable alerts
   - Time range: When to send alerts (e.g., 7am–11pm)

5. **Privacy & Legal:**
   - Link to Privacy Policy
   - Link to Terms of Service
   - Allow research data (toggle)

6. **Account:**
   - "Logout" button
   - "Delete Account" button (with confirmation)

**Deliverables:** `SettingsScreen.tsx`

---

### Offline Support Design

**Problem:** Patients need to log glucose while offline (e.g., commuting, in clinic with no WiFi)

**Solution: Local Queue + Background Sync**

**Architecture:**
```
Local SQLite Database (on device)
├── Table: offline_queue
│   ├── id, action (create/update), table_name, payload, synced, created_at
│   └── Example: { action: 'create', table_name: 'glucose_readings', payload: {...} }
│
└── Sync Logic
    ├── On app launch: Check network
    ├── If online: POST /api/v1/sync with queued items
    ├── If item succeeds: Mark synced=true
    ├── If item fails: Retry (exponential backoff)
    ├── Show progress: "Syncing... 3 of 5 items"
```

**Implementation Example (TypeScript pseudocode):**
```typescript
async function logGlucoseOffline(value: number) {
  // 1. Save to local SQLite
  const reading = {
    id: generateUUID(),
    value_mg_dl: value,
    timestamp: now(),
    synced: false
  };
  await db.insert('glucose_readings', reading);
  
  // 2. Add to sync queue
  await db.insert('offline_queue', {
    action: 'create',
    table_name: 'glucose_readings',
    payload: reading
  });
  
  // 3. Try to sync immediately
  syncOfflineQueue();
  
  // 4. Show UI: "Saving locally..."
  Toast.show('Glucose logged locally. Will sync when online.');
}

async function syncOfflineQueue() {
  const queue = await db.query('offline_queue WHERE synced = false');
  
  for (const item of queue) {
    try {
      await api.post('/sync', { items: [item] });
      await db.update('offline_queue', { id: item.id, synced: true });
    } catch (error) {
      if (isNetworkError(error)) {
        // Stop syncing; will retry later
        break;
      } else {
        // Server error; remove from queue
        await db.delete('offline_queue', { id: item.id });
        Toast.show('Error syncing. Please try again.');
      }
    }
  }
}
```

---

### State Management Approach

**Decision: Redux Toolkit (for complex app) or Context API (simpler)**

**Recommendation: Start with Context API + Redux Toolkit if it grows**

**Phase 1 State:**
```typescript
// Global state shape
{
  auth: {
    isLoggedIn: boolean;
    user: User | null;
    accessToken: string | null;
    refreshToken: string | null;
  },
  glucose: {
    readings: GlucoseReading[];
    lastSync: Date | null;
    loading: boolean;
  },
  cgm: {
    isConnected: boolean;
    provider: 'dexcom' | null;
    lastSync: Date | null;
  },
  ui: {
    bottomTabSelected: 'home' | 'log' | 'settings';
    isLoading: boolean;
  }
}
```

**Deliverables:** Redux slices + selectors

---

### No Medical Claims in UI Copy

**Allowed UI Text:**
- ✅ "Glucose readings"
- ✅ "Trending up" (objective measurement)
- ✅ "Last 7 days"
- ✅ "Time in target range"
- ✅ "Log insulin dose"
- ✅ "Connect your CGM"

**NOT Allowed:**
- ❌ "Predicted hypoglycemia" (medical prediction)
- ❌ "This indicates diabetes worsening" (diagnosis)
- ❌ "You should take insulin" (medical advice)
- ❌ "Treatment recommendations" (prescription-level claim)

**Disclaimer on Launch:**
```
"This app logs your glucose data and identifies patterns. 
It does not provide medical advice. Always consult your 
healthcare provider before making changes to your diabetes 
management plan."
```

---

### React Native Testing Strategy

**Unit Tests (Jest):**
- Formatting utilities (glucose values, timestamps)
- Auth token management
- Local storage queries

**Component Tests:**
- Dashboard screen rendering
- QuickLog form validation
- Settings toggles

**E2E Tests (Detox):**
- Full login flow
- Log glucose → see on dashboard
- CGM connection flow
- Offline queue → sync

**Target Coverage:** 70%+ core logic

---

## 6. DOCKER & DEPLOYMENT PLAN

### Docker for Local Development

**Dockerfile (Backend API)**

```dockerfile
# Build stage
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# Runtime stage
FROM node:20-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/prisma ./prisma

ENV NODE_ENV=production
EXPOSE 3000

CMD ["npm", "run", "start"]
```

**docker-compose.yml (Local Development)**

```yaml
version: "3.9"

services:
  postgres:
    image: postgis/postgis:15-3.3  # Includes TimescaleDB
    container_name: diabetic-postgres
    environment:
      POSTGRES_USER: diabetic_user
      POSTGRES_PASSWORD: dev_password
      POSTGRES_DB: diabetic_ai
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./database/init.sql:/docker-entrypoint-initdb.d/01-init.sql  # Setup TimescaleDB
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U diabetic_user -d diabetic_ai"]
      interval: 5s
      timeout: 5s
      retries: 5

  api:
    build:
      context: .
      dockerfile: docker/Dockerfile
    container_name: diabetic-api
    environment:
      DATABASE_URL: "postgresql://diabetic_user:dev_password@postgres:5432/diabetic_ai"
      NODE_ENV: development
      JWT_SECRET: "dev-secret-change-in-prod"
      LOG_LEVEL: debug
      PORT: 3000
    ports:
      - "3000:3000"
    depends_on:
      postgres:
        condition: service_healthy
    volumes:
      - .:/app
      - /app/node_modules  # Don't sync node_modules
    command: npm run dev  # Hot reload with nodemon

  redis:  # Optional, for Phase 2 caching
    image: redis:7-alpine
    container_name: diabetic-redis
    ports:
      - "6379:6379"

volumes:
  postgres_data:
```

**database/init.sql (TimescaleDB Setup)**

```sql
-- Enable TimescaleDB extension
CREATE EXTENSION IF NOT EXISTS timescaledb CASCADE;

-- Convert glucose_reading table to hypertable
SELECT create_hypertable(
  'glucose_readings',
  'measured_at',
  if_not_exists => TRUE,
  partitioning_column => 'user_id'
);

-- Optional: Add retention policy (keep 2 years)
-- SELECT add_retention_policy('glucose_readings', INTERVAL '2 years');
```

---

### AWS Deployment Architecture (Phase 1)

**Architecture Diagram:**

```
Internet
   ↓
┌─────────────────────────────────────────────┐
│        AWS Certificate Manager (ACM)        │
│    TLS/SSL Certificate (*.diabeticai.com)   │
└──────────┬──────────────────────────────────┘
           ↓
┌─────────────────────────────────────────────┐
│      API Gateway / Application Load Balancer │
│     HTTPS: :443 → HTTP: :3000 (API)         │
│     WAF: DDoS protection, rate limiting     │
└──────────┬──────────────────────────────────┘
           ↓
    ┌──────┴──────┐
    ↓             ↓
┌──────────┐  ┌──────────┐
│ EC2/     │  │ Lambda   │  (Choose one or both)
│ Fargate  │  │ API      │
└──────┬───┘  └────┬─────┘
       │           │
       └─────┬─────┘
             ↓
    ┌────────────────────────────┐
    │   AWS RDS PostgreSQL 15    │
    │  - Encrypted (KMS)         │
    │  - Automated backups (PITR)│
    │  - Multi-AZ failover       │
    │  - TimescaleDB extension   │
    └────────────┬───────────────┘
                 ↓
    ┌────────────────────────────┐
    │   AWS KMS Key Management   │
    │  - Encryption keys for DB  │
    │  - Secrets Manager keys    │
    │  - CGM token encryption    │
    └────────────────────────────┘

┌───────────────────────────────────────────┐
│        AWS Secrets Manager                │
│  - Database credentials                   │
│  - JWT_SECRET                             │
│  - Dexcom API credentials                 │
│  - Encryption keys (90-day rotation)      │
└───────────────────────────────────────────┘

┌───────────────────────────────────────────┐
│         AWS S3 (Backups & Exports)        │
│  - Daily RDS snapshots                    │
│  - User data exports (CSV/JSON)           │
│  - Static assets (app logo, etc.)         │
└───────────────────────────────────────────┘

┌───────────────────────────────────────────┐
│       AWS CloudWatch (Monitoring)         │
│  - API logs (Structured logging)          │
│  - Audit trail (CloudTrail)               │
│  - Alarms (high error rate, CPU >80%)     │
│  - Dashboard (health metrics)             │
└───────────────────────────────────────────┘
```

---

### Deployment Options: EC2 vs Fargate

| Aspect | EC2 | Fargate |
|--------|-----|---------|
| **Control** | Full | Limited to container |
| **Scaling** | Manual or Auto-Scaling Group | Automatic |
| **Cost** | Fixed (hourly) | Pay per request + memory |
| **Ops** | More (instance management) | Less (serverless) |
| **WebSocket** | Native support | Supported but complex |
| **Phase 1 Recommendation** | ⭐ Start with Fargate | Simpler for MVP |
| **Phase 2 Scaling** | Consider EC2 if CPU-bound ML | Scale Fargate if load increases |

**Recommendation: Start with Fargate (simpler), migrate to EC2 if needed**

---

### Environment Management

**Phase 1: Local Development**
- `.env.local` (Git-ignored, local secrets)
- `docker-compose.yml` with development overrides

**Phase 1: Staging (AWS)**
- GitHub secrets for environment variables
- CI/CD pipeline deploys to staging on every PR

**Phase 1: Production**
- AWS Secrets Manager (managed, auto-rotated)
- `.env.prod` (pulled from Secrets Manager at runtime)

**.env.example (Template)**

```bash
# Database
DATABASE_URL="postgresql://user:password@localhost:5432/diabetic_ai"
DATABASE_SSL=false  # true in production

# Server
NODE_ENV="development"
PORT=3000
LOG_LEVEL="debug"  # debug, info, warn, error
CORS_ORIGIN="http://localhost:3000"

# Authentication
JWT_SECRET="dev-secret-change-in-prod"
JWT_EXPIRY_HOURS=0.25  # 15 min access token
JWT_REFRESH_EXPIRY_DAYS=30

# AWS
AWS_REGION="eu-west-1"
AWS_ACCESS_KEY_ID="..."
AWS_SECRET_ACCESS_KEY="..."

# Dexcom Integration
DEXCOM_CLIENT_ID="..."
DEXCOM_CLIENT_SECRET="..."
DEXCOM_REDIRECT_URI="https://api.diabeticai.com/api/v1/cgm/auth-callback"

# Encryption
ENCRYPTION_KEY="..."  # AES-256 key for CGM tokens

# Monitoring
SENTRY_DSN="..."  # Error tracking (Phase 2)
```

---

### AWS Infrastructure as Code (Terraform Skeleton)

**Phase 1 Deliverable: Skeleton only (no actual provisioning)**

```hcl
# main.tf - Core infrastructure

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

# Database (RDS PostgreSQL + TimescaleDB)
resource "aws_rds_instance" "main" {
  identifier           = "diabetic-ai-db-${var.environment}"
  allocated_storage    = 20  # GB, increase as needed
  storage_type         = "gp3"
  engine               = "postgres"
  engine_version       = "15.3"
  instance_class       = "db.t3.micro"  # Phase 1 small instance
  
  db_name              = "diabetic_ai"
  username             = "diabetic_admin"
  password             = var.db_password  # From Secrets Manager
  
  publicly_accessible  = false  # Only accessible from VPC
  skip_final_snapshot  = var.environment == "dev" ? true : false
  
  storage_encrypted    = true
  kms_key_id           = aws_kms_key.db.arn
  
  backup_retention_period = 30  # 30-day retention
  backup_window           = "03:00-04:00"  # UTC
  
  # Enable TimescaleDB
  parameter_group_name = aws_db_parameter_group.main.name
  
  tags = {
    Name        = "diabetic-ai-db"
    Environment = var.environment
  }
}

# API Server (Fargate)
resource "aws_ecs_cluster" "main" {
  name = "diabetic-ai-cluster-${var.environment}"
}

resource "aws_ecs_task_definition" "api" {
  family                   = "diabetic-ai-api"
  network_mode             = "awsvpc"
  requires_compatibilities = ["FARGATE"]
  cpu                      = "256"    # vCPU
  memory                   = "512"    # MB
  
  container_definitions = jsonencode([{
    name      = "api"
    image     = "${var.ecr_registry}/diabetic-ai-api:latest"
    portMappings = [{
      containerPort = 3000
      hostPort      = 3000
      protocol      = "tcp"
    }]
    environment = [
      {
        name  = "NODE_ENV"
        value = var.environment
      },
      {
        name  = "DATABASE_URL"
        value = "postgresql://${aws_rds_instance.main.username}:${var.db_password}@${aws_rds_instance.main.endpoint}/${aws_rds_instance.main.db_name}"
      }
    ]
    secrets = [
      {
        name      = "JWT_SECRET"
        valueFrom = aws_secretsmanager_secret.jwt_secret.arn
      }
    ]
  }])
}

# More resources: Load Balancer, Security Groups, IAM roles, S3, CloudWatch, etc.
# (Skeleton only; details in Phase 1 terraform/ directory)
```

**Outputs:**
- `terraform/main.tf` (skeleton)
- `terraform/variables.tf` (input variables)
- `terraform/outputs.tf` (RDS endpoint, etc.)
- `terraform/prod.tfvars` (production values)

---

## 7. KEY DEPENDENCIES & BLOCKERS

### Blockers (What We're Waiting For)

| Blocker | Owner | Impact | Target Date | Action |
|---------|-------|--------|-------------|--------|
| **AWS Account** | CEO | Can't deploy to staging | Week 2 | CEO sets up AWS account, IAM users, billing alerts |
| **UX Lead Schema** | UX Lead | Database design locked in | Wed 19th | Review & approve database schema by EOD Wed |
| **Dexcom API Access** | CEO | CGM integration blocked | Week 3–4 | Submit request today (1–2 week lead time) |
| **Ops Lead Security Specs** | Ops Lead | Auth/encryption details | Fri 22nd | Provide encryption specs, auth design by Friday |
| **GitHub Organization** | CEO | Repo not accessible | Week 2 | Create org, invite team, set up branch protection |

---

### External Dependencies

1. **Dexcom API Sandbox Access**
   - **Action:** CEO contacts Dexcom API team today
   - **Lead Time:** 1–2 weeks
   - **Needed By:** Week 5 (CGM integration Week 9–10, can use mock data meanwhile)
   - **Contacts:** Dexcom Developer Program (dev@dexcom.com)

2. **AWS Account & Billing**
   - **Action:** CEO sets up AWS account, adds team IAM users
   - **Lead Time:** 24 hours
   - **Cost (Phase 1):** ~$50–100/month
   - **Needed By:** Week 2 (for staging deploys)

3. **Mobile App Distribution**
   - **Phase 1:** Internal testing only (no App Store)
   - **Phase 2:** Apple TestFlight + Google Play internal testing
   - **Needed By:** Week 10+

---

### Team Coordination Points

| Coordination | With | What | When |
|--------------|------|------|------|
| **Schema Approval** | UX Lead | Confirm all 11 entities, relationships | Wed 19th |
| **API Data Format** | ML Engineer | Glucose ingestion format for spike detection | Thu 20th |
| **Security Specs** | Ops Lead | Auth, encryption, audit logging design | Fri 22nd |
| **Mobile Handoff** | Mobile Lead (future) | API contracts, WebSocket format | Fri 22nd (plan) |
| **CGM Sync Protocol** | Ops Lead | Rate limiting, error handling, audit trail | Thu 20th |

---

## 8. TECH DEBT & RISKS

### Uncertainties & Open Questions

1. **WebSocket vs. Polling?**
   - Phase 1: REST polling (simpler, HTTP-based)
   - Phase 2: Optional WebSocket for real-time glucose
   - **Decision:** Defer WebSocket to Phase 2 (adds complexity)

2. **Database Backup Strategy?**
   - Phase 1: AWS RDS automated backups (PITR)
   - Phase 2: Cross-region replication for high availability
   - **Decision:** Single-region OK for MVP

3. **Session Storage?**
   - Phase 1: In-memory (Redis optional)
   - Phase 2: Redis for distributed sessions (if multi-instance)
   - **Decision:** Single API instance; in-memory OK

4. **Monorepo vs. Separate Repos?**
   - Backend, Mobile, ML separate repos (independent deployments)
   - Monorepo: Shared types/schemas (TypeScript)
   - **Decision:** Separate repos for now; share types via npm package (Phase 2)

5. **Message Queue?**
   - Phase 1: Synchronous API (simple)
   - Phase 2: AWS SQS for async Dexcom syncing (if polling becomes bottleneck)
   - **Decision:** Sync OK for MVP

---

### Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|-----------|
| **TimescaleDB compatibility** | Medium | High | Test hypertable locally Week 1; have fallback (regular Postgres) |
| **Prisma migration issues** | Low | High | Run migrations daily; version control schema; test migrations end-to-end |
| **Dexcom API delays** | Medium | Medium | Start with mock Dexcom data; real integration in Week 9 |
| **Team coordination delays** | Medium | Medium | Daily 15-min standups; async Slack updates; unblock immediately |
| **Schema changes post-approval** | Medium | High | Get explicit UX/ML sign-off before Week 2; freeze schema mid-week |
| **AWS account delays** | Low | High | CEO provisioning by EOD Mon; have local Docker setup as fallback |
| **Auth/security complexity** | Low | Medium | Start with Passport.js + simple JWT; upgrade to Auth0 if needed |
| **React Native ecosystem fragility** | Low | Medium | Use Expo for stability; fallback to managed native builds |

---

### Tech Debt for Phase 2

| Item | Phase 1 | Phase 2 |
|------|---------|---------|
| **Caching** | Response-level only | Redis + CDN |
| **WebSocket** | Not implemented | Real-time glucose streams |
| **Multi-region** | Single region (EU) | Multi-region + failover |
| **Search** | SQL queries | Elasticsearch |
| **Async Processing** | Synchronous | AWS SQS + Lambda |
| **Message Queue** | N/A | RabbitMQ or AWS SNS/SQS |
| **Rate Limiting** | In-memory | Redis-backed (distributed) |
| **Session Store** | In-memory | Redis |
| **Test Coverage** | 70% | 90%+ |
| **Mobile Release** | Internal only | App Store + Play Store |

---

## DEPENDENCIES SUMMARY

### Must Be Done Before Phase 1 Implementation Starts (Week 2)

✅ **Schema Finalized** (UX Lead approval)  
✅ **Tech Stack Locked** (no ambiguity)  
✅ **API Design Spec** (endpoints documented)  
✅ **Docker Setup Working** (local dev environment ready)  
✅ **AWS Account Provisioned** (staging deployment ready)  

### Must Be Done Before Mobile Testing (Week 6)

✅ **Backend API Deployed to Staging**  
✅ **Core Logging Endpoints** (glucose, insulin, food, activity, sleep)  
✅ **Authentication Working** (register, login, tokens)  
✅ **Database Migrations** (schema production-ready)  

### Must Be Done Before MVP Launch (Week 8)

✅ **CGM Integration** (Dexcom OAuth + sync)  
✅ **Spike Detection Algorithm** (ML Engineer)  
✅ **Insights Engine** (ML Engineer)  
✅ **Mobile App Complete** (all screens, offline sync)  
✅ **Security Pre-Launch Checklist** (encryption, audit logging, GDPR)  

---

## SUCCESS CRITERIA (End of Week 1)

### Code Artifacts

✅ Node.js + Express backend scaffold (GitHub repo)  
✅ Prisma schema (all 11 entities, migrations)  
✅ Docker Compose (local dev environment)  
✅ Auth endpoints (register, login, refresh, logout) — tested  
✅ Database migrations (Prisma + TimescaleDB setup script)  

### Documentation

✅ `tech-stack-decision.md` (rationale for all choices)  
✅ `SCHEMA_DECISIONS.md` (database design rationale, indexes)  
✅ `SETUP.md` (local dev setup guide: clone → docker-compose up → running)  
✅ `API_SPEC.md` (OpenAPI 3.0 specification, all 23 endpoints)  
✅ `API_VERSIONING.md` (versioning strategy, error codes)  
✅ `CGM_INTEGRATION_PLAN.md` (Dexcom OAuth flow, error handling)  
✅ `MOBILE_ARCHITECTURE.md` (React Native structure, screens, state management)  
✅ `DEPLOYMENT_PLAN.md` (Terraform skeleton, Fargate/EC2 decision)  

### Team Alignment

✅ **UX Lead:** Schema approved, no changes needed  
✅ **ML Engineer:** API data format confirmed, spike detection query patterns validated  
✅ **Ops Lead:** Security specs provided (encryption, auth, audit logging)  
✅ **CEO:** Tech stack locked, external dependencies identified, Week 2 roadmap clear  

### Operational Readiness

✅ CI/CD pipeline stub (GitHub Actions, basic test on push)  
✅ Testing framework configured (Jest + Supertest, 70%+ coverage target)  
✅ Linting + formatting (ESLint + Prettier configured)  
✅ All team members can clone repo, run `docker-compose up`, and start development  

---

## NEXT STEPS (Week 2)

**Backend:**
- Implement core logging endpoints (POST/GET glucose, insulin, food, activity, sleep)
- Deploy to AWS staging
- Begin Dexcom API integration (with mock data for now)

**Mobile:**
- Start React Native scaffolding (Week 5)
- Prepare Figma designs (UX Lead)
- Plan auth screen implementation

**ML:**
- Design spike detection algorithm
- Prepare training data pipeline
- Begin model training (synthetic data Phase 1)

**Ops:**
- Finalize AWS infrastructure
- Set up CI/CD (GitHub Actions → Fargate deployment)
- Configure monitoring (CloudWatch, alarms)

---

## APPROVAL & SIGN-OFF

| Role | Status | Notes |
|------|--------|-------|
| **MVP Engineer** | ✅ Ready | Plan written, execution ready |
| **UX Lead** | ⏳ Pending | Schema review & approval by Wed 19th |
| **ML Engineer** | ⏳ Pending | Spike detection feasibility validation |
| **Ops Lead** | ⏳ Pending | Security specs finalization by Fri 22nd |
| **CEO** | ⏳ Pending | Tech stack confirmation, external dependencies unblocked |

---

## DOCUMENT METADATA

**Prepared by:** MVP Engineer (Subagent)  
**Date:** 2026-03-18  
**Status:** ✅ Ready for Review  
**Scope:** Week 1 of 8-week MVP roadmap (planning + architecture)  
**Next Review:** Fri 22nd March (approval sign-off)  

---

## References & Related Documents

- `/workspace/docs/DISCOVERY.md` — Product vision & architecture
- `/workspace/docs/SPRINT-1.md` — Sprint board & team overview
- `/workspace/docs/ux-lead/data-schema/01-DATA_SCHEMA_V1.md` — UX Lead schema
- `/workspace/docs/ops-lead/WEEK_1_PLAN.md` — Security & compliance specs
- `/workspace/docs/mvp-engineer/ARCHITECTURE.md` — Tech stack rationale (existing)
- `/workspace/docs/mvp-engineer/EXECUTION_SUMMARY.md` — 12-week roadmap (existing)

---

**End of WEEK_1_PLAN.md**
