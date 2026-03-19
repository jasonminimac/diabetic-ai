# SPRINT-1.md — Week 1 Sprint Board
**Sprint:** Week 1 Kickoff (2026-03-18 to 2026-03-25)  
**MVP Target:** 12-week roadmap execution (locked timeline)  
**Status:** In Progress

---

## Sprint Summary

### 🎯 CEO / Product
| Task | Owner | Status | Due | Dependency | Notes |
|------|-------|--------|-----|------------|-------|
| **Founder Kickoff Confirmation** | CEO | ✅ Done | Today | None | Approved Week 1 tasks |
| **Pilot User Recruitment Strategy** | CEO | ✅ Done | Today | None | PILOT-USER-RECRUITMENT.md written; UPDATED: Seb only for Phase 1 |
| **Launch Recruitment Outreach** | CEO | ✅ DEFERRED | TBD | Founder decision | Community recruitment moved to Phase 2; Seb is Pilot User #1 (active now) |
| **Weekly All-Hands (Fri EOD)** | CEO | 🔲 Todo | Fri 22nd | All teams reporting | Status update + blockers |
| **FLOOR.md Team Update** | CEO | 🔲 Todo | Today | Team rosters | Update sprints, status, blockers |

**Sprint Capacity:** 40% time this week (leading meetings, unblocking teams, supporting single pilot user Seb)

---

### 🔧 MVP Engineer
| Task | Owner | Status | Due | Dependency | Notes |
|------|-------|--------|-----|------------|-------|
| **Backend API Scaffolding** | MVP Eng | 🟡 In Progress | Fri 22nd | DISCOVERY.md | Define Phase 1 endpoints, tech stack decision, API design doc |
| **Tech Stack Decision** | MVP Eng | 🟡 In Progress | Wed 19th | None | Node.js/Express? Firebase? Document pro/con decision |
| **Database Schema (Phase 1)** | MVP Eng | 🟡 In Progress | Fri 22nd | UX Lead schema | PostgreSQL + TimescaleDB or alternative |
| **Mobile App Shell Setup** | MVP Eng | 🟡 In Progress | Fri 22nd | None | React Native or native? Project structure, initial screens |
| **Dexcom Sandbox Integration** | MVP Eng | 🔲 Todo | Fri 22nd | FOUNDER DECISION | OAuth flow, token auth, glucose sync — sandbox first (production Week 3–4) |
| **GitHub Repo Structure** | MVP Eng | 🔲 Todo | Wed 19th | FOUNDER DECISION | Set up repo, .gitignore, initial commit + push. CI/CD Week 2 |
| **Docker Compose (Phase 1)** | MVP Eng | 🔲 Todo | Fri 22nd | FOUNDER DECISION | Local Docker: backend, PostgreSQL, volumes. Zero cloud costs. AWS Phase 2+ |
| **Week 1 Deliverables** | MVP Eng | 🟡 In Progress | Fri 22nd | Above tasks | WEEK_1_PLAN.md: endpoints, schema, mobile setup, Dexcom sandbox, Docker, GitHub |

**Blockers (CLEARED):**
- ✅ Dexcom API: Sandbox-first approach — no privacy policy blocker for dev work
- ✅ Infrastructure: Local Docker Compose — no Railway decision overhead
- ✅ GitHub repo: Ready now — authenticated and configured
- [ ] UX Lead schema finalization (needed for database design)
- [ ] Tech stack consensus (Node.js vs Firebase vs other?)

**Notes:**
- **FOUNDER DECISION UPDATE:** Dexcom sandbox active NOW; production application Week 3–4
- **FOUNDER DECISION UPDATE:** Local Docker Compose for Phase 1 (zero costs); AWS Phase 2+
- Keep scope tight—scaffolding only, not full implementation
- Batch work acceptable; focus on decisions + structure
- Document all integration points with UX/ML teams

---

### 🧠 ML Engineer
| Task | Owner | Status | Due | Dependency | Notes |
|------|-------|--------|-----|------------|-------|
| **Algorithm Design Document** | ML Eng | 🟡 In Progress | Fri 22nd | DISCOVERY.md | Spike detection, pattern recognition, predictive model (LSTM/Prophet choice) |
| **Data Pipeline Architecture** | ML Eng | 🟡 In Progress | Fri 22nd | MVP Eng schema | Input validation, processing, feature extraction flow |
| **Phase 1 Model Scope** | ML Eng | 🟡 In Progress | Fri 22nd | None | What models ship Week 8? Spike detection only? Forecasting? |
| **CGM Integration Points** | ML Eng | 🟡 In Progress | Fri 22nd | MVP Eng API design | How does API feed glucose to ML? Real-time vs batch? |
| **Training Data Strategy** | ML Eng | 🟡 In Progress | Fri 22nd | Pilot recruitment | How many pilot users? Volume targets? Synthetic data needed? |
| **Week 1 Deliverables** | ML Eng | 🟡 In Progress | Fri 22nd | Above tasks | WEEK_1_PLAN.md: algorithm summary, data pipeline, model roadmap |

**Blockers:**
- [ ] Pilot user recruitment (need data volume targets)
- [ ] MVP Engineer API schema (for data ingestion)

**Notes:**
- Focus on algorithm choices, not implementation
- Document model inputs/outputs clearly for MVP Eng integration
- Consider synthetic/benchmark data for early testing

---

### 🎨 UX Lead
| Task | Owner | Status | Due | Dependency | Notes |
|------|-------|--------|-----|------------|-------|
| **Data Schema Finalization** | UX Lead | 🟡 In Progress | Wed 19th | DISCOVERY.md | User profile, glucose history, insulin, food, activity, regime models |
| **Core UI Mockups** | UX Lead | 🟡 In Progress | Fri 22nd | Schema done | Auth, Dashboard, Quick Log, Regime Planner screen flows |
| **Pilot UX Plan** | UX Lead | 🟡 In Progress | Fri 22nd | Recruitment strategy | Onboarding flow, tutorial, help docs for 12-week pilot |
| **Design System** | UX Lead | 🟡 In Progress | Fri 22nd | Mockups done | Colors, typography, component library setup (Figma or equiv.) |
| **MVP Eng Integration** | UX Lead | 🟡 In Progress | Fri 22nd | Mockups done | Share screen designs with MVP Eng for app build |
| **Week 1 Deliverables** | UX Lead | 🟡 In Progress | Fri 22nd | Above tasks | WEEK_1_PLAN.md: schema doc, mockups, design system, pilot UX plan |

**Blockers:**
- None identified

**Notes:**
- Schema is critical path for MVP Eng database design
- Keep mockups high-fidelity enough to guide dev, not pixel-perfect
- Pilot onboarding is key—needs to be smooth for non-tech users

---

### ⚖️ Regulatory & Ops Lead
| Task | Owner | Status | Due | Dependency | Notes |
|------|-------|--------|-----|------------|-------|
| **Medical Device Classification** | Ops Lead | 🟡 In Progress | Thu 20th | None | Is this a "medical device"? FDA/MHRA/CE Mark implications? |
| **Compliance Roadmap (12 weeks)** | Ops Lead | 🟡 In Progress | Fri 22nd | Classification done | FDA path? HIPAA? GDPR? What must ship vs. what's pre-launch? |
| **Data Protection Framework** | Ops Lead | 🟡 In Progress | Fri 22nd | None | HIPAA (US), GDPR (EU), local regs. Privacy policy skeleton. |
| **Security Requirements** | Ops Lead | 🟡 In Progress | Thu 20th | None | Encryption at rest/transit, auth, audit logging, MVP scope |
| **Infrastructure: Local Docker Phase 1** | Ops Lead | 🔲 Todo | Fri 22nd | FOUNDER DECISION | Update PHASE1-INFRA-PROPOSAL.md: local Docker Compose, zero costs, AWS Phase 2+ |
| **Healthcare Lawyer Engagement** | Ops Lead | 🟡 In Progress | Fri 22nd | FOUNDER DECISION | Shortlist compiled; select lawyer EOD 2026-03-22; scope: ToS + Privacy review |
| **Operations Manual** | Ops Lead | 🟡 In Progress | Fri 22nd | Above | Incident response, data breach, user support escalation procedures |
| **Week 1 Deliverables** | Ops Lead | 🟡 In Progress | Fri 22nd | All above | WEEK_1_PLAN.md: regulatory roadmap, security requirements, ops manual, launch checklist |

**Blockers (CLEARING):**
- ✅ Infrastructure decision: Local Docker Compose (not Railway) — FOUNDER DECIDED
- ✅ Healthcare lawyer shortlist: Already compiled — READY TO CONTACT
- [ ] Legal review (T&S, privacy policy—may need external counsel)
- [ ] Founder sign-off on regulatory risk tolerance (aggressive MVP vs. compliant MVP?)

**Notes:**
- **FOUNDER DECISION UPDATE:** Local Docker Compose for Phase 1; zero cloud costs
- Medical device classification is critical blocker—impacts timeline
- HIPAA compliance may require 3rd-party audit (budget + 4–8 week lead time)
- Lawyer engagement this week (shortlist ready in workspace/docs/ops-lead/HEALTHCARE-LAWYER-SHORTLIST.md)

---

## Cross-Team Dependencies

```
DISCOVERY.md (Product Context)
    ↓
    ├─→ MVP Engineer (API + Mobile scaffolding)
    ├─→ ML Engineer (Algorithm + Data pipeline)
    ├─→ UX Lead (Schema + UI mockups)
    └─→ Ops Lead (Compliance framework)
    
UX Lead Schema ──→ MVP Engineer (Database design)
                ├─→ ML Engineer (Feature engineering)

MVP Engineer API Design ──→ ML Engineer (Data ingestion)
                         ├─→ UX Lead (UI/API validation)

Pilot Recruitment Strategy ──→ ML Engineer (Data volume targets)
                             ├─→ UX Lead (Onboarding flow)
                             └─→ MVP Eng (Early build for pilots)

Regulatory Roadmap ──→ All teams (Feature scope, launch gates)
```

---

## Critical Blockers (Escalation Path)

| Blocker | Owner | Impact | Resolution | Escalate If |
|---------|-------|--------|-----------|------------|
| UX Schema not done | UX Lead | MVP Eng DB stuck | UX Lead accelerates Wed | Thu 20th (>24h) |
| Tech stack debate (Node vs Firebase) | MVP Eng | Backend blocked | Founder decides or trial both | Thu 20th (>24h) |
| Medical device classification unclear | Ops Lead | Entire roadmap at risk | Legal research, regulatory call | Thu 20th (>12h) — CRITICAL |
| ✅ Dexcom API blocker | RESOLVED | No longer blocking | Sandbox-first approach active | Resolved |
| ✅ Infrastructure blocker | RESOLVED | No longer blocking | Local Docker Compose decided | Resolved |

**Escalation Rule:** Any remaining blocker >2 hours = flag to **agent:floor1-ceo:main** immediately.

---

## Founder Decisions Applied (2026-03-18 22:00)

**All four founder decisions have been applied to Sprint planning:**

1. ✅ **Dexcom API:** Sandbox first (Week 1–2 active), production application Week 3–4
2. ✅ **Infrastructure:** Local Docker Compose (zero costs, Phase 1), AWS (Phase 2+)
3. ✅ **GitHub:** Repo ready and authenticated, MVP Eng to set up structure + initial commit
4. ✅ **SPRINT-1 Update:** Reflects all new directions, blockers cleared

---

## Weekly Rituals

- **Daily Standup** (Async in Slack, `#diabetic-ai-standup`)
  - What did I complete? What's my focus today? Any blockers?
  - Post by 10am GMT each morning

- **Wednesday Check-In Call** (30 min, 2pm GMT)
  - Blocker resolution, dependency coordination
  - CEO + all team leads

- **Friday EOD Status Report** (30 min call, 4pm GMT)
  - Week 1 review: Completed / In Progress / Blocked
  - Pilot recruitment update
  - Next week planning

---

## Metrics & Success Criteria (End of Week 1)

| Deliverable | Owner | Success = | Target |
|-------------|-------|-----------|--------|
| WEEK_1_PLAN.md | MVP Eng | Endpoints list, tech stack decided, schema drafted | ✅ File delivered, no major unknowns |
| WEEK_1_PLAN.md | ML Eng | Algorithm summary, data pipeline outlined, model scope clear | ✅ File delivered, integration points defined |
| WEEK_1_PLAN.md | UX Lead | Schema finalized, mockups (low-fidelity ok), design system started | ✅ File delivered, MVP Eng can start dev |
| WEEK_1_PLAN.md | Ops Lead | Regulatory roadmap, security requirements, ops playbook drafted | ✅ File delivered, no legal blockers >2h |
| PILOT-USER-RECRUITMENT.md | CEO | Strategy complete, outreach launched | ✅ File delivered, 5–10 inquiries by Fri EOD |
| FLOOR.md | CEO | Team roster + sprint status updated | ✅ File updated, ready for public view |

---

## Notes & Context

- **MVP Target:** 12 weeks (end of June 2026, locked timeline)
- **Pilot Launch:** Week 3 (early April)
- **Public Beta:** Week 8+
- **Batch Work Acceptable:** No need to finish everything Week 1; focus on decisions & structure
- **Async-First:** Most team members may be part-time; use Slack + shared docs, not sync meetings

---

## Attachments & References
- `workspace/docs/DISCOVERY.md` — Product vision & architecture
- `workspace/docs/PILOT-USER-RECRUITMENT.md` — Recruitment strategy (this week)
- `workspace/docs/mvp-engineer/WEEK_1_PLAN.md` — MVP Eng deliverables (due Fri)
- `workspace/docs/ml-engineer/WEEK_1_PLAN.md` — ML Eng deliverables (due Fri)
- `workspace/docs/ux-lead/WEEK_1_PLAN.md` — UX Lead deliverables (due Fri)
- `workspace/docs/ops-lead/WEEK_1_PLAN.md` — Ops Lead deliverables (due Fri)
