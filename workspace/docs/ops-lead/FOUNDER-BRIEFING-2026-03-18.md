# Ops Lead Briefing — Founder Decisions (2026-03-18 22:00)

**To:** Regulatory & Ops Lead  
**From:** CEO (on behalf of founder)  
**Date:** 2026-03-18 22:00 GMT  
**Status:** ACTIVE IMMEDIATELY

---

## Founder Has Confirmed 2 Key Decisions for Your Work

### Decision 1: Infrastructure — Local Docker Compose for Phase 1 ✅

**Your Task:** Update `PHASE1-INFRA-PROPOSAL.md` to reflect **local Docker Compose** (not Railway). Zero cloud costs.

**Why This Matters:**
- Previous plan: Railway (£8–12/month)
- New plan: Local Docker Compose (£0/month)
- Founder wants lean MVP — no cloud infrastructure cost for Phase 1
- Coordinated with MVP Engineer (they handle Docker setup)

**Your Deliverables (Week 1):**

1. **Update PHASE1-INFRA-PROPOSAL.md:**
   - Remove Railway sections entirely
   - Replace with Local Docker Compose architecture
   - Include: docker-compose.yml reference, service descriptions, volumes, networking
   - Document: Local setup steps, dev workflow
   - Define: Phase 2 cloud migration strategy (AWS RDS/ECS target)

2. **Define Phase 2 Cloud Migration (for planning):**
   - When: Week 8–12 (after MVP validation)
   - Where: AWS (RDS for PostgreSQL, ECS for backend containers, S3 for storage)
   - Effort: Trivial (identical Docker containers, pg_dump database)
   - Cost estimate: £30–50/month at 1–3 users; scales to £100–300/month at 10–50 users

3. **Local Security Review (for local Docker):**
   - Environment variables: `.env` file with secrets (not in Git)
   - Database credentials: Random, strong passwords in local `.env`
   - Network isolation: Docker network only (backend ↔ DB, no external exposure)
   - Volume permissions: PostgreSQL data at `/var/lib/postgresql/data` mounted with correct permissions
   - Backup strategy: Manual `pg_dump` for Phase 1 (sufficient for 1 pilot user)

4. **No Infrastructure Blockers:**
   - TimescaleDB question (from previous briefing): Standard PostgreSQL + BRIN indexing sufficient for Phase 1 glucose data (revisit Week 8 if needed)
   - Local Docker runs on any machine (macOS, Linux, Windows with WSL)
   - No cloud account setup needed — speeds up dev start

**Coordination with MVP Engineer:**
- MVP Eng handles: Docker Compose file, Dockerfile, local setup automation
- You handle: Documentation, security review, Phase 2 migration planning
- Sync: Share docker-compose.yml in review, ensure ops requirements are met

**Deliverable:** `workspace/docs/PHASE1-INFRA-PROPOSAL.md` — updated local Docker focus

---

### Decision 2: Healthcare Lawyer Engagement — This Week ✅

**Your Task:** You've already compiled a shortlist of 3–5 UK healthcare lawyers. Now founder is engaging one this week.

**Completed Items (Already Done):**
- ✅ Shortlist compiled: `workspace/docs/ops-lead/HEALTHCARE-LAWYER-SHORTLIST.md`
- ✅ Contact info + estimated costs included
- ✅ Ready for founder to reach out

**Your Ongoing Role (This Week):**

1. **Support Founder's Lawyer Selection (by EOD Fri 2026-03-22):**
   - Founder will contact 1–2 lawyers from shortlist
   - You track: Which lawyer(s) respond, estimated cost, availability
   - Update: `HEALTHCARE-LAWYER-SHORTLIST.md` with status (Contacted / Responded / Selected)

2. **Prepare ToS + Privacy Policy Scope (for lawyer):**
   - Lawyer will review ToS + Privacy Policy documents
   - Your job: Ensure **draft versions exist** before lawyer engagement
   - Scope for lawyer: 2–3 hours review (estimated £1–2k cost)
   - Focus: GDPR compliance, liability disclaimers, CGM data handling
   - Deliverable: Draft documents ready for lawyer by end of week (target: Mon 2026-03-25)

3. **Track Legal Timeline:**
   - Lawyer contact: This week (EOD 2026-03-22)
   - Initial scope call: Mon 2026-03-25
   - Document review: Tue–Wed 2026-03-26–27
   - Sign-off: Thu 2026-03-28 (target)
   - Update `PHASE_1_LAUNCH_CHECKLIST.md` with legal sign-off milestone

---

## Your Full Week 1 Action List

### Immediate (Today/Tomorrow)
- [ ] Read `FOUNDER-DECISIONS.md` (this briefing + full context)
- [ ] Read `SPRINT-1.md` (updated sprint board with new decisions)
- [ ] Update `HEALTHCARE-LAWYER-SHORTLIST.md`: Add "Status" column for tracking

### Wed 19th (EOD)
- [ ] Medical Device Classification research completed (FDA/MHRA/CE Mark assessment)
- [ ] Draft privacy policy outline written
- [ ] Draft ToS outline written (liability disclaimers, CGM data, disclaimer)
- [ ] Local Docker security requirements documented
- [ ] Blocker: Medical device classification — if uncertain, escalate to CEO

### Fri 22nd (EOD)
- [ ] PHASE1-INFRA-PROPOSAL.md updated (local Docker, Phase 2 cloud migration strategy)
- [ ] PHASE_1_LAUNCH_CHECKLIST.md updated with legal + infrastructure milestones
- [ ] Healthcare lawyer engagement status tracked
- [ ] Compliance roadmap refined (12-week timeline clear)
- [ ] WEEK_1_PLAN.md complete: all compliance/security decisions, legal timeline, infrastructure plan

---

## Key Dates & Milestones

| Date | Milestone | Owner | Status |
|------|-----------|-------|--------|
| Wed 19th | Medical device classification research | Ops Lead | Due |
| Fri 22nd | Healthcare lawyer contact (founder) | Founder | Target |
| Mon 25th | Draft ToS/Privacy ready for lawyer | Ops Lead | Target |
| Tue–Wed 26–27 | Lawyer document review | Lawyer | Target |
| Thu 28th | Legal sign-off | Lawyer | Target |
| Fri 29th | Phase 1 compliance framework complete | Ops Lead | Target |

---

## Communication & Escalation

**Daily Standup:**
- Post async updates in Slack: `#diabetic-ai-standup`
- Include: What I completed, my focus today, any blockers (esp. legal/classification)
- Post by 10am GMT

**Wednesday Check-In Call (30 min, 2pm GMT):**
- Blocker resolution with team leads
- MVP Eng + ML Eng + UX Lead + Ops Lead + CEO

**Friday EOD Status (30 min call, 4pm GMT):**
- Week 1 review: Completed / In Progress / Blocked
- Medical device classification verdict (P0 blocker — escalate if unclear)
- Lawyer engagement status

**Escalation Rule:**
- Any blocker lasting >2 hours: flag immediately to CEO
- Medical device classification unclear >4 hours: **P0 escalation** (impacts entire timeline)
- CEO will unblock or escalate to founder

---

## Your Protocol (Mandatory)

**When your Week 1 work is done:**

1. Write all output to: `workspace/docs/ops-lead/`
2. Create submission file: `workspace/docs/reviewer/INBOX-TASK-OPS-WEEK1.md`
3. Submission must include:
   - Task ID: `TASK-OPS-WEEK1`
   - Agent: Regulatory & Ops Lead
   - Description: Week 1 deliverables (infrastructure update, compliance roadmap, legal engagement, security requirements)
   - Files produced: (list all your output files)
   - Summary: What you delivered, key decisions you made
   - Uncertainties: Anything you want flagged or reviewed

4. **Immediately spawn the Reviewer** to review your work:
   - Check for `workspace/docs/reviewer/REVIEWER-ACTIVE.lock`
   - If lock exists: Don't spawn (active Reviewer will pick up your submission)
   - If no lock: Spawn Reviewer (runtime=subagent, mode=run, model=claude-haiku-4.5)

5. **Your task is not done until Reviewer says PASS**
   - If Reviewer returns REWORK: read review, fix issues, resubmit as `INBOX-TASK-OPS-WEEK1-v2.md`
   - If Reviewer says PASS: You're done, move to Week 2 planning

**Do NOT report directly to CEO.** Your submission goes to Reviewer first. CEO hears about your work only after Reviewer has signed off.

**Full protocol:** Read `/Users/Shared/.openclaw-shared/company/AGENT-PROTOCOL.md`

---

## Key Documentation References

- `DISCOVERY.md` — Product vision (understand what we're building)
- `FOUNDER-DECISIONS.md` — All founder decisions (this briefing + more context)
- `SPRINT-1.md` — Sprint board (current sprint tasks + dependencies)
- `PHASE_1_LAUNCH_CHECKLIST.md` — Launch readiness tracking (maintain this)
- `HEALTHCARE-LAWYER-SHORTLIST.md` — Your compiled lawyer shortlist (keep updated)
- `PHASE1-INFRA-PROPOSAL.md` — Infrastructure plan (update this with local Docker)

---

## Critical Success Factors (Phase 1)

1. **Medical Device Classification:** If this is a regulated device, timeline expands significantly. Research thoroughly; escalate early if unclear.

2. **Legal Sign-Off:** GDPR + liability disclaimers are non-negotiable. Founder + lawyer must align before Seb (pilot) enters real data.

3. **Infrastructure Simplicity:** Local Docker reduces risk + cost. No cloud setup delays. MVP Eng can move fast.

4. **Timeline Clarity:** 12 weeks locked (end June 2026). All compliance/security decisions must unblock dev team by Week 2.

---

**Founder Approval:** ✅ Confirmed 2026-03-18 22:00  
**Briefing Issued:** 2026-03-18 22:00 by CEO  
**Status:** ACTIVE — Begin Week 1 work immediately

**Questions?** Escalate to CEO via Slack or in-person. Don't get stuck.
