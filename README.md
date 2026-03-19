# Diabetic AI - MVP Backend & Infrastructure

**Version:** 0.1.0 (Week 1 Scaffold)  
**Status:** 🟡 **In Development** — Phase 1 MVP (target: 2026-06-18)  
**Author:** Diabetic AI MVP Team  
**Repository:** git@github.com:jasonminimac/diabetic-ai.git

---

## 📋 Project Overview

**Diabetic AI** is an AI-powered diabetes management platform that transforms reactive glucose management into proactive, data-driven self-care.

**Phase 1 (MVP) Goal:**
- Glucose logging from Dexcom CGM (sandbox first, production Week 3–4)
- Spike detection algorithm (ML pipeline, F1 > 0.80)
- Personal insights dashboard
- Mobile app (iOS/Android via React Native)
- Local Docker deployment for 1–5 pilot users

**Success Criteria:**
- Founder (Seb) uses app daily with real CGM data
- 3+ genuine insights per week, verified against lived experience
- Zero critical bugs affecting workflow
- End-to-end spike detection pipeline working

---

## 🏗️ Architecture

### Tech Stack (Locked)
- **Backend:** Node.js v20 LTS + Express.js 4.18
- **Mobile:** React Native + Expo
- **Database:** PostgreSQL 15 + TimescaleDB (time-series)
- **ORM:** Prisma (TypeScript-first, migrations)
- **Deployment:** Docker Compose (Phase 1), AWS Fargate + RDS (Phase 2)
- **Auth:** JWT (token-based, OAuth 2.0 for Dexcom)
- **Encryption:** AES-256 (at rest, CGM tokens), TLS 1.3 (in transit)

### Folder Structure

```
diabetic-ai/
├── backend/              # Node.js/Express API
│   ├── src/
│   │   ├── api/         # Route handlers
│   │   ├── db/          # Database utilities
│   │   ├── middleware/  # Auth, logging, error handling
│   │   ├── services/    # Business logic
│   │   └── utils/       # Helpers
│   ├── prisma/
│   │   ├── schema.prisma    # Database schema (locked with UX Lead)
│   │   └── migrations/      # Database version control
│   ├── tests/           # Jest test suite
│   ├── Dockerfile       # Production multi-stage build
│   ├── Dockerfile.dev   # Development build
│   ├── package.json
│   └── tsconfig.json
├── mobile/              # React Native app (Phase 1 setup only)
│   ├── screens/         # Auth, Dashboard, Quick Log, Settings
│   ├── services/        # API client, state management
│   └── app.json
├── ml/                  # Python ML pipeline (separate repo, referenced)
│   └── spike_detector/  # Spike detection algorithm
├── scripts/             # Helper scripts (DB init, etc.)
├── docker-compose.yml   # Local dev: Postgres + Backend + Redis
├── .env.example         # Environment template
├── .gitignore
└── README.md            # This file
```

---

## 🚀 Quick Start (Local Development)

### Prerequisites
- Docker & Docker Compose
- Node.js v20+
- Git

### 1. Clone & Setup

```bash
git clone git@github.com:jasonminimac/diabetic-ai.git
cd diabetic-ai

# Copy environment template
cp .env.example .env

# (Optional) Update .env with your Dexcom sandbox credentials
# DEXCOM_CLIENT_ID=4ImAYL7wlPKTbzGLoQmeqxMCZsZBfsBV
# DEXCOM_CLIENT_SECRET=<get from developer.dexcom.com>
```

### 2. Start Local Services

```bash
# Start PostgreSQL, backend, and optional Redis
docker-compose up -d

# Verify containers are running
docker-compose ps

# View backend logs
docker-compose logs -f backend
```

### 3. Initialize Database

```bash
# Run Prisma migrations
docker-compose exec backend npm run db:push

# Verify schema
docker-compose exec backend npx prisma studio
```

### 4. Test API

```bash
# Health check
curl http://localhost:3000/health

# Should return:
# {"status":"ok","timestamp":"2026-03-19T...","version":"0.1.0"}
```

### 5. Stop Services

```bash
docker-compose down

# To delete volumes (reset database)
docker-compose down -v
```

---

## 🔐 Security (Phase 1)

### Implemented
- ✅ Helmet.js (HTTP headers hardening)
- ✅ CORS (localhost + React Native dev servers)
- ✅ Rate limiting (100 req/15 min per IP)
- ✅ Request logging + audit trail schema
- ✅ HTTPS/TLS ready (Phase 2 deployment)

### In Progress (Week 2–3)
- 🟡 JWT token-based auth
- 🟡 AES-256 encryption for CGM tokens
- 🟡 GDPR consent flows
- 🟡 API endpoint authorization

### Phase 2+
- 🔲 AWS KMS integration
- 🔲 GDPR data export/deletion
- 🔲 Advanced session management
- 🔲 Two-factor authentication

---

## 📊 Database Schema (Locked)

**11 Core Entities** (coordinated with UX Lead):

| Entity | Purpose | TimescaleDB? |
|--------|---------|--------------|
| `User` | Identity, profile, settings | ✅ Indexed by email, createdAt |
| `GlucoseReading` | CGM glucose values (288/day per user) | ✅ Hypertable (user_id + timestamp) |
| `InsulinEvent` | Insulin administration logs | ✅ Indexed (user_id + timestamp) |
| `FoodEntry` | Meal logs (description, carbs, etc.) | ✅ Indexed (user_id + timestamp) |
| `ActivityEntry` | Exercise/movement logs | ✅ Indexed (user_id + timestamp) |
| `SleepEntry` | Sleep quality/duration | ✅ One per day per user |
| `PersonalRule` | Discovered patterns ("white rice → spike") | ✅ Indexed (user_id + activeFlag) |
| `Regime` | Daily AI recommendations (meal times, insulin) | ✅ JSON flexibility, versioning |
| `SpikeEvent` | ML-detected glucose spikes | ✅ Hypertable (user_id + peakTime) |
| `DailyInsight` | Cached insights (one per day per user) | ✅ Indexed (user_id + date) |
| `AuditLog` | GDPR compliance trail | ✅ Indexed (user_id + timestamp) |
| `CgmToken` | Encrypted OAuth tokens | ✅ Indexed (user_id) |

**Notes:**
- All timestamps are ISO 8601
- All sensitive fields (CGM tokens, etc.) are AES-256 encrypted
- Soft deletes + retention policies for GDPR Article 17
- Audit trail on all PHI modifications

---

## 🔌 API Spec (Phase 1)

### Endpoints Overview

**Auth** (4 endpoints)
- `POST /api/v1/auth/register` — User registration
- `POST /api/v1/auth/login` — Login with email/password
- `POST /api/v1/auth/refresh` — Refresh JWT token
- `POST /api/v1/auth/logout` — Logout (invalidate token)

**CGM Integration** (3 endpoints)
- `POST /api/v1/cgm/authorize` — Dexcom OAuth callback
- `GET /api/v1/cgm/status` — CGM sync status
- `POST /api/v1/cgm/sync` — Manual sync trigger

**Glucose Logging** (2 endpoints)
- `POST /api/v1/glucose/log` — Log a glucose reading
- `GET /api/v1/glucose/history` — Fetch readings (time range, pagination)

**Insulin Logging** (2 endpoints)
- `POST /api/v1/insulin/log` — Log insulin administration
- `GET /api/v1/insulin/history` — Fetch insulin records

**Food Logging** (2 endpoints)
- `POST /api/v1/food/log` — Log a meal
- `GET /api/v1/food/history` — Fetch food entries

**Activity Logging** (2 endpoints)
- `POST /api/v1/activity/log` — Log activity/exercise
- `GET /api/v1/activity/history` — Fetch activity records

**Sleep Logging** (2 endpoints)
- `POST /api/v1/sleep/log` — Log sleep
- `GET /api/v1/sleep/history` — Fetch sleep records

**Analytics & Insights** (2 endpoints)
- `GET /api/v1/insights/daily` — Daily insights (spikes, patterns, recommendations)
- `GET /api/v1/insights/food-correlations` — Food trigger analysis

**Regime Management** (2 endpoints)
- `GET /api/v1/regime/suggestions` — AI-suggested regime
- `PUT /api/v1/regime/active` — Update active regime

**User Profile** (3 endpoints)
- `GET /api/v1/user/profile` — Fetch profile
- `PUT /api/v1/user/profile` — Update profile
- `DELETE /api/v1/user/profile` — Soft delete user

**Total: 23 Phase 1 endpoints** (all specified in `SHARED-API-CONTRACT.md`)

---

## 🧠 ML Integration (External Service)

The ML pipeline runs as a **separate microservice** (`ml-service`) communicating with the backend via internal HTTP.

**Key Integration Points:**
- `POST /v1/ml/glucose/ingest` — Backend sends CGM readings
- `POST /v1/ml/spike/detect` — Trigger spike analysis
- `GET /v1/ml/insights/daily` — Fetch daily insights

**Data Flow:**
```
Mobile App
  ↓ (POST /api/v1/glucose/log)
Backend API
  ↓ (POST /v1/ml/glucose/ingest via service JWT)
ML Service
  ├─ Validate & buffer readings
  ├─ Run spike detection (≥6 readings = 30 min window)
  ├─ Analyze patterns (food, activity, stress)
  └─ Store insights to shared DB
  ↑
Backend API
  ↓ (GET /v1/ml/insights/daily)
Mobile App
```

**ML Spec Reference:** See `workspace/docs/SHARED-API-CONTRACT.md` for full integration spec.

---

## 🧪 Testing (Phase 1 Setup)

```bash
# Run test suite (Jest)
npm run test

# Watch mode
npm run test -- --watch

# Coverage report
npm run test -- --coverage
```

**Phase 1 Coverage Target:** 60% (core paths)  
**Phase 2+ Target:** 80%+ (comprehensive)

---

## 📦 Deployment

### Phase 1 (Local Docker Compose)
```bash
docker-compose up -d
# Runs: PostgreSQL, Backend, optional Redis
# Cost: £0 (local)
```

### Phase 2+ (AWS)
```bash
# Planned: AWS Fargate + RDS + ALB + KMS
terraform init
terraform plan -out=tfplan
terraform apply tfplan
# Cost: ~£50–100/month for 5–20 users
```

---

## 📝 Development Workflow

### Week 1–2: API Scaffolding
- [x] Backend app structure
- [ ] Auth endpoints (JWT)
- [ ] Database migrations
- [ ] Dexcom OAuth integration (sandbox)

### Week 3–4: Core Features
- [ ] Glucose logging + sync
- [ ] Spike detection algorithm
- [ ] Basic dashboard (mobile)
- [ ] Dexcom production upgrade

### Week 5–8: Refinement & Testing
- [ ] Pilot user testing with Seb
- [ ] Algorithm validation
- [ ] UX polish
- [ ] Security audit
- [ ] Launch readiness

---

## 🚨 Important Notes

### Compliance & Safety
- ✅ No diagnostic claims ("this app diagnoses diabetes")
- ✅ Medical disclaimer required on launch
- ✅ GDPR/HIPAA awareness built-in
- ✅ Audit trail for all PHI access
- 🟡 Legal review in progress (healthcare lawyer)

### Data Privacy
- All glucose data is treated as Protected Health Information (PHI)
- User consent required before data collection
- Right to export/deletion (GDPR Article 15/17)
- Secure deletion of sensitive fields after 24 months

### Known Limitations (Phase 1)
- No real-time WebSocket alerts (polling only)
- Single CGM brand (Dexcom; Freestyle Libre in Phase 2)
- No wearable integration (Phase 2)
- Basic ML (spike detection only; predictive models Phase 2+)

---

## 🔗 Related Docs

- **Architecture:** `/workspace/docs/DISCOVERY.md`
- **API Spec:** `/workspace/docs/SHARED-API-CONTRACT.md`
- **Sprint Board:** `/workspace/docs/SPRINT-1.md`
- **Week 1 Plan:** `/workspace/docs/mvp-engineer/WEEK_1_PLAN.md`
- **Database Schema:** `/backend/prisma/schema.prisma` (this repo)

---

## 👥 Team & Contact

**Founder/Pilot User:** Seb (Type 1 diabetic)  
**MVP Engineer:** (@floor1-ceo, subagent)  
**ML Engineer:** (@floor1-ceo, subagent)  
**UX Lead:** (@floor1-ceo, subagent)  
**Regulatory & Ops Lead:** (@floor1-ceo, subagent)

---

## 📅 Timeline

| Phase | Weeks | Status | Target |
|-------|-------|--------|--------|
| **Phase 1** | 1–12 | 🟡 In Progress | 2026-06-18 |
| **Phase 2** | 13–24 | 🔲 Planned | Post-launch |
| **Phase 3+** | 25+ | 🔲 Planned | TBD |

---

## 📄 License

**PROPRIETARY** — Diabetic AI Ltd. All rights reserved.  
Unauthorized copying, modification, or distribution prohibited.

---

**Last Updated:** 2026-03-19  
**Next Review:** Week 2 Standup (2026-03-25)
