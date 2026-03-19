# GDPR Compliance Checklist & Data Governance — Diabetic AI

**Date:** 2026-03-17  
**Version:** 1.0  
**Scope:** Phase 1 MVP — All users in UK/EU  
**Status:** For Immediate Implementation

---

## Executive Summary

This checklist ensures Diabetic AI Phase 1 is fully GDPR-compliant (UK GDPR + EU GDPR). Compliance is mandatory if serving UK or EU users.

**Key Compliance Areas:**
- ✅ Data mapping & consent
- ✅ Lawful basis for processing
- ✅ User rights (access, deletion, portability)
- ✅ Data Protection Impact Assessment (DPIA)
- ✅ Encryption & security
- ✅ Data Processing Agreements (DPA)
- ✅ Breach notification protocol
- ✅ Privacy by design

---

## 1. GDPR Fundamentals

### 1.1 Key Concepts

| Term | Definition | Diabetic AI Application |
|------|------------|------------------------|
| **Data Subject** | Person whose data is processed | App user |
| **Controller** | Org. that determines processing purposes/means | Diabetic AI (company) |
| **Processor** | Org. that processes data on behalf of controller | AWS, Sendgrid, Dexcom |
| **PHI** | Protected Health Information | Glucose, insulin, health data |
| **Consent** | Voluntary, specific agreement to process data | User must opt-in |
| **Lawful Basis** | Legal reason for processing (Article 6) | Consent + Legitimate interest |
| **DPIA** | Data Protection Impact Assessment | Required for health data processing |

### 1.2 GDPR Principles (Article 5)

- ✅ **Lawfulness:** Process only on legal basis (consent)
- ✅ **Fairness:** Transparent about what we do with data
- ✅ **Transparency:** Clear privacy policy; user knows what's collected
- ✅ **Purpose Limitation:** Use data only for stated purposes
- ✅ **Data Minimization:** Collect only necessary data
- ✅ **Accuracy:** Keep data current; allow users to correct
- ✅ **Storage Limitation:** Retain only as long as needed
- ✅ **Integrity & Confidentiality:** Protect data from loss, theft, misuse
- ✅ **Accountability:** Document everything; prove compliance

---

## 2. DATA MAPPING & INVENTORY

### 2.1 What Data Do We Collect?

| Data Category | Type | Source | Purpose | Retention |
|---------------|------|--------|---------|-----------|
| **Glucose Readings** | Health data (PHI) | User input + Dexcom API | Tracking, pattern detection, insights | 7 years |
| **Insulin Logs** | Health data (PHI) | User input | Tracking, analysis | 7 years |
| **Food Logs** | Health data (PHI) | User input | Correlation analysis | 7 years |
| **Activity Logs** | Health data (PHI) | User input + Apple Health | Activity impact analysis | 7 years |
| **Sleep Data** | Health data (PHI) | User input + Apple Health | Sleep-glucose correlation | 7 years |
| **Email Address** | Personal ID | User registration | Account access, notifications | Until deletion |
| **Name & DOB** | Personal ID | User registration | Account identification | Until deletion |
| **Password Hash** | Security | User registration | Authentication | Until deletion |
| **CGM Tokens** | Sensitive credential | Dexcom OAuth | API access | Until revoked |
| **Device ID** | Technical data | Mobile app | App identification, crash logs | 90 days |
| **IP Address** | Technical data | Server logs | Security, audit logs | 3 years (audit) |
| **Personal Rules** | Derived health data | Algorithm inference | User insights | 7 years |
| **Consent Records** | Legal proof | User agreement | Prove compliance | Until withdrawn + 3 years |

### 2.2 Data Flows Diagram

```
User logs glucose → Stored encrypted in DB → Audit log: "User X logged 150 mg/dL"
                                            ↓
                                    Processor: AWS RDS
                                            ↓
                          (Encrypted backup to S3)
                                            ↓
                          ML Pipeline: Identify spikes
                                            ↓
                          Store insights: "Pasta causes delayed spikes"
                                            ↓
                            User sees insight in app
                                            ↓
                        User exports data (CSV)
                                            ↓
                    User shares with doctor (outside Diabetic AI)
```

### 2.3 Data Processing Sub-processors (Article 28)

All processors handling user data must have a signed Data Processing Agreement (DPA).

| Processor | Type | Role | DPA Status | Notes |
|-----------|------|------|-----------|-------|
| **AWS (RDS, S3, KMS)** | Cloud host | Store, encrypt, backup data | ✅ AWS DPA signed | Standard AWS GDPR terms |
| **Dexcom** | CGM provider | Provide glucose API | ✅ Dexcom privacy policy | User authorizes via OAuth |
| **SendGrid** | Email service | Send notifications & password resets | ✅ SendGrid DPA signed | Optional; email notifications only |
| **Google Analytics** | Analytics | Optional traffic analytics | ✅ Signed (if enabled) | Anonymized data only; opt-in |
| **Auth0 (if used)** | Auth provider | User authentication | ✅ Auth0 DPA signed | Optional; depends on implementation |

---

## 3. LAWFUL BASIS FOR PROCESSING (Article 6)

### 3.1 Lawful Basis Selection

**Diabetic AI uses TWO lawful bases:**

#### Basis 1: Consent (Article 6(1)(a))
**Primary basis for health data collection.**

```
When: User creates account and opts-in to data collection
What: Glucose, insulin, food, activity, sleep logs
How: Explicit opt-in checkbox in app ("I agree to share my health data")
Proof: Consent record stored in database (timestamp, user ID, consent text version)
Withdrawal: User can withdraw anytime → app pauses data collection
```

**Consent Record:**
```json
{
  "user_id": "user123",
  "consent_type": "health_data_collection",
  "timestamp": "2026-03-17T10:00:00Z",
  "version": "1.0",
  "consent_text": "I agree to Diabetic AI collecting my glucose, insulin, food, activity, and sleep data for tracking and personalized insights.",
  "status": "accepted",
  "ip_address": "192.0.2.1",
  "device": "iPhone 14"
}
```

#### Basis 2: Legitimate Interest (Article 6(1)(f))
**Secondary basis for analytics & anonymized research.**

```
Interest: Improve app accuracy & user experience via pattern analysis
Scope: Anonymized, aggregated data only (no individual identification)
Balance Test: Users' privacy interest vs. our interest to improve service
Outcome: Legitimate—users benefit from better insights
Process: Documented in privacy policy; users can opt-out
```

### 3.2 Special Category Data (Article 9)

**Health data is a "special category."** Extra protections required.

**Our approach:**

```
Article 9(2)(a) - Explicit Consent:
- User must explicitly consent to health data processing
- Separate from generic data processing consent
- User can withdraw anytime
- We store proof of consent
```

**Implementation:**

```
Consent Banner (at registration):

┌─────────────────────────────────────────────────────┐
│ Health Data Collection                              │
│                                                     │
│ Diabetic AI will collect your health information:   │
│ • Glucose readings                                  │
│ • Insulin doses                                     │
│ • Food intake                                       │
│ • Activity levels                                   │
│ • Sleep metrics                                     │
│                                                     │
│ Your data is encrypted and processed only to:       │
│ 1. Show you personalized insights                   │
│ 2. Improve our algorithms (anonymized)              │
│                                                     │
│ You can withdraw consent anytime (Settings).        │
│                                                     │
│ ☐ I agree to share my health data                  │
│                                                     │
│ [Continue]  [Learn More - Privacy Policy]          │
└─────────────────────────────────────────────────────┘
```

---

## 4. USER RIGHTS IMPLEMENTATION (Articles 15–22)

### 4.1 Right to Access (Article 15)

**User can request copy of all personal data.**

**Implementation:**
```
1. User clicks: Settings → "Export My Data"
2. System generates CSV/JSON with:
   - Profile info (email, name, DOB, settings)
   - All glucose readings (timestamp, value, source)
   - All insulin logs
   - All food/activity/sleep entries
   - All personal rules & insights generated
   - Consent records
   - Audit log (who accessed your account & when)
3. File encrypted and downloadable (expires after 7 days)
4. Email confirmation sent
5. Log recorded: "User X exported data on [date]"
```

**Timeframe:** Provide within 30 days of request

### 4.2 Right to Rectification (Article 16)

**User can correct inaccurate data.**

**Implementation:**
```
1. User edits glucose reading, food entry, or profile info
2. System records change in audit log: "User X updated [field] from [old] to [new]"
3. Displays: "Last edited: [date] by you"
4. User can request help correcting data: support@diabeticai.com
5. Support team can bulk-correct data if needed (logged in audit trail)
```

**Timeframe:** Implement correction immediately

### 4.3 Right to Erasure ("Right to Be Forgotten") (Article 17)

**User can request deletion of account & data.**

**Implementation:**
```
1. User clicks: Settings → "Delete Account"
2. Confirmation dialog: "This cannot be undone. All data will be permanently deleted."
3. User must confirm twice (anti-accident measure)
4. Account marked as "scheduled for deletion"
5. Process (within 30 days):
   - Day 1: Account deactivated; cannot log in
   - Day 7: Hard-delete from production database
   - Day 30: Delete from all backups
   - Day 90: Confirmed complete deletion

Exception: Audit logs retained for 3 years (for legal/compliance reasons)
           Consent record retained for 3 years (proof we had consent)
```

**Legal exceptions (data NOT deleted):**
- Audit logs (security & compliance)
- Consent records (proof of agreement)
- Data required by law (taxation, fraud prevention)

**Timeframe:** Complete deletion within 30 days of request

### 4.4 Right to Restrict Processing (Article 18)

**User can pause certain processing (e.g., research data sharing).**

**Implementation:**
```
1. User clicks: Settings → "Manage Data Processing"
2. Toggle options:
   - ☑ Allow glucose tracking (essential—cannot disable)
   - ☑ Allow insight generation (essential—cannot disable)
   - ☐ Allow research data sharing (optional—can toggle OFF)
   - ☐ Allow marketing emails (optional—can toggle OFF)
3. Changes take effect immediately
4. Logged: "User X restricted research data processing on [date]"
```

**Effect of restriction:**
- Data still stored & used for service
- Not used for research without consent
- Not shared with analytics tools

### 4.5 Right to Data Portability (Article 20)

**User can export data in standard format.**

**Implementation:**
```
1. Same as "Right to Access" (Section 4.1)
2. Data exported as CSV (open format)
3. Can import into competitor's app (if they support import)
4. Includes all personal data & health records
```

**Supported formats:**
- CSV (all fields)
- JSON (structured)
- FHIR (healthcare standard, if applicable)

**Timeframe:** Provide within 30 days

### 4.6 Right to Object (Article 21)

**User can object to processing for marketing or research.**

**Implementation:**
```
1. User unsubscribes from emails: "Unsubscribe" link in every email
2. User opts out of research: Settings → "Research Data Sharing" → OFF
3. System honors request immediately
4. Data not used for that purpose going forward
5. Logged: "User X objected to [processing type] on [date]"
```

### 4.7 Right to Not Be Subject to Automated Decision-Making (Article 22)

**User has right to human review of algorithmic decisions.**

**Implementation:**
```
1. Diabetic AI's insights are RECOMMENDATIONS, not automated decisions
2. User is NOT bound by algorithmic recommendations
3. User always has option to ignore insights
4. If in future we implement automated alerts (e.g., "dose now"), user can request human review
5. Documented in privacy policy: No automated decision-making without user control
```

---

## 5. DATA PROTECTION IMPACT ASSESSMENT (DPIA)

**Required because we process health data (high-risk).**

### 5.1 DPIA Template

```
┌─────────────────────────────────────────────────────────────────┐
│ DATA PROTECTION IMPACT ASSESSMENT (DPIA)                         │
│ Diabetic AI — Glucose Tracking & Insights App                    │
├─────────────────────────────────────────────────────────────────┤
│ 1. PROCESSING DESCRIPTION                                        │
│                                                                  │
│ What: Collection, processing, storage of glucose & health data   │
│ Who: Users (diabetics), Diabetic AI (controller)                 │
│ Why: Provide personalized insights; improve algorithm            │
│ How: Mobile app (logging), API (storage), ML (analysis)          │
│ Where: AWS cloud (UK/EU data centers)                            │
│                                                                  │
│ 2. NECESSITY & PROPORTIONALITY                                   │
│                                                                  │
│ Necessity: YES — Users need data stored to see patterns          │
│ Proportionality: YES — Encrypted, minimized, 7-year retention    │
│ Less Invasive: Alternative = manual spreadsheet (worse security) │
│                                                                  │
│ 3. RISK ASSESSMENT                                               │
│                                                                  │
│ High Risk:                                                       │
│ • Health data is sensitive (special category)                    │
│ • Breach could harm users (insulin dose errors)                  │
│ • Scale: Millions of users (eventually)                          │
│                                                                  │
│ Mitigations:                                                     │
│ • AES-256 encryption at rest, TLS in transit                     │
│ • Access control: RBAC, MFA for admins                           │
│ • Audit logging: Track all access                                │
│ • Incident response: Breach notification within 72 hours         │
│ • Penetration testing: Annual security audit                     │
│ • Consent: Explicit opt-in; user can withdraw                    │
│ • Retention: 7 years (proportional); deletion available          │
│                                                                  │
│ 4. STAKEHOLDER CONSULTATION                                      │
│                                                                  │
│ ✅ Security team: Encryption & access control reviewed           │
│ ✅ Legal counsel: Privacy policy & terms reviewed                │
│ ✅ Users (beta): Feedback on data handling                       │
│ ✅ Data Protection Officer: DPA review (if appointed)            │
│                                                                  │
│ 5. CONCLUSION                                                    │
│                                                                  │
│ Risk Level: MEDIUM (mitigated to LOW with controls)              │
│ Proceed: YES (with mitigations in place)                         │
│ Review: Annually + when processing changes materially            │
│                                                                  │
│ DPIA Approved: [Legal counsel signature] — [Date]               │
└─────────────────────────────────────────────────────────────────┘
```

---

## 6. DATA PROCESSING AGREEMENTS (DPA)

**Mandatory when third parties process data on our behalf.**

### 6.1 DPA Checklist

For each processor (AWS, Sendgrid, Dexcom, etc.):

- ✅ **Signed DPA** confirming they process data per our instructions
- ✅ **Sub-processor clause:** They notify us before adding new sub-processors
- ✅ **Data subject rights:** They support our fulfillment of user rights
- ✅ **Encryption & security:** They maintain appropriate security measures
- ✅ **Data location:** Data stored in EU/UK (or with appropriate safeguards)
- ✅ **Breach notification:** They notify us of breaches within 24 hours
- ✅ **Deletion protocol:** They delete data when we request
- ✅ **Audits:** They allow us to audit their security & processes

### 6.2 DPA Tracking

| Processor | DPA Signed | Date | Renewal | Sub-processors |
|-----------|-----------|------|---------|-----------------|
| AWS | ✅ | 2026-01-01 | 2027-01-01 | RDS, S3, Lambda, Secrets Manager |
| Sendgrid | ✅ | 2026-03-01 | 2027-03-01 | None |
| Dexcom | ✅ | 2026-02-01 | 2027-02-01 | None (user's choice to integrate) |
| Auth0 (if used) | ⏳ | Pending | TBD | Auth0 infrastructure |

---

## 7. ENCRYPTION & SECURITY (GDPR Article 32)

**Mandatory security measures:**

- ✅ **Encryption at rest:** AES-256 (AWS KMS)
- ✅ **Encryption in transit:** TLS 1.3
- ✅ **Access control:** RBAC, MFA for admins
- ✅ **Audit logging:** All access logged, 3-year retention
- ✅ **Backups:** Encrypted, tested annually
- ✅ **Penetration testing:** Annual security audit
- ✅ **Data minimization:** Collect only necessary fields
- ✅ **Retention:** 7 years (proportional)
- ✅ **Incident response:** Breach notification protocol

---

## 8. BREACH NOTIFICATION PROTOCOL (GDPR Articles 33–34)

**If data breach occurs:**

### 8.1 Breach Definition
A "personal data breach" is accidental or unlawful destruction, loss, or disclosure of encrypted or unencrypted personal data.

### 8.2 Incident Response Timeline

```
T+0 (Breach Detected)
├─ Contain: Isolate compromised system
├─ Preserve: Don't delete logs (forensics)
├─ Alert: Notify security team + legal
└─ Log: Begin incident log

T+24 hours
├─ Investigation: Determine scope (which users, which data?)
├─ Damage Assessment: How severe? What data exposed?
├─ Root Cause: How did it happen?
└─ Fix: Patch vulnerability; prevent recurrence

T+72 hours (GDPR Deadline)
├─ Notify ICO (UK Information Commissioner's Office)
│  If breach affects >250 users OR is serious
│  
├─ Notify Users
│  If breach likely causes risk to their rights/freedoms
│  Email: "What happened, what we're doing, what you should do"
│  
└─ Public Statement (if severe)
   "We experienced a security incident. Here's what we did..."

T+30 days
└─ Post-mortem: What did we learn? How do we prevent this?
   Document findings; update security measures
```

### 8.3 ICO Notification Email Template

```
Subject: Data Breach Notification — Diabetic AI

To: privacy@ico.org.uk

Dear ICO,

INCIDENT NOTIFICATION

We are writing to notify you of a personal data breach that occurred on [date].

DETAILS:
- Organization: Diabetic AI Limited
- Data Controller: [Contact name], [Title]
- Affected Users: Approximately [number]
- Data Types: Glucose readings, insulin logs, user email addresses
- Breach Type: Unauthorized access / Data exfiltration / Encryption failure
- Data Accessible: Yes / Partially / No

ROOT CAUSE:
[Description of how breach occurred]

MITIGATION MEASURES:
- Contained on [date]
- Affected users notified on [date]
- Vulnerability patched on [date]
- Enhanced security measures implemented: [list]

USER NOTIFICATION:
Users were notified via email on [date] with:
- What data was affected
- What Diabetic AI is doing
- What users should do (e.g., change passwords, monitor credit)

EXPECTED OUTCOME:
Low risk to affected users because:
- Data was encrypted
- Limited financial/health impact from exposure
- No evidence of misuse yet

Please confirm receipt of this notification.

Regards,
[Data Protection Officer / Legal Counsel]
Diabetic AI Limited
```

### 8.4 User Notification Email Template

```
Subject: Important: Security Incident Affecting Your Diabetic AI Account

Dear [User Name],

SECURITY INCIDENT NOTICE

We are writing to inform you that Diabetic AI experienced a security incident on [date] 
that may have affected your account.

WHAT HAPPENED:
[Explain simply and honestly. Avoid jargon.]

WHAT DATA WAS AFFECTED:
Your email address and glucose readings were exposed. 
Your password remains secure (we don't store plaintext passwords).

WHAT WE'RE DOING:
✓ We've contained the incident
✓ We're investigating the root cause
✓ We're notifying regulatory authorities
✓ We've patched the vulnerability

WHAT YOU SHOULD DO:
1. Change your password: settings.diabeticai.com/change-password
2. Monitor your email for suspicious activity
3. Contact us with questions: support@diabeticai.com

COMPENSATION:
[If applicable: free premium features for 3 months, credit monitoring, etc.]

We take your security seriously. Thank you for your patience.

Regards,
Diabetic AI Security Team
```

---

## 9. PRIVACY POLICY OUTLINE

**Required by GDPR; must be clear, transparent, concise.**

**Topics to cover:**

1. **Who we are:** Company info, data controller
2. **What data we collect:** List all data categories
3. **Why we collect it:** Lawful basis, purposes
4. **How long we keep it:** Retention periods table
5. **Who we share it with:** Processors, processors list
6. **Your rights:** Articles 15–22 explained
7. **How to exercise rights:** Contact info, process
8. **Cookies:** Cookie types, consent, opt-out
9. **Automated decision-making:** None (or explain if applicable)
10. **Changes:** How we notify of changes
11. **Contact:** DPO / legal contact info

---

## 10. COMPLIANCE IMPLEMENTATION TIMELINE

### Phase 1 (Week 1–2) — Foundation
- ✅ Data mapping (what data, where, why)
- ✅ DPIA (risk assessment)
- ✅ Lawful basis decision (consent + legitimate interest)

### Phase 1.5 (Week 2–4) — Documentation
- ✅ Privacy Policy (finalized, legal review)
- ✅ Terms of Service (including user rights)
- ✅ DPA with AWS, Sendgrid, etc.
- ✅ Consent flow design (UI mockups)

### Phase 1.5 (Week 4–6) — Implementation
- ✅ Consent mechanism in app (checkboxes, consent record storage)
- ✅ Data export feature (CSV/JSON generation)
- ✅ Account deletion flow (30-day delete process)
- ✅ Audit logging (all access logged)
- ✅ Encryption (AES-256 at rest, TLS in transit)

### Before MVP Launch
- ✅ Legal sign-off (privacy policy, ToS, DPA reviewed)
- ✅ User testing (consent flow tested with real users)
- ✅ Compliance checklist (all items checked)
- ✅ Incident response plan (documented, team trained)

---

## 11. CHECKLIST FOR MVP LAUNCH

**All items must be ✅ before launch:**

### Data Governance
- ✅ Data mapping complete (all data types identified)
- ✅ Lawful basis documented (consent + legitimate interest)
- ✅ DPIA completed & approved by legal counsel
- ✅ Retention periods defined (7 years for health data)
- ✅ Deletion process documented (30-day process)

### User Rights
- ✅ Right to access (export data feature)
- ✅ Right to rectification (edit data, support process)
- ✅ Right to erasure (account deletion, 30-day delete)
- ✅ Right to restrict (processing toggles in settings)
- ✅ Right to portability (CSV/JSON export)
- ✅ Right to object (unsubscribe from emails)

### Privacy & Consent
- ✅ Privacy Policy (finalized, legal review)
- ✅ Consent mechanism (in-app consent checkboxes)
- ✅ Consent records stored (timestamp, user ID, version)
- ✅ Withdrawal of consent easy (one-click opt-out)
- ✅ Disclaimer prominent (medical disclaimer in app)

### Processors & DPA
- ✅ DPA with AWS (signed)
- ✅ DPA with Sendgrid (signed, if used)
- ✅ DPA with Dexcom (privacy policy reviewed)
- ✅ Sub-processor tracking (list maintained)

### Security & Encryption
- ✅ Encryption at rest (AES-256, KMS)
- ✅ Encryption in transit (TLS 1.3)
- ✅ Audit logging (all access logged, 3-year retention)
- ✅ Access control (RBAC, MFA for admins)
- ✅ Penetration test (internal or contractor)

### Incident Response
- ✅ Breach notification protocol (documented)
- ✅ ICO contact info (known)
- ✅ Notification templates (drafted)
- ✅ Incident response team (roles assigned)
- ✅ Response timeline (72 hours for ICO notification)

### Compliance & Legal
- ✅ Terms of Service (legal review, public in app)
- ✅ Disclaimer (medical disclaimer prominent)
- ✅ Contact info (privacy@diabeticai.com, support@diabeticai.com)
- ✅ Legal counsel review (all documents approved)
- ✅ Insurance (professional liability, cyber insurance)

---

## 12. GDPR Compliance Contacts & Resources

### Internal Contacts
- **Data Protection Officer:** privacy@diabeticai.com
- **Legal Counsel:** legal@diabeticai.com
- **Security Team:** security@diabeticai.com

### Regulatory Contacts
- **UK ICO:** https://ico.org.uk (data breaches)
- **EU DPA:** National data protection authority (if EU expansion)
- **FDA (USA):** https://www.fda.gov (if expanding to USA)

### Industry Standards
- **GDPR Full Text:** https://eur-lex.europa.eu/eli/reg/2016/679/oj
- **ICO Guidance:** https://ico.org.uk/for-organisations/
- **International Association of Privacy Professionals (IAPP):** https://iapp.org

---

**Document Owner:** Regulatory & Ops Lead  
**Last Updated:** 2026-03-17  
**Status:** Ready for Implementation — All Items Must Be Completed Before MVP Launch
