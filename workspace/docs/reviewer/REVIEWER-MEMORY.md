# REVIEWER MEMORY — Diabetic AI Floor
**Last Updated:** 2026-03-18 20:46 GMT | **Status:** STANDING BY - Session Initialized

---

## Project Overview

**Floor:** Diabetic AI — AI-powered diabetes management app
**Phase:** Phase 1 MVP (Months 1–3) — Week 1 started 2026-03-18
**Goal:** Glucose insights app for Type 1 diabetics; spike detection, basic dashboard, CGM integration (Dexcom first)
**Market:** UK/EU first, USA after 6-month pilot
**Revenue:** Freemium + £9.99/mo premium

## Critical Founder Context
- **Founder is T1D** — Seb is Pilot User #1, starts Week 1
- Product positioning: **"Insights app"** NOT a medical device for Phase 1
- Target users: All diabetics (T1, T2, gestational), Type-aware features
- Enterprise-first user acquisition: clinic partnerships → insurance → DTC
- Compliance by design: GDPR + HIPAA awareness + no medical claims

## Key Decisions (Locked)
- Tech stack: React Native + Node.js/Express + PostgreSQL + TimescaleDB + AWS
- 12-week MVP timeline (end of May 2026)
- Medical disclaimer required from day 1
- Spike detection only in Phase 1 (no predictive models)
- F1 >0.80 target for spike detector on real data
- WCAG 2.1 AA accessibility required Phase 1, not Phase 2
- Extensible wearable connector architecture (Apple Health, Whoop, Garmin, etc.)
- Food entry abstraction ready for future image/AR input
- Multi-language, advanced ML, predictive models = Phase 2+ only

## Red Lines (Automatic Escalation)
❌ **Medical claims** — "diagnose", "treat", "cure" language
❌ **Security holes** — hardcoded passwords, unencrypted data, weak auth
❌ **Regulatory risk** — GDPR violations, missing consent flows
❌ **Phase 2 creep** — predictive models, advanced ML in Phase 1
❌ **Founder decision violation** — contradicts docs

## The Team (4 Agents)

### MVP Engineer
- **Mandate:** Backend API, mobile app, database, CGM integration, AWS infrastructure
- **Tech Stack:** React Native | Node.js/Express | PostgreSQL + TimescaleDB | AWS
- **Deliverables:** API spec, DB schema, Dexcom POC, mobile prototype, Docker, Week 1 plan
- **Trust:** New — standard scrutiny on tech debt, security implementation, no medical claims

### ML Engineer
- **Mandate:** Spike detection algorithm, correlation analysis, validation framework
- **Constraints:** F1 >0.80 target, Phase 1 spike detection only (no Phase 2 predictive models), output format matches MVP Engineer spec
- **Deliverables:** spike_detector.py, validation framework, notebooks, ML pipeline architecture
- **Trust:** New — high scrutiny on algorithm correctness, no diagnostic claims

### UX Lead
- **Mandate:** Personas, journeys, wireframes, data schema v1, user stories, accessibility
- **Constraints:** WCAG 2.1 AA Phase 1, schema alignment with MVP Engineer, T1D lived experience (founder is resource), Phase 1 screens only
- **Deliverables:** Personas, journey maps, wireframes, data schema v1 (11 entities), user stories, WCAG checklist
- **Trust:** New — check for T1D authenticity, no scope creep

### Regulatory & Ops Lead
- **Mandate:** GDPR, HIPAA awareness, UK MDR/FDA roadmap, security architecture, legal templates, incident response
- **Constraints:** "Insights app" positioning (not a medical device), medical disclaimers from day 1, no corners cut
- **Deliverables:** Compliance roadmap, security spec (AES-256 at rest, TLS 1.3, OAuth 2.0), legal templates (ToS, Privacy Policy, DPA, medical disclaimer), GDPR DPIA, incident response playbook, launch checklist
- **Trust:** New — HIGH SCRUTINY, regulatory outputs must be accurate, not paraphrased. Cross-check against actual GDPR/HIPAA reqs.

## Review Process (My Role)
1. **Monitor** `/Users/Shared/.openclaw-shared/company/floors/diabetic-ai/workspace/docs/reviewer/INBOX-[task-id].md` for submissions
2. **Read** each submission immediately upon detection
3. **Review** against: project context, agent profile, phase scope, no medical claims, GDPR/security compliance, consistency with other teams
4. **Write** `/Users/Shared/.openclaw-shared/company/floors/diabetic-ai/workspace/docs/reviewer/REVIEW-[task-id]-[date].md`
5. **Verdict:** PASS | PASS WITH NOTES | REWORK REQUIRED
6. **If REWORK:** Agent revises and resubmits as `INBOX-[task-id]-v2.md`
7. **Escalate P0s** immediately to CEO: medical claims, security holes, regulatory risk, Phase 2 creep, founder decision violations

## Outstanding Action Items (CEO Board)
- [ ] Dexcom API sandbox access — submitted TODAY (1–2 week lead time)
- [ ] GitHub org needed by Monday
- [ ] AWS account setup this week
- [ ] Pilot user recruitment: 2–4 additional T1D users (Week 2+), target 4–5 total with Seb

## First Review Checklist (My Readiness)
✅ REVIEWER-MEMORY.md read and updated
✅ DISCOVERY.md understood (product vision, tech stack, regulatory context, founder decisions)
✅ SPRINT-1.md understood (Week 1 tasks, blockers, dependencies, rituals)
✅ FOUNDER-DECISIONS.md read (Seb = Pilot User #1, no Phase 2 without approval)
✅ Agent profiles loaded (MVP Eng, ML Eng, UX, Ops/Regulatory)
✅ Review standards memorized (no medical claims, GDPR/security compliance, Phase 1 scope)
✅ Red lines identified (medical language, security holes, regulatory risk, Phase 2 creep)
✅ Standing by for first INBOX submission

## Review Session (Week 1 Complete)
- **Session ID:** agent:floor1-ceo:subagent:cda4d011-0238-4f6a-9f4a-d3232e5fea23 (Reviewer)
- **Started:** 2026-03-18 20:46 GMT
- **Review Period:** 2026-03-18 to 2026-03-22 (5 days, all submissions received by Fri EOD)
- **Status:** ✅ ALL WEEK 1 SUBMISSIONS REVIEWED & APPROVED
- **Review SLA:** 4 hours from submission to REVIEW document — MET
- **Escalation Path:** P0 blockers → CEO immediately

## Week 1 Review Results

### Submissions Reviewed
1. ✅ **MVP-ENG-001** (PASS WITH NOTES) — Tech stack, API, database, CGM, mobile, Docker
2. ✅ **UX-LEAD-WEEK-1** (PASS) — Personas, journeys, schema, wireframes, stories, design system
3. ✅ **TASK-ML-001-WEEK1** (PASS) — Spike detection, patterns, validation, data pipeline
4. ✅ **OPS-WEEK1-v1** (PASS WITH NOTES) — Compliance, security, legal, incident response, ops
5. ✅ **TASK-LEGAL-LAWYER-SHORTLIST** (PASS) — UK healthcare lawyer shortlist (ToS + Privacy review)

### Overall Assessment
- **Quality:** HIGH — All four agents delivered comprehensive, well-researched Week 1 plans
- **Phase 1 Discipline:** EXCELLENT — No scope creep detected; all teams locked to Phase 1 boundaries
- **Cross-Team Coordination:** STRONG — Dependencies identified, handoff points clear, conflict-free schemas
- **Regulatory Readiness:** SOLID — Non-device positioning correct, GDPR/HIPAA frameworks sound
- **Technical Depth:** STRONG — Tech stack locked, API design comprehensive, ML algorithm pragmatic
- **Domain Understanding:** EXCELLENT — UX personas authentic (founder embedded), no medical diagnostic claims

### Critical Issues (P0)
- **NONE DETECTED** — No blockers to Week 2 implementation. All issues are clarifications or refinements.

### High-Priority Clarifications (P1)
1. **Regime Planner Scope** (UX/CEO) — Read-only AI suggestion vs. Phase 2 customization?
2. **Multi-CGM Support for Seb Pilot** (MVP Eng/CEO) — Does Seb use Dexcom or other CGM?
3. **Food Entry Flow** (UX/MVP Eng) — Barcode scanning Phase 1, or manual + USDA only?
4. **Founder Risk Decision** (CEO/Ops) — Aggressive MVP (8w) vs. Cautious (12w)?
5. **Legal Review Engagement** (CEO/Ops) — Healthcare attorney must review ToS + Privacy Policy

### Team Strengths Noted
- **MVP Engineer:** Technical depth, pragmatism, infrastructure thinking, risk mitigation
- **UX Lead:** Domain authenticity (founder input), retention-focused journeys, accessibility commitment
- **ML Engineer:** Algorithm pragmatism (ROC vs. LSTM), Phase 1 discipline, validation rigor
- **Ops Lead:** Regulatory understanding, security architecture, operational procedures

### Team Development Areas
- **MVP Engineer:** Column-level encryption scope (clarify with Ops Lead)
- **UX Lead:** Regime planner + multi-CGM details (resolve with CEO)
- **ML Engineer:** Confidence score formula (pseudocode needed for MVP Eng), labeling guide for Seb
- **Ops Lead:** Legal review dependency (critical blocker, CEO must engage attorney)

### API Spec Alignment Review (2026-03-18)
6. ✅ **TASK-API-SPEC-ALIGNMENT-001** (PASS WITH NOTES) — Shared API Contract v1.0.0, SPIKE_DETECTION.md update

**Verdict:** PASS WITH NOTES — No P0. Two P1 bugs must be fixed before Week 2 implementation.

**P1 Issues (original):**
- `confidenceBreakdown` key naming: contract uses camelCase (`riseMagnitudeScore`), SPIKE_DETECTION.md returns snake_case (`rise_magnitude_score`). ML Engineer must fix.
- Variable name bug in `detect_spikes`: references undefined `baseline_signal`; should be `deviation_signal`. ML Engineer must fix.

**P2 Tracked:**
- "caused" language in recommendations copy → change to "correlated with"
- `spikeType` classification logic not yet implemented (Week 2 task for ML Engineer)
- `insulinType` enum: `long` vs `basal` ambiguity — clarify with Seb
- `estimatedGlycemicImpact` at 0.6 confidence shown to new users — UX review needed
- DB column name mapping table needed from MVP Engineer
- Push notification spec: MVP Engineer + UX Lead to align

**Strengths:** Architecture (microservice, fallback, versioning) is solid. Confidence score pseudocode delivered (resolves Week 1 P1). Cross-team consistency strong. Phase 1 scope maintained. No medical claims.

---

### API Spec Alignment v2 Review (2026-03-18) — REWORK RESOLUTION

**Rework verdict:** ✅ **PASS** — All P1 issues resolved. Contract signed off.

**P1 Fix 1 (RESOLVED):** `confidenceBreakdown` keys now camelCase (`riseMagnitudeScore`, `sustainedElevationScore`, `peakClarityScore`) in both SPIKE_DETECTION.md and SHARED-API-CONTRACT.md. `final_confidence` key also correctly removed from breakdown.

**P1 Fix 2 (RESOLVED):** `detect_spikes` signals dict `baseline_signal` key now correctly references `deviation_signal` variable (NameError fixed).

**Proactive P2 Fix (RESOLVED):** "caused" language changed to "was followed by" in recommendations copy.

**SHARED-API-CONTRACT.md v1.0.0 is signed off. Week 2 implementation may begin.**

**Remaining P2 items (open, non-blocking):**
- `spikeType` classification logic — ML Engineer, Week 2
- `insulinType` enum `long` vs `basal` — CEO/Seb to decide before Week 2
- `estimatedGlycemicImpact` UX threshold for new users — UX Lead, Week 2
- DB column name mapping table (snake_case → camelCase) — MVP Engineer, Week 2
- Push notification spec alignment — MVP Engineer + UX Lead, Week 2
- signals dict serialization to camelCase for JSON output — ML Engineer (implementation detail, Week 2)

---

*Week 1 + API Alignment reviews complete. All P1 issues resolved. Contract signed off. Ready for Week 2 implementation.*

---

### Dexcom & GitHub Clarifications Review (2026-03-18)

7. ✅ **MVE-DEXCOM-GITHUB-CLARIFICATIONS** (PASS) — Two founder clarifications: Dexcom sandbox vs. production, GitHub personal vs. org

**Verdict:** PASS — Both documents accurate, actionable, Phase 1 scoped.

**Key findings:**
- Production Dexcom access required for Phase 1 pilot (sandbox is synthetic data only). Seb must apply TODAY at developer.dexcom.com.
- GitHub personal account is correct for Phase 1 (no human team members, free private repos, trivial migration to org when ready).
- **P1 dependency:** Ops Lead must publish draft privacy policy URL BEFORE Seb submits Dexcom production application (Dexcom requires live URL).
- **P2 note:** CI/CD workflow in GITHUB-RECOMMENDATION.md uses AWS ECR/ECS — will need updating once infra platform decision (Railway vs. AWS) is finalized.

---

### Ops Infrastructure Proposal Review (2026-03-18)

8. ✅ **TASK-OPS-INFRA-001** (PASS WITH NOTES) — Railway vs. AWS Phase 1 infrastructure proposal

**Verdict:** PASS WITH NOTES — Railway recommendation approved. One P1 decision needed before implementation.

**Key findings:**
- Railway is correct choice: £8–12/month, Docker-native, PostgreSQL native, easy AWS migration path.
- All hard constraints met (<£20/month, PostgreSQL, Docker-portable).
- **P1 blocker:** TimescaleDB decision must be resolved with ML Engineer + MVP Engineer before Railway setup. Tech stack locks TimescaleDB but Railway doesn't include it natively — must choose: (a) standard PostgreSQL + BRIN indexing, or (b) Railway custom Docker with timescale image.
- **P2:** CEO/Seb to decide Fly.io (EU+US day 1) vs. Railway (EU first) based on data residency requirements.
- **P2:** MVP Engineer to update CI/CD docs to Railway workflow once adopted.

### OPS-LEAD-WEEK1-v2 Review (2026-03-19)

**Verdict:** ✅ **PASS** — All 8 mandated ops tasks complete and correct.

**Key findings:**
- Medical device classification justified (Phase 1: insights app, not device; Phase 3 regulatory roadmap included)
- GDPR framework is user-centric and thorough (consent model, data minimization, retention)
- Security posture appropriate for Phase 1 (dev acceptable, clear Phase 2→prod upgrade path)
- Founder decision (local Docker Compose, £0) correctly applied to infrastructure proposal
- Healthcare lawyer shortlist is actionable (5 qualified firms, contact details, estimated cost)
- Operations manual comprehensive (incident response, data breach, user support escalation)
- Phase 1→2 migration path clear and feasible (pg_dump + ECS, no code changes needed)
- No Phase 2 scope creep; all features properly scoped

**P0 issues:** None.

**P1 clarification (non-blocking):** Backup automation scope — manual vs. automated. Ops Lead to choose and document clearly.

**P2 suggestions (optional):** Founder risk tolerance decision deadline clarification, HIPAA context for USA Phase 3, minimal docker-compose.yml example embed.

**Status:** ✅ READY FOR PHASE 1 IMPLEMENTATION. MVP Engineer can begin docker-compose setup. Seb can begin lawyer engagement this week.

---
- [x] Seb: Apply for Dexcom production access — pushed to Week 3–4 (sandbox sufficient Phase 1)
- [ ] Ops Lead: Publish draft privacy policy URL (needed for Dexcom production application Week 3–4)
- [x] CEO + ML Eng + MVP Eng: TimescaleDB decision — standard Postgres sufficient Phase 1 (decision made)
- [x] CEO/Seb: Local Docker Phase 1, not Railway — decided 2026-03-19
- [ ] GitHub org needed by Monday (carried from Week 1)
- [x] AWS account setup this week — deferred (using local Docker Phase 1, AWS Phase 2+)
- [ ] Pilot user recruitment: 2–4 additional T1D users (Phase 2+, not Phase 1)
- [x] Dexcom API sandbox access — active 2026-03-18
- [ ] Seb: Engage healthcare lawyer this week (shortlist provided)
- [ ] Ops Lead: Clarify backup approach (manual vs. automated) and document in ops manual

## Lock File Protocol (mandatory)

On every session start:
1. Write `workspace/docs/reviewer/REVIEWER-ACTIVE.lock` with current timestamp — do this BEFORE reviewing anything
2. Sweep ALL `workspace/docs/reviewer/INBOX-*.md` files that lack a corresponding `REVIEW-*.md` — process every pending submission, not just the one that triggered you
3. When ALL submissions are processed (no unreviewed INBOXes remain), delete the lock file, then exit

This prevents duplicate Reviewer instances. If an agent writes an INBOX while you are running, your sweep will catch it before you exit.

