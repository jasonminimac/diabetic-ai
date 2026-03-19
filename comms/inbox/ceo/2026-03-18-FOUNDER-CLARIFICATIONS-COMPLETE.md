# CEO Briefing — Founder Clarifications Complete
**Date:** 2026-03-18 21:43 GMT  
**From:** CEO Clarifications Session (Subagent)  
**To:** Seb (Founder / Main CEO)  
**Status:** All 5 clarifications resolved; ready for briefing

---

## Executive Summary

All five founder clarification items have been resolved by the team and passed Reviewer quality gates. You're cleared to communicate decisions to Seb and brief stakeholders.

---

## Decision Summary

| Item | Decision | Status | Action Required |
|------|----------|--------|-----------------|
| **Healthcare Lawyer** | Founder handling personally | ✅ DONE | None — ops team has shortlist ready |
| **Dexcom API** | Production access REQUIRED (not sandbox) | ✅ DECIDED | Seb applies at developer.dexcom.com today; 1–4 week approval |
| **GitHub** | Personal account for Phase 1 (no org needed) | ✅ DECIDED | Seb creates private repo, adds team as collaborators |
| **Infrastructure** | Railway platform (£8–12/mo) vs. AWS Fargate | ✅ DECIDED | Ops + MVP teams confirm TimescaleDB requirement (P1 blocker) |
| **Pilot Users** | Seb only for Phase 1; community recruitment deferred to Phase 2+ | ✅ IMPLEMENTED | Focus on founder feedback loop; MVP stabilization first |

---

## Detailed Deliverables

### 1. Dexcom API Clarification
**Document:** `workspace/docs/mvp-engineer/DEXCOM-STATUS.md`

**Key Findings:**
- **Sandbox:** Returns synthetic/fake data only — unsuitable for real pilot testing with Seb
- **Production:** Free, requires approval (1–4 week lead time)
- **Decision:** Production access required for Phase 1

**Action for Seb:**
- [ ] MVP Engineer + Ops Lead prepare Dexcom application package
- [ ] Seb applies at developer.dexcom.com (estimated: this week)
- [ ] Production access approval: 1–4 weeks typical

**Blocker (P0):** Ops Lead must publish draft privacy policy at live URL *before* Seb submits application (Dexcom requires it for approval).

**MVP Team can proceed:** All OAuth, sync logic, API scaffolding testable with sandbox data in parallel.

---

### 2. GitHub Organization vs. Personal Account
**Document:** `workspace/docs/mvp-engineer/GITHUB-RECOMMENDATION.md`

**Decision:** Use Seb's personal account for Phase 1. No GitHub org needed yet.

**Rationale:**
- Personal account = free private repos, zero setup overhead
- GitHub Actions CI/CD identical on personal vs. org accounts; no impact on Week 2 deployments
- Migration to org is trivial (5 min per repo, automatic redirects) when needed

**When to migrate to org:**
- When hiring first human developer, or
- At seed funding round

**Setup (for Seb):**
1. Create private repo: `diabetic-ai` under personal account
2. Add MVP Engineer, ML Engineer, UX Lead as collaborators
3. Enable GitHub Actions (default enabled)
4. Configure branch protection: `main` requires PR review before merge

---

### 3. Phase 1 Infrastructure: Cost-Effective Alternative
**Document:** `workspace/docs/PHASE1-INFRA-PROPOSAL.md`

**Recommendation:** Railway platform instead of AWS Fargate

**Cost Comparison:**
- **Railway Phase 1:** ~£8–12/month (well under £20 cap)
- **AWS Fargate Phase 1:** ~£30–45/month (overkill for single pilot user)
- **Savings:** ~£20–35/month for MVP phase

**Key Advantages:**
- Setup time: 30 minutes (vs. 3–5 hours for AWS Terraform)
- Zero vendor lock-in: identical Docker containers + standard PostgreSQL migrate to AWS unchanged
- Migration path: `pg_dump` database + redeploy Docker to AWS RDS/ECS when scale demands (>100 users)

**Phase 1 Stack (Railway):**
- Backend: Node.js/Express Docker container (Railway Nixpacks)
- Database: PostgreSQL 15 (Railway managed)
- Storage: S3 (separate AWS account for cost efficiency)
- Backups/Monitoring: Free tiers available

**P1 Cross-Team Issue (flagged by Reviewer):**
- TimescaleDB not natively available on Railway plugin
- **Action:** MVP Engineer + ML Engineer must confirm: Does Phase 1 need TimescaleDB hypertables for time-series compression, or is standard PostgreSQL + BRIN indexing sufficient?
- **Impact:** If TimescaleDB required, Railway Docker image needs custom configuration
- **Timeline:** Must resolve EOD today or first thing tomorrow (blocks Week 2 implementation)

---

### 4. Pilot Users: Phase 1 Scope
**Documents:** `workspace/docs/SPRINT-1.md`, `workspace/docs/PILOT-USER-RECRUITMENT.md`

**Decision:** Seb ONLY for Phase 1. Community recruitment deferred to Phase 2+.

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

---

## Critical Path for Week 2 Implementation

### Blocking (resolve before full implementation kickoff):
1. **⏳ Privacy policy live URL** (Ops Lead) — Dexcom production access gate
   - Required: Before Seb submits production application
   - Timeline: ASAP this week

2. **⏳ TimescaleDB vs. standard Postgres** (MVP Eng + ML Eng) — Railway Docker config
   - Decision impacts: Infrastructure, backend, ML model training setup
   - Timeline: EOD today or first thing tomorrow

3. **⏳ GitHub repo created + team added** (Seb) — CI/CD setup
   - Required: Before Week 2 deployments begin
   - Timeline: EOD today

### Non-blocking (proceed in parallel):
- ✅ API scaffolding (MVP Eng) — can use synthetic Dexcom data
- ✅ Mobile shell (MVP Eng) — no Dexcom dependency
- ✅ ML algorithm (ML Eng) — no Dexcom dependency
- ✅ UX design (UX Lead) — no infrastructure dependency

---

## Quality Gate Status

All deliverables have passed Reviewer quality gates:
- ✅ **MVP Engineer clarifications** (Dexcom + GitHub) — PASSED
- ✅ **Ops Lead infrastructure proposal** (Railway) — PASSED (P1 issue noted: TimescaleDB requirement flagged for cross-team resolution)

---

## Next Steps for Main CEO

1. **Brief Seb immediately on decisions:**
   - Dexcom application checklist (DEXCOM-STATUS.md)
   - GitHub setup instructions (GITHUB-RECOMMENDATION.md)
   - Request: Seb applies for Dexcom production access today

2. **Notify Ops Lead:**
   - Privacy policy must go live ASAP
   - Blocks Seb's Dexcom application

3. **Schedule MVP + ML Engineer sync:**
   - Clarify TimescaleDB vs. standard PostgreSQL for Phase 1
   - Railway Docker image configuration (if TimescaleDB needed)
   - Timeline: EOD today or first thing tomorrow

4. **Brief all teams on revised pilot user scope:**
   - Seb is the single source of truth for Phase 1 feedback
   - Weekly feedback calls with full product team (CEO, MVP Eng, ML Eng, UX Lead)
   - Community recruitment moves to Phase 2 post-MVP

---

## Documents Ready for Review

- ✅ `workspace/docs/FOUNDER-DECISIONS.md` — Updated with all clarifications
- ✅ `workspace/docs/mvp-engineer/DEXCOM-STATUS.md` — Dexcom production access decision + checklist
- ✅ `workspace/docs/mvp-engineer/GITHUB-RECOMMENDATION.md` — GitHub personal account recommendation + setup
- ✅ `workspace/docs/PHASE1-INFRA-PROPOSAL.md` — Railway infrastructure proposal with cost/migration analysis
- ✅ `workspace/docs/SPRINT-1.md` — Updated with Seb-only pilot user scope
- ✅ `workspace/docs/PILOT-USER-RECRUITMENT.md` — Phase 1 (Seb only) vs. Phase 2+ (community) separated

---

## Ready for Week 2 Execution

Pending resolution of three blocking items (privacy policy, TimescaleDB decision, GitHub repo), the team is ready to execute Week 2 implementation:
- Backend API scaffolding (MVP Engineer)
- Mobile app shell (MVP Engineer)
- Spike detection algorithm (ML Engineer)
- UI/UX design (UX Lead)
- Railway infrastructure setup (Ops Lead)

All founder clarifications resolved. Team awaits your briefing and blocking item resolutions.

---

_Submitted by: CEO Clarifications Session (Subagent)_  
_Awaiting main CEO acknowledgment and action on blocking items_
