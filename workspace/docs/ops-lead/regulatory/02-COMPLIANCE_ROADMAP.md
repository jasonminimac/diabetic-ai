# Compliance Roadmap: Phase 1 → Phase 3 — Diabetic AI

**Date:** 2026-03-17  
**Version:** 1.0  
**Scope:** Multi-year regulatory strategy  
**Status:** Ready for CEO Review & Board Approval

---

## Executive Summary

Diabetic AI will launch as a **non-regulated glucose insights app** (Phase 1), then progressively pursue FDA/MHRA certification (Phase 2–3) as evidence and business scale warrant.

**Phase Gates:**
1. **Phase 1 (MVP):** Launch with disclaimers; focus on user feedback & algorithm validation
2. **Phase 2 (Intelligence):** Validate algorithms; decide FDA/CE pathway
3. **Phase 3 (Scale):** Pursue FDA 510(k) or CE marking (optional, based on Phase 2 findings)

**Cost & Timeline:**
- Phase 1: $25k–$50k regulatory spend
- Phase 2: $60k–$130k regulatory + algorithm validation
- Phase 3: $250k–$1M+ (depends on clinical trial scope)

---

## Phase 1: MVP (Months 1–3)

### Goals
- ✅ Launch functional app with core features
- ✅ Establish legal & security foundation
- ✅ Prove user value & engagement
- ✅ Gather real-world data for algorithm tuning

### Regulatory Positioning

**Product:** "Glucose Logging & Personalized Insights App"

**Claim Types (ALLOWED):**
- ✅ "Log your glucose, insulin, food, activity, sleep"
- ✅ "See patterns in your data"
- ✅ "Get personalized insights"
- ✅ "Discover what foods affect your glucose"

**Claim Types (FORBIDDEN):**
- ❌ "Predicts glucose" (device claim)
- ❌ "Diagnose diabetes"
- ❌ "Replace your insulin pump"
- ❌ "Approved by FDA" (not true)
- ❌ "Clinically proven" (no data yet)

### Compliance Deliverables

| Item | Owner | Deadline | Status |
|------|-------|----------|--------|
| **Legal** | | | |
| Terms of Service | Legal Counsel | Week 2 | ✅ Complete |
| Privacy Policy (GDPR-compliant) | Legal Counsel | Week 2 | ✅ Complete |
| Disclaimer (in-app) | Legal Counsel | Week 2 | ✅ Complete |
| Medical Disclaimer | Legal Counsel | Week 1 | ✅ Complete |
| | | | |
| **Security & Encryption** | MVP Engineer | Week 4 | |
| TLS 1.3 (all API traffic) | MVP Engineer | Week 2 | ✅ Complete |
| Database encryption (AES-256) | MVP Engineer | Week 2 | ✅ Complete |
| API key management (Secrets Manager) | MVP Engineer | Week 2 | ✅ Complete |
| Audit logging (all PHI access) | MVP Engineer | Week 4 | ✅ Complete |
| Rate limiting & input validation | MVP Engineer | Week 3 | ✅ Complete |
| | | | |
| **GDPR Compliance** | Ops Lead | Week 4 | |
| Data mapping | Ops Lead | Week 1 | ✅ Complete |
| Consent mechanism (app UI) | UX Lead | Week 3 | ✅ Complete |
| Data export feature (CSV/JSON) | MVP Engineer | Week 4 | ✅ Complete |
| Account deletion (30-day process) | MVP Engineer | Week 4 | ✅ Complete |
| DPIA (Data Protection Impact Assessment) | Legal Counsel | Week 3 | ✅ Complete |
| DPA with processors (AWS, Sendgrid, etc.) | Legal Counsel | Week 2 | ✅ Complete |
| | | | |
| **Operational** | Ops Lead | Week 4 | |
| Incident response plan | Ops Lead | Week 3 | ✅ Complete |
| Security audit checklist | Security Lead | Week 4 | ✅ Complete |
| Dev team guidelines (PHI handling) | Ops Lead | Week 2 | ✅ Complete |
| | | | |
| **Before Launch** | | | |
| Penetration test (internal) | Security Lead | Week 5 | ⏳ Pending |
| Legal review (all documents) | Legal Counsel | Week 5 | ⏳ Pending |
| Security audit (checklist) | Ops Lead | Week 6 | ⏳ Pending |
| User testing (consent flow) | UX Lead | Week 5 | ⏳ Pending |

### Phase 1 Regulatory Risks (Managed)

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|-----------|
| FDA later classifies as device | Medium | High | Clear non-device positioning; early FDA consultation |
| User injury due to wrong alert | Low | Critical | Strong disclaimers; limitation of liability |
| GDPR breach | Low | Critical | Encryption, access controls, incident response |
| Competitors claim device → gain advantage | Medium | Medium | First-mover + build evidence in Phase 2 |

### Phase 1 Success Metrics

- ✅ Launched without regulatory blockers
- ✅ <5% error rate in alerts (beta feedback)
- ✅ GDPR compliance audit passed
- ✅ Zero security incidents
- ✅ 100+ active beta users
- ✅ NPS ≥40 (early traction)

---

## Phase 2: Intelligence & Validation (Months 4–9)

### Goals
- ✅ Validate ML algorithms (accuracy, safety)
- ✅ Gather real-world evidence for regulatory pathway
- ✅ Decide: FDA 510(k) vs. non-regulated scaling
- ✅ Plan Phase 3 (if pursuing regulation)

### Key Milestones

#### Q2 (Months 4–6): Algorithm Validation

```
Deliverables:
- Advanced spike detection (rate-of-change based)
- Predictive glucose forecasting (1/2/4-hour)
- Correlation analysis (food, activity, sleep → glucose)
- Personalized insulin sensitivity estimation
- Regime optimization recommendations

Validation:
- Compare predictions vs. actual user data (accuracy metrics)
- Track false alarms & missed lows (safety metrics)
- User feedback: "Do the insights match your experience?"
- Identify edge cases (pregnant users, athletes, Type 2, gestational)

Output:
- Algorithm white papers (document approach & accuracy)
- Real-world validation study (500 users, 30 days)
- User safety metrics (adverse events log)
```

#### Q3 (Months 7–9): Regulatory Pathway Decision

```
Activities:
1. FDA Informal Meeting (Optional)
   - Submit RFD (Request for Determination): Is this a device?
   - FDA responds with guidance
   - Option A: "Not a device, proceed as before"
   - Option B: "Device classification applies; need 510(k)"
   - Timeline: 3–6 months for FDA response

2. Clinical Evidence Roadmap
   - Small pilot study (50 users, 2 months)
   - Measure: Accuracy, safety, user satisfaction
   - Outcome: Publishable results for credibility

3. Regulatory Path Assessment
   - If FDA says DEVICE:
     ├─ Predicate device identification (find similar cleared device)
     ├─ 510(k) pathway planning
     └─ Cost estimate: $50k–$200k + 6–12 months
   
   - If FDA says NON-DEVICE:
     ├─ Continue scaling Phase 1 approach
     └─ Monitor for competitive advantage

Outputs:
- FDA determination letter (or RFD summary)
- Regulatory pathway plan (Phase 3 roadmap if needed)
- Board decision: Pursue FDA/CE in Phase 3? Or stay non-regulated?
```

### Phase 2 Compliance Activities

| Item | Owner | Timeline | Scope |
|------|-------|----------|-------|
| Algorithm white papers | ML Engineer | Months 4–6 | Spike detection, prediction, correlation |
| Real-world validation study | ML Eng + UX Lead | Months 4–6 | 500 users, 30 days, safety tracking |
| FDA RFD (if pursuing) | Legal + Regulatory Consultant | Month 5 | Determine device classification |
| DPIA update | Ops Lead | Month 6 | Reassess risks with new algorithms |
| Clinical evidence roadmap | Regulatory Consultant | Month 7 | Plan Phase 3 studies if needed |
| Board recommendation | CEO + Legal | Month 9 | Phase 3 go/no-go decision |

### Phase 2 Budget

```
Algorithm Development: $0 (included in ML Engineer salary)
Validation Study: $20k–$40k (user incentives, analysis)
Regulatory Consulting: $10k–$20k (FDA pathway advice)
Clinical Study (optional): $50k–$100k (if Phase 3 planned)

Total Phase 2: $80k–$160k
```

### Phase 2 Success Metrics

- ✅ Spike detection ≥95% accurate (vs. manual labeling)
- ✅ Prediction accuracy ≥80% (within 20 mg/dL)
- ✅ <1% false high/low alarms (user feedback)
- ✅ Zero serious adverse events (safety log)
- ✅ FDA determination letter received (if RFD submitted)
- ✅ Board approves Phase 3 (or confirms non-regulated path)

---

## Phase 3: Scaling & Regulation (Months 10+)

### Path A: FDA 510(k) Pathway (If Device Classification)

#### Timeline: 12–24 months

```
Month 10–12: Predicate Device & 510(k) Planning
├─ Identify predicate device (similar already-cleared)
├─ Design 510(k) submission package
└─ Budget: $30k–$50k (consulting)

Month 13–15: Clinical Evidence & Testing
├─ Conduct equivalence testing (vs. predicate device)
├─ Real-world study (200+ users, 12 weeks minimum)
├─ Safety monitoring (adverse events log)
└─ Budget: $100k–$300k (study costs)

Month 16–18: Submission Preparation
├─ Write detailed 510(k) submission document
├─ Design controls (how we ensure safety/effectiveness)
├─ Quality system documentation
├─ Budget: $20k–$40k (consulting/legal)

Month 19: FDA Submission
├─ Submit to FDA Center for Devices & Radiological Health (CDRH)
├─ FDA internal review (30–90 days)
└─ Budget: $5k (submission fee)

Month 20–22: FDA Review & Interaction
├─ FDA may ask questions (requests for additional info)
├─ Respond to FDA within 30 days
├─ Multiple interactions possible (2–5 typical)
└─ Budget: $10k–$20k (consulting for responses)

Month 23–24: Clearance & Launch
├─ FDA issues 510(k) clearance letter
├─ Update marketing materials with FDA clearance statement
├─ Launch "FDA-cleared" version
└─ Continue post-market surveillance

Total Phase 3A (FDA pathway): $165k–$450k + 12–24 months
```

**Outcome:** Marketing can claim "FDA-cleared software as a medical device"

#### Key 510(k) Requirements

```
1. Predicate Device Identification
   - Find similar device already FDA-cleared
   - Example: "MyFitnessPal" type health tracking (if cleared)
   - Demonstrate substantial equivalence

2. Indented Use Statement
   - "Software for tracking glucose trends and providing personalized insights"
   - "Intended for users with diabetes who want data-driven self-care"
   - "NOT for insulin dosing or medical diagnosis"

3. Design Controls
   - How do you ensure the app is safe & effective?
   - Test cases, validation studies, user feedback loops
   - Risk management (what could go wrong?)

4. Clinical Evidence
   - Accuracy study (predictions vs. actual)
   - Safety study (adverse events tracking)
   - User satisfaction (usability testing)

5. Manufacturing & Quality
   - How is the app built, tested, released?
   - Change control process
   - Post-release monitoring

6. Labeling & Instructions for Use (IFU)
   - Clear instructions for users
   - Warnings (what not to do)
   - Data retention & privacy notice
```

### Path B: Non-Regulated Scaling (If Not a Device)

#### Timeline: Ongoing

```
Month 10+: Scale Without Regulation
├─ Continue Phase 1 + 2 security/privacy model
├─ Annual independent security audits
├─ Continuous algorithm improvement & validation
├─ Market expansion (new countries, languages)
└─ Budget: Regular ops + marketing

Advantages:
✓ Faster market entry
✓ Lower regulatory costs
✓ More flexibility in features
✓ Competitive advantage (first to market)

Disadvantages:
✗ Cannot claim "FDA-cleared"
✗ Insurance partnerships may require regulation
✗ Enterprise sales (hospitals, insurers) may require device status
✗ Competitor with FDA clearance could gain market advantage
```

### Path C: CE Marking (EU Regulation)

**If expanding to EU and pursuing regulation:**

```
Timeline: 18–36 months (typically longer than FDA)

Process:
1. Classify device (Class IIa, IIb, or III)
   - Typically IIa or IIb for software
2. Choose route: Self-certification (IIa) or Notified Body (IIb/III)
3. Technical file preparation (similar to 510(k))
4. Clinical evidence (European studies)
5. Quality management system (ISO 13485)
6. Submission to Notified Body (if required)
7. CE marking granted
8. Post-market surveillance

Cost: €100k–€300k + 18–36 months

Benefit: Market in all EU countries with single CE marking
```

---

## Decision Matrix: FDA vs. Non-Regulated

### Criteria for Pursuing FDA 510(k) in Phase 3

| Criterion | Pursue FDA? | Rationale |
|-----------|------------|-----------|
| **Predicate Device Exists** | Must | Without predicate, pathway unknown |
| **Market Size** | Yes if large | FDA costs ($150k+) need addressable market |
| **Clinical Evidence Strong** | Should | Weak evidence = hard 510(k) path |
| **Competitor Pursuing FDA** | Yes | Risk of losing market if they clear first |
| **Insurance Partnership Interest** | Yes | Insurers often require FDA clearance |
| **Enterprise Pilot Demand** | Yes | Hospitals/clinic integrations require device status |
| **Startup Capital Available** | Yes | $200k+ FDA spend is significant |
| **Regulatory Team** | Yes | Need experienced regulatory consultant |

**CEO Decision Points:**
1. **Month 9 (Phase 2 end):** Decide Path A (FDA), Path B (non-regulated), or Path C (EU) based on above
2. **Month 12 (Phase 3 start):** Commit resources & timeline
3. **Ongoing:** Annual review of regulatory strategy

---

## Compliance Governance

### Roles & Responsibilities

| Role | Responsibility |
|------|----------------|
| **CEO** | Approve regulatory strategy; allocate budget; make Phase gate decisions |
| **Ops Lead** | Own compliance roadmap; track milestones; coordinate with legal/security |
| **Legal Counsel** | Draft/review legal docs; advise on regulations; interact with FDA |
| **Regulatory Consultant** | FDA pathway guidance; 510(k) strategy; clinical study design |
| **Data Protection Officer** | GDPR compliance; privacy audits; data subject rights |
| **Security Lead** | Encryption, access control, incident response; annual audits |
| **MVP Engineer** | Implement security controls; maintain audit logs; support compliance testing |
| **ML Engineer** | Algorithm validation; safety monitoring; real-world evidence gathering |

### Escalation & Decision Rights

```
Regulatory Decision Tree

Low Risk (e.g., privacy policy update)
└─ Ops Lead decides + documents

Medium Risk (e.g., new feature with PHI)
└─ Ops Lead + Legal review + MVP Engineer input

High Risk (e.g., FDA determination, Phase 3 pathway)
└─ CEO + Legal + Ops Lead + Board approval

Strategic Shift (e.g., pursue FDA, enter new jurisdiction)
└─ CEO + Board + Legal + Regulatory Consultant
```

---

## Compliance Budget Summary

| Phase | Regulatory | Security | Legal | Consulting | Total |
|-------|-----------|----------|-------|-----------|-------|
| **Phase 1 (MVP)** | $5k | $15k | $5k | $0 | $25k–$50k |
| **Phase 2 (Intelligence)** | $20k | $10k | $10k | $30k | $60k–$130k |
| **Phase 3A (FDA)** | $50k | $20k | $40k | $100k | $210k–$600k |
| **Phase 3B (Non-regulated)** | $0 | $20k | $5k | $10k | $35k–$70k/yr |
| **Phase 3C (CE Marking)** | $50k | $20k | $50k | $100k | $220k–$650k |
| | | | | | |
| **Total (Phases 1–3A)** | | | | | **$295k–$780k** |
| **Total (Phases 1–3B)** | | | | | **$120k–$250k/yr** |

---

## Annual Compliance Checklist

**Every January, complete:**

- ✅ Review all regulatory changes (FDA, GDPR, MHRA, etc.)
- ✅ Update privacy policy if needed
- ✅ Update DPIA (reassess risks)
- ✅ Security audit (internal + external if budget allows)
- ✅ Penetration test (annual)
- ✅ Dependency security scan (libraries for CVEs)
- ✅ Data retention audit (ensure old data deleted per policy)
- ✅ Incident review (any breaches? Lessons learned?)
- ✅ Team training (security, GDPR, incident response)
- ✅ Vendor audit (DPA compliance with AWS, Sendgrid, etc.)
- ✅ Board update (regulatory status, risks, roadmap)

---

## Contact & Escalation

### Internal Contacts

- **CEO:** [Email] — Final approval on regulatory decisions
- **Ops Lead:** [Email] — Day-to-day compliance owner
- **Legal Counsel:** [Email] — Legal documents & regulatory guidance
- **Security Lead:** [Email] — Encryption, access control, audits

### External Contacts

- **Regulatory Consultant:** [To be hired if Phase 3 pursued]
- **Data Protection Officer (DPO):** [Optional; consider hiring if >250 employees]
- **Law Firm (Healthcare):** [To be retained if FDA 510(k) needed]
- **Insurance Provider:** Professional liability + cyber insurance

---

## Next Steps

**Immediate (Week 1):**
1. ✅ CEO reviews & approves regulatory roadmap
2. ✅ Legal counsel finalizes Phase 1 docs (ToS, Privacy Policy, DPA)
3. ✅ MVP Engineer confirms security architecture in place
4. ✅ Ops Lead briefs team on compliance requirements

**Week 2–6 (Phase 1):**
1. ✅ Implement all Phase 1 compliance deliverables
2. ✅ Run security audit & penetration test
3. ✅ User test consent flows & data export
4. ✅ Legal review all documents

**Week 6+ (MVP Launch):**
1. ✅ Monitor for any regulatory issues
2. ✅ Gather user feedback on algorithm accuracy
3. ✅ Begin Phase 2 algorithm validation

**Month 9 (Phase 2 End):**
1. ✅ Board review & Phase 3 decision
2. ✅ If FDA path: Hire regulatory consultant
3. ✅ If non-regulated: Plan Phase 3 scaling

---

**Document Owner:** Regulatory & Ops Lead  
**Last Updated:** 2026-03-17  
**Approved By:** [CEO Signature]  
**Next Review:** Q2 2026 (Phase gate decision)  
**Status:** Ready for Board Approval
