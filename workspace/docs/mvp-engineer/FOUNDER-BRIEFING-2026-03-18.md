# MVP Engineer Briefing — Founder Decisions (2026-03-18 22:00)

**To:** MVP Engineer  
**From:** CEO (on behalf of founder)  
**Date:** 2026-03-18 22:00 GMT  
**Status:** ACTIVE IMMEDIATELY

---

## Founder Has Confirmed 3 Key Decisions for Your Work

### Decision 1: Dexcom API — Sandbox First, Production Later ✅

**Your Task:** Build and test the full Dexcom OAuth integration against **sandbox** immediately. Do NOT wait for production access.

**Details:**
- Client ID: `4ImAYL7wlPKTbzGLoQmeqxMCZsZBfsBV` (already registered)
- Redirect URI: `http://localhost:3000/auth/dexcom/callback`
- Sandbox credentials are ready to use (see `DEXCOM-STATUS.md`)
- Full API docs: https://developer.dexcom.com/ (sandbox section)

**What You Build This Week:**
1. ✅ Complete OAuth flow: user clicks "Connect Dexcom" → authorization → token storage
2. ✅ Token refresh logic: handle 24h expiry, silent refresh before expiry
3. ✅ Glucose sync: Poll every 5 min, store readings in local PostgreSQL
4. ✅ Error handling: Network failures, auth failures, rate limiting gracefully
5. ✅ Data validation: Sanity check glucose values (0–600 mg/dL)

**Timeline:**
- **Week 1–2:** Full sandbox integration working locally
- **Week 3–4:** Production application with evidence of working sandbox code
- **After approval:** Switch credentials to production (code identical)

**Why This Order:**
- Dexcom requires proof of working sandbox integration before they approve production
- You'll have better code quality if you prove sandbox first
- Sandbox data is sufficient for MVP algorithm testing
- This is the right way to do it

**Deliverable:** `workspace/docs/mvp-engineer/DEXCOM-STATUS.md` — updated sandbox + production timeline

---

### Decision 2: Infrastructure — Local Docker Compose for Phase 1 ✅

**Your Task:** Set up **local Docker Compose** with all Phase 1 services. Zero cloud costs.

**Why Local Docker (Not Railway):**
- Founder wants lean MVP: £0 infrastructure cost, not £8–12/month
- Team already has Docker—no new tool dependencies
- Identical Docker containers scale to AWS unchanged (trivial migration Week 8)
- Perfect for 1 pilot user (Seb) + testing with team

**What You Need to Deploy Locally:**
1. ✅ Backend container: Node.js/Express running on `localhost:3000`
2. ✅ Database container: PostgreSQL 15 running on `localhost:5432`
3. ✅ Volumes: Persistent database storage, environment config
4. ✅ Networking: Services communicate via Docker network (backend ↔ DB)
5. ✅ Optional: Local Redis for session caching (defer if not needed Week 1)

**Docker Compose File Template:**
```yaml
version: '3.8'
services:
  backend:
    build: ./src
    ports:
      - "3000:3000"
    environment:
      DATABASE_URL: postgres://user:pass@db:5432/diabetic_ai
      DEXCOM_CLIENT_ID: 4ImAYL7wlPKTbzGLoQmeqxMCZsZBfsBV
    depends_on:
      - db
    networks:
      - diabetic-ai

  db:
    image: postgres:15
    volumes:
      - db_data:/var/lib/postgresql/data
    environment:
      POSTGRES_USER: diabetic_user
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: diabetic_ai
    networks:
      - diabetic-ai

volumes:
  db_data:

networks:
  diabetic-ai:
```

**Dev Workflow (for Seb + team):**
1. Clone repo
2. `cp .env.example .env` (with secrets)
3. `docker-compose up -d`
4. Backend ready at `http://localhost:3000`
5. DB accessible at `localhost:5432`

**Week 1 Deliverables:**
- ✅ Docker Compose file (docker-compose.yml)
- ✅ Dockerfile for backend service
- ✅ `.dockerignore` file
- ✅ Local setup docs (README: how to run Docker Compose)
- ✅ Database init script (schema creation)

**When to Move to Cloud (Phase 2+):**
- When 3–5 real users → AWS RDS (managed PostgreSQL) + ECS (managed containers)
- No code changes needed; just redeploy same Docker image
- Migration cost estimate: £30–50/month depending on load

**Deliverable:** Updated `workspace/docs/PHASE1-INFRA-PROPOSAL.md` — local Docker focus, no Railway

---

### Decision 3: GitHub Repo — Ready Now ✅

**Your Task:** Set up repo structure, create `.gitignore`, make initial commit + push.

**Repository Details:**
- Repo: `git@github.com:jasonminimac/diabetic-ai.git`
- Remote: Already configured (checked)
- SSH key: `~/.ssh/id_ed25519` (authenticated)

**Repo Structure (Create This Week):**
```
diabetic-ai/
├── .github/
│   └── workflows/
│       └── ci.yml (Week 2 — CI/CD setup)
├── src/
│   ├── index.js (Express entry point)
│   ├── api/ (routes)
│   ├── models/ (data models)
│   └── services/ (business logic)
├── db/
│   ├── schema.sql (PostgreSQL schema)
│   └── migrations/ (schema changes)
├── mobile/
│   └── app/ (React Native or native starter — UX Lead provides)
├── tests/
│   ├── unit/
│   └── integration/
├── docs/
│   ├── API.md (endpoint reference)
│   └── DEVELOPMENT.md (local setup)
├── .gitignore (node_modules, .env, .DS_Store, etc.)
├── Dockerfile
├── docker-compose.yml
├── package.json
└── README.md
```

**`.gitignore` Essentials:**
```
node_modules/
.env
.env.local
.DS_Store
*.log
dist/
build/
coverage/
.vscode/
.idea/
```

**Initial Commit:**
```bash
git init  # skip if repo already has commits
git add .
git commit -m "Initial commit: repo structure, Docker setup, README"
git push origin main
```

**Branch Protection (Set Up This Week):**
- Protect `main` branch
- Require PR review before merge
- This prevents accidental commits to production-ready code

**CI/CD Setup (Defer to Week 2):**
- GitHub Actions: Run tests on every PR
- Deploy to local Docker on merge to main
- Details: `workflow in .github/workflows/ci.yml`

**Deliverable:** Repo structure + initial commit visible at GitHub

---

## Your Full Week 1 Action List

### Immediate (Today/Tomorrow)
- [ ] Read `FOUNDER-DECISIONS.md` (this briefing + full context)
- [ ] Read `SPRINT-1.md` (updated sprint board with new decisions)
- [ ] Clone repo locally (should already be cloned, check SSH auth)

### Wed 19th (EOD)
- [ ] Tech stack finalized (Node.js/Express? Confirm in WEEK_1_PLAN.md)
- [ ] GitHub repo structure created + initial commit pushed
- [ ] Docker Compose file written + tested locally
- [ ] Dexcom OAuth flow design documented

### Fri 22nd (EOD)
- [ ] Backend API scaffolding (endpoints list in WEEK_1_PLAN.md)
- [ ] PostgreSQL schema designed (work with UX Lead on data model)
- [ ] Dexcom sandbox integration scaffolding (OAuth handlers + glucose sync stub)
- [ ] Mobile app shell setup (React Native or native? — coordinate with UX Lead)
- [ ] WEEK_1_PLAN.md complete: all decisions, blockers, dependencies, deliverables

---

## Communication & Escalation

**Daily Standup:**
- Post async updates in Slack: `#diabetic-ai-standup`
- Include: What I completed, my focus today, any blockers
- Post by 10am GMT

**Wednesday Check-In Call (30 min, 2pm GMT):**
- Blocker resolution with team leads
- MVP Eng + ML Eng + UX Lead + Ops Lead + CEO

**Friday EOD Status (30 min call, 4pm GMT):**
- Week 1 review: Completed / In Progress / Blocked
- Next week planning

**Escalation Rule:**
- Any blocker lasting >2 hours: flag immediately to CEO
- CEO will unblock or escalate to founder

---

## Your Protocol (Mandatory)

**When your Week 1 work is done:**

1. Write all output to: `workspace/docs/mvp-engineer/`
2. Create submission file: `workspace/docs/reviewer/INBOX-TASK-MVP-WEEK1.md`
3. Submission must include:
   - Task ID: `TASK-MVP-WEEK1`
   - Agent: MVP Engineer
   - Description: Week 1 deliverables (API scaffolding, Dexcom sandbox, Docker, GitHub, mobile shell)
   - Files produced: (list all your output files)
   - Summary: What you delivered, key decisions you made
   - Uncertainties: Anything you want flagged or reviewed

4. **Immediately spawn the Reviewer** to review your work:
   - Check for `workspace/docs/reviewer/REVIEWER-ACTIVE.lock`
   - If lock exists: Don't spawn (active Reviewer will pick up your submission)
   - If no lock: Spawn Reviewer (runtime=subagent, mode=run, model=claude-haiku-4.5)

5. **Your task is not done until Reviewer says PASS**
   - If Reviewer returns REWORK: read review, fix issues, resubmit as `INBOX-TASK-MVP-WEEK1-v2.md`
   - If Reviewer says PASS: You're done, move to Week 2 planning

**Do NOT report directly to CEO.** Your submission goes to Reviewer first. CEO hears about your work only after Reviewer has signed off.

**Full protocol:** Read `/Users/Shared/.openclaw-shared/company/AGENT-PROTOCOL.md`

---

## Risks & Questions?

**Dexcom Questions:**
- Sandbox & production credentials both provided — should be smooth
- Rate limiting: Dexcom API allows 1 request per minute (document in code)
- Token expiry: 24 hours (handle silently; don't break user experience)

**Docker Questions:**
- Ensure Docker & Docker Compose are installed locally
- If not: `brew install docker-compose` (macOS)
- Test: `docker run hello-world` before building

**GitHub Questions:**
- SSH key already configured? Test: `ssh -T git@github.com`
- Should see: "Hi jasonminimac! You've successfully authenticated."

**Blocker? Flag it.** Use the standup, or message CEO directly in Slack. Don't get stuck for >2 hours.

---

**Founder Approval:** ✅ Confirmed 2026-03-18 22:00  
**Briefing Issued:** 2026-03-18 22:00 by CEO  
**Status:** ACTIVE — Begin Week 1 work immediately  
