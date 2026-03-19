# FLOOR.md — Diabetic AI

**Floor:** diabetic-ai — AI-powered diabetes management platform
**Opened:** 2026-03-17
**Status:** Week 1 Kickoff — Sprint 1 Active (8-week MVP roadmap)

## Mission

Build an AI-powered diabetes management app that tracks insulin doses, food intake, workouts, sleep, and overall health. The AI identifies what causes glucose spikes or prolonged high glucose, what brings levels down, and generates personalised insights and regimes for each user.

## Team

| Name | Role | Session Label | Status | Workspace |
|------|------|---------------|--------|-----------|
| **Seb** | CEO / Product Lead | `agent:floor1-ceo:main` | ✅ Active (Sprint 1) | `agents/ceo/` |
| **MVP Engineer** | Backend, Mobile, Database | `diabetic-engineer` | 🟡 Week 1: API + Schema (Subagent spawned) | `workspace/docs/mvp-engineer/` |
| **ML Engineer** | Spike Detection, Algorithms | `diabetic-ml` | 🟡 Week 1: Algorithm Design (Subagent spawned) | `workspace/docs/ml-engineer/` |
| **UX Lead** | Product Design & Schema | `diabetic-ux` | 🟡 Week 1: Schema + Wireframes (Subagent spawned) | `workspace/docs/ux-lead/` |
| **Regulatory & Ops Lead** | Compliance & Security | `diabetic-ops` | 🟡 Week 1: Regulatory Roadmap (Subagent spawned) | `workspace/docs/ops-lead/` |
| **Reviewer** | Quality Gate | `diabetic-reviewer` | ✅ Active (Monitoring INBOX) | `workspace/docs/reviewer/` |

## Floor Root

`/Users/Shared/.openclaw-shared/company/floors/diabetic-ai/`

## Week 1 Kickoff Status

**Launched:** 2026-03-18  
**MVP Target:** 8 weeks (May 2026)  
**Pilot Users:** 3–5 by Week 3  

| Component | Owner | Deliverable | Due | Status |
|-----------|-------|-------------|-----|--------|
| **Sprint Planning** | CEO | SPRINT-1.md | ✅ Done | ✅ Completed |
| **Pilot Recruitment** | CEO | PILOT-USER-RECRUITMENT.md | ✅ Done | ✅ Completed |
| **MVP Engineering** | Engineer | WEEK_1_PLAN.md | Fri 22nd | 🟡 In Progress |
| **ML & Algorithms** | ML Team | WEEK_1_PLAN.md | Fri 22nd | 🟡 In Progress |
| **UX & Schema** | UX Team | WEEK_1_PLAN.md | Fri 22nd | 🟡 In Progress |
| **Regulatory & Ops** | Ops Lead | WEEK_1_PLAN.md | Fri 22nd | 🟡 In Progress |

**Critical Path:**
1. ✅ Product discovery & architecture (DISCOVERY.md)
2. 🟡 Team Week 1 plans (due Fri 22nd)
3. ⬜️ Medical device classification (Ops, Thu 20th)
4. ⬜️ Pilot recruitment launch (CEO, Wed 19th)
5. ⬜️ Team integration & dependencies (All, ongoing)

## Key Paths

| Purpose | Path |
|---------|------|
| CEO files | `agents/ceo/` |
| CEO inbox | `comms/inbox/ceo/` |
| Decisions | `decisions/` |
| Workspace | `workspace/docs/` |
| **Sprint Board** | **`workspace/docs/SPRINT-1.md`** |
| **Pilot Strategy** | **`workspace/docs/PILOT-USER-RECRUITMENT.md`** |
| **MVP Engineer** | **`workspace/docs/mvp-engineer/`** |
| **ML Engineer** | **`workspace/docs/ml-engineer/`** |
| **UX Lead** | **`workspace/docs/ux-lead/`** |
| **Regulatory & Ops** | **`workspace/docs/ops-lead/`** |

## Phase Gate Rule

**PHASE 1 ONLY.** No agent or team is permitted to begin Phase 2 work without explicit written approval from the founder (Seb).

When Phase 1 is complete, CEOs must present a Phase 1 review to the founder and await green light before proceeding.


## Reviewer

Every floor has one dedicated Reviewer agent. The Reviewer is triggered by the CEO after every agent task completes — not weekly, not per sprint, after every task.

**Memory:** workspace/docs/reviewer/REVIEWER-MEMORY.md
**Reviews:** workspace/docs/reviewer/REVIEW-[task-id]-[date].md
**SOP:** /Users/Shared/.openclaw-shared/company/REVIEWER-SOP.md

### Triggering a Review
After any agent completes a task, the CEO spawns the Reviewer (runtime=subagent, mode=run, model=claude-haiku-4.5) with:
- Task ID and description
- Producing agent name
- Output file paths
- The Reviewer reads REVIEWER-MEMORY.md first, always

### Issue Levels
- P0 — Blocker: CEO acts immediately, escalate to founder if unresolved in 24h
- P1 — Fix required: resolve before next dependent task
- P2 — Track: log and monitor

### Verdict
Each review ends with: PASS / PASS WITH NOTES / REWORK REQUIRED


## Reviewer Memory Declaration (for heartbeat)
REVIEWER_MEMORY_ROOT: workspace/docs/reviewer/
REVIEWER_MEMORY_MASTER: workspace/docs/reviewer/REVIEWER-MEMORY.md
REVIEWER_MEMORY_AGENTS: workspace/docs/reviewer/agents/

### Agent Self-Routing Rule
All agents on this floor must self-route to the Reviewer on task completion.
Agents write to: workspace/docs/reviewer/INBOX-[task-id].md
Agents do NOT report to CEO until Reviewer has signed off.
