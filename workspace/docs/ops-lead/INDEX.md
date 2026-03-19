# Regulatory & Ops Lead — Complete Documentation Index

**Last Updated:** 2026-03-17  
**Status:** Phase 1 MVP Foundation Complete  
**Total Documentation:** 4,187 lines | 8 comprehensive guides

---

## 📋 Quick Navigation

### Strategic Planning
- **[Compliance Roadmap](regulatory/02-COMPLIANCE_ROADMAP.md)** — Phase 1–3 regulatory strategy & budget
- **[Regulatory Assessment](regulatory/01-REGULATORY_ASSESSMENT.md)** — Jurisdiction-specific requirements (UK, EU, USA)

### Security & Infrastructure
- **[Security Architecture](security/01-SECURITY_ARCHITECTURE.md)** — Encryption, TLS, access control, audit trails

### Legal & Privacy
- **[Terms of Service](legal/01-TERMS_OF_SERVICE.md)** — User agreement with medical disclaimers
- **[GDPR Compliance Checklist](compliance/01-GDPR_CHECKLIST.md)** — Data governance, user rights, DPA templates

### Operations & Incident Response
- **[Operational Handbook](operations/01-OPERATIONAL_HANDBOOK.md)** — Dev guidelines, PHI handling, code review checklist
- **[Incident Response Playbook](operations/02-INCIDENT_RESPONSE_PLAYBOOK.md)** — SEV-1 breach procedures, templates, escalation

---

## 📄 Document Summaries

### 1. Regulatory Assessment (415 lines)

**What it covers:**
- Jurisdiction-specific regulations (UK GDPR, USA FDA, EU MDR, others)
- Phase 1 positioning: "Non-regulated glucose insights app" with disclaimers
- What claims are ALLOWED vs. FORBIDDEN in Phase 1
- Data classification & handling
- Phase 1–3 regulatory roadmap (device classification decision in Phase 2)
- Regulatory budget & risk matrix
- Key decisions for CEO (FDA pathway, EU market entry, regulation timeline)

**Key Outputs:**
- ✅ Phase 1 can launch without device classification (under disclaimer)
- ✅ Phase 2 includes FDA consultation to determine device status
- ✅ Phase 3 ready to pursue FDA 510(k) or CE marking if needed
- ✅ Risk level LOW (if disclaimers clear, security robust)

**Use This For:**
- Justifying non-device positioning to users & partners
- Understanding when we need FDA approval (Phase 2 decision)
- Planning regulatory budget ($25k Phase 1 → $200k+ Phase 3)

---

### 2. Security Architecture (820 lines)

**What it covers:**
- High-level infrastructure diagram (mobile → API → DB → ML → alerts)
- Encryption at rest (AES-256 via AWS KMS)
- Encryption in transit (TLS 1.3 + certificate pinning optional)
- Authentication: OAuth 2.0 + JWT for users, MFA for admins
- Authorization: Role-Based Access Control (RBAC)
- API security: Input validation, rate limiting, CORS protection
- Audit logging: Every PHI access tracked (immutable 3-year retention)
- Secrets management: AWS Secrets Manager, 90-day rotation
- Third-party integrations: Secure Dexcom OAuth flow
- Incident response: Breach detection, containment, forensics
- Regular reviews: Annual penetration tests, security audits

**Key Outputs:**
- ✅ All health data encrypted at rest & in transit
- ✅ All database access logged (GDPR audit trail requirement)
- ✅ API keys never hardcoded (Secrets Manager only)
- ✅ Penetration test + annual security audit scheduled

**Use This For:**
- Implementation guide for MVP Engineer
- Code review checklist for security
- Explaining security to users & regulators
- AWS infrastructure templates (Terraform examples included)

---

### 3. Terms of Service (296 lines)

**What it covers:**
- Clear disclaimer: "NOT a substitute for professional medical advice"
- User obligations & prohibited activities
- Intellectual property rights (user owns their data)
- Limitation of liability (we're not liable for user's medical decisions)
- Privacy & data rights (GDPR/CCPA compliance)
- Data retention & deletion policy
- Third-party service disclosures (CGM APIs, etc.)
- Breach notification procedures
- Jurisdiction & dispute resolution (UK/USA)

**Key Phrases:**
- "The Service is provided for informational purposes only"
- "You are responsible for all healthcare decisions"
- "Consult your doctor before changing insulin regimen"
- "Users retain all rights to their personal data"

**Use This For:**
- In-app legal agreement (users must accept to register)
- Public website legal page
- Showing liability protection to insurance/legal review

---

### 4. GDPR Compliance Checklist (683 lines)

**What it covers:**
- GDPR fundamentals (lawful basis, data subjects, processors)
- Data inventory (what data, why, where, retention)
- Lawful basis selection (Consent + Legitimate Interest)
- Special category data handling (health data = extra protection)
- User rights implementation (Articles 15–22)
  - Right to access (export data)
  - Right to rectification (edit data)
  - Right to erasure (delete account)
  - Right to restrict processing (pause data sharing)
  - Right to portability (CSV/JSON export)
  - Right to object (unsubscribe from emails)
- DPIA (Data Protection Impact Assessment) template
- DPA (Data Processing Agreement) with vendors
- Encryption & security checklist
- Breach notification protocol (72-hour ICO deadline)
- Compliance implementation timeline (Week 1–6 for Phase 1)

**Key Checklist Items (Must ✅ Before Launch):**
```
☐ Data mapping complete
☐ Consent mechanism working (explicit opt-in)
☐ Data export feature live
☐ Account deletion working (30-day process)
☐ DPIA approved by legal
☐ DPA signed with all processors
☐ Privacy policy finalized & legally reviewed
☐ Encryption verified (AES-256, TLS 1.3)
☐ Audit logging implemented
☐ Incident response plan documented
```

**Use This For:**
- MVP launch pre-flight checklist (compliance sign-off)
- Training new team members on GDPR
- Responding to user data access/deletion requests
- Annual compliance review

---

### 5. Operational Handbook (647 lines)

**What it covers:**
- **Golden Rules** (never log PHI, always use TLS, encrypt at rest, audit log access, etc.)
- Code examples (Python) showing WHAT TO DO vs. WHAT NOT TO DO
- Data handling in production (memory safety, batch processing, minimal exposure)
- API response design (return only necessary fields, not all user data)
- **Code Review Security Checklist:** Auth, data protection, encryption, audit, error handling, dependencies
- Testing with synthetic (not real) PHI
- Pre-deployment checklist (tests, security audit, no secrets)
- Deployment procedure with rollback plan
- Incident response (immediate response, investigation, notification)
- Common security mistakes & how to avoid them
- On-call runbook (triage, escalation, recovery)
- Privacy by design checklist (new features)
- Team onboarding (training, quizzes, NDA, security pledge)

**Key Quote:**
> "PHI is sacred. Treat it like nuclear material. If you're unsure, ask."

**Use This For:**
- Dev team onboarding (mandatory reading)
- Code review process (use checklist)
- On-call incident response (procedures + templates)
- Building new features (privacy by design)

---

### 6. Incident Response Playbook (854 lines)

**What it covers:**
- **Incident team** (roles: Commander, Security Lead, Eng Lead, Legal, Communications, CEO)
- **Severity levels** (SEV-1 Critical → SEV-4 Low) with response times
- **5-phase response workflow:**
  1. Alert & Triage (T+0–15 min)
  2. Containment (T+15–60 min)
  3. Communication (Ongoing)
  4. Investigation (T+60 min–24 hours)
  5. Notification & Remediation (T+24–72 hours)
- **Specific incident playbooks:**
  - Data Breach (SQL injection example)
  - Service Outage (rollback procedures)
  - Data Loss (restore from backup)
  - Unauthorized Access (session revocation)
  - Third-party API failure (Dexcom outage)
- **Notification templates:**
  - ICO notification (GDPR breach reporting)
  - User notification email (honest, clear communication)
  - Internal incident report (documentation & remediation)
- **Escalation matrix** (who approves what, when)
- **Post-incident procedures** (post-mortem, action items, continuous improvement)
- **Training & drills** (annual incident simulation)

**Sample Timeline (SEV-1 Breach):**
```
T+0–5 min:  Isolate system, preserve logs
T+5–30 min: Investigate root cause
T+30–60 min: Patch vulnerability, verify no ongoing access
T+72 hours: Notify ICO
T+24 hours: Notify affected users
T+48 hours: Post-mortem meeting
```

**Use This For:**
- On-call incident response (follow playbook steps)
- Team training on breach response
- Demonstrating preparedness to regulators & investors
- Post-incident learning & improvement

---

### 7. Compliance Roadmap (472 lines)

**What it covers:**
- **Three-phase strategy:**
  - Phase 1 (MVP): Non-regulated app with disclaimers
  - Phase 2 (Intelligence): Validate algorithms, decide FDA pathway
  - Phase 3 (Scale): Pursue FDA 510(k) or CE marking (if Phase 2 warrants)
- **Phase 1 compliance deliverables** (legal, security, GDPR, ops)
- **Phase 2 goals** (algorithm validation, FDA decision point)
- **Phase 3 pathways:**
  - Path A: FDA 510(k) (12–24 months, $165k–$450k)
  - Path B: Non-regulated scaling ($35k–$70k/year)
  - Path C: CE marking (EU, 18–36 months, $220k–$650k)
- **Decision matrix:** When to pursue FDA based on predicate device, market size, evidence, competition
- **Governance:** Roles, escalation, annual compliance checklist
- **Budget summary:** Phase 1 ($25k–$50k) → Phase 3 ($210k–$650k depending on path)

**Key Decision Points:**
- **Month 9 (Phase 2 end):** Board decides FDA 510(k), non-regulated, or CE pathway
- **Month 12 (Phase 3 start):** Commit resources to chosen regulatory path

**Use This For:**
- Board presentations (show regulatory roadmap)
- Long-term budget planning ($295k–$780k for FDA path, $120k–$250k/year for non-regulated)
- CEO decision-making on regulatory strategy
- Investor relations (demonstrate regulatory foresight)

---

### 8. README (Overview)

**Quick reference** for navigating all Regulatory & Ops documentation.

---

## 🎯 Implementation Sequence

### Week 1–2 (Immediate)
1. ✅ Legal counsel finalizes ToS, Privacy Policy, DPA
2. ✅ Disclaimer review & in-app placement
3. ✅ MVP Engineer reviews Security Architecture (TLS, encryption specs)
4. ✅ Regulatory Assessment shared with CEO/Board for buy-in

### Week 2–4 (Parallel Work)
- ✅ MVP Engineer: Implement encryption, audit logging, API security
- ✅ UX Lead: Design consent flow (GDPR Article 7)
- ✅ Ops Lead: Set up AWS KMS, Secrets Manager, CloudWatch
- ✅ Legal: DPA preparation with AWS, Sendgrid, Dexcom

### Week 4–6 (Pre-Launch)
- ✅ Penetration test (security assessment)
- ✅ Legal final review of all documents
- ✅ User testing: Consent flow, data export, account deletion
- ✅ Team training: Operational Handbook, security pledge
- ✅ Incident response team: Rehearse playbook

### Before MVP Launch
- ✅ Security audit checklist (all items verified)
- ✅ GDPR compliance audit (all boxes ticked)
- ✅ Backup & restore testing (verify disaster recovery)
- ✅ Legal sign-off on ToS, Privacy, DPA

---

## 📊 Key Metrics to Track

### Phase 1 Launch (Must-Haves)
- ✅ Zero security incidents in first 90 days
- ✅ GDPR compliance audit: 100% pass rate
- ✅ User consent rate: ≥95% (clear communication)
- ✅ Data export success rate: 100% (feature works)
- ✅ Penetration test: Zero critical/high vulnerabilities unpatched

### Phase 1 Ongoing
- 📈 User-reported data accuracy: ≥90% (from feedback)
- 📈 Breach attempt blocking rate: ≥99% (WAF + validation)
- 📈 Incident response time (detection to containment): <60 min for SEV-1
- 📈 Post-mortem action item completion: ≥90%

---

## 🚀 Next Steps (For CEO)

### This Week
1. **Review & Approve** all 8 documents (especially Regulatory Assessment & Compliance Roadmap)
2. **Confirm** non-device positioning is acceptable to board
3. **Allocate** Phase 1 budget ($25k–$50k for regulatory/legal/security)
4. **Assign** data protection officer or designate CEO as interim DPO

### Week 2
1. **Engage** healthcare attorney (if not already retained)
2. **Brief** team on compliance expectations (mandatory reading: Operational Handbook)
3. **Schedule** pre-launch compliance audit

### Week 6 (Pre-Launch)
1. **Sign off** on final legal documents (ToS, Privacy Policy, DPA)
2. **Authorize** deployment (all security/compliance checks passed)
3. **Notify** team: Launch day checklist, post-launch monitoring

### Month 9 (Phase 2 End)
1. **Decide** regulatory pathway: FDA 510(k), non-regulated, or CE marking
2. **Budget** Phase 3 spending ($165k–$650k depending on path)
3. **Hire** regulatory consultant if pursuing FDA

---

## 📞 Contact & Escalation

### For Questions on These Documents
- **Regulatory & Ops Lead:** [Email]
- **MVP Engineer (Security):** [Email]
- **Legal Counsel:** [Email]
- **CEO:** [Email]

### External Support (To Be Engaged)
- **Healthcare Attorney:** (Phase 1 document review, Phase 3 FDA submission)
- **Regulatory Consultant:** (Phase 2 FDA pathway, Phase 3 510(k) strategy)
- **Penetration Testing Firm:** (Security audit, annual testing)
- **Cyber Insurance Broker:** (Professional liability, cyber insurance quotes)

---

## ✅ Approval Sign-Off

| Role | Name | Approval | Date |
|------|------|----------|------|
| CEO | | [ ] | |
| Legal Counsel | | [ ] | |
| Data Protection Officer (or interim) | | [ ] | |
| MVP Engineer Lead | | [ ] | |
| Security Lead | | [ ] | |

---

## 📅 Document Maintenance

**Review Schedule:**
- **Monthly:** Incident response (if any incidents)
- **Quarterly:** Regulatory & compliance checklist
- **Annually:** Full review + external security audit + team training refresh

**Update Log:**
| Date | Change | Owner |
|------|--------|-------|
| 2026-03-17 | Phase 1 foundation complete | Ops Lead |
| TBD | Phase 2 algorithm validation findings | ML Engineer |
| TBD | Phase 3 regulatory pathway decision | CEO |

---

**Status:** ✅ Phase 1 MVP Foundation Complete & Ready for Implementation  
**Owner:** Regulatory & Ops Lead  
**Last Updated:** 2026-03-17  
**Next Review:** Month 9 (Phase 2 End → Phase 3 Planning)
