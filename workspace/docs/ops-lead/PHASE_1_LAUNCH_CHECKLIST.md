# Phase 1 MVP Launch Checklist — Immediate Action Items

**Status:** Pre-Launch (Weeks 1–6)  
**Owner:** Regulatory & Ops Lead (Coordinator)  
**Last Updated:** 2026-03-17

---

## 🚨 CRITICAL PATH (Must Complete Before MVP Launch)

### Legal & Compliance (Owner: Legal Counsel)

- [ ] **Week 1:** Draft Terms of Service (use template in legal/01-TERMS_OF_SERVICE.md)
- [ ] **Week 1:** Draft Privacy Policy (GDPR-compliant, data mapping complete)
- [ ] **Week 1:** Prepare medical disclaimer (review in-app placement with UX)
- [ ] **Week 2:** Get legal counsel sign-off on ToS & Privacy Policy
- [ ] **Week 2:** Prepare Data Processing Agreements (DPA) with:
  - [ ] AWS (for RDS, S3, KMS, Lambda)
  - [ ] SendGrid (if used for emails)
  - [ ] Auth0 or identity provider (if used)
- [ ] **Week 3:** Get DPA signatures from all vendors
- [ ] **Week 3:** Legal review of entire compliance package
- [ ] **Before launch:** Publish ToS, Privacy Policy, Disclaimer in app (users must accept before registration)

### Security & Encryption (Owner: MVP Engineer)

- [ ] **Week 1:** Set up AWS KMS for database encryption (AES-256)
- [ ] **Week 1:** Configure RDS with encryption enabled
- [ ] **Week 1:** Set up AWS Secrets Manager for API keys
- [ ] **Week 2:** Implement TLS 1.3 on API Gateway (certificate from ACM)
- [ ] **Week 2:** Remove all hardcoded credentials from code (git secrets check)
- [ ] **Week 3:** Implement OAuth 2.0 + JWT authentication
- [ ] **Week 3:** Implement RBAC (role-based access control) for admin/user roles
- [ ] **Week 3:** Implement audit logging (all PHI access logged)
- [ ] **Week 4:** Implement rate limiting (5 login attempts/min, 100 API calls/hour per user)
- [ ] **Week 4:** Implement input validation (Pydantic for all endpoints)
- [ ] **Week 4:** Review & complete Security Architecture checklist (security/01-SECURITY_ARCHITECTURE.md)
- [ ] **Before launch:** Run internal penetration test or hire contractor for security audit

### User Privacy Features (Owner: UX Lead + MVP Engineer)

- [ ] **Week 2:** Design & implement consent flow (explicit opt-in for health data)
- [ ] **Week 3:** Implement data export feature (CSV/JSON download)
- [ ] **Week 4:** Implement account deletion (30-day hard delete process)
- [ ] **Week 4:** Add consent record storage (timestamp, user ID, consent version)
- [ ] **Week 5:** User test consent flow (5+ real users, verify clarity)
- [ ] **Week 5:** Test data export (verify all fields exported correctly)
- [ ] **Week 5:** Test account deletion (verify deletion workflow works)

### GDPR Compliance (Owner: Ops Lead)

- [ ] **Week 1:** Complete data mapping (what data, why, where)
- [ ] **Week 2:** Complete DPIA (Data Protection Impact Assessment)
- [ ] **Week 2:** Get legal counsel approval on DPIA
- [ ] **Week 3:** Create retention policy (7 years for glucose data)
- [ ] **Week 3:** Create backup & recovery procedure
- [ ] **Week 4:** Create data breach notification protocol (72-hour ICO deadline)
- [ ] **Week 4:** Document incident response team & roles
- [ ] **Week 5:** Complete GDPR Compliance Checklist (compliance/01-GDPR_CHECKLIST.md)
- [ ] **Before launch:** Verify all GDPR checklist items complete & signed off

### Operations & Incident Response (Owner: Ops Lead)

- [ ] **Week 2:** Finalize Incident Response Playbook (operations/02-INCIDENT_RESPONSE_PLAYBOOK.md)
- [ ] **Week 2:** Assign incident response team (Commander, Security, Eng, Legal, Communications, CEO)
- [ ] **Week 3:** Create on-call rotation (weekly)
- [ ] **Week 3:** Set up incident alerting (CloudWatch → Slack #incidents-critical)
- [ ] **Week 4:** Create incident war room (Zoom link template)
- [ ] **Week 5:** Brief team on incident procedures (30-min training)
- [ ] **Before launch:** Run incident response drill (simulate SEV-1 breach)

### Team Training (Owner: Ops Lead)

- [ ] **Week 2:** All dev team members read Operational Handbook (operations/01-OPERATIONAL_HANDBOOK.md)
- [ ] **Week 2:** All team members sign security pledge
- [ ] **Week 3:** All team members pass security quiz (20 questions, 80% to pass)
- [ ] **Week 3:** New team members: GDPR training (online course or internal presentation)
- [ ] **Week 4:** All team members: Code review security checklist training
- [ ] **Week 5:** All team members: Incident response procedures training
- [ ] **Before launch:** Verify 100% team training completion

---

## 🔐 Security Pre-Launch Verification

### Encryption & Key Management
- [ ] Database encryption enabled (AWS RDS KMS)
- [ ] Backups encrypted (AES-256)
- [ ] API keys in Secrets Manager (not in code)
- [ ] Secrets rotation scheduled (90 days)
- [ ] TLS 1.3 enforced on all endpoints
- [ ] Certificate pinning (optional, for mobile app)

### Access Control & Authentication
- [ ] OAuth 2.0 / JWT authentication implemented
- [ ] RBAC for admin/user roles working
- [ ] MFA for admin accounts enabled
- [ ] Rate limiting active (login, API calls)
- [ ] Input validation on all endpoints
- [ ] SQL injection prevention verified (parameterized queries)
- [ ] XSS prevention verified (output encoding if applicable)

### Audit & Monitoring
- [ ] Audit logging implemented (all PHI access)
- [ ] CloudWatch monitoring configured
- [ ] Alerts set up (failed auth, unusual queries, errors)
- [ ] Log retention: 3 years for audit logs
- [ ] Backup testing: Restore from backup, verify integrity
- [ ] Database query logs reviewed (no sensitive data exposed)

### Code & Dependencies
- [ ] All hardcoded credentials removed
- [ ] Dependencies scanned for CVEs (zero critical/high vulns)
- [ ] Code review process documented & enforced
- [ ] Git secrets scanner enabled
- [ ] `.gitignore` verified (no secrets in repo)

### Documentation
- [ ] Security architecture documented (security/01-SECURITY_ARCHITECTURE.md)
- [ ] Operational handbook complete (operations/01-OPERATIONAL_HANDBOOK.md)
- [ ] Incident response playbook complete (operations/02-INCIDENT_RESPONSE_PLAYBOOK.md)
- [ ] Dev guidelines on PHI handling clear
- [ ] Code review checklist created & linked in PR template

---

## ⚖️ Legal & Compliance Pre-Launch Verification

### Terms & Policies
- [ ] Terms of Service finalized & legal-approved
- [ ] Privacy Policy finalized & legal-approved
- [ ] Medical disclaimer in-app & clear
- [ ] DPA with all processors signed
- [ ] GDPR privacy policy published

### User Rights Implementation
- [ ] Consent flow working (explicit opt-in)
- [ ] Consent records stored (timestamp, version)
- [ ] Consent withdrawal easy (1-click)
- [ ] Data export feature live & tested
- [ ] Data export includes all user data (CSV/JSON)
- [ ] Account deletion working (30-day process)
- [ ] Deletion confirmation email sent
- [ ] GDPR rights explained in privacy policy

### Regulatory Positioning
- [ ] Non-device positioning clear (disclaimers prominent)
- [ ] What we CAN claim (logging, patterns, insights)
- [ ] What we CANNOT claim (predictions, medical advice, approved by FDA)
- [ ] Liability limits clear (user responsible for medical decisions)
- [ ] No medical claims in app or marketing
- [ ] Regulatory assessment reviewed by CEO (regulatory/01-REGULATORY_ASSESSMENT.md)

### Data Protection
- [ ] Data mapping complete & documented
- [ ] DPIA approved by legal counsel
- [ ] Retention periods defined & implemented
- [ ] Backup procedures documented
- [ ] Breach notification protocol documented
- [ ] ICO contact info known & procedures clear

---

## 📊 Pre-Launch Testing Checklist

### User Acceptance Testing (UAT)
- [ ] Consent flow: 5+ users test, verify clarity
- [ ] Data entry: Glucose logging works, validated
- [ ] Dashboard: Data displays correctly
- [ ] Data export: CSV download works, all data included
- [ ] Account deletion: Deletion request → 30-day delete works
- [ ] Encryption: Network traffic encrypted (check with browser dev tools)
- [ ] Errors: No PHI in error messages (check logs)

### Security Testing
- [ ] SQL injection test: Input validation prevents attack
- [ ] XSS test: Output encoding prevents attack
- [ ] Rate limiting: 5+ login attempts blocked
- [ ] Authorization: User can't access another user's data
- [ ] Token expiration: Sessions expire correctly
- [ ] MFA: Admin MFA working correctly
- [ ] Backup restore: Restore test completed

### Compliance Testing
- [ ] Consent required before data collected (mandatory agreement)
- [ ] Audit logs: Access logged for all PHI reads
- [ ] Encryption: Data encrypted in transit & at rest
- [ ] Backup: Encrypted backup works
- [ ] Secrets: No credentials in logs or error messages

### Performance & Reliability
- [ ] API responds <500ms for typical requests
- [ ] Database handles 1000 concurrent users
- [ ] Backup & restore tested (works in <30 min)
- [ ] Failover procedure tested (if applicable)
- [ ] Load testing: App stable under expected load

---

## 📋 Documentation Checklist

### Public-Facing
- [ ] Terms of Service (legal/01-TERMS_OF_SERVICE.md) — in app
- [ ] Privacy Policy — in app + website
- [ ] Medical Disclaimer — prominent in app
- [ ] Help documentation (how to use app, FAQ)

### Internal Team
- [ ] Operational Handbook (operations/01-OPERATIONAL_HANDBOOK.md)
- [ ] Security Architecture (security/01-SECURITY_ARCHITECTURE.md)
- [ ] Incident Response Playbook (operations/02-INCIDENT_RESPONSE_PLAYBOOK.md)
- [ ] Code Review Checklist (in README or PR template)
- [ ] GDPR Compliance Checklist (compliance/01-GDPR_CHECKLIST.md)
- [ ] Regulatory Assessment (regulatory/01-REGULATORY_ASSESSMENT.md)
- [ ] Compliance Roadmap (regulatory/02-COMPLIANCE_ROADMAP.md)

### Regulatory & Auditors
- [ ] DPIA (completed & approved)
- [ ] Data Mapping (documented)
- [ ] Incident Response Plan (documented)
- [ ] Security Audit Report (penetration test results)
- [ ] Compliance Roadmap (for Phase 1–3)

---

## 👥 Team Assignments

| Task | Owner | Partner | Deadline | Status |
|------|-------|---------|----------|--------|
| Legal docs (ToS, Privacy, DPA) | Legal Counsel | Ops Lead (review) | Week 2 | ⏳ |
| Security architecture implementation | MVP Engineer | Security Lead | Week 4 | ⏳ |
| Encryption, KMS, Secrets Manager | MVP Engineer | Ops Lead | Week 2 | ⏳ |
| Audit logging implementation | MVP Engineer | Ops Lead | Week 4 | ⏳ |
| Consent flow design | UX Lead | MVP Engineer | Week 3 | ⏳ |
| Data export feature | MVP Engineer | Ops Lead | Week 4 | ⏳ |
| Account deletion feature | MVP Engineer | Ops Lead | Week 4 | ⏳ |
| GDPR checklist completion | Ops Lead | Legal Counsel | Week 5 | ⏳ |
| Incident response playbook | Ops Lead | CEO, Legal | Week 3 | ⏳ |
| Security audit / pen test | Security Lead | MVP Engineer | Week 6 | ⏳ |
| Team training (handbook, pledge) | Ops Lead | All team | Week 5 | ⏳ |
| Go/no-go decision | CEO | All leads | Week 6 | ⏳ |

---

## 🎯 Launch Criteria

**MVP Launch approved ONLY IF:**

✅ **Legal & Compliance:**
- [ ] All legal documents finalized & signed
- [ ] GDPR compliance audit: 100% pass
- [ ] Consent flow tested & working
- [ ] Privacy policy published & in-app

✅ **Security:**
- [ ] Encryption at-rest & in-transit working
- [ ] Audit logging active (PHI access logged)
- [ ] Secrets management in place (no hardcoded credentials)
- [ ] Penetration test completed (critical vulns patched)
- [ ] Security audit checklist: 100% items verified

✅ **Operations:**
- [ ] Incident response team assigned & trained
- [ ] On-call rotation established
- [ ] Alerting configured (CloudWatch → Slack)
- [ ] Incident response playbook practiced

✅ **Product:**
- [ ] Core features working (logging, dashboard, insights)
- [ ] Consent flow clear & prominent
- [ ] Disclaimer visible & understood
- [ ] User acceptance testing passed (5+ users)

✅ **Team:**
- [ ] All team members trained & signed security pledge
- [ ] Code review process in place
- [ ] On-call procedures understood
- [ ] 24/7 incident response capability confirmed

**Final Sign-Off:**
- [ ] CEO approves launch
- [ ] Legal approves launch
- [ ] Security Lead approves launch
- [ ] Ops Lead approves launch

---

## 📞 Launch Coordination

### Launch Day Checklist

**T-1 day (Pre-launch confirmation):**
- [ ] All team members on call & alert
- [ ] Monitoring systems live (CloudWatch, alerts active)
- [ ] Incident response team on standby
- [ ] Release notes prepared
- [ ] Support team briefed on common issues

**T+0 (Launch):**
- [ ] App deployed to production
- [ ] Health checks passing (API responding, DB connected)
- [ ] First users signing up
- [ ] Monitoring alerts active

**T+1–24 hours (Post-launch monitoring):**
- [ ] Monitor error rate (should be <1%)
- [ ] Monitor performance (API <500ms)
- [ ] Watch for security alerts (unusual queries, failed auth)
- [ ] Check support email (any issues reported)

**T+24–72 hours (Stabilization):**
- [ ] Continue monitoring
- [ ] Fix any critical bugs
- [ ] Gather initial user feedback
- [ ] Update status page

---

## 📅 Timeline Summary

```
Week 1–2: Legal & GDPR foundation
├─ ToS, Privacy Policy, DPA drafting
├─ Data mapping, consent flow design
└─ Legal counsel review starts

Week 2–4: Security & compliance implementation
├─ MVP Engineer: Encryption, TLS, audit logging
├─ UX Lead: Consent flow, data export UI
├─ Ops Lead: KMS setup, Secrets Manager, monitoring
└─ Legal: DPA signatures

Week 4–6: Testing & training
├─ Penetration test
├─ User acceptance testing
├─ Team training (handbook, incident procedures)
└─ Final legal/compliance review

Week 6+: LAUNCH
├─ Soft launch (beta users)
├─ Monitor 24/7
└─ Production deployment (broad release)
```

---

## 🆘 If You Get Stuck

**Legal Questions:** → legal@diabeticai.com  
**Security Questions:** → security@diabeticai.com  
**Ops/Compliance Questions:** → ops@diabeticai.com  
**Privacy/GDPR Questions:** → privacy@diabeticai.com  

**Escalation:** If blocked on anything, reach out to Regulatory & Ops Lead or CEO immediately. Don't let blockers delay launch.

---

**Prepared By:** Regulatory & Ops Lead  
**Date:** 2026-03-17  
**Status:** Ready for Team Coordination  
**Last Updated:** 2026-03-17
