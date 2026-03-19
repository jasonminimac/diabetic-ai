# Regulatory Assessment — Diabetic AI Floor

**Date:** 2026-03-17  
**Version:** 1.0  
**Scope:** Phase 1 (MVP) — Glucose Insights App (Non-Device)  
**Status:** Ready for Review

---

## Executive Summary

Diabetic AI is positioning Phase 1 as a **"Glucose Logging and Insights App"** — not a medical device. This positioning allows us to launch quickly with strong disclaimers while building the foundation for future regulatory pathways (FDA 510(k), CE marking) without rework.

**Key regulatory risks are:**
1. **GDPR compliance** (if serving EU users) — mandatory data privacy by design
2. **Data security** — health data requires encryption and audit trails
3. **Liability** — clear disclaimers critical; cannot make medical claims
4. **Future pathways** — Phase 2–3 requires FDA/MHRA awareness

**Recommendation:** Launch Phase 1 with strong disclaimers and robust security. Plan FDA/CE pathway in parallel for Phase 2/3.

---

## 1. Jurisdiction-Specific Regulatory Landscape

### 1.1 United Kingdom (MHRA, GDPR, MDR)

#### Regulatory Bodies & Requirements

| Requirement | Body | Phase 1 Status | Notes |
|-------------|------|----------------|-------|
| **Medical Device Classification** | MHRA | ❌ Avoided | Positioned as app, not device; no clinical claims |
| **GDPR Compliance** | ICO (Information Commissioner's Office) | ✅ Mandatory | All UK users; data privacy by design required |
| **General Data Protection Regulation** | UK GDPR | ✅ Mandatory | User consent, data processing agreement (DPA) required |
| **Accessibility (WCAG 2.1 AA)** | Equality Act 2010 | ⚠️ Recommended | Not strictly required, but good practice |
| **Consumer Protection** | CMA (Competition & Markets Authority) | ✅ Mandatory | Clear ToS; no misleading claims about medical efficacy |

#### Phase 1 Action Items

- ✅ **Terms of Service:** Include liability disclaimers; clarify app provides insights, not medical advice
- ✅ **Privacy Policy:** GDPR-compliant; explain data processing, storage, retention
- ✅ **Data Processing Agreement (DPA):** If any processor (cloud host, analytics) handles user data
- ✅ **Consent Mechanism:** Opt-in consent for glucose data collection; separate opt-in for research data sharing
- ✅ **Data Retention:** Default 7 years (aligns with medical record standards); users can request deletion
- ✅ **Encryption:** TLS in transit, AES-256 at rest (required for health data)
- ✅ **Breach Notification:** Protocol to notify ICO within 72 hours if >250 affected users

#### Phase 2–3 Pathway (Future)

- **MHRA Medical Device Classification:** If Phase 2 includes predictive alerts or clinical validation, reassess device classification
- **MDR 2017/745:** Formal pathway if moving toward CE marking (typically 18–36 months)

---

### 1.2 European Union (GDPR, MDR, National Laws)

#### Regulatory Bodies & Requirements

| Requirement | Body | Phase 1 Status | Notes |
|-------------|------|----------------|-------|
| **GDPR Compliance** | National Data Protection Authorities | ✅ Mandatory | All EU users; privacy by design; data subject rights |
| **Medical Device Directive / MDR** | Notified Bodies | ❌ Avoided | Phase 1 = app only; reassess in Phase 2 |
| **ePrivacy Directive (2002/58/EC)** | National implementations | ✅ Mandatory | Cookie consent, email opt-in required |
| **Accessibility (EN 301 549)** | ETSI standard | ⚠️ Recommended | Not required for MVP; implement gradually |
| **Consumer Rights Directive** | National regulators | ✅ Mandatory | Right to withdraw consent, clear ToS |

#### Phase 1 Action Items

- ✅ **GDPR Compliance Framework:**
  - Legal basis: Consent (Article 6(1)(a)) for data collection
  - Data mapping: What data, from whom, for what purpose
  - DPA with all processors (cloud host, email service, analytics)
  - Privacy by design: Minimal data collection; encryption mandatory
  
- ✅ **Data Subject Rights (Articles 15–22):**
  - Right to access: Users can export their data (CSV, JSON)
  - Right to rectification: Users can edit/correct glucose logs, food entries
  - Right to erasure ("right to be forgotten"): Delete account → delete all user data within 30 days
  - Right to data portability: Export data in standard format (CSV, FHIR if applicable)
  - Right to restrict processing: Users can pause data sharing/analytics
  
- ✅ **Cookies & Tracking:**
  - Cookie banner on web app (if applicable)
  - Only essential cookies without explicit consent
  - Analytics (Google Analytics, Segment) require user opt-in
  
- ✅ **Cookie Policy & Privacy Policy:** Available in English + major EU languages

#### Phase 2–3 Pathway (Future)

- **MDR 2017/745:** If app makes clinical claims or includes predictive alerts, formal device classification
- **National implementations:** Some EU countries (e.g., Germany, France) have additional regulations for health apps

---

### 1.3 United States (FDA, HIPAA, State Laws)

#### Regulatory Bodies & Requirements

| Requirement | Body | Phase 1 Status | Notes |
|-------------|------|----------------|-------|
| **FDA (Software as a Medical Device)** | FDA / CDRH | ⚠️ Monitor | Phase 1 avoids device claims; Phase 2 reassesses |
| **HIPAA (Health Insurance Portability & Accountability Act)** | HHS / OCR | ✅ De facto | Recommended encryption, audit logs, breach notification |
| **State Privacy Laws (CCPA, CPRA, etc.)** | State AGs | ✅ Mandatory | California: CCPA (if serving CA residents) |
| **FDA Pre-Market Notification (510(k))** | FDA | ❌ Avoided (Phase 1) | Phase 2–3 if predictive alerts or clinical claims |

#### Phase 1 Action Items

- ✅ **FDA Classification Decision:**
  - Phase 1: App is not a device (no clinical claims, just logging + insights)
  - Document: "Reasons for non-device determination" memo (for internal records)
  - Positioning: Clear disclaimers; app does not diagnose, treat, or prescribe
  
- ✅ **HIPAA-Aligned Security (recommended, not required for non-regulated apps):**
  - Encryption at rest (AES-256) and in transit (TLS 1.3)
  - Access controls: Role-based (RBAC); multi-factor authentication for admins
  - Audit logs: All data access, modification, deletion logged
  - Incident response: 60-day breach notification protocol (HIPAA standard)
  
- ✅ **State Privacy Compliance:**
  - **CCPA (California Consumer Privacy Act):** If serving CA residents, must provide:
    - Right to know: What data is collected
    - Right to delete: Users can request account deletion
    - Right to opt-out: Data not sold to third parties
  - Privacy policy must include: Categories of data, purposes, retention periods
  
- ✅ **Terms of Service:**
  - Clear disclaimer: App provides insights, not medical advice
  - User responsibility: Users must consult doctor; app not a substitute
  - Limitation of liability: Company not liable for glucose mismanagement

#### Phase 2–3 Pathway (Future)

- **FDA 510(k) SaMD Pathway:** If Phase 2 includes predictive glucose forecasts or clinical validation
  - Typical timeline: 6–12 months for FDA review (after internal development)
  - Requires: Clinical validation, algorithm documentation, adverse event tracking
  - Cost: $50k–$200k for submissions + legal/consulting

---

### 1.4 Other Key Markets (Canada, Australia, Asia)

#### Canada (Health Canada, PIPEDA)

- **Health Canada Medical Device License:** Required only if device claims; Phase 1 avoids this
- **PIPEDA (Personal Information Protection & Electronic Documents Act):** Similar to GDPR; mandatory consent, encryption, breach notification
- **Action:** GDPR compliance covers most PIPEDA requirements

#### Australia (TGA, Privacy Act)

- **TGA Medical Device Registration:** Phase 1 avoids; Phase 2 reassesses
- **Privacy Act 1988:** User consent required; similar to GDPR (ABS)
- **Action:** GDPR-aligned Privacy Policy sufficient

#### Japan, Singapore, South Korea

- **PMDA (Pharmaceuticals & Medical Devices Agency):** Phase 1 avoids
- **PDPA (Personal Data Protection Act):** Consent + encryption required
- **Action:** Build privacy controls; defer market entry to Phase 2

---

## 2. Phase 1 (MVP) — Regulatory Positioning

### 2.1 What We Can Claim (✅ Allowed in Phase 1)

- "Log your glucose readings, insulin doses, food, activity, and sleep"
- "See patterns: which foods spike your glucose, what activity brings it down"
- "Get personalized insights based on your data"
- "Track your glucose trends over 7 days, 30 days, 90 days"
- "Export your data to share with your doctor"

### 2.2 What We CANNOT Claim (❌ Forbidden in Phase 1)

- ❌ "Predicts your glucose" (makes clinical prediction claim → FDA device)
- ❌ "Replace your insulin pump / CGM" (device-level claim)
- ❌ "Treat / manage / cure diabetes" (medical claim → FDA)
- ❌ "Approved by FDA / MHRA / CE" (no approval in Phase 1)
- ❌ "Clinically proven to reduce A1C" (requires clinical trial)

### 2.3 Disclaimer Language (Mandatory in App & Legal Docs)

**In-App Disclaimer (Dashboard, Insights Feed):**

> **Important Notice:** Diabetic AI provides insights and personalized recommendations based on your logged data. It is **not a substitute for professional medical advice**. Always consult your doctor before changing your insulin regimen, diet, or exercise routine. Diabetic AI does not diagnose, treat, or cure diabetes. The app provides information only; you are responsible for all healthcare decisions.

**In Terms of Service (Legal Section):**

> The Service is provided for informational purposes only and does not constitute medical advice. Users acknowledge that the Service is not a substitute for professional medical consultation. Users agree to consult a healthcare provider before making any changes to their diabetes management regimen based on insights provided by the Service.

---

## 3. Data Classification & Handling

### 3.1 Health Data Status

**User data collected by Diabetic AI:**

| Data Type | Classification | Regulatory Impact | Handling |
|-----------|----------------|-------------------|----------|
| Glucose readings (mg/dL) | PHI / Personal health data | GDPR, HIPAA-aligned | Encrypt at rest; TLS in transit; audit logs |
| Insulin doses (units, type, timing) | PHI | GDPR, HIPAA-aligned | Encrypt; restricted access |
| Food logs (amount, carbs, GI) | Personal data (not strictly PHI) | GDPR | Encrypt (consistency) |
| Activity logs (type, duration, intensity) | Personal data | GDPR | Encrypt |
| Sleep logs (duration, quality) | Personal data | GDPR | Encrypt |
| CGM data (integrated from Dexcom, Libre) | PHI (sourced from medical device) | GDPR, HIPAA-aligned | Encrypt; audit all access |
| User email, name, DOB | Personal identification data | GDPR | Encrypt; restrict access |
| Inferred health insights ("Your body responds to pasta delayed") | Derived health data | GDPR | Treat as health data; offer export |

**Conclusion:** All user data should be encrypted at rest and in transit. This is non-negotiable for Phase 1.

### 3.2 Data Retention Policy

| Data Category | Default Retention | Deletion Method | User Override |
|---------------|-------------------|-----------------|----------------|
| Glucose readings | 7 years (medical standard) | Soft delete (marked as deleted) | User can delete specific entries or entire account |
| Insulin/food/activity logs | 7 years | Soft delete | User can delete |
| Personal rules & insights | 7 years | Soft delete | Auto-delete with account |
| Account profile | Indefinite (unless user deletes) | Hard delete with GDPR right to erasure | User can request full deletion (30 days) |
| Audit logs (who accessed data) | 3 years | Hard delete after 3 years | Not user-deletable (compliance requirement) |
| Crash/error logs | 90 days | Auto-delete | Not user-deletable |

**Rationale:** 7 years aligns with UK medical record retention standards; allows 1 user year (365 days) + historical context.

---

## 4. Phase 1 Compliance Roadmap

### Phase 1 (MVP) — Launch with Disclaimers

**Timeline:** Months 1–3

**Regulatory Milestones:**
- ✅ Legal: ToS, Privacy Policy, DPA finalized & approved by legal counsel
- ✅ Security: Encryption (AES-256 at rest, TLS in transit), audit logging, database hardening
- ✅ GDPR: Data mapping, consent mechanism, breach notification protocol
- ✅ Disclaimer: Clear, in-app notices; user agrees before accessing insights
- ✅ Data security: Penetration test (internal or contractor); security audit checklist
- ✅ Operational: Incident response playbook, on-call runbook, dev guidelines

**Risk Level:** ✅ Low (if disclaimers clear, security robust, GDPR-compliant)

### Phase 2 (Intelligence) — Validate Algorithms

**Timeline:** Months 4–9

**Regulatory Milestones:**
- ⏳ **FDA Pathway Decision:** Meet with FDA; submit RFD (Request for Determination) or equivalent
  - If FDA determines it's a device: Begin 510(k) preparation
  - If FDA confirms non-device: Continue Phase 2 with monitoring
- ⏳ **Algorithm Validation:** Clinical study or real-world evidence; compare predictions to user outcomes
- ⏳ **Data Safety Monitoring:** Track adverse events (wrong predictions, missed lows)
- ⏳ **Privacy Audit:** Third-party GDPR audit (optional but recommended)

**Risk Level:** ⚠️ Medium (regulatory pathway unclear; algorithm confidence building)

### Phase 3 (Scaling) — FDA/CE Preparation

**Timeline:** Months 10–18

**Regulatory Milestones:**
- 🔄 **FDA 510(k) or CE Marking:** Formal submission process
  - FDA 510(k): 3–6 months typical review; requires predicate device
  - CE marking (EU): Notified Body review; 6–12 months typical
- 🔄 **Clinical Evidence:** Randomized controlled trial (optional but strengthens submission)
- 🔄 **Labeling & Instructions:** Clinical claims, proper labeling, instructions for use
- 🔄 **Post-Market Surveillance Plan:** Track adverse events, version updates, user feedback

**Risk Level:** 🔴 High (regulatory uncertainty; clinical trial costs; timeline unpredictable)

### Phase 4+ (Post-Market) — Ongoing Compliance

**Timeline:** After FDA/CE approval (if pursued)

**Regulatory Milestones:**
- 📋 **Post-Market Surveillance:** Annual review; adverse event tracking; algorithm versioning
- 📋 **Periodic Safety Updates:** Communicate changes to users; log algorithm updates
- 📋 **Adverse Event Reporting:** Report serious events to FDA/MHRA within 5 days
- 📋 **Renewal Cycles:** FDA: 510(k) update every 2 years; CE: Annual review

---

## 5. Key Regulatory Decisions for CEO

### Decision 1: Medical Device Classification (Phase 2)

**Question:** Does Diabetic AI become a medical device?

**Factors:**
- ✅ **Non-device path:** App provides insights, not predictions → Launch Phase 1 quickly, low regulatory burden
- 🔴 **Device path:** App includes predictive alerts ("Spike likely in 90 min") → FDA 510(k), longer timeline, clinical validation required

**Recommendation:** **Start non-device (Phase 1), reassess in Phase 2 based on user feedback & algorithm confidence.**

If Phase 2 shows strong prediction accuracy & demand for alerts:
- Option A: Pursue FDA 510(k) for CE marking (formal device route)
- Option B: Keep Phase 1 non-device; add predictive alerts as "experimental" feature with additional disclaimers

### Decision 2: EU Market Entry

**Question:** Do we target EU users from Phase 1, or defer to Phase 2?

**Factors:**
- ✅ **Phase 1 EU Launch:** Requires full GDPR compliance, longer legal review, multi-language support
- ✅ **Phase 2 EU Launch:** Focus UK/USA MVP first; expand to EU once product-market fit proven

**Recommendation:** **Target UK/USA only in Phase 1. EU expansion in Phase 2 (6+ months), after GDPR audit & legal polish.**

If early EU demand: Can launch with geo-blocking (UK only) or require GDPR audit before EU access.

### Decision 3: Regulated vs. Unregulated

**Question:** Do we seek regulatory approval (FDA/CE) or remain unregulated?

**Factors:**
- ✅ **Unregulated:** Lower cost, faster time-to-market, simpler operations
- 🔴 **Regulated:** Higher credibility, insurance partnerships possible, liability protection (arguably), future-proof

**Recommendation:** **Plan for regulation in Phase 3, not Phase 1. Use Phase 1–2 to build evidence, user feedback, and algorithm confidence. Then decide based on market traction.**

---

## 6. Regulatory Risk Matrix

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|-----------|
| **FDA classifies app as device after launch** | Medium | High | Phase 1: Clear non-device positioning. Phase 2: Early FDA consultation. Plan pivots. |
| **GDPR breach (user data exposed)** | Low | Critical | Encryption, audit logs, incident response plan, cyber insurance |
| **User injury due to wrong prediction** | Very Low | Critical | Strong disclaimers, limitation of liability clause, incident response plan |
| **Competitor launches regulated device** | Medium | Medium | First-mover advantage; market share; Phase 2 regulatory pathway |
| **Third-party (Dexcom) API changes** | Low | Medium | API abstraction layer; support multiple CGM providers; fallback to manual entry |
| **International regulatory changes (e.g., GDPR evolution)** | Low | Low | Legal monitoring; annual compliance review; flexibility to adapt |

---

## 7. Recommended Regulatory Budget (Phase 1–3)

| Item | Phase 1 | Phase 2 | Phase 3 | Total |
|------|---------|---------|---------|-------|
| **Legal Services** | $10k–$20k | $20k–$40k | $50k–$100k | $80k–$160k |
| **Healthcare Compliance Consultant** | $5k–$10k | $10k–$20k | $20k–$40k | $35k–$70k |
| **Security Audit / Penetration Test** | $5k–$10k | $10k–$20k | $10k–$20k | $25k–$50k |
| **GDPR Privacy Audit (3rd party)** | — | $5k–$15k | — | $5k–$15k |
| **FDA/CE Regulatory Strategy Consulting** | — | $10k–$20k | $30k–$60k | $40k–$80k |
| **Clinical Trial (if Phase 3)** | — | — | $100k–$500k | $100k–$500k |
| **Insurance (Cyber + Professional Liability)** | $2k–$5k/yr | $3k–$8k/yr | $5k–$15k/yr | $10k–$28k/yr |
| **Total (Phase 1–3)** | $22k–$45k | $58k–$123k | $215k–$735k | **$295k–$903k** |

**Note:** Phase 3 heavily depends on clinical trial scope. Lean approach (real-world data only) = $215k; formal trial = $735k+.

---

## 8. Immediate Action Items (Phase 1)

### Week 1–2
- ✅ **Legal:** Engage healthcare attorney (UK-based, GDPR expertise)
- ✅ **ToS/Privacy/DPA:** Draft templates (can use startup templates as base; customize for health data)
- ✅ **Disclaimer:** Write in-app disclaimer language; get legal review

### Week 3–4
- ✅ **Data Mapping:** List all data collected, stored, processed, shared
- ✅ **GDPR Checklist:** Complete data mapping, consent flow, DPA with processors
- ✅ **Security Spec:** Define encryption, TLS, access controls, audit logging (coordinate with MVP Engineer)

### Week 5–6
- ✅ **Incident Response Plan:** Document breach notification process, timeline, responsibilities
- ✅ **Operational Handbook:** Write dev guidelines (how to handle PHI, code review, logging)
- ✅ **Audit Checklist:** Create security audit checklist for Phase 1

### Before Launch
- ✅ **Legal Review:** Full ToS, Privacy Policy, DPA reviewed by counsel
- ✅ **Security Audit:** Internal or external penetration test + checklist review
- ✅ **Consent Mechanism:** Test user consent flow in app; verify opt-in/opt-out works

---

## 9. References & Resources

### Regulatory Guidance

- **FDA:** [Software as a Medical Device (SaMD) Guidance](https://www.fda.gov/medical-devices/digital-health-center-excellence/software-medical-device-samd)
- **MHRA:** [UK Medical Device Rules & Guidance](https://www.mhra.gov.uk/medical-device-overview)
- **MDR 2017/745:** [EU Medical Device Regulation](https://ec.europa.eu/growth/tools-databases/nando/index.cfm)
- **ICO (UK GDPR):** [Guide to GDPR](https://ico.org.uk/for-organisations/uk-gdpr/)
- **FDA/HIPAA:** [Guidance on HIPAA Compliance for Software](https://www.hhs.gov/hipaa)

### Industry Standards

- **FHIR (Fast Healthcare Interoperability Resources):** Standard for health data exchange
- **HL7:** Health data messaging standard
- **SNOMED CT:** Clinical terminology for medical concepts

### Startup Resources

- **LawGeex / Rocket Lawyer:** Generic ToS/Privacy templates (start here, then customize)
- **IAPP (International Association of Privacy Professionals):** GDPR training & certifications
- **Health IT Security:** Industry blog for compliance updates

---

## 10. Next Steps (Regulatory Lead)

1. ✅ **This week:** Engage legal counsel; start ToS/Privacy draft
2. ✅ **This week:** Coordinate with MVP Engineer on security architecture
3. ✅ **Week 2:** Complete data mapping; draft GDPR checklist
4. ✅ **Week 2:** Draft incident response plan & dev guidelines
5. ✅ **Week 3:** Security audit checklist; coordinate penetration test
6. ✅ **Week 4:** Legal review; refine all documents
7. ✅ **Before launch:** Final security audit; consent flow verification

---

**Document Owner:** Regulatory & Ops Lead  
**Last Updated:** 2026-03-17  
**Status:** Ready for Team Review & CEO Sign-Off
