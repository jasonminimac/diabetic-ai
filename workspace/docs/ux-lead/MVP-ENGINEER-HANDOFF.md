# MVP Engineer Handoff — Diabetic AI Week 1

**Date:** 2026-03-19  
**From:** UX Lead  
**To:** MVP Engineer  
**Status:** Ready for implementation  
**Critical Path:** Database schema design (Wed 3/19 EOD) blocks mobile/API build timeline

---

## Executive Summary

UX Lead has completed Phase 1 specification. You now have everything needed to:

1. **Design PostgreSQL schema** (11 entities, ready to review)
2. **Design REST API** (endpoints for all Phase 1 user stories)
3. **Set up mobile app shell** (React Native or native, pick tech stack)
4. **Begin backend scaffolding** (Node.js/Express recommended, but your call)

**This handoff document** maps UX deliverables to your work; identifies decisions you need to make; flags any schema questions before you commit.

---

## Part 1: Data Schema (Your Primary Input)

### Start Here: `workspace/docs/ux-lead/WEEK_1_PLAN.md` (Section 3)

Full PostgreSQL schema v1 is documented with:
- ✅ All 11 core entities (User, GlucoseReading, InsulinEvent, FoodEntry, ActivityEntry, SleepEntry, PersonalRule, Regime, Insight, NotificationPreference, UserMedicalProfile)
- ✅ Field constraints & validation rules
- ✅ Relationships (foreign keys, cardinality)
- ✅ Indexes for query performance
- ✅ Time-series optimization notes (TimescaleDB recommendation for GlucoseReading)
- ✅ Privacy & data retention rules (GDPR compliance)

### Your Tasks: Schema Review & Build

**Task 1: Review Schema Design**
- Read WEEK_1_PLAN.md Section 3 (Data Schema v1)
- Check: Does schema support all Phase 1 user stories (US-001 to US-016)?
- Check: Are indexes optimal? (listed: user_id, timestamp, confidence_score, is_active)
- Check: Any normalization issues or performance concerns?
- Check: Foreign key relationships — any cascading delete risks?
- **Flag questions/concerns** for UX Lead before committing to schema

**Task 2: Recommend Tech Stack**
- PostgreSQL (locked, per DISCOVERY.md)
- TimescaleDB for time-series (optional, but recommended for GlucoseReading scaling)
- Backend: Node.js/Express vs Python/FastAPI vs Go? (Your call; recommend Node.js for speed)
- Mobile: React Native (faster) vs native iOS/Android (slower but more polished)?
- **Recommend choice** by Wed 19th (needed for sprint planning)

**Task 3: Create Database Migrations**
- Convert SQL schema to migration files (e.g., Knex.js, Sequelize, or Alembic)
- Add seed data for testing (test user, sample glucose readings, test regime)
- Document migration strategy (backward compatibility? Phase 2 migration path?)
- PR ready by end of Week 1

**Critical Decision: Hosted vs. Local DB for Phase 1?**
- Per FOUNDER-DECISIONS.md: **Local Docker Compose** (zero costs)
- Implication: Your backend + PostgreSQL both in Docker containers (dev only)
- Phase 2: Migrate to AWS RDS + ECS (not your problem Week 1, but design for it)

---

## Part 2: API Design (Your Secondary Input)

### Start Here: `workspace/docs/SHARED-API-CONTRACT.md`

The **API contract between backend and ML pipeline** is finalized:
- ✅ 8 key endpoints defined (glucose ingest, spike detect, insights, etc.)
- ✅ Request/response schemas specified
- ✅ Error handling & fallback strategy
- ✅ Rate limits & throughput specs
- ✅ Service-to-service JWT auth (backend → ML service)

### Your Tasks: API Scaffolding

**Task 1: User-Facing API (Mobile ↔ Backend)**
- Design REST endpoints for user actions (not yet in contract; that was backend↔ML)
- Examples:
  - `POST /api/v1/auth/login`
  - `POST /api/v1/glucose/log` (manual entry)
  - `POST /api/v1/food/log`
  - `POST /api/v1/insulin/log`
  - `GET /api/v1/dashboard/metrics` (7-day trend)
  - `GET /api/v1/insights/latest`
  - `GET /api/v1/insights/all`
  - `PUT /api/v1/user/profile`
  - etc.

**Task 2: Backend ↔ ML Integration**
- Implement the contract endpoints (`/v1/ml/*`)
- Your backend calls these when user logs food/insulin/glucose
- ML service returns spike detection, insights
- **Fallback strategy**: If ML is down, data queued and reprocessed later (no loss)

**Task 3: Real-time Features (WebSocket)**
- Phase 1: Optional. If time allows, implement WebSocket for live glucose updates
- Phase 2 priority: Instant Dexcom glucose → dashboard (no polling)
- For now, polling every 5 min acceptable

**Task 4: Auth & Session Management**
- User auth: Email + password (hashed bcrypt) OR Apple ID OAuth
- Session: JWT token (24h expiry, refresh token for mobile)
- GDPR compliance: Token revocation on logout, audit log of auth events

---

## Part 3: Wireframes & UI Specs (Your Design Input)

### Start Here: `workspace/docs/ux-lead/WEEK_1_PLAN.md` (Section 4)

Five screens fully specified:
1. **Dashboard** — 7-day trend chart, latest insight card, quick stats
2. **Quick-Log Modal** — 4 tabs (food, insulin, activity, sleep); <15 sec entry
3. **Insights Feed** — All patterns, filterable, evidence details
4. **Settings** — Medical config, notifications, privacy
5. **Onboarding** — 5 steps (email → diagnosis → CGM → insulin → done)

### Your Tasks: App Shell & Screen Build

**Task 1: Choose Mobile Framework**
- React Native (recommend): Single codebase for iOS + Android; faster iteration
- Native (iOS + Android): More polished UX, harder to maintain
- Hybrid (Expo): Simplest setup, but less flexible
- **Recommendation**: React Native for MVP speed

**Task 2: App Architecture**
- State management: Redux, Zustand, or Jotai? (recommend Zustand for simplicity)
- Navigation: React Navigation (recommended for RN)
- API client: Axios + custom hooks (or React Query)
- Storage: AsyncStorage + SQLite for offline support (later)
- **PR ready**: App shell with navigation between 5 screens (empty screens OK)

**Task 3: Screen Implementation** (Prioritized)
1. **Auth screens** (Priority 1): Login, sign-up, password reset
2. **Dashboard** (Priority 1): Show placeholder glucose + trend chart
3. **Quick-Log** (Priority 2): Form with 4 tabs
4. **Settings** (Priority 2): Medical config, notification toggles
5. **Insights** (Priority 3): Feed, evidence details

**Task 4: Accessibility (WCAG 2.1 AA)**
- All screens: Button sizes ≥48×48 px
- All screens: Color contrast 4.5:1 (AA) or 7:1 (AAA)
- All screens: Focus visible (outline on all interactive elements)
- Glucose value: 18px+ font size (critical)
- Forms: Labels associated with inputs (not placeholder-only)
- Charts: Alt text describing trends
- **Test**: iOS VoiceOver, Android TalkBack (manual testing)

---

## Part 4: Dexcom Integration (Critical Path)

### Per FOUNDER-DECISIONS.md: Sandbox-First Approach

**Timeline:**
- **Week 1–2 (NOW):** Build OAuth flow against **Dexcom Sandbox**
- **Week 3–4:** Apply for production access (after proving sandbox works)

**Your Tasks:**

**Task 1: Dexcom OAuth Setup**
- Sandbox client ID: `4ImAYL7wlPKTbzGLoQmeqxMCZsZBfsBV` (already configured)
- Redirect URI: `http://localhost:3000/auth/dexcom/callback` (local dev)
- Implement OAuth flow: User taps "Authorize Dexcom" → browser opens Dexcom login → redirects back with code → exchange for access token

**Task 2: Glucose Sync**
- Fetch last 30 days of CGM readings (sandbox data is synthetic but realistic)
- Store in PostgreSQL GlucoseReading table
- Test: Verify glucose readings appear on dashboard
- Schedule job: Sync every 5 min (cron job; Phase 2: WebSocket for real-time)

**Task 3: Token Refresh**
- Dexcom tokens expire every 4 hours
- Implement automatic refresh (transparent to user)
- Handle token revocation (user logs out)

**Task 4: Error Handling**
- OAuth timeout → show manual entry fallback
- Sync failure → queue for retry (exponential backoff)
- Invalid token → ask user to re-authorize

---

## Part 5: Pilot Testing Infrastructure

### Seb Will Be First Pilot User (Week 3)

**Your Setup Tasks:**

**Task 1: Create Test Build**
- iOS: TestFlight build (requires Apple Developer account)
- Android: Firebase App Distribution build
- Include: Latest schema, Dexcom sandbox auth, dashboard, quick-log
- Can be rough; bugs OK for beta

**Task 2: Data Seeding**
- Pre-load test user (Seb's account) with 30 days of synthetic Dexcom data
- Pre-load sample food/insulin logs
- This lets Seb see dashboard populated immediately (engage faster)

**Task 3: Logging Infrastructure**
- Backend logs all API requests (for debugging)
- Client logs app crashes, errors (send to Slack or error tracking service)
- Monitoring: Simple dashboard showing app health (uptime, error rate)

**Task 4: Support Channel**
- Slack channel: #diabetic-ai-beta
- Seb can post bugs/feedback directly
- MVP Eng monitors and triages

---

## Part 6: Critical Dependencies & Blockers

### Dependency Chain

```
UX Spec (✅ DONE)
  ↓ (INPUT FOR YOU)
  
MVP Eng: Schema Design (Wed 19th)
  ↓
  
MVP Eng: API Scaffolding (Fri 22nd)
  ↓
  
MVP Eng: App Shell (Fri 22nd)
  ↓
  
ML Eng: Integrate API endpoints (Week 2–3)
  ↓
  
Combined Build: Test end-to-end (Week 4)
```

### Blockers (If Stuck, Escalate Immediately)

| Blocker | What to Do |
|---------|-----------|
| Tech stack unclear (Node vs Firebase vs other) | **Decide by Wed EOD.** If unsure, default to Node.js/Express + React Native. Email CEO for Founder decision if truly stuck. |
| Schema questions | **Email UX Lead.** We can iterate schema via asyncdocs; don't block build. |
| Dexcom sandbox auth fails | **Check Client ID** (provided above). If still broken, escalate to CEO (may need Dexcom partnership help). |
| Don't have Apple Developer account for TestFlight | **Ask CEO.** May need to use Firebase App Distribution (Android) only for Week 1 testing. |
| Too many unknowns about database | **Ask UX Lead or CEO.** Better to clarify now than refactor later. |

---

## Part 7: Weekly Deliverables (Your Checklist)

### End of Week 1 (Fri 2026-03-22 EOD)

**You must deliver:**

1. ✅ **Tech Stack Decision** — Email CEO + team with choice (Node/Firebase, React Native/native)
2. ✅ **Database Schema PR** — Migrations + seed data, ready for code review
3. ✅ **API Design Doc** — List of all user-facing endpoints (20+) with request/response examples
4. ✅ **App Shell** — Navigation working between 5 screens (can be empty)
5. ✅ **Dexcom OAuth** — Login flow works against sandbox (shows glucose reading in app)
6. ✅ **WEEK_1_PLAN.md** (Your section) — Document decisions + blockers + plan for Week 2

### If Behind

**Prioritize in this order** (cut scope if time short):
1. Schema + database design (critical path for ML Eng)
2. Tech stack decision (unblocks team)
3. API design doc (guides frontend build)
4. App shell (can iterate screens Weeks 2–3)
5. Dexcom OAuth (nice to have; manual entry fallback available)

**If 2+ days behind,** escalate to CEO immediately (don't wait til Friday).

---

## Part 8: Questions for UX Lead?

### Common Questions

**Q: Do I need all 16 user stories implemented Week 1?**
A: No. Priority 0 (critical path):
- US-001 (Sign up)
- US-002 (Medical profile)
- US-003 (Dexcom OAuth)
- US-004 (Quick-log food)
- US-009 (Dashboard chart)
- US-010 (Insight card)

US-005 to US-008, US-011 to US-016 can be Week 2–3.

**Q: How detailed do wireframes need to be?**
A: Wireframes in WEEK_1_PLAN are ASCII (low-fidelity). They're **specifications, not mockups**. 
- Build from spec (button size, input type, validation rules)
- Don't wait for Figma mockups (Phase 2 priority)
- Figma will come Week 2–3 (design team working in parallel)

**Q: Can I change the schema after I start?**
A: Yes, but expensive (data migration). Try to finalize by **end of Week 1**. After that, changes require migration strategy.

**Q: Do I need offline support Week 1?**
A: No. Online only acceptable for MVP. Phase 2: Add offline queue + sync.

**Q: Do I need background glucose sync (5 min)?**
A: Nice to have, but not critical for Week 1. Polling on app open sufficient initially. Background job can be Phase 1.5.

---

## Part 9: File References

**UX Lead deliverables:**
- `workspace/docs/ux-lead/WEEK_1_PLAN.md` — Primary spec (Section 3: Data Schema, Section 4: Wireframes, Section 5: User Stories)
- `workspace/docs/ux-lead/data-schema/01-DATA_SCHEMA_V1.md` — Detailed schema (if you want deep dive)
- `workspace/docs/ux-lead/wireframes/01-WIREFRAMES_AND_SPECS.md` — Screen specs (if you want detailed wireframes)
- `workspace/docs/ux-lead/specs/01-FEATURE_SPECS_PHASE1.md` — User stories (if you want full acceptance criteria)

**Team contracts:**
- `workspace/docs/SHARED-API-CONTRACT.md` — Backend ↔ ML API (your responsibility to implement)
- `workspace/docs/DISCOVERY.md` — Product context (read if confused about product direction)
- `workspace/docs/FOUNDER-DECISIONS.md` — Key decisions (Dexcom sandbox, local Docker, Seb as Pilot User #1)

---

## Sign-Off

**From UX Lead to MVP Engineer:**

✅ Schema is ready for your review (no major unknowns)  
✅ Wireframes provide enough spec to build (don't need perfect mockups first)  
✅ User stories are prioritized (focus on P0 first)  
✅ API contract is finalized (backend↔ML defined)  
✅ Tech stack decision is yours to make (Node.js recommended)  
✅ Timeline is tight but achievable (12 weeks locked, schema is critical path)  

**Your move:** Review schema → decide tech stack → start scaffolding.

**Questions?** Slack #diabetic-ai-eng or email UX Lead.

---

**Handoff Date:** 2026-03-19  
**Handoff From:** UX Lead (subagent:345cb644-060c-4126-9b66-a67babcd14bb)  
**Status:** Ready for MVP Engineer to execute  
**Next Review:** Wed 2026-03-19 (tech stack decision due)
