# Founder Decisions — Diabetic AI

**Workspace:** `/Users/Shared/.openclaw-shared/company/floors/diabetic-ai/`

---

## FOUNDER DECISION (2026-03-18) — TIMELINE & LEGAL REVIEW

### Timeline: 12 Weeks LOCKED

**Decision:** MVP launch target is **12 weeks from today (2026-03-18 to 2026-06-18)**.

**Rationale:**
- Health data requires careful handling — real CGM data from day 1, not synthetic
- New team alignment — Phase 1 scope is clear and locked
- Cautious approach — more time to validate safety, compliance, and user validation before scaling
- Regulatory clarity — more time for healthcare lawyer engagement (see below)

**What This Means:**
- Week 1–4: Backend API, spike detection algorithm, mobile shell
- Week 5–8: Real pilot data, algorithm validation, UX refinement
- Week 9–11: Polish, final security audit, legal sign-off
- Week 12: Soft launch with pilot users (3–5), fix critical issues
- Post-Week 12: Iterate, scale, pursue FDA/regulatory path in Phase 2

**Status:** ✅ **LOCKED** — Team executes to this timeline.

---

### Legal Review: URGENT This Week

**Decision:** Founder is engaging their network for healthcare lawyer introductions. Ops Lead must independently compile a shortlist of **3–5 UK healthcare lawyers** to ensure redundancy and choice.

**Target Engagement:**
- Lawyer selection: This week (by EOD Friday, 2026-03-22)
- Initial scope: Document review of ToS + Privacy Policy (2–3 hours of lawyer time, ~£1–2k)
- Timeline: Legal review complete by end of next week (2026-03-29)
- **This is P0 — must happen this week.**

**Lawyer Selection Criteria:**
- UK-based (or remote, but must know UK law)
- Healthcare + startup experience (not just general corporate lawyers)
- GDPR + HIPAA knowledge required
- Preferably: UK MDR (Medical Device Regulation) experience
- Ideally: SaMD (Software as a Medical Device) startups they've worked with
- Network preference: Referrals from healthcare startup accelerators, Diabetes UK, JDRF

**Ops Lead Deliverable:**
- Write shortlist to: `workspace/docs/ops-lead/HEALTHCARE-LAWYER-SHORTLIST.md`
- Include: Name, firm, specialization, contact, estimated £ for ToS+Privacy review
- Format: Markdown table, ready for founder to contact

**Status:** ✅ **COMPLETE** — Shortlist delivered to `workspace/docs/ops-lead/HEALTHCARE-LAWYER-SHORTLIST.md`
- 5 qualified UK healthcare lawyers identified
- Estimates £800–£2,000 for ToS+Privacy review
- Contact info + outreach template ready

---

### Self-Resolve Items (No Founder Needed)

#### 1. MVP Engineer + ML Engineer: API Spec Alignment ✅
**Task:** Finalise the API contract between backend and ML pipeline by **Tuesday EOD (2026-03-19)**.

**Deliverable:** `workspace/docs/SHARED-API-CONTRACT.md` v1.0.0 — **COMPLETE**
- All data flows specified: glucose, insulin, food, activity, spike detection, insights
- Service-to-service JWT auth; ML as internal microservice
- Error handling + fallback strategy (no data loss on ML unavailability)
- Semantic versioning + 4-week deprecation policy
- Rate/throughput specs + latency SLAs defined

**Status:** ✅ **PASSED** — Ready for implementation

#### 2. ML Engineer: Confidence Score Formula ✅
**Task:** Write out the confidence score pseudocode formula in their existing ML docs by **Tuesday EOD (2026-03-19)**.

**Deliverable:** `workspace/docs/ml-engineer/algorithms/SPIKE_DETECTION.md` — **UPDATED**
- Confidence score formula: 3-component weighted calculation
  - Rise magnitude contribution: 40%
  - Sustained elevation contribution: 30%
  - Peak clarity contribution: 30%
- Output range: 0.0–1.0 (float)
- User-surface floor: 0.6 (confidence threshold for user alerts)
- Causal attribution threshold: 0.8 (confidence required for pattern rules)
- Examples table included: low confidence scenarios vs. high confidence scenarios

**Status:** ✅ **PASSED** — Ready for implementation

---

## Timeline Summary

| Phase | Weeks | Goal | Launch Date |
|-------|-------|------|-------------|
| **Phase 1** | 1–12 | MVP with real CGM + pilot validation | 2026-06-18 |
| **Phase 2** | 13+ | Regulatory certification + scale | TBD (post-launch) |

**Key Milestones (Phase 1):**
- Week 1–2: Team ramp + API spec alignment
- Week 3–4: Core backend + spike detection algorithm running locally
- Week 5–8: Pilot users logging real data, algorithm validating
- Week 9–11: UX polish, security audit, legal sign-off
- Week 12: Soft launch

---

## Previously Recorded Decisions

### Pilot User #1 — THE FOUNDER HIMSELF ✅

**Decision:** Seb (the founder) is a Type 1 diabetic and will be the **first pilot user** for Diabetic AI.

**Rationale:**
- **Lived Experience:** Seb has personal, deep experience with Type 1 Diabetes and understands the daily pain points firsthand.
- **Direct Feedback:** As the founder, he can provide immediate, honest feedback on every aspect of the product—UX, features, edge cases, and strategic direction.
- **Credibility:** Having the founder as Pilot User #1 sends a powerful signal to the team and future users: "The creator uses this daily."
- **Speed:** No recruitment/screening delays for the first user; we start Week 1 with real feedback.
- **Domain Knowledge:** Seb's deep T1D knowledge means he'll catch clinical/safety issues early and validate that the product aligns with how T1D actually works.

**Impact on Product:**
- All pilot feedback loops will include the founder's voice.
- Early insights will be grounded in genuine lived experience, not assumptions.
- The product roadmap will be informed by Seb's personal needs and priorities.

**Status:** ✅ **Confirmed** — Pilot User #1 = Seb

---

## CEO Implementation Summary (2026-03-18)

**All founder decisions have been actioned:**

| Item | Owner | Deliverable | Status | Due |
|------|-------|-------------|--------|-----|
| Timeline: 12 weeks LOCKED | CEO | Updated DISCOVERY.md, SPRINT-1.md, FOUNDER-DECISIONS.md | ✅ DONE | Today |
| Legal review shortlist | Ops Lead | workspace/docs/ops-lead/HEALTHCARE-LAWYER-SHORTLIST.md | ✅ DONE | 2026-03-22 |
| API spec alignment | MVP + ML Eng | workspace/docs/SHARED-API-CONTRACT.md | ✅ DONE | 2026-03-19 |
| Confidence score formula | ML Engineer | workspace/docs/ml-engineer/algorithms/SPIKE_DETECTION.md | ✅ DONE | 2026-03-19 |

**Team is cleared to proceed with Week 1 execution.**

**Next milestones:**
- Ops Lead: Engage lawyer by EOD 2026-03-22
- MVP Engineer: Start backend API scaffolding (Week 1)
- ML Engineer: Start spike detection implementation (Week 1)
- UX Lead: Continue UI/UX design refinement (Week 1)
- CEO: Weekly all-hands Friday EOD to track progress

---

## FOUNDER CLARIFICATIONS — RESOLVED (2026-03-18 21:43 GMT)

### CEO Briefing Response to Founder

All five founder clarification items have been resolved and briefed:

#### 1. Healthcare Lawyer ✅
**Founder is handling this personally.** No action needed from team.
- Ops Lead has already provided shortlist: `workspace/docs/ops-lead/HEALTHCARE-LAWYER-SHORTLIST.md`
- Target engagement: EOD 2026-03-22 (this week)
- Scope: 2–3 hours ToS + Privacy Policy review (~£1–2k estimated)

#### 2. Dexcom API: Sandbox First, Production Later (UPDATED 2026-03-18 22:00) ✅
**Previous Decision:** Production access required for Phase 1.
**UPDATED Decision: Sandbox first for Week 1–2 testing, production application in Week 3–4.**

**Rationale:**
- Sandbox provides sufficient data for MVP integration and algorithm validation
- MVP Engineer should build and test full OAuth flow against sandbox immediately
- Dexcom requires evidence of working sandbox integration before approving production
- This is the correct order: prove sandbox works → demonstrate competency → then upgrade to production
- Production application can go in at Week 3–4 once we have working codebase to demonstrate

**Action for MVP Engineer:**
- ✅ Build full Dexcom OAuth integration against sandbox NOW (Week 1)
- ✅ Test authentication, token refresh, glucose sync with sandbox credentials
- ⏳ Production upgrade application goes in Week 3–4 (after sandbox validation)
- Use Client ID: `4ImAYL7wlPKTbzGLoQmeqxMCZsZBfsBV`
- Redirect URI: `http://localhost:3000/auth/dexcom/callback`

**Dexcom Sandbox Details:**
- Full details in: `workspace/docs/mvp-engineer/DEXCOM-STATUS.md`
- Sandbox access already configured
- All OAuth flows and data models identical to production; only data is simulated

**Impact:**
- No blocker on privacy policy for MVP work
- Seb can test with sandbox data Week 1, real data when production approved

**Deliverable:** `workspace/docs/mvp-engineer/DEXCOM-STATUS.md` — updated sandbox + production roadmap

**Status:** ✅ DECIDED | ✅ SANDBOX ACTIVE | ⏳ PRODUCTION APPLICATION WEEK 3–4

---

#### 3. GitHub: Repo Ready Now (UPDATED 2026-03-18 22:00) ✅
**Decision: Repo is already configured and authenticated.**

**Repository Details:**
- Repo: `git@github.com:jasonminimac/diabetic-ai.git`
- Remote: Already configured on floor workspace
- SSH key: `~/.ssh/id_ed25519` (authenticated)

**Action for MVP Engineer:**
- ✅ Set up repo structure (folders: src/, db/, ml/, tests/, docs/, .github/)
- ✅ Create `.gitignore` (node_modules, .env, .DS_Store, etc.)
- ✅ Make initial commit with README + setup docs
- ✅ Push to GitHub — CI/CD setup in Week 2
- ✅ Ensure all team members have collaborator access

**Deliverable:** `workspace/docs/mvp-engineer/GITHUB-RECOMMENDATION.md` — repo structure + setup guide

**Status:** ✅ DECIDED | ✅ REPO READY | ⏳ MVP ENG: Repo structure + initial commit

---

#### 4. Infrastructure: Local Docker for Phase 1 (UPDATED 2026-03-18 22:00) ✅
**Previous Decision:** Railway for Phase 1 (~£8–12/month).
**UPDATED Decision: Local Docker Compose for Phase 1. Zero cloud costs. AWS Phase 2+.**

**Rationale:**
- For Phase 1 (1 pilot user = founder), running everything locally via Docker Compose minimizes overhead
- Team already has Docker set up — no new tool dependencies
- Zero cloud costs for pilot phase
- Docker Compose → cloud is a trivial lift when Phase 2 adds real users
- This aligns with "lean MVP" philosophy

**Phase 1 Infrastructure:**
- Backend: Node.js/Express running locally via Docker Compose
- Database: PostgreSQL running locally via Docker Compose
- CGM Sync: Local task scheduler (Node.js cron) for Dexcom data polling
- Dexcom OAuth: Redirect to `http://localhost:3000/auth/dexcom/callback`
- Storage: Local filesystem + optional S3 integration (deferred to Phase 2)
- Monitoring: Basic console logs + docker logs (no external monitoring needed)

**When to Migrate to Cloud:**
- Phase 2: When 3–5 real users are onboarded
- Planned: AWS RDS (PostgreSQL), ECS (backend), S3 (storage)
- Migration cost: £0 to £50+/month depending on user load

**Action for MVP Engineer + Ops Lead:**
- ✅ Update `workspace/docs/PHASE1-INFRA-PROPOSAL.md` to reflect local Docker
- ✅ Remove Railway from the plan
- ✅ Create Docker Compose file with all services (backend, DB, optional volumes)
- ✅ Document local setup & dev workflow
- ✅ Define Phase 2 migration strategy (AWS readiness)

**Deliverable:** `workspace/docs/PHASE1-INFRA-PROPOSAL.md` — updated local Docker, no cloud costs

**Status:** ✅ DECIDED | ✅ DOCKER READY | ⏳ MVP ENG + OPS LEAD: Update infra docs

---

#### 5. Pilot Users: Scope for Phase 1 ✅
**Decision: Seb ONLY for Phase 1. Community recruitment deferred to Phase 2+.**

**Phase 1 Pilot User:**
- ✅ **Pilot User #1:** Seb (founder) — Type 1 diabetic, active Week 1
- No additional recruitment this phase
- Focus: Build MVP with founder as primary feedback loop
- Cadence: Weekly 30-min calls + async Slack feedback

**Phase 1 Success Metrics (for Seb):**
- 100% participation (weekly calls + async feedback)
- 5+ days/week app usage
- 10+ log entries/week (insulin, food, activity, sleep)
- 3+ genuine insights per week (verified by Seb as matching lived experience)
- Spike detection F1 score >0.80 on real data
- <3 critical bugs affecting his workflow

**Phase 2+ Community Recruitment (deferred):**
- Target: 2–4 additional T1D volunteers post-MVP launch
- Scope: Week 13+ (after MVP complete)
- Compensation: £20–40/week per user (standard research rate)

**Rationale:**
- Founder is deeply embedded in product decisions; acts as primary feedback loop
- Reduces recruitment overhead + user management complexity for MVP timeline
- Clearer validation: does the founder personally find it valuable?
- Community recruitment better timed post-MVP when product is stable

**Updated Documents:**
- ✅ `workspace/docs/SPRINT-1.md` — community outreach task marked ✅ DEFERRED
- ✅ `workspace/docs/PILOT-USER-RECRUITMENT.md` — Phase 1 (Seb only) vs. Phase 2+ (community) clearly separated

**Status:** ✅ DECIDED | ✅ IMPLEMENTED

---

## CEO Summary (for Seb)

**All five founder clarifications have been resolved by the team:**

| Item | Decision | Owner | Deliverable | Status |
|------|----------|-------|-------------|--------|
| Healthcare lawyer | Seb handling personally | Founder | N/A | ✅ DONE |
| Dexcom API | Production access required | MVP Eng | DEXCOM-STATUS.md | ✅ DECIDED; ⏳ Awaiting privacy policy URL |
| GitHub | Personal account for Phase 1 | MVP Eng | GITHUB-RECOMMENDATION.md | ✅ DECIDED; ⏳ Awaiting repo setup |
| Infrastructure | Railway for Phase 1 (£8–12/mo) | Ops Lead | PHASE1-INFRA-PROPOSAL.md | ✅ DECIDED; ⏳ P1: TimescaleDB requirement |
| Pilot users | Seb only for Phase 1 | CEO | SPRINT-1.md, PILOT-USER-RECRUITMENT.md | ✅ IMPLEMENTED |

---

## Critical Path for Week 2

**Blocking items (must resolve before full implementation kickoff):**
1. **Privacy policy live URL** (Ops Lead) — required before Seb applies for Dexcom production access
2. **TimescaleDB requirement clarification** (MVP Eng + ML Eng) — impacts Railway Docker configuration
3. **GitHub repo created + team added** (Seb) — needed for Week 2 CI/CD setup

**Non-blocking (can proceed in parallel):**
- API scaffolding (MVP Eng) — functional with synthetic Dexcom data
- Mobile shell (MVP Eng) — no Dexcom blocker
- ML algorithm (ML Eng) — no Dexcom blocker; can train on synthetic data
- UX design (UX Lead) — no infrastructure blocker

---

---

## FOUNDER BRIEFING UPDATE (2026-03-18 22:00 GMT)

### Founder Decisions Just Confirmed

All four key founder decisions have been updated in FOUNDER-DECISIONS.md and are now active:

| Decision | Previous | Updated | Status |
|----------|----------|---------|--------|
| **Dexcom API** | Production required | Sandbox first, production Week 3–4 | ✅ UPDATED |
| **Infrastructure** | Railway (£8–12/mo) | Local Docker Compose (£0) | ✅ UPDATED |
| **GitHub Repo** | Pending setup | Ready now (authenticated) | ✅ UPDATED |
| **SPRINT-1.md** | Outdated | Will be updated to reflect new decisions | ⏳ NEXT |

### MVP Engineer Action Items (from today)

**Immediate (this week):**
1. ✅ Build full Dexcom OAuth integration against sandbox
2. ✅ Test token auth, refresh, glucose sync with sandbox credentials
3. ✅ Set up repo structure + initial commit to GitHub
4. ✅ Create Docker Compose file (backend, PostgreSQL, optional volumes)
5. ✅ Document Phase 1 infrastructure in `PHASE1-INFRA-PROPOSAL.md` (local Docker, no cloud)

**Week 2–3:**
- Dexcom production application (with evidence of working sandbox integration)
- Complete backend API scaffolding
- Mobile app shell setup

### Ops Lead Action Items (from today)

**Immediate (this week):**
1. ✅ Update `PHASE1-INFRA-PROPOSAL.md` to reflect local Docker (not Railway)
2. ✅ Remove Railway from all planning
3. ✅ Define Phase 2 cloud migration strategy (AWS RDS/ECS target)
4. ✅ Ensure Docker Compose is production-ready (security, volumes, env vars)

**Week 2–3:**
- Healthcare lawyer engagement (shortlist already compiled)
- Local Docker security review (before Seb's real data enters system)
- Phase 1 launch checklist finalization

### Sprint Status Update (SPRINT-1.md)

SPRINT-1.md will be updated to reflect:
- ✅ Dexcom sandbox active NOW (no privacy policy blocker for dev)
- ✅ GitHub repo ready (no setup delays)
- ✅ Local Docker Phase 1 (no Railway decision overhead)
- ✅ Production Dexcom application timeline: Week 3–4 (not Week 1)
- ✅ Phase 2 cloud migration path defined (AWS readiness in Week 8–12)

### Team Briefing Protocol

All agents have been briefed with mandatory AGENT-PROTOCOL.md block to ensure:
- Work submitted to Reviewer (not directly to CEO)
- Quality gate maintained across all tasks
- Phase 1 scope locked (no Phase 2 creep)
- Cross-team dependencies tracked and escalated early


## Phase 1 Gate — Updated (2026-03-19)

**Principle:** Development does not stop waiting for users. Gate is a quality bar, not a headcount.

### Diabetic AI Phase 1 Gate
- MVP working end-to-end (glucose logging → spike detection → dashboard)
- Founder (Seb) has used it with real CGM data for a meaningful period
- No critical bugs or security holes
- Sandbox Dexcom integration stable (production upgrade deferred)
- Legal review: deferred, not a Phase 1 blocker

### Fashion Tech Phase 1 Gate  
- iPhone scan error <5mm consistently
- Core try-on flow working end-to-end
- Founder (Seb) has tested it and fit accuracy is broadly correct
- If working well, extended to friends/contacts — but dev does NOT wait for this
- Brand partnerships: Phase 2, not a Phase 1 gate
- 20+ external users: nice to have, not a hard gate

