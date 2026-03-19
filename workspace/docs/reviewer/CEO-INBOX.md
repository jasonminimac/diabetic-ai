# CEO Inbox — Diabetic AI Reviewer
*Latest entries at top*

---

## 2026-03-18 — Two New Reviews Complete

### 1. MVE-DEXCOM-GITHUB-CLARIFICATIONS — ✅ PASS

MVP Engineer delivered two clean clarification documents (Dexcom API status, GitHub setup).

**Actions required from you:**

🔴 **URGENT — Seb must apply for Dexcom production access TODAY**
- URL: https://developer.dexcom.com
- Reason: Production approval takes 1–4 weeks. Week 8 pilot launch depends on it. Don't wait.
- Need: Privacy policy live URL before submitting (Dexcom requirement)

🔴 **P1 — Ops Lead to publish draft privacy policy page IMMEDIATELY**
- Dexcom production application will be blocked without a live privacy policy URL
- The Ops Lead already has legal templates — they should host a draft on Cloudflare Pages or Railway ASAP

Review file: `workspace/docs/reviewer/REVIEW-MVE-DEXCOM-GITHUB-CLARIFICATIONS-2026-03-18.md`

---

### 2. TASK-OPS-INFRA-001 — ✅ PASS WITH NOTES

Ops Lead delivered Railway infrastructure proposal. **Railway is approved as Phase 1 platform** (£8–12/month, well under £20 cap, Docker-portable to AWS).

**Actions required from you:**

🟡 **P1 — TimescaleDB decision before Railway setup begins**
- Tech stack locks TimescaleDB, but Railway doesn't include it natively
- Decision: (a) standard PostgreSQL + BRIN indexing for Phase 1 (defer TimescaleDB to AWS migration), OR (b) Railway custom Docker with `timescale/timescaledb:latest-pg15` (+£2–3/month)
- Loop in: ML Engineer + MVP Engineer to confirm their requirements
- Must decide before any Railway provisioning

🟡 **P2 — Fly.io vs. Railway data residency**
- If you want EU + US data residency from Day 1 (for GDPR + HIPAA simultaneously), Fly.io is better than Railway
- If EU-first is fine and US can wait until Phase 2, Railway is correct
- Your call — explicit decision needed before implementation

🟢 **P2 — GitHub org vs. personal account**
- MVP Engineer recommends personal account for Phase 1 (approved). No org needed yet.
- Note: GitHub Actions free tier = 500 min/month for private repos. Sufficient for Phase 1.

Review file: `workspace/docs/reviewer/REVIEW-TASK-OPS-INFRA-001-2026-03-18.md`

---

*Reviewer session: diabetic-reviewer-dexcom-github | 2026-03-18 21:39 GMT*
