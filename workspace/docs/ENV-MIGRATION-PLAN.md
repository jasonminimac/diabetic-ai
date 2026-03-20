# Environment Migration Plan: Diabetic AI
**Date:** 2026-03-19  
**Status:** DRAFT — Awaiting Founder Review  
**Prepared by:** CEO Environment Audit

---

## Executive Summary

The Diabetic AI project currently exists in **BOTH** the dev environment (`/Users/Jason/.openclaw/workspace/projects/diabetic-ai/`) AND the production floor (`/Users/Shared/.openclaw-shared/company/floors/diabetic-ai/workspace/docs/`), with critical content duplicated and dispersed across both locations.

**The Problem:**
- Dev environment contains: production code (`apps/`, `services/`, `packages/`), technical infrastructure (`infra/`, `docker-compose.yml`), AND some design/compliance docs (`workspace/`)
- Production floor contains: all agent outputs, reviewer feedback, executive summaries, and working documentation in `workspace/docs/`
- **Separation is unclear:** Where should a new agent put output? Where is the source of truth?

**The Solution:**
Consolidate the dev environment as THE canonical project repository while keeping the production floor as the **operational hub** for agents and decision-making.

---

## Current State Audit

### 1. Dev Environment: `/Users/Jason/.openclaw/workspace/projects/diabetic-ai/`

**Size:** ~274 MB (mostly Python ML service cache)  
**Key Contents:**

```
├── apps/                          ← React Native patient app, clinic portal (starter scaffolds)
├── services/                      ← API, ML service, connector service (partial code)
│   ├── api/                       ← Node.js API scaffold
│   ├── ml-service/                ← Python FastAPI ML service (274 MB with cache)
│   └── connector-service/         ← CGM connector scaffold
├── packages/                      ← Shared types, Prisma DB schema
│   ├── shared-types/              ← TypeScript interfaces
│   └── db/                        ← Prisma schema, seed data
├── infra/                         ← Terraform (AWS IaC, minimal)
├── workspace/                     ← Design + compliance reference docs
│   ├── design/                    ← Wireframes (15 files)
│   └── docs/                      ← User profiles, security, regulatory, compliance
├── docs/                          ← Sprint summaries, project decisions (64 KB)
├── PROJECT.md                     ← Architecture guide
├── QUICKSTART.md                  ← Dev setup instructions
├── docker-compose.yml             ← Local dev environment
└── .git/                          ← Git repository
```

**Status:** This is the ACTIVE DEVELOPMENT SOURCE. Contains code, infrastructure, and canonical design/spec files.

---

### 2. Production Floor: `/Users/Shared/.openclaw-shared/company/floors/diabetic-ai/workspace/`

**Size:** ~1.8 MB (docs only)  
**Key Contents:**

```
└── docs/                          ← All agent work + decisions
    ├── ROADMAP.md                 ← Project roadmap
    ├── DISCOVERY.md               ← Research + discovery
    ├── FOUNDER-DECISIONS.md       ← Founder executive decisions
    ├── CEO-BRIEFING-SUMMARY.md    ← CEO briefings
    ├── PHASE1-INFRA-PROPOSAL.md   ← Infrastructure recommendations
    ├── SPRINT-1.md                ← Sprint planning
    ├── reviewer/                  ← All review history + agent submissions
    │   ├── INBOX-*.md             ← Agent output submissions
    │   ├── REVIEW-*.md            ← Reviewer feedback & decisions
    │   ├── REVIEWER-MEMORY.md     ← Reviewer institutional knowledge
    │   └── agents/                ← Agent profiles
    ├── ml-engineer/               ← ML engineer work output
    ├── mvp-engineer/              ← MVP engineer work output
    ├── ux-lead/                   ← UX designer work output
    ├── ops-lead/                  ← Ops lead work output
    └── [empty dirs]               ← ceo/, data/, engineer/, ml/, regulatory/, shared/, seb-reviews/, ux/
```

**Status:** This is the OPERATIONAL HUB for agents and coordination. Contains decision history, review trails, and working documents for the team.

---

## The Problem: Confused Separation

### What's Duplicated?
1. **Design files** exist in BOTH:
   - Dev: `/Users/Jason/.openclaw/workspace/projects/diabetic-ai/workspace/design/`
   - Production: Referenced in UX lead output and specs

2. **Compliance/Regulatory docs** exist in BOTH:
   - Dev: `/Users/Jason/.openclaw/workspace/projects/diabetic-ai/workspace/docs/`
   - Production: Referenced in ml-engineer and ops-lead work

3. **ML code** (spike_detector.py) exists in BOTH:
   - Dev: `services/ml-service/spike_detector.py`
   - Production: `docs/ml-engineer/algorithms/spike_detector.py` (reference copy)

### What's Not Clearly Owned?
- Where does Phase 2 planning go? (Dev or Production?)
- When an agent produces output, does it go to Production floor or Dev?
- Is the dev environment's PROJECT.md the source of truth for architecture?
- Are the Prisma schema, API specs, and wireframes in dev canonical or just references?

---

## Target Architecture (Post-Migration)

### ✅ Dev Environment (Source of Truth for Code & Technical Specs)

**Path:** `/Users/Jason/.openclaw/workspace/projects/diabetic-ai/`

**Owns:**
```
├── apps/                          ← All application code
├── services/                      ← All backend services & ML
├── packages/                      ← Shared code, types, database schema
├── infra/                         ← Terraform, Docker, CI/CD configs
├── workspace/
│   ├── design/                    ← Canonical UI/UX wireframes & specs
│   └── docs/
│       ├── ARCHITECTURAL-DECISIONS.md ← Technical decision log
│       ├── SCHEMA.md              ← Canonical data schema (linked from Prisma)
│       ├── API-SPEC.md            ← Canonical API contract
│       ├── SECURITY-REQUIREMENTS.md
│       ├── REGULATORY-BASELINE.md
│       ├── COMPLIANCE-CHECKLIST.md
│       ├── USER-PROFILES.md
│       └── CONSENT-FLOWS.md
├── docs/                          ← Sprint summaries & execution logs
├── PROJECT.md                     ← Architecture & setup guide (updated frequently)
├── QUICKSTART.md                  ← Dev setup
├── docker-compose.yml
├── .gitignore                     ← Include /workspace/docs/drafts/
├── .env.example
├── package.json
└── .git/
```

**Updated behaviors:**
- All code changes committed to Git
- All code reviews against main branch
- Technical decisions logged in ARCHITECTURAL-DECISIONS.md
- Design updates flow through designer → reviewed → committed

---

### ✅ Production Floor (Operational Hub for Agents & Decisions)

**Path:** `/Users/Shared/.openclaw-shared/company/floors/diabetic-ai/workspace/`

**Owns:**
```
├── docs/
│   ├── ROADMAP.md                 ← Project roadmap (maintained by CEO)
│   ├── DISCOVERY.md               ← Research & findings
│   ├── FOUNDER-DECISIONS.md       ← Strategic decisions from founder
│   ├── CEO-BRIEFING-SUMMARY.md    ← Executive summaries
│   ├── PHASE1-INFRA-PROPOSAL.md   ← Infrastructure decisions
│   ├── SPRINT-COORDINATION.md     ← Sprint planning & tracking (NEW)
│   ├── VISION-STRATEGY.md         ← Strategic vision (NEW)
│   │
│   ├── reviewer/                  ← Quality gate & review trail
│   │   ├── INBOX-*.md             ← Agent submissions (auto-created)
│   │   ├── REVIEW-*.md            ← Reviewer decisions (auto-created)
│   │   ├── REVIEWER-MEMORY.md     ← Reviewer institutional knowledge
│   │   └── agents/                ← Agent role profiles
│   │
│   ├── ml-engineer/               ← ML work logs & outputs (linked to dev repo)
│   ├── mvp-engineer/              ← Backend/infra work logs & outputs (linked to dev repo)
│   ├── ux-lead/                   ← UX work logs & outputs (linked to dev repo)
│   ├── ops-lead/                  ← Ops work logs & outputs
│   ├── data-lead/                 ← Data/schema work logs & outputs (linked to dev repo)
│   ├── regulatory-lead/           ← Regulatory/compliance work logs & outputs
│   │
│   └── archive/                   ← Old decisions, canceled work
```

**Updated behaviors:**
- Agents work in isolation, output to `docs/[role]/`
- Reviewer quality gate triggered after each task
- CEO uses floor for strategic decisions, sprint planning
- Cross-role decisions documented in FOUNDER-DECISIONS.md
- Technical reference docs point/link to dev repo equivalents

---

## Migration Sequence

### Phase 1: Analysis & Preparation (No changes to production yet)

**Step 1.1:** ✅ Audit current state
- [x] List all files in dev environment (done)
- [x] List all files in production floor (done)
- [x] Identify overlaps & duplicates (done)
- [x] Map canonical locations (done)

**Step 1.2:** Validation & Founder Review
- [ ] Present migration plan to founder
- [ ] Get approval before proceeding
- [ ] Document any founder-specific decisions

---

### Phase 2: Cleanup & Consolidation (Dev environment)

Once founder approves:

**Step 2.1:** Clean up dev environment
- Verify all code in `/services/`, `/apps/`, `/packages/` is tracked in Git
- Remove Python ML service cache: `rm -rf services/ml-service/.pytest_cache/`
- Remove Node cache: `rm -rf node_modules/` (rebuild via `npm install`)
- Ensure `.gitignore` excludes: `.pytest_cache/`, `node_modules/`, `.DS_Store`, `.env` (keep `.env.example`)

**Step 2.2:** Update canonical docs in dev
- Move `workspace/docs/` content to top-level locations:
  - `workspace/docs/SECURITY-REQUIREMENTS.md` → keep as reference, link to canonical
  - `workspace/docs/REGULATORY-BASELINE.md` → create `docs/REGULATORY-BASELINE.md`
  - `workspace/docs/COMPLIANCE-LOG.md` → create `docs/COMPLIANCE-CHECKLIST.md`
  - `workspace/docs/USER-PROFILES.md` → keep, this is canonical
  - `workspace/docs/CONSENT-FLOWS.md` → keep, this is canonical
  
- Create `docs/ARCHITECTURAL-DECISIONS.md` with:
  - Fastify + Node.js for backend (why)
  - FastAPI + Python for ML (why)
  - React Native for mobile (why)
  - Prisma + PostgreSQL (why)
  - Dexcom OAuth2 approach (why)

**Step 2.3:** Commit and tag
```bash
cd /Users/Jason/.openclaw/workspace/projects/diabetic-ai/
git add -A
git commit -m "chore: normalize dev environment - cleanup caches, consolidate docs, prepare for migration"
git tag -a v1.0-pre-migration -m "State before production floor migration"
```

---

### Phase 3: Production Floor Restructuring

**Step 3.1:** Create new structure on production floor

```bash
mkdir -p /Users/Shared/.openclaw-shared/company/floors/diabetic-ai/workspace/docs/{
  ml-engineer,
  mvp-engineer,
  ux-lead,
  ops-lead,
  data-lead,
  regulatory-lead,
  archive,
  reviewer
}
```

**Step 3.2:** Add new coordination docs to production floor

Create `SPRINT-COORDINATION.md`:
- Sprint planning templates
- Weekly standup structure
- Risk tracking
- Blocker management
- Links to all Sprint 1 output locations

Create `VISION-STRATEGY.md`:
- Product vision
- Strategic goals for Phase 1
- Key success metrics
- User success criteria

**Step 3.3:** Update REVIEWER-MEMORY.md with canonical repo locations

Add section:
```markdown
## Canonical Source Locations

All technical work is tracked in the dev repository:
- **Code:** GitHub: [diabetic-ai]
- **API Spec:** /Users/Jason/.openclaw/workspace/projects/diabetic-ai/workspace/docs/API-SPEC.md
- **Schema:** /Users/Jason/.openclaw/workspace/projects/diabetic-ai/packages/db/schema.prisma
- **Designs:** /Users/Jason/.openclaw/workspace/projects/diabetic-ai/workspace/design/
- **Regulatory:** /Users/Jason/.openclaw/workspace/projects/diabetic-ai/docs/REGULATORY-BASELINE.md

All operational decisions & review trail live on this floor.
```

---

### Phase 4: Update Workflows & Agent Protocols

**Step 4.1:** Update agent spawn templates

All agent briefings must include:
```markdown
## Environment Guidance

**Development Repo:** `/Users/Jason/.openclaw/workspace/projects/diabetic-ai/`
- Use this for: reading specs, reviewing architecture, understanding design decisions
- Link to this: when referencing API specs, schema, wireframes, or technical decisions

**Production Floor:** `/Users/Shared/.openclaw-shared/company/floors/diabetic-ai/workspace/`
- Use this for: reading ROADMAP, FOUNDER-DECISIONS, sprint planning, reviewer decisions
- Submit your work here: `docs/[your-role]/` for operational tracking
```

**Step 4.2:** Update AGENT-PROTOCOL.md

Add section on file locations:
```markdown
## Where Your Work Goes

1. **Technical implementation** → dev repo (commit to Git)
   - Code: services/, apps/, packages/
   - Specs/Design: workspace/docs/ or workspace/design/
   - Push to feature branch, open PR for review

2. **Operational output** → production floor
   - Work logs: `/Users/Shared/.openclaw-shared/company/floors/diabetic-ai/workspace/docs/[your-role]/`
   - Final submission: `INBOX-[task-id].md` for reviewer
   - Linked from operational docs to dev repo for reference

3. **Decisions** → production floor
   - Strategic: FOUNDER-DECISIONS.md (founder updates)
   - Operational: SPRINT-COORDINATION.md (CEO updates)
   - Review feedback: reviewer/ directory (auto-created)
```

---

## What Moves Where

### ✅ TO DEV REPO (from production floor)

**Action:** Copy/link the following from production to dev, then maintain in dev going forward:

| Content | From | To | Status |
|---------|------|-----|---------|
| API Specification | `mvp-engineer/api/API_SPEC.md` | `workspace/docs/API-SPEC.md` | Copy, maintain in dev |
| Data Schema docs | `mvp-engineer/database/SCHEMA.md` | `workspace/docs/SCHEMA.md` | Copy, maintain in dev |
| Spike Detection Algorithm | `ml-engineer/algorithms/spike_detector.py` | `services/ml-service/spike_detector.py` | Canonical in dev |
| Spike Detection Docs | `ml-engineer/algorithms/SPIKE_DETECTION.md` | `services/ml-service/README.md` | Update dev docs |
| ML Validation Strategy | `ml-engineer/validation/VALIDATION_STRATEGY.md` | `services/ml-service/VALIDATION.md` | Move to dev |
| Deployment Architecture | `mvp-engineer/infra/DEPLOYMENT.md` | `infra/DEPLOYMENT.md` | Move to dev |
| Design Wireframes | `ux-lead/wireframes/` | Verify in `workspace/design/` in dev | Already there |
| UX Personas | `ux-lead/personas/01-PERSONAS.md` | `workspace/docs/USER-PROFILES.md` | Already in dev, verify sync |

### ❌ STAYS IN PRODUCTION FLOOR

**Action:** Do NOT move these. They are operational, not technical:

| Content | Location | Reason |
|---------|----------|--------|
| ROADMAP.md | `workspace/docs/` | CEO maintains strategy |
| DISCOVERY.md | `workspace/docs/` | Research & findings log |
| FOUNDER-DECISIONS.md | `workspace/docs/` | Strategic record |
| All Reviewer output | `workspace/docs/reviewer/` | Quality gate history & decisions |
| Agent work logs | `workspace/docs/[role]/` | Operational tracking, handoff context |
| Sprint planning | `workspace/docs/` | Coordination hub |

### 🔄 HYBRID: Reference in Both

**Action:** Maintain in dev, LINK from production:

| Content | Dev Location | Production Link |
|---------|--------------|-----------------|
| Wireframes | `workspace/design/` | Link from `ux-lead/wireframes/` |
| API Contract | `workspace/docs/API-SPEC.md` | Link from `mvp-engineer/api/` |
| Regulatory docs | `docs/REGULATORY-BASELINE.md` | Link from `regulatory-lead/` |
| Architectural decisions | `docs/ARCHITECTURAL-DECISIONS.md` | Link from `reviewer/REVIEWER-MEMORY.md` |

---

## Risks & Mitigation

### Risk 1: Duplicate Maintenance
**Problem:** If specs live in dev but agents update them on production floor, they diverge.  
**Mitigation:**
- Agent briefings explicitly state: "Read specs from dev repo, DO NOT copy them locally"
- Reviewer checks that any spec changes are submitted as PR to dev repo, not floor
- REVIEWER-MEMORY.md tracks canonical locations

### Risk 2: Git History Loss
**Problem:** Existing code in dev has history; moving files could break `git blame`/`git log`.  
**Mitigation:**
- Use `git mv` to move files (preserves history)
- Commit consolidation as a single "chore: environment consolidation" commit
- Tag before migration (`v1.0-pre-migration`)

### Risk 3: Broken References
**Problem:** Agent outputs in production floor reference files that move from dev.  
**Mitigation:**
- After migration, audit all existing INBOX-*.md, REVIEW-*.md files
- Update paths: `/Users/Jason/.openclaw/workspace/projects/diabetic-ai/workspace/docs/` → correct location
- Post migration checklist: run `grep -r "workspace/docs/" /Users/Shared/.openclaw-shared/company/floors/diabetic-ai/workspace/ | grep -v "Binary"`

### Risk 4: Agent Confusion During Transition
**Problem:** Agents spawned during migration might not know where to read/write.  
**Mitigation:**
- Pause Phase 2 agent spawns until migration complete
- Update all SOUL.md, agent protocol docs BEFORE resuming agent work
- First post-migration task: "Verify environment setup" (read a file from dev, confirm access)

### Risk 5: Incomplete Dev Repo Setup
**Problem:** Dev repo is missing some configuration (CI/CD, deployment scripts).  
**Mitigation:**
- Audit dev repo before migration:
  - [ ] `.github/workflows/ci.yml` configured
  - [ ] `docker-compose.yml` updated
  - [ ] `.env.example` complete
  - [ ] All services have README.md
  - [ ] Package.json scripts working
- Add missing configs in Phase 2.1

---

## Validation Checklist (Post-Migration)

Before declaring migration complete:

- [ ] Dev repo builds locally: `npm install && docker-compose up`
- [ ] Dev repo tests pass: `npm test`
- [ ] All .md files in dev workspace are readable and not corrupted
- [ ] Git history intact: `git log workspace/docs/` shows all changes
- [ ] Production floor docs correctly link to dev locations
- [ ] Reviewer memory updated with canonical locations
- [ ] No broken file paths in existing agent submissions (production floor)
- [ ] At least one test agent can successfully read from dev repo
- [ ] CI/CD pipeline in GitHub Actions working
- [ ] All team members notified of new locations

---

## Timeline Estimate

Assuming founder approval on Day 1:

- **Phase 1:** ✅ Complete (analysis done)
- **Phase 2:** 2-3 hours
  - Cleanup: 30 min
  - Doc updates: 1 hour
  - Git commit & tag: 15 min
  - Validation: 30 min
- **Phase 3:** 1-2 hours
  - Directory creation: 15 min
  - New docs: 45 min
  - REVIEWER-MEMORY update: 20 min
- **Phase 4:** 1-2 hours
  - Protocol updates: 30 min
  - Agent briefing templates: 45 min
  - Test spawn: 30 min
- **Total:** ~5-8 hours (can be done in one day with focus)

---

## Next Steps

1. **Founder Review:** Present this plan to the founder
2. **Approval:** Get explicit go-ahead before Phase 2
3. **Execution:** Once approved, execute phases 2-4 in sequence
4. **Notification:** Notify all current and future agents of changes
5. **Validation:** Run checklist before resuming normal agent work

---

## Appendix: File Inventory

### Dev Environment - Complete File Listing

```
/Users/Jason/.openclaw/workspace/projects/diabetic-ai/
  ├── .DS_Store
  ├── .env
  ├── .gitignore
  ├── .github/workflows/ci.yml
  ├── PROJECT.md
  ├── QUICKSTART.md
  ├── SPRINT1-COMPLETE.md
  ├── HANDOFF.md
  ├── package.json
  ├── docker-compose.yml
  ├── apps/
  │   ├── mobile/README.md
  │   └── clinic-portal/README.md
  ├── services/
  │   ├── api/README.md
  │   ├── connector-service/README.md
  │   └── ml-service/ [274 MB, includes .pytest_cache]
  ├── packages/
  │   ├── shared-types/
  │   │   ├── package.json
  │   │   ├── tsconfig.json
  │   │   └── index.ts
  │   └── db/
  │       ├── package.json
  │       ├── schema.prisma
  │       └── prisma/seed.ts
  ├── infra/
  │   └── terraform/README.md
  ├── workspace/
  │   ├── design/
  │   │   ├── patient-app/ [5 files]
  │   │   ├── clinic-portal/ [3 files]
  │   │   └── design-system/ [empty]
  │   └── docs/ [9 files]
  └── docs/ [4 files]
```

### Production Floor - Complete Org Chart

```
/Users/Shared/.openclaw-shared/company/floors/diabetic-ai/workspace/docs/
  ├── ROADMAP.md
  ├── DISCOVERY.md
  ├── FOUNDER-DECISIONS.md
  ├── CEO-BRIEFING-SUMMARY-2026-03-18.md
  ├── WEEK-1-KICKOFF-SUMMARY.md
  ├── PHASE1-INFRA-PROPOSAL.md
  ├── PILOT-USER-RECRUITMENT.md
  ├── SPRINT-1.md
  ├── TEAM-PROPOSAL.md
  ├── SHARED-API-CONTRACT.md
  ├── archive/ [empty]
  ├── reports/ [empty]
  ├── sprints/ [empty]
  ├── reviewer/ [40 files]
  │   ├── REVIEWER-MEMORY.md
  │   ├── WEEK1-REVIEW-INDEX.md
  │   ├── CEO-INBOX.md
  │   ├── agents/ [4 files]
  │   ├── INBOX-*.md [many]
  │   └── REVIEW-*.md [many]
  ├── ml-engineer/ [18 files]
  ├── mvp-engineer/ [19 files]
  ├── ux-lead/ [14 files]
  ├── ops-lead/ [13 files]
  └── [empty dirs]: ceo/, data/, engineer/, ml/, regulatory/, shared/, seb-reviews/, ux/
```

---

**Document Status:** Draft awaiting founder review & approval  
**Next Action:** Present to founder; do not execute until approved
