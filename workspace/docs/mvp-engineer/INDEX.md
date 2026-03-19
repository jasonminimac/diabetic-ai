# MVP Engineer Documentation Index

**Floor:** Diabetic AI  
**Phase:** Phase 1 (MVP)  
**Timeline:** 12 weeks  
**Date Created:** 2026-03-17

---

## 📚 Documentation Overview

All technical documentation for Diabetic AI MVP is organized in this directory. Use this index to navigate and understand the complete architecture.

```
workspace/docs/mvp-engineer/
├── EXECUTION_SUMMARY.md ......... 👈 **START HERE** (12-week plan, blockers, next steps)
├── ARCHITECTURE.md ............. High-level system design, tech stack, decisions
├── api/
│   └── API_SPEC.md ............ Complete REST API specification (all endpoints)
├── database/
│   └── SCHEMA.md .............. PostgreSQL schema v1, Prisma, indexes
├── mobile/
│   └── ARCHITECTURE.md ........ React Native app structure, screens, state management
├── infra/
│   └── DEPLOYMENT.md .......... AWS infrastructure, Terraform, CI/CD, monitoring
└── codebase/
    └── (Starter code to be generated)
```

---

## 🚀 Quick Start

### For the CEO
1. Read **EXECUTION_SUMMARY.md** (10 min)
   - Overview of what's been done
   - 12-week plan
   - Key decisions + blockers
   - Questions for you
   
2. Review **ARCHITECTURE.md** (20 min)
   - Tech stack choices
   - System diagram
   - Data models
   - Why each decision was made

### For the Backend Engineer
1. Read **ARCHITECTURE.md** → **API_SPEC.md** → **SCHEMA.md** (1–2 hours)
   - Understand the overall system
   - API endpoints you need to build
   - Database schema to implement
   
2. Start with **SCHEMA.md**
   - Create PostgreSQL + TimescaleDB locally
   - Run Prisma migrations
   - Create indexes
   
3. Then **API_SPEC.md**
   - Implement endpoints in order
   - Follow the request/response formats exactly
   - Add validation
   
4. Setup with **INFRA/DEPLOYMENT.md**
   - Docker Compose for local dev
   - GitHub Actions for CI/CD
   - Deploy to AWS staging

### For the Mobile Engineer
1. Read **ARCHITECTURE.md** → **MOBILE/ARCHITECTURE.md** (1–2 hours)
   - Understand React Native setup
   - Screen layout + navigation structure
   - State management with Redux
   
2. Review **API_SPEC.md**
   - Understand what endpoints the app will call
   - Request/response formats
   - Error handling
   
3. Start with **MOBILE/ARCHITECTURE.md**
   - Scaffold React Native project
   - Setup navigation, Redux, AsyncStorage
   - Implement auth screens
   - Implement dashboard + logging screens
   
4. Test with **API_SPEC.md** endpoints (backend team provides them)

### For Ops / DevOps
1. Read **INFRA/DEPLOYMENT.md** (1–2 hours)
   - AWS architecture (VPC, RDS, ECS, ALB)
   - Terraform code for infrastructure as code
   - CI/CD pipeline (GitHub Actions)
   - Monitoring + alerting
   
2. Setup
   - Create AWS account, configure billing alerts
   - Apply Terraform to staging environment
   - Setup GitHub Actions secrets
   - Configure RDS backups + monitoring

### For Regulatory & Ops
1. Read **ARCHITECTURE.md** (section on Security & Compliance)
   - Encryption strategy
   - Audit logging
   - GDPR compliance
   
2. Work with **SCHEMA.md**
   - Understand audit_logs table
   - Plan data retention policy
   - Create privacy policy + ToS templates

---

## 📖 Document Descriptions

### EXECUTION_SUMMARY.md
**What:** 12-week project plan + quick reference  
**Length:** ~5 pages  
**Audience:** CEO, all team leads  
**Key Info:**
- What's been done (5 docs completed)
- 12-week execution breakdown (week-by-week tasks)
- Key decisions + blockers
- Success criteria
- Open questions for CEO

### ARCHITECTURE.md
**What:** High-level system design + tech stack decisions  
**Length:** ~15 pages  
**Audience:** All engineers, CEO  
**Key Info:**
- System architecture (diagram)
- Tech stack rationale (why React Native, why Postgres, why Node.js)
- Data models (User, GlucoseReading, Insulin, Food, Activity, Sleep, PersonalRule, Regime)
- Core API endpoints (auth, glucose, insulin, food, activity, sleep, CGM, insights)
- Security & compliance (encryption, audit trail, GDPR)
- Performance targets
- Phase 2 roadmap
- Decision log

### API_SPEC.md
**What:** Complete REST API specification  
**Length:** ~30 pages  
**Audience:** Backend engineers, mobile engineers, API users  
**Key Info:**
- HTTP conventions (format, auth, errors, rate limiting)
- Error response format
- All endpoints organized by feature:
  - Authentication (register, login, refresh)
  - User Profile (get, update, delete, export)
  - Glucose (log, fetch, stats)
  - Insulin, Food, Activity, Sleep (CRUD)
  - CGM Integration (authorize, sync, status, disconnect)
  - Insights & Rules (fetch, create)
  - Regime (CRUD)
  - Health check
- Request/response examples for each
- Validation rules
- Rate limiting
- OpenAPI/Swagger docs available at `/api/v1/openapi.json`

### SCHEMA.md
**What:** PostgreSQL schema design v1  
**Length:** ~25 pages  
**Audience:** Backend engineers, DevOps, data engineers  
**Key Info:**
- Schema diagram (tables + relationships)
- Table definitions (users, glucose_readings, insulin_events, etc.)
- Indexes for performance (glucose: userId + timestamp, etc.)
- TimescaleDB hypertable setup (for time-series optimization)
- Encryption strategy (at-rest + in-transit)
- Audit logging (audit_logs table)
- Data retention policy (7 years for audit logs)
- Migration strategy (Prisma)
- Backup & recovery procedures
- Performance tuning (connection pooling, prepared statements)
- Query examples (7-day trend, active rules, spike detection)
- Prisma schema snippet

### MOBILE/ARCHITECTURE.md
**What:** React Native app structure + implementation guide  
**Length:** ~30 pages  
**Audience:** Mobile engineers, frontend engineers  
**Key Info:**
- Project structure (folders: screens, components, store, services, hooks)
- Tech stack (React Native, TypeScript, Redux, Axios, React Navigation)
- Navigation structure (Auth flow, App flow, Tab navigation)
- Core screens:
  - Auth: SplashScreen, LoginScreen, RegisterScreen
  - Dashboard: Main entry, glucose gauge, 7-day trend, quick logs
  - Logging: QuickLogScreen, detailed log forms (insulin, food, activity, sleep)
  - Glucose Trends: Detailed history, charts, stats
  - Insights: AI insights feed, personal rules
  - Settings: Profile, health settings, CGM integration, preferences
- State management (Redux slices: user, glucose, logging, insights)
- API integration patterns (Axios, interceptors, error handling)
- Offline handling (AsyncStorage queue, background sync, NetInfo)
- WebSocket for real-time glucose updates
- Testing strategy (Jest, React Native Testing Library)
- Error handling + UX
- Build & deployment (EAS Build, app stores)
- Performance optimizations
- Security (token storage, certificate pinning, input validation)
- Accessibility (WCAG 2.1 AA compliance)

### INFRA/DEPLOYMENT.md
**What:** AWS infrastructure setup + DevOps guide  
**Length:** ~30 pages  
**Audience:** DevOps engineers, backend engineers  
**Key Info:**
- Architecture overview (VPC, EC2/Fargate, RDS, ALB, S3, CloudFront)
- AWS services cost breakdown ($30–45/month MVP)
- Local development setup (docker-compose.yml)
- Backend containerization (Node.js Dockerfile)
- Infrastructure as Code (Terraform):
  - VPC + subnets
  - RDS PostgreSQL + security groups
  - ALB + target groups
  - ECS cluster + services
  - Auto-scaling policies
  - CloudWatch logs + alarms
  - Secrets Manager
- CI/CD pipeline (GitHub Actions: build → test → deploy)
- Backup & recovery (RDS snapshots, WAL archiving, point-in-time restore)
- Monitoring & observability (CloudWatch dashboards, Pino logs, query slow log)
- Security & compliance (encryption, secrets, audit logging, IAM)
- Cost optimization strategies
- Deployment checklist (pre, during, post)
- Next steps

---

## 🎯 Key Files by Role

### Backend Engineer
**Start with:** `SCHEMA.md` → `API_SPEC.md` → `INFRA/DEPLOYMENT.md`  
**Critical sections:**
- SCHEMA.md: Table definitions, indexes, Prisma schema
- API_SPEC.md: Endpoint signatures, request/response formats, error codes
- INFRA/DEPLOYMENT.md: Docker setup, Terraform, CI/CD

### Mobile Engineer
**Start with:** `MOBILE/ARCHITECTURE.md` → `API_SPEC.md`  
**Critical sections:**
- MOBILE/ARCHITECTURE.md: Project structure, screens, Redux setup
- API_SPEC.md: All endpoints (to integrate with)
- ARCHITECTURE.md: Error handling, offline sync strategy

### DevOps / Ops
**Start with:** `INFRA/DEPLOYMENT.md`  
**Critical sections:**
- INFRA/DEPLOYMENT.md: Terraform, AWS setup, CI/CD
- SCHEMA.md: Database setup, backups
- ARCHITECTURE.md: Security model, encryption

### CEO / Product Lead
**Start with:** `EXECUTION_SUMMARY.md` → `ARCHITECTURE.md`  
**Critical sections:**
- EXECUTION_SUMMARY.md: 12-week plan, blockers, success criteria
- ARCHITECTURE.md: Tech decisions, system design, compliance

---

## 🔗 Cross-References

### If you need to understand:

**How data flows end-to-end:**
1. Start: ARCHITECTURE.md (system diagram)
2. Mobile: MOBILE/ARCHITECTURE.md (logging screens)
3. API: API_SPEC.md (POST /glucose endpoint)
4. Database: SCHEMA.md (glucose_readings table)
5. Backend: INFRA/DEPLOYMENT.md (deployment pipeline)

**How to build the backend API:**
1. SCHEMA.md (create database)
2. API_SPEC.md (implement endpoints)
3. INFRA/DEPLOYMENT.md (containerize + deploy)

**How to build the mobile app:**
1. MOBILE/ARCHITECTURE.md (project setup)
2. API_SPEC.md (learn endpoints)
3. ARCHITECTURE.md (auth, offline sync, real-time)

**How to deploy to production:**
1. INFRA/DEPLOYMENT.md (Terraform + GitHub Actions)
2. ARCHITECTURE.md (security + monitoring)
3. EXECUTION_SUMMARY.md (deployment checklist)

---

## 📋 Checklist for Getting Started

### Before Week 1 Begins
- [ ] CEO reads EXECUTION_SUMMARY.md + approves tech stack
- [ ] All team members have access to these docs
- [ ] AWS account created + billing alerts set
- [ ] Dexcom sandbox access requested (1–2 week turnaround)
- [ ] GitHub repo created + protected branches configured
- [ ] Slack channel #diabetic-ai-dev created
- [ ] Weekly sync scheduled (Monday 10am)
- [ ] Biweekly CEO sync scheduled (Thursday 3pm)

### Backend Engineer (Week 1)
- [ ] Node.js project scaffolded (typescript, Express, Prisma)
- [ ] Docker Compose running locally (Postgres + API + Redis)
- [ ] SCHEMA.md schema implemented in Prisma
- [ ] Migrations working
- [ ] Tests for schema integrity passing
- [ ] Auth endpoints stubbed (ready to implement Week 1)

### Mobile Engineer (Week 5)
- [ ] React Native project scaffolded (typescript, Redux, navigation)
- [ ] Navigation structure in place
- [ ] Redux store configured
- [ ] Auth screens ready for implementation
- [ ] API service layer stubbed
- [ ] Local build running on iOS + Android simulators

### DevOps (Week 1)
- [ ] Terraform code checked into repo
- [ ] AWS staging environment ready (VPC, RDS, ECS)
- [ ] GitHub Actions secrets configured
- [ ] CI/CD pipeline running (builds Docker image, pushes to ECR)
- [ ] RDS backups automated
- [ ] CloudWatch monitoring dashboard created

---

## ❓ FAQ

**Q: I'm new to this project. Where do I start?**  
A: Read EXECUTION_SUMMARY.md first (10 min), then the role-specific docs above.

**Q: What if I disagree with a tech choice?**  
A: See the decision log in ARCHITECTURE.md, section 11. Discuss with CEO + team.

**Q: Can I use a different tech stack?**  
A: Not recommended. We chose proven, simple tech to hit 3-month MVP target. Phase 2 allows more flexibility.

**Q: How do I report blockers?**  
A: Slack #diabetic-ai-dev immediately, escalate to CEO if blocking other teams.

**Q: What if the timeline slips?**  
A: Weekly syncs identify delays early. De-scope features (move to Phase 2) rather than miss MVP.

**Q: Is this architecture production-ready?**  
A: MVP is production-ready (encryption, auth, audit logs). Phase 2 adds HA (multi-AZ, cross-region backups).

**Q: Where do I find starter code / templates?**  
A: See `codebase/` directory (to be generated Week 1). Links will be added here as code is scaffolded.

---

## 📞 Contact & Escalation

**Questions about docs?**  
→ Ask in #diabetic-ai-dev, tag @mvp-engineer

**Blockers?**  
→ Slack @ceo immediately, include context + impact

**Tech decisions?**  
→ Discuss in weekly Monday sync, CEO decides

**Urgent production issue?**  
→ Page on-call engineer (TBD), notify CEO

---

## 🗓️ Document Updates

| Date | Author | Change | Version |
|------|--------|--------|---------|
| 2026-03-17 | MVP Engineer | Initial documentation (5 docs) | 1.0 |
| TBD | Team | Updates as implementation progresses | 1.1+ |

---

**Last Updated:** 2026-03-17  
**Status:** Ready for team execution  
**Next Review:** 2026-03-24 (after Week 1 kickoff)
