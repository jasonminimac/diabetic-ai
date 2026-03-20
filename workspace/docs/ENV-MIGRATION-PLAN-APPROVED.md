# Diabetic AI — Environment Migration Plan (APPROVED)

**Status:** APPROVED — Execute in Week 4 (after Sprint 3 wraps)  
**Approved by:** Founder (Seb)  
**Approval date:** 2026-03-19  
**Planned execution window:** Week 4 (approx 2026-04-01), 2-3 days notice to teams before execution

---

## Founder Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Code source of truth | Dev environment | Floor workspace for coordination only |
| Duplicated docs | Dev wins for technical specs; floor wins for agent outputs | Clean separation by type |
| Timing | After Sprint 3 ends | Avoid disruption to active development |
| Archive strategy | Move to `_archive/` folder, no deletes | Zero-risk, supports rollback |

---

## Environment Architecture (Post-Migration)

**Dev** (`/Users/Jason/.openclaw/workspace/projects/diabetic-ai/`)  
→ All source code, git-tracked, CI/CD  
→ Technical specs (API contracts, ML algorithms) live here as part of the codebase  
→ Permanent: apps, services, packages, infrastructure

**Floor workspace** (`/Users/Shared/.openclaw-shared/company/floors/diabetic-ai/workspace/`)  
→ Team coordination hub only  
→ Home for: sprint docs, agent outputs, reviewer logs, founder decisions, INBOX  
→ Technical reference docs that were duplicated: remove from floor, keep in dev

---

## Migration Steps (Execute in Week 4)

### Pre-migration (2-3 days before)
- [ ] Notify all agents: no new technical spec files to floor workspace
- [ ] Confirm Sprint 3 complete and all work committed to dev repo
- [ ] Create full backup of both environments

### Phase 1 — Resolve duplicated technical docs
- API contract: Keep dev version as source of truth; archive floor copy
- ML specs: Keep dev version; archive floor copy
- Compliance docs: Floor is source of truth (agent outputs); dev can reference

### Phase 2 — Archive superseded floor docs
```bash
mkdir -p /Users/Shared/.openclaw-shared/company/floors/diabetic-ai/workspace/_archive
# Move any technical spec duplicates to archive
# Keep all agent outputs, reviewer logs, sprint docs — these stay on floor
```

### Phase 3 — Update agent briefings
- All agents briefed: technical specs read from dev repo
- Deliverables still submitted to floor INBOX as normal
- FLOOR.md updated with clear path guidance

### Phase 4 — Validate
- [ ] Dev repo is single source of truth for all code and technical specs
- [ ] Floor workspace contains only coordination docs
- [ ] No broken references in agent briefings

---

## Risks & Mitigations

| Risk | Mitigation |
|------|------------|
| Agents referencing old floor paths for specs | Update all briefing templates |
| Duplicate maintenance creep returning | Documented rule in FLOOR.md + AGENTS.md |
| Lost compliance history | Archive, never delete |

---

## Post-Migration: Agent Briefing Update

All agents must be briefed that:
- Code and technical specs live in `/Users/Jason/.openclaw/workspace/projects/diabetic-ai/`
- Floor workspace is for coordination, decisions, and review outputs only
- When in doubt: code → dev, docs about working → floor
