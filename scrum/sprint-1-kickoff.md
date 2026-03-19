# Sprint 1 Kickoff — 2026-03-18

**Status:** DISPATCHED  
**Theme:** Scaffold & Specs  
**Duration:** Days 1–14  

## Agents Dispatched

| Agent | Session Key | Status |
|-------|-------------|--------|
| MVP Engineer | agent:diabetic-ai-ceo:subagent:db88f965-6fd9-4410-badc-290a68d497fa | ✅ Done |
| ML Specialist | agent:diabetic-ai-ceo:subagent:f9af7b45-d455-4a23-9842-8ed310708493 | ✅ Done |
| UX Designer | agent:diabetic-ai-ceo:subagent:94cf8767-a693-4c16-913b-f0607e4dcd25 | ✅ Done |
| Regulatory Lead | agent:diabetic-ai-ceo:subagent:be8f8437-0341-4cb5-a43d-fab37e12f2eb | ✅ Done |

## Project Environment Created

`/Users/Jason/.openclaw/workspace/projects/diabetic-ai/` — full directory scaffold live.

## Sprint 1 Deliverables Expected

**Engineer:**
- Monorepo scaffold (pnpm workspaces)
- Fastify API + JWT auth + all stub endpoints
- Dexcom OAuth2 flow
- Prisma schema (14 models)
- Docker Compose (Postgres + TimescaleDB + API + ML)
- GitHub Actions CI
- Shared TypeScript types

**ML:**
- FastAPI scaffold with stub routes
- SpikeDetector (Savitzky-Golay → ROC → spike labelling)
- Feature vector schema (Pydantic)
- Synthetic 30-day eval notebook

**UX:**
- User type profiles (T1, T2-no-insulin, T2-insulin, Gestational)
- Feature gating matrix
- Patient app wireframes (5 screens)
- Clinic portal wireframes (3 screens)

**Regulatory:**
- REGULATORY-BASELINE.md
- SECURITY-REQUIREMENTS.md ← to Engineer by Day 4
- CONSENT-FLOWS.md ← to Engineer by Day 4
- DISCLAIMERS.md
- COMPLIANCE-LOG.md (5+ Sprint 1 decisions)

## Phase 1 Scope Reminder

Phase 1 only: Sprints 1–3 (Weeks 1–6). No Phase 2 work.
