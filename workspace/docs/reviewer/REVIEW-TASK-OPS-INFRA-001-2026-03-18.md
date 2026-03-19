# Review: TASK-OPS-INFRA-001
**Reviewer:** Diabetic AI Reviewer  
**Date:** 2026-03-18  
**Submission:** INBOX-OPS-INFRA-PROPOSAL.md  
**Agent:** Ops Lead  
**Verdict:** ✅ PASS WITH NOTES

---

## Summary

Solid, well-researched infrastructure proposal that correctly identifies Railway as the right choice for Phase 1. The founder's cost constraint (<£20/month) is met with headroom. Migration path to AWS is concrete and technically sound. All hard constraints are satisfied. One P1 issue to resolve before implementation; several P2 notes tracked.

---

## Hard Constraints Check

✅ PostgreSQL: Native Railway plugin — not SQLite/MongoDB  
✅ <£20/month: Estimated £8–12/month, well within cap  
✅ Docker-based: Same Dockerfile deploys to both Railway and AWS ECS/Fargate  
✅ Backend + DB covered

---

## Section-by-Section Review

### Section 1: Recommended Solution
✅ Railway recommendation is correct. The AWS Fargate setup documented by MVP Engineer is genuinely overkill for a 1-user pilot — the £30–45/month vs £8–12/month cost comparison is accurate.  
✅ Cost breakdown is realistic. The "realism check" on 50GB storage (actual Phase 1 data is <100MB) is honest and useful.  
✅ AWS free tier correctly excluded — the 12-month expiry and operational overhead are real concerns at this phase.

### Section 2: Architecture Diagram
✅ Clean, correct. Private network between API container and DB (no public DB exposure) is correct security posture.  
✅ Cloudflare Pages for static assets (ToS, Privacy Policy) is a smart free-tier choice.  
✅ TimescaleDB note is honest — Railway doesn't include it natively, and the recommendation to defer to Phase 2 with BRIN indexing is pragmatic.

**P1 Issue — TimescaleDB dependency not resolved with ML Engineer:**  
The Week 1 tech stack decision locks in TimescaleDB (per REVIEWER-MEMORY.md, tech stack is "locked"). The SHARED-API-CONTRACT.md and ML Engineer deliverables were built with TimescaleDB in mind. This proposal recommends deferring TimescaleDB to Phase 2. Before implementation, the ML Engineer and MVP Engineer must confirm whether standard PostgreSQL + BRIN indexing is sufficient for their Phase 1 spike detection pipeline, or whether the timescale Docker custom service option should be used. This should be resolved before Railway setup begins.

### Section 3: Migration Path
✅ pg_dump procedure is correct and complete.  
✅ The 15–30 minute downtime estimate for Phase 1 is realistic and acceptable.  
✅ Zero-downtime logical replication path is correctly deferred to Phase 2.  
✅ Cost-at-scale table (Railway vs. AWS) is useful for timing the migration decision.  
✅ Clear migration trigger: "100+ users AND Railway bill > £40/month" — concrete and objective.

### Section 4: Deployment Instructions
✅ Step-by-step instructions are complete and accurate.  
✅ Railway CLI commands are correct.  
✅ GitHub Actions CI/CD YAML is functional.  
✅ Sentry integration snippet is minimal and correct.  
✅ UptimeRobot + Sentry + Railway logs as monitoring stack is appropriate for Phase 1.

**P2 Note — Secrets management scope:**  
The Ops Lead's Week 1 security spec called for AES-256 at rest, TLS 1.3, and OAuth 2.0. Railway provides TLS automatically. The secrets management story here uses Railway environment variables — acceptable for Phase 1, but the Ops Lead should note in their compliance documentation that Railway env vars are not equivalent to AWS Secrets Manager (no rotation, no audit trail). This is acceptable for Phase 1 pilot but should be documented as a known gap.

### Section 5: Risks & Tradeoffs
✅ Cold start risk correctly mitigated (CGM sync every 5 min prevents container sleep).  
✅ Uptime SLA assessment is honest — 99.5% without formal guarantee is acceptable for a founder-only pilot.  
✅ Lock-in risk analysis is correct — Railway is paradoxically lower lock-in than AWS for this workload.  
✅ Support limitation acknowledged appropriately.

### Section 6: Comparison Table
✅ Fly.io multi-region note is valuable — correctly flagged as worth considering if EU + US data residency is needed from day 1.  
✅ Render alternative noted — good fallback option.  
✅ Supabase correctly excluded as DB-only (no container hosting).

---

## Phase Gate
✅ Phase 1 scope only. No Phase 2 features. TimescaleDB and advanced monitoring explicitly deferred.

---

## Issues

### P1 — TimescaleDB Decision Needed Before Implementation
**Severity:** P1 — must resolve before Railway setup  
**Detail:** Tech stack locks in TimescaleDB but this proposal recommends deferring it. The ML Engineer's spike detection pipeline may have PostgreSQL-specific indexing requirements. The MVP Engineer's schema already accounts for time-series data.  
**Action:** CEO or MVP Engineer + ML Engineer to confirm: (a) standard PostgreSQL + BRIN indexing is sufficient for Phase 1, OR (b) deploy Railway custom Docker service with `timescale/timescaledb:latest-pg15`. Document decision.

### P2 — Railway Env Vars Not Equivalent to Secrets Manager
**Detail:** For compliance documentation, note this gap. Acceptable Phase 1; must upgrade in Phase 2.

### P2 — Fly.io Multi-Region Decision Deferred
**Detail:** If founder wants EU + US data residency from day 1 (for GDPR + HIPAA simultaneously), Fly.io is superior. The proposal correctly defers this to founder. CEO/Seb should explicitly decide before implementation begins.

### P2 — GitHub Actions CI/CD Conflict with MVP Engineer Document
**Detail:** MVP Engineer's GITHUB-RECOMMENDATION.md CI/CD example uses AWS ECR + ECS. This proposal uses Railway CI/CD. Once Railway is adopted, the MVP Engineer should update their CI/CD documentation to use the Railway workflow. No code conflict — just documentation alignment needed.

---

## Final Verdict

**✅ PASS WITH NOTES**

The Railway recommendation is sound, well-justified, and correctly scoped for Phase 1. The proposal is approved to move forward pending resolution of the P1 TimescaleDB decision. Implementation can begin once that decision is documented.

**Outstanding before implementation:**
1. (P1) Confirm TimescaleDB approach with ML Engineer + MVP Engineer — standard Postgres BRIN vs. Railway custom Docker service
2. (P2) CEO/Seb: Explicitly decide on Fly.io (EU+US data residency) vs. Railway (EU only, migrate later)
3. (P2) Once adopted: MVP Engineer to update CI/CD docs to Railway workflow
