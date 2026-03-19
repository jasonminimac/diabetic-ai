# WEEK 1 PLAN — Regulatory & Ops Lead
**Diabetic AI**  
**Sprint:** Week 1 (2026-03-18 to 2026-03-25)  
**Due:** Friday 22nd March 2026  
**Author:** Regulatory & Ops Lead  
**Status:** Final Submission

---

## Executive Summary

Diabetic AI enters Week 1 with a clear regulatory and operational foundation. This plan establishes:

1. **Medical Device Classification** → "insights app" (NOT medical device in Phase 1), but compliance-ready for future pathway
2. **GDPR compliance** → EU data residency, consent model, privacy by design
3. **HIPAA awareness** → Design now, implement Phase 3 (USA expansion)
4. **Security architecture** → AES-256, TLS 1.3, OAuth 2.0, audit trails
5. **Legal & incident response** → Templates, disclaimers, breach playbook
6. **Operations playbook** → Deployment, monitoring, backups, escalation
7. **Launch checklist** → Go/No-Go gates for Week 8 pilot launch

**Key Decision Point:** This plan assumes **"risk-aware MVP" positioning** — strong disclaimers, transparent operation, but not pursuing FDA 510(k) formal submission in Phase 1. Founder decision on risk tolerance (aggressive MVP vs. cautious) due Thursday 20th March impacts legal language severity.

**Critical Dependencies:** Founder sign-off on regulatory pathway; Legal review of Terms of Service and Medical Disclaimer; MVP Engineer implementation of security specs.

---

## 1. Medical Device Classification (Critical Path)

### 1.1 Classification Decision: Phase 1 Positioning

**Diabetic AI is NOT classified as a medical device for Phase 1 launch.**

**Rationale:**
- **Function:** App logs user data (glucose, insulin, food, activity) and generates insights (pattern detection, rule discovery, recommendations)
- **What it does NOT do:** 
  - Does not diagnose diabetes or complications
  - Does not prescribe insulin doses or medical treatment
  - Does not make autonomous medical decisions
  - Does not process continuous glucose monitor readings directly (integrates via user data + CGM partner APIs, but user retains control)
- **Positioning:** "Diabetes insights and logging app" — comparable to a structured spreadsheet or diary with ML-powered analysis
- **Liability model:** User is responsible for all medical decisions; app provides suggestions only

### 1.2 Regulatory Landscape by Jurisdiction

| Jurisdiction | Body | Phase 1 Status | Phase 2/3 Path | Compliance Required Now |
|--------------|------|---------------|------------------|---------------------------|
| **UK** | MHRA (Medical and Healthcare products Regulatory Agency) | Not a device | CE Marking (MDR 2017/745) if reclassified | GDPR + Medicines & Medical Devices Act awareness |
| **EU** | EU regulatory (MDR 2017/745) | Not a device | CE Marking submission if device status changes | GDPR + MDR awareness |
| **USA** | FDA (CDRH) | Not a device | Potential 510(k) SaMD pathway if diagnostic claims | State health app regulations (varies by state) |
| **General** | Data Protection | N/A | N/A | GDPR (EU users), HIPAA equivalents (if applicable), state-level regs |

### 1.3 FDA SaMD Criteria (Why We're NOT a Device Yet)

**FDA SaMD Guidance (2019 & updates):**
- A device must be "intended to diagnose, cure, mitigate, treat, or prevent disease" or "diagnose, cure, mitigate, treat, prevent disease in humans"
- Diabetic AI provides **insights and recommendations**, not diagnoses or treatments
- User has full agency in applying recommendations (or discarding them)

**Example borderline cases:**
- ❌ "This app will predict your hypoglycemia 10 minutes before it occurs" → Device claim (prediction is diagnostic)
- ✅ "Based on your data, low blood sugar typically follows vigorous exercise; consider having a snack on that day" → Insight (learning aid)
- ❌ "Take 5 units of insulin based on this meal" → Device claim (prescriptive)
- ✅ "You typically need ~2 units per 15g carbs; adjust as you see fit" → Rule discovery (descriptive)

**Phase 1 Language Rule:** All insights must be **observational & educational**, never **prescriptive or diagnostic**.

### 1.4 Phase 3 Regulatory Pathway (Preview — Not Phase 1)

When Diabetic AI matures (Phase 3, 18–36 months):

**Option A: FDA 510(k) SaMD Pathway (USA)**
- Intended use: "Assists patients in glucose management by predicting glucose trends and suggesting personalised regime adjustments"
- Classification: Likely **Class II SaMD** (moderate risk, predicate devices exist)
- Timeline: 4–8 months, ~$100k–$500k (depending on data requirements)
- Requirements: Clinical validation (retrospective study), algorithm documentation, cybersecurity controls, post-market surveillance

**Option B: CE Marking (EU/UK)**
- Classification: **Class IIa or IIb medical device** (depending on risk assessment)
- Required: DPIA, clinical validation, quality management system, notified body review
- Timeline: 6–12 months, €50k–€200k
- Post-market surveillance required

**Option C: Stay as Non-Device App**
- Maintain strong disclaimers indefinitely
- Simpler regulatory path, but limits marketing/partnerships
- Suitable if target is direct-to-consumer wellness market, not healthcare provider integrations

**Founder Decision Needed (Thu 20th):** Which pathway appeals for Phase 3? This shapes Phase 1 legal language and data collection rigor.

### 1.5 UK Medicines and Medical Devices Act 2021 (Awareness)

- UK now diverged from EU MDR; has own regulatory framework
- Applies to "medical devices" as defined
- **Diabetic AI Phase 1:** Not applicable (non-device)
- **Phase 3 consideration:** If pursuing UK market, MHRA CE Marking equivalent will be required

### 1.6 Medical Disclaimer (Required for Phase 1 MVP)

**Mandatory disclaimer language (must appear in app, ToS, and marketing):**

```
⚠️ MEDICAL DISCLAIMER

Diabetic AI is NOT a medical device, medical diagnosis tool, or treatment recommendation system.

- This app provides INSIGHTS and OBSERVATIONS about your data
- Diabetic AI CANNOT diagnose diabetes, predict hypoglycemia with medical certainty, 
  or prescribe insulin or medication
- ALL MEDICAL DECISIONS ARE YOUR RESPONSIBILITY
- ALWAYS consult your healthcare provider before changing your insulin, diet, 
  or diabetes management plan
- If you experience a medical emergency (severe high or low blood sugar), 
  seek immediate medical attention
- Diabetic AI is not a substitute for professional medical care

Use this app as a learning tool and personal diary enhancement. Do not rely on it as 
medical advice or treatment guidance.
```

**Placement:**
- On-screen during first app launch (user must acknowledge)
- In Terms of Service (full disclaimer)
- In Privacy Policy (data limitations)
- On marketing website (above fold)

---

## 2. GDPR Compliance Roadmap (Phase 1 & Future)

### 2.1 Phase 1 GDPR MVP Requirements

Diabetic AI will collect Personal Data (user profile, email, glucose readings, insulin records, food logs, activity). If any user is in the EU, GDPR applies in full.

**Compliance checklist (Phase 1 MVP):**

- ✅ **Lawful basis:** User consent (explicit opt-in before data collection)
- ✅ **Privacy notice:** Published privacy policy (Section 2.2 template below)
- ✅ **Data minimization:** Only collect glucose, insulin, food, activity, sleep (no location, no biometric video, no social data)
- ✅ **Data residency:** EU data stored in EU (AWS EU regions: Frankfurt, Ireland, Stockholm)
- ✅ **User rights:** Export (CSV), delete account (cascade delete), rectify data (edit past entries)
- ✅ **Data Retention Policy:** Default 90 days (user-configurable)
- ✅ **Third-party sharing:** Only with explicit user consent (e.g., "Share with my doctor")
- ✅ **Breach notification:** Process + GDPR 72-hour notification readiness (Section 7)
- ✅ **DPA template:** Ready for pilot users to sign (Section 2.3 template)

### 2.2 Privacy Policy (Draft Template)

**Diabetic AI Privacy Policy — Draft**

```
VERSION 1.0 | EFFECTIVE: [Date of Launch]

1. DATA CONTROLLER
   - Diabetic AI Ltd (UK entity)
   - Data Protection Officer: [Name + Contact]
   - Contact: privacy@diabeticai.com

2. DATA PROCESSING OVERVIEW
   We collect the following personal data about you:

   **Essential Data (Required to use the app):**
   - Account: Email, password (hashed), timezone, username
   - Profile: Diabetes type, insulin regimen, CGM brand, dietary preferences
   - Health Metrics: Glucose readings, insulin doses, food entries, activity logs, sleep data
   - Authentication: Login history, session tokens (15-min expiry)

   **Optional Data (User may provide):**
   - Wearable integration: Apple Health/Google Fit/Whoop (user chooses to connect)
   - Health notes: Free-text observations about stress, menstrual cycle, etc.
   - Doctor sharing: Contact info of healthcare provider (only if user chooses "export for doctor")

   **Automatically Generated:**
   - Audit logs: Timestamp, user action, success/failure (for security + GDPR audit)
   - Analytics: Anonymous app feature usage (no personal data)
   - Derived insights: Rules, patterns, regime suggestions (computed from your data, stored in your account)

3. LAWFUL BASIS FOR PROCESSING
   - User Consent (Article 6(1)(a)): You explicitly consent when creating account
   - Contract (Article 6(1)(b)): Processing necessary to provide app services
   - Legal Obligation (Article 6(1)(c)): Audit logging, breach notification
   - Legitimate Interest (Article 6(1)(f)): Fraud detection, system security (balanced against your rights)

4. DATA RETENTION
   - Active Account: Data retained while you use the app
   - Deleted Account: All personal data deleted within 30 days of deletion request
   - Legal/Compliance: Audit logs retained 90 days minimum for security; longer if required by law
   - You may choose: Keep data longer than 90 days (e.g., 6 months, 1 year) in your privacy settings

5. THIRD-PARTY SHARING
   - CGM Vendors (Dexcom, Freestyle Libre): Only if you authenticate via their API
   - Cloud Infrastructure: AWS (data processor; DPA in place)
   - Healthcare Providers: ONLY if you explicitly export data + share link
   - Analytics Partners: None (we do not sell data)
   - Law Enforcement: Only with legal order (we will notify you unless prohibited by law)

6. YOUR RIGHTS (GDPR Articles 15–22)
   - **Right to Access**: Request all your data in machine-readable format (CSV)
   - **Right to Rectification**: Correct inaccurate data in-app
   - **Right to Erasure**: Delete your account (all data deleted within 30 days)
   - **Right to Restriction**: Ask us to stop processing (we'll comply; app may not function)
   - **Right to Portability**: Export your data in open format (CSV)
   - **Right to Object**: Opt-out of specific processing (e.g., analytics)
   - **Right to Not Be Subject to Automated Decision**: You control all insights/recommendations; no autonomous decisions

   **To exercise a right:** Email privacy@diabeticai.com with your request + proof of identity

7. INTERNATIONAL DATA TRANSFERS
   - **EU Data**: Stored in EU (AWS Ireland or Frankfurt)
   - **USA/Other**: Transfers governed by Standard Contractual Clauses (SCCs) or other lawful mechanism
   - **Adequacy**: We only transfer to jurisdictions with GDPR equivalence

8. COOKIES & TRACKING
   - **Session cookies**: Essential for authentication (expires when you log out)
   - **Analytics cookies**: Optional; user may opt-out (no tracking if opted out)
   - **Third-party cookies**: None (CGM vendor integrations do not track you)
   - Cookie Policy: [Separate document or in-app settings]

9. SECURITY MEASURES
   - **Encryption at rest**: AES-256 for all glucose/insulin data (PostgreSQL encryption)
   - **Encryption in transit**: TLS 1.3 for all API calls
   - **Authentication**: OAuth 2.0 or JWT (no plaintext passwords stored)
   - **Audit logging**: All data access logged (user_id, timestamp, action)
   - **Regular reviews**: Annual security audit + penetration testing

10. CONTACT US
    Data Protection Officer: dpo@diabeticai.com
    General Privacy Queries: privacy@diabeticai.com
    Complaints: You have the right to lodge a complaint with your national data protection authority

LAST UPDATED: [Date] | NEXT REVIEW: [Date + 6 months]
```

**Notes for MVP Engineer:**
- Privacy Policy must be displayed in-app (tap: "Settings → Privacy Policy")
- Consent flow must log: timestamp, version agreed, user email (audit trail)
- All GDPR right requests must be tracked in a log file (legal hold for disputes)

### 2.3 Data Processing Agreement (DPA) Template

**For pilot users and future enterprise customers:**

```
DATA PROCESSING AGREEMENT (DPA)

1. PARTIES
   - Data Controller: [User/Customer Name] ("Controller")
   - Data Processor: Diabetic AI Ltd ("Processor")

2. SCOPE
   The Processor processes personal data on behalf of the Controller, specifically:
   - User account information (email, profile)
   - Health data (glucose, insulin, food, activity, sleep records)

3. PROCESSOR OBLIGATIONS
   - Process data only on documented instructions from Controller
   - Ensure persons authorized to process data are bound by confidentiality
   - Implement technical & organizational measures (encryption, access controls, audit logs)
   - Not engage sub-processors without prior written authorization from Controller
   - Assist Controller in responding to data subject rights requests
   - Delete or return all personal data upon termination (unless law requires retention)

4. SUB-PROCESSORS
   Authorized sub-processors:
   - AWS (cloud storage, compute)
   - Dexcom / Freestyle Libre (if user authenticates)
   - [Other partners as they arise]

   Controller may object to new sub-processors within 15 days.

5. INTERNATIONAL TRANSFERS
   If data transferred outside EU:
   - Processor ensures Standard Contractual Clauses (SCCs) in place
   - Processor responsible for adequacy assessment

6. AUDIT & COMPLIANCE
   - Processor undergoes annual SOC 2 Type II audit
   - Audit report available to Controller upon request
   - Processor maintains incident log (data breaches, unauthorized access)

7. TERMINATION
   Upon termination or expiry:
   - All data deleted or returned within 30 days
   - Certification of deletion provided to Controller

SIGNATURE BLOCK: [to be signed by pilot users and customers]
```

### 2.4 GDPR DPIA (Data Protection Impact Assessment) — Roadmap

**Phase 1:** Not required (low-risk data handling, no large-scale processing, no automated decision-making that affects user freedoms)

**Phase 2+:** DPIA becomes necessary if:
- Using predictive models to make automated recommendations that affect user healthcare decisions
- Processing genetic/health data at scale (>5,000 users)
- Integrating with third parties (insurance, employer health programs) that rely on Diabetic AI insights

**Future DPIA checklist:**
- Purpose and necessity assessment
- Risk analysis (confidentiality, integrity, availability)
- Mitigation measures evaluation
- Stakeholder consultation

---

## 3. HIPAA Awareness & Readiness (USA Future Phase)

### 3.1 Phase 1 Status: Not Required, Design for It

Diabetic AI is **not a HIPAA-covered entity** in Phase 1 because:
- UK/EU market first (GDPR applies, not HIPAA)
- No formal covered entity or healthcare provider using the app

**But:** Phase 3 (USA expansion) will likely trigger HIPAA compliance. Design Phase 1 to support it.

### 3.2 Protected Health Information (PHI) Definition

Under HIPAA, the following are PHI if linked to an individual:
- Glucose readings (individually identifiable health data)
- Insulin records (medication data)
- Food entries (nutritional health data)
- Activity/sleep data (health metrics)

**Diabetic AI approach:** Treat all user health data as potentially PHI. Even though not bound by HIPAA Phase 1, this sets the standard.

### 3.3 HIPAA Phase 3 Requirements (Preview)

**Covered Entities & Business Associates:**
- Diabetic AI becomes a "Business Associate" if it handles PHI on behalf of a covered entity (hospital, clinic, insurance)
- Requires Business Associate Agreement (BAA) before processing any PHI

**HIPAA Privacy Rule (45 CFR Part 164 Subpart E):**
- Users have rights to access, amend, and receive accounting of disclosures (similar to GDPR, but different timeline)
- Minimum necessary principle: Collect only what's needed for stated purpose

**HIPAA Security Rule (45 CFR Part 164 Subpart C):**
- Administrative Safeguards: Risk analysis, security management plan, workforce training
- Physical Safeguards: Access controls, facility security, media controls
- Technical Safeguards: Encryption, access controls, audit controls, integrity controls
- Audit logging: All PHI access logged (user, timestamp, action, success/failure)

**HIPAA Breach Notification Rule:**
- Notification timeline: **60 calendar days** (vs. GDPR's 72 hours for notification; much tighter for investigation)
- Notify: Affected users, media (if >500), HHS/OCR
- Document: Breach incidents, mitigation steps, investigation findings

### 3.4 HIPAA Business Associate Agreement (BAA) Template — Phase 3

```
BUSINESS ASSOCIATE AGREEMENT (BAA) — HIPAA

[This is a preview; full version to be drafted Phase 3]

1. PARTIES
   - Covered Entity: [Healthcare Provider/Institution]
   - Business Associate: Diabetic AI Ltd

2. PERMITTED USES & DISCLOSURES
   Business Associate may only use/disclose PHI to:
   - Perform services under Service Agreement
   - Required administrative functions (billing, compliance)
   - As required by law

3. PHI SAFEGUARDS
   Business Associate implements:
   - Administrative Safeguards: Authorized workforce, access management, training
   - Physical Safeguards: Secure facility, workstation security, device/media controls
   - Technical Safeguards: Encryption (AES-256 at rest, TLS 1.3 in transit), access logs, integrity controls
   - Audit Logging: All PHI access logged with user, timestamp, action, outcome

4. SUB-CONTRACTORS
   Any subcontractors handling PHI must sign BAA or equivalent.

5. BREACH NOTIFICATION
   Upon discovery of unauthorized access/disclosure:
   - Investigation within 48 hours
   - Notification to Covered Entity within 72 hours
   - Investigation report within 14 days
   - Documentation of mitigation steps

6. TERM & TERMINATION
   - BAA runs coterminous with Service Agreement
   - Upon termination: All PHI deleted/returned or retained only if required by law
   - Certification of deletion provided

[Full legal language to follow—must be reviewed by healthcare counsel]
```

### 3.5 Audit Trail Requirements (HIPAA & GDPR)

**Logging standard (Phase 1, supports both HIPAA Phase 3 + GDPR Phase 1):**

```
AuditLog {
  id: UUID
  timestamp: ISO 8601 (UTC)
  userId: String
  action: String (e.g., "glucose_read", "profile_update", "export_requested")
  resourceId: String (what was accessed? glucose reading #123, user profile #456)
  resourceType: String ("glucose", "insulin", "user_profile", "session_token")
  result: String ("success", "failure", "denied")
  reason: String (if failure: "invalid_token", "permission_denied", "rate_limited")
  ipAddress: String (for anomaly detection)
  userAgent: String (for device fingerprinting)
}
```

**Retention:**
- **Phase 1 (GDPR):** 90 days minimum; archive older logs (keep for 2 years in case of disputes)
- **Phase 3 (HIPAA):** 6 years minimum (per HIPAA regulations)

**Access to audit logs:**
- Only authorized admin users (CEO, Ops Lead, Security Officer)
- No application code can read audit logs (prevents self-serving tampering)
- Immutable storage (logs written once, never updated or deleted)

---

## 4. Data Security Architecture (Phase 1 MVP)

### 4.1 Encryption at Rest (Database Level)

**Requirement:** AES-256 encryption for all health data (glucose, insulin, food, activity, sleep records)

**Implementation (PostgreSQL + AWS RDS):**

```
1. Enable RDS Encryption:
   - Use AWS KMS (Key Management Service) for key management
   - Create CMK (Customer Master Key) in KMS
   - Enable RDS encryption on database creation
   - TDE (Transparent Data Encryption) via KMS

2. Column-Level Encryption (for extra sensitivity):
   - encrypt_glucose_reading(value: float) → ciphertext
   - Decrypt only when necessary (on query)
   - Key rotation: Annual

3. Backups:
   - RDS automated backups encrypted with same CMK
   - Manual snapshots: Also encrypted
   - Backup retention: 30 days (Phase 1), 90 days (Phase 2)
   - Backup testing: Monthly restore to staging DB (validate integrity)

4. Secrets:
   - Never store encryption keys in code
   - Use AWS Secrets Manager for all secrets (DB password, API keys, JWT signing keys)
   - Rotate secrets every 90 days
   - Automated rotation via Lambda
```

### 4.2 Encryption in Transit (API + Mobile)

**Requirement:** TLS 1.3 for all client-server communication

**Implementation:**

```
1. TLS 1.3 Enforcement:
   - HTTPS only (no HTTP fallback)
   - API Gateway (AWS or custom): Require TLS 1.3 minimum
   - Mobile app: Pin SSL certificates (prevent MITM attacks)
   - Certificate provider: Let's Encrypt (free, auto-renewal)

2. Certificate Pinning (Mobile):
   - iOS: Use NSPinningDelegate
   - Android: Use Network Security Configuration
   - Update pins when certificate rotates (biannually)

3. API Gateway Configuration:
   - Require TLS 1.3
   - Disable older protocols (TLS 1.0, 1.1, 1.2 deprecated)
   - HSTS header: Strict-Transport-Security: max-age=31536000
   - CSP header: Content-Security-Policy (prevent XSS)

4. Load Balancer:
   - Termination at ALB (Application Load Balancer)
   - Certificate managed by AWS Certificate Manager (auto-renewal)
```

### 4.3 Authentication & Authorization

**Requirement:** OAuth 2.0 or JWT + refresh token model (recommend JWT)

**Implementation:**

```
1. User Registration & Login:
   POST /auth/register
     Input: email, password (plaintext), timezone, diabetes_type
     Process:
       - Validate email format + password strength (≥12 chars, mixed case, number, symbol)
       - Hash password: bcrypt (cost=12) or Argon2
       - Create user record in database
       - Send verification email (link expires in 24h)
     Response: { verified: false, email_sent: true }

   POST /auth/login
     Input: email, password
     Process:
       - Fetch user from DB
       - Verify password hash
       - Generate JWT access token + refresh token
       - Log login attempt (audit trail)
     Response: { access_token, refresh_token, expires_in: 900s }

2. JWT Token Format:
   Header:
     { "alg": "HS256", "typ": "JWT" }
   
   Payload:
     { 
       "sub": "user-uuid-123",
       "email": "user@example.com",
       "iat": 1234567890,
       "exp": 1234568790,     // 15 minutes from now
       "aud": "diabeticai-api"
     }
   
   Signature: HMAC-SHA256(header.payload, secret_key)

3. Refresh Token:
   - Separate token, longer lifetime (7 days)
   - Issued only with refresh_token flow
   - One-time use: after refresh, both tokens invalidated, new pair issued
   - Stored in secure HTTP-only cookie (not localStorage)

4. Session Management:
   - Access token valid for 15 minutes
   - Refresh token valid for 7 days
   - If refresh token expires: User must log in again
   - On logout: Invalidate both tokens (add to revocation list)
   - Token revocation list: In-memory cache (Redis) or database

5. Rate Limiting (Authentication):
   - Max 5 failed login attempts per email per hour
   - Lockout: 30-minute account freeze after 5 failures
   - Alert user: Email notification on repeated failures
   - Admin override: Allow Ops to unlock account

6. Multi-Factor Authentication (MFA):
   - Phase 1: Optional (via TOTP app, e.g., Authy)
   - Phase 2: Mandatory for all users
   - Backup codes: User receives 10 one-time codes (store securely)
```

### 4.4 Password Policy

**Minimum requirements (Phase 1 MVP):**

```
1. Length: ≥12 characters
2. Complexity: Require 3 of 4:
   - Uppercase letters (A-Z)
   - Lowercase letters (a-z)
   - Numbers (0-9)
   - Symbols (!@#$%^&*)
3. No dictionary words (check against common password list)
4. Cannot be same as previous 5 passwords
5. Expiration: None (Phase 1); optional change reminders every 90 days
6. Hashing: bcrypt (cost=12) or Argon2 (recommended)
```

### 4.5 API Rate Limiting & Abuse Prevention

**Rate limits (per user, per minute):**

```
1. General API endpoints: 100 requests/min
2. Authentication endpoints: 10 requests/min
3. Data export (CSV download): 5 requests/min (resource-intensive)
4. File upload: 2 requests/min

Implementation:
- Use Redis (in-memory) to track request counts per user_id
- Implement sliding window algorithm
- Return 429 status + Retry-After header when exceeded
- Log rate limit violations (audit trail)
- Admin: Whitelist/blacklist users for rate limiting

Example Response (Rate Limited):
  HTTP/1.1 429 Too Many Requests
  Retry-After: 60
  X-RateLimit-Limit: 100
  X-RateLimit-Remaining: 0
  X-RateLimit-Reset: 1711000000
```

### 4.6 CORS Policy

**Allowed origins (Phase 1 MVP):**

```
1. Mobile app (iOS, Android):
   - No CORS needed (mobile uses native HTTP)
   - Validate Origin header server-side

2. Web dashboard (future):
   - Specific domain only: https://dashboard.diabeticai.com
   - No wildcard origins
   - No credentials unless same-site

3. Third-party integrations:
   - Whitelist partners explicitly (e.g., doctor portal)
   - Use API keys (not browser credentials)

Implementation:
  Access-Control-Allow-Origin: https://dashboard.diabeticai.com
  Access-Control-Allow-Methods: GET, POST, PUT, DELETE
  Access-Control-Allow-Headers: Authorization, Content-Type
  Access-Control-Allow-Credentials: false (unless needed)
  Access-Control-Max-Age: 86400 (24 hours for preflight caching)
```

### 4.7 SQL Injection Prevention

**Implementation:**

```
1. Parameterized Queries (mandatory):
   
   ❌ NEVER:
     query = `SELECT * FROM glucose WHERE user_id = ${userId}`
   
   ✅ ALWAYS:
     query = `SELECT * FROM glucose WHERE user_id = $1`
     db.query(query, [userId])
   
   Library examples:
   - Node.js: pg.query() with parameterized $1, $2, etc.
   - Python: psycopg2 with %s placeholders
   - Go: database/sql with ? placeholders

2. ORM Usage (optional but helpful):
   - TypeORM, Sequelize, SQLAlchemy auto-parameterize queries
   - Still review generated SQL in code review

3. Input Validation:
   - Whitelist expected input types (e.g., glucose must be integer 0–600)
   - Reject unexpected data before query execution
   - Log suspicious inputs (audit trail)

4. Stored Procedures:
   - Avoid if possible (harder to audit)
   - If used: Also parameterize procedure arguments
```

### 4.8 Input Validation & Data Type Checks

**Example validation rules (MVP Engineer implements):**

```
1. Glucose Reading:
   - Type: Float
   - Range: 0–600 mg/dL (or mmol/L if international)
   - Decimal places: Max 1
   - Reject: Negative, NaN, >600, text input

2. Insulin Dose:
   - Type: Float
   - Range: 0–100 units
   - Reject: Negative, >100, text input

3. Food Entry:
   - Description: String, max 200 chars (prevent database explosion)
   - Carbs: Float, 0–500g
   - Glycemic Index: Integer, 0–100 (optional)

4. Email:
   - Format: RFC 5322 compliant
   - Max length: 254 chars
   - Reject: Obvious typos (e.g., user@localhost)

5. Password:
   - As defined in Section 4.4

Implementation (Node.js example):
  const Joi = require('joi');
  
  const glucoseSchema = Joi.object({
    value: Joi.number().min(0).max(600).required(),
    timestamp: Joi.date().iso().required(),
  });
  
  try {
    const { error, value } = glucoseSchema.validate(req.body);
    if (error) throw error;
    // Process validated data
  } catch (err) {
    res.status(400).json({ error: 'Invalid input' });
  }
```

### 4.9 CSRF Protection (if applicable)

**CSRF (Cross-Site Request Forgery):**

For mobile app: Not applicable (native app, not browser-based).
For future web dashboard: Implement CSRF tokens.

```
1. Token Generation:
   - On login, server generates CSRF token (random, 32+ bytes)
   - Token stored in HTTP-only cookie + session

2. Token Validation:
   - For any state-changing request (POST, PUT, DELETE):
     - Require X-CSRF-Token header (from frontend)
     - Server compares header token vs. cookie token
     - If mismatch: Reject with 403 Forbidden

3. Implementation:
   - Library: Express.js → csrf middleware
   - Library: Django → built-in CSRF middleware
   - Custom: Generate + validate manually if needed
```

### 4.10 Secrets Management

**Phase 1 Implementation:**

```
1. Never Hardcode Secrets:
   ❌ const dbPassword = "super-secret-123"  // NEVER
   ✅ const dbPassword = process.env.DB_PASSWORD  // from AWS Secrets

2. Use AWS Secrets Manager:
   - Store: Database password, JWT signing key, API tokens (Dexcom, etc.)
   - Rotation: Automated (30–90 days)
   - Access Control: IAM policies (only app server can read)
   - Versioning: Automatic; old versions retained for rollback

3. Environment Variables:
   - Phase 1: Use .env file (LOCAL ONLY, never in Git)
   - .gitignore: Add .env to prevent accidental commit
   - Production: Inject via CI/CD or Secrets Manager

4. .env Template (LOCAL ONLY):
   DATABASE_URL=postgresql://user:pass@host/db
   JWT_SECRET=your-secret-key-here
   DEXCOM_API_KEY=...
   AWS_ACCESS_KEY_ID=...
   AWS_SECRET_ACCESS_KEY=...

5. CI/CD Integration:
   - GitHub Actions, GitLab CI, CircleCI: Load secrets from Secrets Manager
   - Never log secrets in CI output
   - Rotate CI/CD credentials every 6 months

6. Key Rotation:
   - Database password: Every 90 days (automated)
   - JWT signing key: Every 90 days (with multi-version support during rotation)
   - API tokens: Every 60 days

7. Audit & Monitoring:
   - Log all secret access (not the value, just the access event)
   - Alert on failed secret fetch (may indicate misconfiguration)
   - Alert on unusual access patterns (anomaly detection)
```

---

## 5. Security Requirements Spec (for MVP Engineer)

### 5.1 Security.md Document (to be drafted by Ops + handed to MVP Engineer)

Create `workspace/docs/ops-lead/security.md` with detailed implementation requirements:

```markdown
# SECURITY.md — Diabetic AI Phase 1

## Overview
This document specifies security requirements for MVP Engineer to implement.
Owner: Ops Lead | Review: CEO | Implementation: MVP Engineer

## 1. API Authentication
- Endpoint: POST /auth/login, /auth/register
- Token format: JWT (HS256 or RS256)
- Token lifetime: 15 min (access), 7 days (refresh)
- Refresh flow: POST /auth/refresh (returns new access + refresh token)
- Session invalidation: DELETE /auth/logout (add token to revocation list)

## 2. HTTPS/TLS
- Minimum: TLS 1.3
- Certificate: Let's Encrypt (auto-renew)
- HSTS: Strict-Transport-Security: max-age=31536000; includeSubDomains
- CSP: Content-Security-Policy: default-src 'self'; script-src 'self'

## 3. Rate Limiting
- General API: 100 requests/min per user
- Auth endpoints: 10 requests/min per IP + email
- Lockout: 30 min after 5 failed login attempts
- Implementation: Redis (in-memory) or DynamoDB

## 4. CORS Policy
- Allowed origins: https://dashboard.diabeticai.com (if exists), mobile via native stack
- Methods: GET, POST, PUT, DELETE
- Headers: Authorization, Content-Type
- Credentials: false (unless explicitly needed)

## 5. SQL Injection Prevention
- All queries: Parameterized (e.g., pg.query(sql, [params]))
- ORM: TypeORM or equivalent (auto-parameterizes)
- Input validation: Whitelist expected types/ranges
- Code review: Security team reviews all SQL queries

## 6. Input Validation
- Glucose: 0–600 mg/dL, float, 1 decimal place
- Insulin: 0–100 units, float
- Email: RFC 5322, max 254 chars
- Password: ≥12 chars, mixed complexity (see Section 4.4)
- Strings: Max field lengths (food description: 200 chars)
- Library: Joi, Yup, or similar

## 7. CSRF Protection
- For web dashboard: CSRF tokens on state-changing requests
- For mobile: Not applicable (native, no same-origin issue)

## 8. Secrets Management
- Database credentials: AWS Secrets Manager (not .env in prod)
- JWT signing key: AWS Secrets Manager
- API keys (Dexcom, etc.): AWS Secrets Manager
- Rotation: Automated every 90 days
- Audit: Log all secret access (not values)

## 9. Data Encryption
- At rest: AES-256 via AWS KMS (on RDS)
- In transit: TLS 1.3
- Backup: Encrypted snapshots, test restore monthly
- Key rotation: Annual (AWS KMS manages)

## 10. Audit Logging
- Log all data access: user_id, timestamp, action, resource, result
- Log all auth attempts: login, logout, token refresh
- Retention: 90 days (Phase 1), 6 years (Phase 3 HIPAA)
- Immutable storage: Write-once, read-only access for admins
- Do not log: Passwords, tokens, sensitive data

## 11. Incident Response
- Definition: Unauthorized access, data breach, DDoS, malware
- Discovery timeline: <1 hour from first alert
- Reporting: CEO + Legal + Ops Lead (within 2 hours of discovery)
- User notification: <72 hours (GDPR requirement)
- Documentation: Incident log, root cause analysis, mitigation steps

## 12. Testing & Validation
- Security tests: OWASP Top 10 coverage (SQL injection, XSS, CSRF, etc.)
- Penetration testing: Phase 2 (if budget permits)
- Code review: Security-focused review before merge to main
- Dependency scanning: npm audit, pip audit weekly
- Static analysis: SonarQube or similar (optional)
```

### 5.2 API Endpoint Specifications

Create `workspace/docs/ops-lead/API-SECURITY.md` with endpoint-by-endpoint security requirements:

```markdown
# API SECURITY SPECIFICATION

## Authentication Endpoints

### POST /auth/register
- Body: { email, password, timezone, diabetes_type }
- Security: 
  - Rate limit: 5 requests/min per IP
  - Password strength check: ≥12 chars, mixed case + number + symbol
  - Hash: bcrypt (cost=12) or Argon2
  - Verification email sent (link expires 24h)
- Response: { verified: false, email_sent: true }
- Errors: 400 (invalid input), 409 (email exists), 429 (rate limited)

### POST /auth/login
- Body: { email, password }
- Security:
  - Rate limit: 10 requests/min per email
  - Account lockout: 30 min after 5 failures
  - Logs: timestamp, email, IP, success/failure
  - Response time: Constant (prevent timing attacks)
- Response: { access_token, refresh_token, expires_in: 900 }
- Errors: 401 (invalid credentials), 429 (rate limited), 423 (account locked)

### POST /auth/refresh
- Headers: { Authorization: "Bearer <refresh_token>" }
- Security:
  - Refresh token one-time use: Invalidate old pair, issue new pair
  - Rate limit: 30 requests/min per user
- Response: { access_token, refresh_token }
- Errors: 401 (invalid token), 429 (rate limited)

### DELETE /auth/logout
- Headers: { Authorization: "Bearer <access_token>" }
- Security:
  - Adds access_token to revocation list (Redis, 24h expiry)
  - Invalidates associated refresh_token
- Response: { success: true }
- Errors: 401 (invalid token)

## Data Endpoints (All require Authorization header)

### POST /glucose/log
- Headers: { Authorization: "Bearer <access_token>", Content-Type: "application/json" }
- Body: { value: 120, timestamp: "2026-03-18T10:30:00Z", source: "cgm" | "manual" }
- Security:
  - Validate: value (0–600), timestamp (not in future), source enum
  - Rate limit: 100 requests/min
  - Encrypt: value stored as AES-256 ciphertext
  - Audit: Log userId, timestamp, action, success
- Response: { id, value, timestamp, created_at }
- Errors: 400 (invalid data), 401 (unauthorized), 429 (rate limited)

### GET /glucose?start=YYYY-MM-DD&end=YYYY-MM-DD
- Query: start (required), end (optional, defaults to now)
- Security:
  - Validate date range: max 90 days (prevent huge exports)
  - Rate limit: 100 requests/min
  - Return only user's own data (filter by user_id from token)
  - Audit: Log access
- Response: [ { id, value, timestamp, source }, ... ]
- Errors: 400 (invalid date), 401 (unauthorized), 429 (rate limited)

### GET /profile
- Security:
  - Return only user's own profile (filter by user_id from token)
  - Rate limit: 100 requests/min
- Response: { id, email, timezone, diabetes_type, created_at, cgm_brand, ... }
- Errors: 401 (unauthorized)

### PUT /profile
- Body: { timezone, cgm_brand, insulin_regimen, ... }
- Security:
  - Whitelist updatable fields (don't allow user_id, email, password update here)
  - Validate input types/ranges
  - Rate limit: 100 requests/min
  - Audit: Log changes
- Response: { success: true, updated_fields: [...] }
- Errors: 400 (invalid data), 401 (unauthorized)

### POST /profile/change-password
- Body: { current_password, new_password }
- Security:
  - Verify current_password (bcrypt compare)
  - New password meets requirements (Section 4.4)
  - Invalidate all existing tokens (force re-login on other devices)
  - Rate limit: 5 requests/min
  - Audit: Log password change
- Response: { success: true, message: "Password updated" }
- Errors: 401 (wrong current password), 400 (weak new password)

### GET /data/export?format=csv
- Query: format (csv, json)
- Security:
  - Rate limit: 5 requests/min (resource-intensive)
  - Export all user data: profile, glucose, insulin, food, activity, sleep
  - Filename: diabetes-export-YYYY-MM-DD.csv (no user identifiers in filename)
  - Audit: Log export request
  - Response: File download (Content-Type: text/csv or application/json)
- Errors: 401 (unauthorized), 429 (rate limited)

### DELETE /account
- Body: { password, confirm: true }
- Security:
  - Verify password (prevent accidental deletion)
  - Cascade delete: All user data, sessions, audit logs (except legal hold)
  - Rate limit: 1 request/min (prevent abuse)
  - Audit: Log deletion request (store in legal hold table)
  - Timeline: Complete deletion within 30 days
- Response: { success: true, message: "Account and all data deleted" }
- Errors: 401 (wrong password), 400 (confirm flag missing)

## Admin Endpoints (Ops Lead only)

### GET /admin/audit-log?user_id=xxx&days=30
- Headers: { Authorization: "Bearer <admin_token>" }
- Security:
  - Require special "admin" scope on JWT
  - Rate limit: 100 requests/min
  - Log: Who accessed the audit log (audit of audits)
- Response: [ { timestamp, user_id, action, resource, result }, ... ]
- Errors: 401 (unauthorized), 403 (insufficient privileges)

### POST /admin/unlock-user
- Body: { email, reason: "account_locked" }
- Security:
  - Require admin scope
  - Rate limit: 10 requests/min
  - Audit: Log unlock action, admin user, reason
- Response: { success: true, user_id, email }
- Errors: 401 (unauthorized), 404 (user not found)
```

---

## 6. Legal Templates & Disclaimers

### 6.1 Terms of Service (Draft)

```
DIABETIC AI — TERMS OF SERVICE
Version 1.0 | Effective: [Date]

1. ACCEPTANCE OF TERMS
By creating an account and using Diabetic AI, you agree to these terms. 
If you do not agree, do not use the app.

2. SERVICE DESCRIPTION
Diabetic AI is a mobile application for logging and analyzing personal health data 
(glucose readings, insulin doses, food entries, activity, sleep).

The app provides INSIGHTS and OBSERVATIONS based on your data. It is NOT a medical device, 
medical diagnosis tool, or treatment recommendation system.

3. MEDICAL DISCLAIMER (CRITICAL)

⚠️ NOT MEDICAL ADVICE
Diabetic AI is NOT a substitute for professional medical care. 
The app provides educational insights only.

- You are solely responsible for all medical decisions
- Always consult your healthcare provider before changing insulin, diet, or medication
- If you experience a medical emergency, seek immediate medical attention
- Diabetic AI cannot diagnose, predict, or treat any medical condition
- Use this app as a personal learning tool and diary supplement

4. USER RESPONSIBILITIES
You agree to:
- Use the app only for your own diabetes management
- Not share your account credentials
- Not attempt to hack, reverse-engineer, or abuse the app
- Provide accurate health data (we are not liable for inaccurate input)
- Not use the app for any illegal or harmful purpose

5. NO WARRANTY
Diabetic AI is provided "AS IS" without warranty of any kind, express or implied:
- We do not guarantee accuracy of insights or predictions
- We do not guarantee uptime or availability
- We do not guarantee data integrity (though we use industry-standard safeguards)
- We do not guarantee the app will solve any health problems

6. LIMITATION OF LIABILITY
TO THE FULLEST EXTENT PERMITTED BY LAW:
- Diabetic AI's liability is limited to the amount you paid for the app (if any)
- We are NOT liable for indirect, incidental, special, or consequential damages
- We are NOT liable for any health outcomes, decisions, or consequences arising from app use
- We are NOT liable for data loss, unauthorized access, or service interruption 
  (unless caused by our gross negligence)

7. INDEMNIFICATION
You agree to indemnify and hold harmless Diabetic AI, its owners, employees, and agents 
from any claims, damages, or losses arising from:
- Your use of the app
- Your violation of these terms
- Your infringement of third-party rights
- Any health decisions you make based on (or influenced by) the app

[This section must be reviewed by legal counsel before launch]

8. PRIVACY
See our Privacy Policy for data handling, retention, and your rights.

9. ACCOUNT TERMINATION
We may terminate your account if:
- You violate these terms
- You engage in fraudulent or illegal activity
- You exceed resource limits or abuse the service

10. CHANGES TO TERMS
We may update these terms at any time. Continued use of the app constitutes acceptance.

11. GOVERNING LAW
These terms are governed by [UK / California / Other] law.

12. CONTACT
Questions? Email: legal@diabeticai.com

LAST UPDATED: [Date]
```

### 6.2 Privacy Policy (Already drafted in Section 2.2)

Use the draft from Section 2.2 above.

### 6.3 Data Processing Agreement (Already drafted in Section 2.3)

Use the draft from Section 2.3 above.

### 6.4 Liability Waiver (Additional to ToS)

```
LIABILITY & RISK ACKNOWLEDGMENT

By using Diabetic AI, you acknowledge and accept the following risks:

1. HEALTH RISKS
- The app is not a medical device and does not provide medical advice
- Relying solely on the app for diabetes management may lead to harm
- You must consult a healthcare provider for all medical decisions
- Missed low blood sugar alerts, missed high blood sugar predictions, or 
  incorrect recommendations could result in serious health consequences

2. DATA RISKS
- While we encrypt your data, no system is 100% secure
- Your glucose, insulin, and health data could be accessed by unauthorized parties 
  in the event of a breach
- You are responsible for keeping your password secure
- You accept the risk of data breach as a condition of using the app

3. SERVICE RISKS
- The app may have bugs, errors, or inaccuracies
- The app may be unavailable due to server outages, maintenance, or unforeseen events
- Your data may be lost or corrupted
- You assume all risks of service interruption

4. ASSUMPTION OF RISK
By using Diabetic AI, you assume all risks associated with diabetes management 
and acknowledge that you have consulted with a healthcare professional before using this app.

[This waiver must be reviewed by legal counsel and may require specific legal language 
depending on jurisdiction]
```

---

## 7. Incident Response & Breach Playbook

### 7.1 Security Incident Definition

**What triggers an incident:**

| Incident Type | Severity | Response Time | Examples |
|---------------|----------|----------------|----------|
| **Data Breach** | Critical | Immediate (1h) | Unauthorized access to glucose data, user credentials exposed |
| **Service Outage** | High | 30 min | API down, database unavailable, CDN failure |
| **Malware/Intrusion** | Critical | Immediate (1h) | Malicious code deployed, server compromised, ransomware |
| **DDoS Attack** | Medium | 15 min | API flooded, service slow, availability impacted |
| **Unauthorized Access Attempt** | Medium | 4h | Failed login attacks, API key compromised (but not accessed) |
| **Data Integrity Issue** | Medium | 2h | Glucose readings corrupted, audit logs missing, data inconsistency |
| **Third-Party Breach** | Medium | 4h | AWS account compromised, sub-processor breach, partner attacked |

### 7.2 Incident Reporting Chain

**Escalation path (fastest to slowest):**

```
1. Discovery (Alert, automated monitoring, user report)
   ↓
2. Triage (Ops Lead or on-call engineer)
   - Verify incident is real (not false alarm)
   - Assess severity level (Critical/High/Medium/Low)
   - Decide if escalation needed
   ↓
3. Escalation (if Critical or High)
   - Notify CEO immediately (call, not email)
   - Notify Legal (if data breach)
   - Notify Security team (if available)
   ↓
4. Investigation
   - Isolate affected systems (if necessary)
   - Assess scope (how many users, how much data)
   - Document timeline (when discovered, when started)
   ↓
5. Mitigation
   - Stop ongoing attack/breach (e.g., revoke compromised credentials)
   - Patch vulnerability (if code issue)
   - Restore from backup (if data corruption)
   ↓
6. Notification
   - User notification (if GDPR breach: <72h; HIPAA: 60 days)
   - Regulatory notification (if required: ICO in UK, FDA if applicable)
   - Media/press (if >500 users affected or public interest)
   ↓
7. Post-Incident Review
   - Root cause analysis
   - Lessons learned
   - Corrective actions
   - Update incident playbook
```

**Emergency Contact List (to be filled in):**
- CEO: [Name, Phone, Email]
- Ops Lead: [Name, Phone, Email]
- Legal Counsel: [Name, Phone, Email]
- AWS Support: [Account ID, Support Plan Contact]
- Cyber Insurance: [Provider, Claim Contact]

### 7.3 Data Breach Playbook (GDPR 72-Hour Rule)

**GDPR Requirement:** Notify affected users within 72 hours of breach discovery (unless data is encrypted and key is not compromised).

**Timeline:**

```
Hour 0 (Breach Discovered)
  - Confirm breach is real (not false alarm)
  - Alert CEO, Legal, Ops Lead (via phone/SMS, not email)
  - Document: Time discovered, what was accessed, how many users

Hour 0–1 (Investigation)
  - Isolate affected systems (if active breach, shut down access)
  - Check audit logs: Which users/records were accessed
  - Assess: Was data encrypted? Was key compromised? (determines notification timeline)
    - If encrypted + key not compromised: No immediate notification required (data not readable)
    - If unencrypted OR key compromised: Must notify within 72h
  - Estimate: Number of affected users, severity of exposure

Hour 1–4 (Mitigation)
  - Stop ongoing breach (revoke access, patch vulnerability, reset passwords)
  - Secure evidence (don't modify audit logs; preserve for investigation)
  - Prepare breach notification template (draft, not send yet)
  - Consult legal counsel on notification language & regulatory obligations

Hour 4–24 (Notification Preparation)
  - Finalize notification text (with legal review)
  - Prepare communication channels: Email, in-app notification, SMS (if critical)
  - Prepare FAQ for users
  - Notify regulatory body (ICO in UK) at same time as users (if required)
  - Prepare statement for press/media (if breach is public)

Hour 24–48 (Send Notifications)
  - Send user notifications (email primary, SMS for critical)
  - Notification must include:
    - What happened (plain language, not jargon)
    - What data was exposed (glucose readings, insulin records, etc.)
    - Timeline (when occurred, when discovered)
    - What we're doing about it (mitigation steps)
    - What users should do (change password, monitor for fraud)
    - Contact info (support@, privacy@)
    - Regulatory body contact (ICO in UK: ico.org.uk)
  - Post-incident update on website/app

Hour 48–72 (Regulatory Notification)
  - If breach was not encrypted data:
    - Notify ICO (UK Information Commissioner's Office) within 72h
    - File formal breach notification with relevant authority
  - If USA customers (future): Notify state AGs + individuals (HIPAA: 60 days)

Day 3–30 (Investigation & Remediation)
  - Conduct full root cause analysis
  - Identify all affected records (recheck audit logs)
  - Implement technical fixes (patch, update, remediate)
  - Offer affected users free credit monitoring or cyber insurance (if serious)
  - Regular updates to affected users: "Here's what we've done so far"

Day 30+ (Lessons Learned)
  - Incident post-mortem (what went wrong, why, how to prevent)
  - Update security processes/policies
  - File cyber insurance claim (if applicable)
  - Share learnings with team (culture of continuous improvement)
```

### 7.4 Incident Log Template

**Store in immutable location (S3, append-only database):**

```
IncidentLog {
  id: UUID
  date_discovered: ISO 8601
  date_reported: ISO 8601
  type: "data_breach" | "outage" | "malware" | "ddos" | "unauthorized_access" | "data_integrity" | "third_party"
  severity: "critical" | "high" | "medium" | "low"
  
  description: String (brief summary)
  affected_users_count: Integer
  affected_data_types: ["glucose", "insulin", "user_profile"] (what was exposed)
  
  root_cause: String (what allowed the incident)
  timeline: String (minute-by-minute reconstruction)
  
  actions_taken: [
    { timestamp, action: String }
  ]
  
  mitigation_steps: String (what we did to stop it)
  preventive_measures: String (what we'll do to prevent recurrence)
  
  regulatory_notification: {
    required: Boolean
    body: String (e.g., ICO)
    notification_date: ISO 8601
    notification_method: "email" | "phone" | "form_submission"
  }
  
  user_notification: {
    sent_date: ISO 8601
    affected_users_count: Integer
    notification_text: String
    response_count: Integer (support tickets, inquiries)
  }
  
  status: "open" | "investigating" | "mitigated" | "closed"
  status_updated: ISO 8601
  
  lessons_learned: String
  improvements_implemented: [String]
  
  reviewer: String (CEO or Legal signature)
  review_date: ISO 8601
}
```

---

## 8. Operations Playbook (MVP Phase)

### 8.1 Deployment Safety

**Phase 1 (MVP):** Single-region, simple deployment to AWS

```
Deployment Pipeline:
  Local (dev) → Staging (AWS EC2) → Production (AWS EC2)

1. Code Changes
   - Developer creates feature branch
   - Submits pull request (must pass security + functional tests)
   - Code review: Minimum 1 approval (peer + Ops Lead for security changes)
   - Tests: Unit (90%+ coverage), integration, security (OWASP Top 10 check)

2. Staging Deployment
   - Automated via GitHub Actions / GitLab CI
   - Deploy to staging environment (identical to prod)
   - Run smoke tests: API health, DB connectivity, basic logging
   - Manual QA: Functional testing by team member
   - Timeline: 15 min

3. Production Deployment
   - Automated via CI/CD pipeline (no manual command-line deploys)
   - Requires approval from CEO or Ops Lead
   - Blue-green deployment (new version runs alongside old)
   - Health check: Verify new version is healthy
   - If healthy: Route traffic to new version
   - If unhealthy: Automatic rollback to previous version
   - Timeline: 10 min (deployment) + 5 min (validation)

4. Rollback Plan
   - If production is unhealthy:
     - Automatic rollback to previous working version (within 2 min)
     - Alert CEO + Ops Lead
     - Investigation begins immediately
   - No manual rollback required in normal cases
   - Docs: Rollback procedure stored in runbook

5. Deployment Window
   - Preferred: Tuesday–Thursday, 9am–12pm GMT (low-traffic time)
   - No deployments: Fri 5pm–Mon 9am (minimizes on-call incidents)
   - Exception: Critical security patches (deploy ASAP, any time)

6. Git Practices
   - Main branch: Always deployable (must pass all tests)
   - Feature branches: Prefix with task ID (e.g., TASK-SEC-001-tls-upgrade)
   - Merge: Squash commits (clean history)
   - Tags: Version numbers follow Semantic Versioning (v1.0.0)

7. Secrets Handling
   - Secrets NEVER in git
   - .env file: .gitignore (local only)
   - Production secrets: AWS Secrets Manager (injected at runtime)
   - Rotation: Automated (30–90 days)

Configuration Management:
  - Infrastructure as Code (Terraform or CloudFormation)
  - Version control: All IaC in git
  - Docs: Updated when infrastructure changes
```

### 8.2 Monitoring & Alerting

**Phase 1 Monitoring Stack:**

```
Monitoring Tools:
  - Logging: CloudWatch Logs (AWS) or ELK Stack (self-hosted)
  - Metrics: CloudWatch Metrics or Prometheus
  - Alerting: CloudWatch Alarms or PagerDuty
  - Uptime: Statuspage.io or similar
  - Health checks: Synthetic tests (ping API every 5 min)

Key Metrics to Monitor:
  1. API Response Time
     - Target: <200ms (p95)
     - Alert threshold: >500ms
     - Dashboard: Track by endpoint (auth, glucose, profile)

  2. Error Rate
     - Target: <0.5%
     - Alert threshold: >2%
     - Dashboard: By error type (4xx client, 5xx server)

  3. Database Performance
     - Connection pool usage (alert if >80%)
     - Query latency (target <50ms, alert >500ms)
     - Disk usage (alert if >80%)
     - Backup status (alert if backup failed)

  4. Infrastructure
     - CPU usage (alert if >70%)
     - Memory usage (alert if >85%)
     - Disk space (alert if >85%)
     - Network I/O (detect DDoS: alert if spike >10x normal)

  5. Auth & Security
     - Failed login attempts (alert if >10 per minute per email)
     - Token refresh failures (alert if >5%)
     - Rate limit violations (log for analysis)
     - Suspicious API usage (monitor for scraping patterns)

  6. Data Quality
     - Data ingestion latency (CGM sync delay, alert if >10 min)
     - Glucose readings validation errors (track invalid inputs)
     - Audit log completeness (verify all actions logged)

Alerting Channels:
  - Critical (P1): Phone call + email + Slack
    - Example: API down, database unavailable, data breach detected
  - High (P2): Email + Slack
    - Example: Error rate >5%, response time >1s
  - Medium (P3): Slack only
    - Example: Disk usage >80%, backup delayed

Example Alert Rule (CloudWatch):
  Metric: APIErrorRate
  Threshold: >2%
  Evaluation: Over 5 minutes
  Action: Send to SNS → trigger PagerDuty → on-call engineer alerted

Runbook Link:
  Each alert includes link to runbook (e.g., "API Down? See ops/runbooks/api-down.md")
```

### 8.3 Database Backups & Disaster Recovery

**Phase 1 Backup Strategy:**

```
RDS Automated Backups:
  - Frequency: Daily (automated, no manual intervention)
  - Retention: 30 days (Phase 1); 90 days (Phase 2)
  - Location: AWS-managed (multi-AZ)
  - Encryption: AES-256 (same CMK as production)

Manual Snapshots:
  - Frequency: Weekly (Friday 6pm UTC, low-traffic time)
  - Retention: 3 months (1 recent, 1 last week, 1 last month)
  - Naming: diabetic-ai-backup-YYYY-MM-DD
  - Location: Tagged and organized in AWS

Recovery Procedures:
  1. Point-in-Time Recovery (if <30 days old)
     - Restore to new RDS instance (takes 5–10 min)
     - Verify integrity: Run queries, check data counts
     - Switch app traffic to restored instance (in-place failover)
     - Test rollback: Can we revert if restored instance is bad?

  2. Snapshot Recovery (if >30 days old)
     - Create new RDS instance from snapshot
     - Update security groups, parameters
     - Test connectivity, integrity
     - Switch app traffic

  3. Cross-Region Recovery (disaster recovery)
     - Maintain read replica in different AWS region (optional, Phase 2)
     - In case of region-wide outage: Promote read replica to standalone DB
     - Failover time: 5–10 min
     - Data loss: <5 min (async replication lag)

Monthly Restore Testing:
  - First Friday of month: Restore backup to staging DB
  - Verify all data is present: Run integrity checks
  - Verify app can connect: Deploy app against restored DB
  - Document: Restore time, any issues, learnings
  - If restore fails: Escalate immediately, fix backup process

Backup Monitoring:
  - Alert if backup fails
  - Alert if backup size anomaly (sudden 10x increase → possible data corruption)
  - Alert if backup age >36 hours (something's wrong)
```

### 8.4 Scaling & Capacity Planning

**Phase 1 (MVP):**

```
Expected User Growth (Estimate):
  - Week 1–4: 5–10 pilot users (internal + close friends)
  - Week 5–8: 50–100 users (pilot expansion)
  - Month 3–6: 500–1,000 users (if successful)
  - Month 12: 5,000–10,000 users (target)

Resource Allocation (Phase 1 MVP):
  - API Server: 2x EC2 t3.medium instances (redundancy)
  - Database: RDS db.t3.small (single-AZ, sufficient for <10k users)
  - Storage: 100 GB PostgreSQL (grows ~50 MB/1000 users)
  - CDN: CloudFront for static assets (images, JS bundles)

Scaling Triggers (When to resize):
  - CPU >70% for 5+ min: Add API instance
  - Database CPU >60% for 5+ min: Upgrade to larger instance type
  - Database storage >70%: Increase allocated storage
  - API response time >500ms: Investigate (often DB latency), consider caching

Phase 2 Scaling (if needed):
  - Auto-scaling groups: Spin up/down API instances based on load
  - Read replicas: Distribute read traffic across multiple DB instances
  - Caching layer: Redis for session tokens, frequently-accessed profiles
  - Load balancer: Distribute traffic across API instances
  - CDN improvement: Serve mobile app binary from CDN

Cost Monitoring:
  - AWS spend: Monitor weekly (set budget alert at $500/month Phase 1)
  - Database costs: Dominant expense (RDS + backups)
  - Data transfer: Minimize cross-region/cross-AZ traffic
  - Unused resources: Clean up old snapshots, instances (monthly audit)
```

### 8.5 Support Escalation Procedure

**Phase 1 (MVP):**

```
Support Channels:
  - Email: support@diabeticai.com (reply within 24h)
  - In-app: Support chat (beta, Phase 2)
  - Twitter/Social: @diabeticai (monitored, Phase 2)

Triage (Support Agent or CEO):
  - Categorize: Bug, feature request, account issue, other
  - Assess urgency: Critical (health & safety), high (data loss), medium (feature), low (UI)

Escalation Path:
  - Critical (health/safety): Notify CEO immediately
    - Example: "App said I had high blood sugar but I didn't"
    - Response: User calls doctor immediately; we investigate
    - Timeline: <2h response time
  
  - High (data loss, account locked): Notify Ops Lead
    - Example: "I can't log in" or "My glucose history disappeared"
    - Timeline: <4h response time
    - Action: Check audit logs, verify data, unlock account or restore from backup
  
  - Medium (app bug): Notify MVP Engineer
    - Example: "The insights page shows old data"
    - Timeline: <24h response time
    - Action: Reproduce, file bug ticket, prioritize in next sprint
  
  - Low (feature request): Backlog
    - Timeline: Quarterly review
    - Action: Collect feedback, consider for future sprint

Security Escalation:
  - If user reports potential security issue: Notify Ops Lead immediately
    - Example: "I saw another user's glucose data"
    - Response: Isolate issue, check if real, notify affected user if breach
    - Timeline: <1h

Escalation Tracking:
  - Maintain ticket system (Jira, Linear, Asana)
  - Track: Issue, category, assignee, status, resolution
  - SLA: Meet response time targets (track in dashboard)

Response Template (for email):
  Subject: Re: Your support request

  Hi [User],

  Thank you for contacting us. We received your support request about [issue].

  Our team is looking into this and will follow up within [24h / 4h / 2h] with an update.

  In the meantime, if this is a critical health issue, please consult your healthcare provider 
  or call emergency services if needed.

  Best regards,
  Diabetic AI Support
```

### 8.6 Security Escalation

**Who to notify & when:**

```
Internal Security Issues (Bug, Misconfiguration):
  - Discovery: Ops Lead
  - Investigation: MVP Engineer
  - Notification: CEO (if data breach likely)
  - Timeline: Patch within 24h (critical), 1 week (high), 1 month (medium)

External Security Issues (Report from User or Security Researcher):
  - Email: security@diabeticai.com (monitored by Ops Lead)
  - Responsible Disclosure: Acknowledge receipt within 48h
  - Investigation: Ops Lead + MVP Engineer (48h)
  - Fix & Test: 1–2 weeks
  - Public Notification: Only if breach confirmed
  - Timeline: Responsible Disclosure Coordination Protocol (CDCP)

Examples of Security Issues:
  - SQL injection vulnerability in API
  - Weak encryption found in database
  - API endpoint allows unauthorized access
  - Malware detected in server
  - Credentials leaked on GitHub
  - Third-party service compromised (AWS, Dexcom, etc.)
```

### 8.7 Data Retention Policy

**Phase 1 MVP:**

```
Default Retention by Data Type:
  - Glucose readings: 90 days (user-configurable: 7 days to 2 years)
  - Insulin records: 90 days
  - Food entries: 90 days
  - Activity logs: 90 days
  - Sleep data: 90 days
  - User profile: Retained indefinitely (user can delete anytime)
  - Audit logs: 90 days (archived, legal hold for 2 years if incident)
  - Session tokens: 24 hours (after logout, revoked)

User Control:
  - Settings: User can adjust retention (delete old data automatically)
  - Export: User can download all data before deletion
  - Right to erasure: User can delete account + all data (30-day deletion window)

Compliance Notes:
  - GDPR: 90-day default is reasonable (not indefinite retention)
  - HIPAA Phase 3: Will need 6-year minimum (differs from GDPR)
  - Regulatory: Document retention policy in Privacy Policy

Implementation (MVP Engineer):
  - Cron job: Daily at 2am UTC, delete records older than 90 days
  - Backup: Preserve last backup before deletion (for recovery)
  - Audit: Log all deletions (user_id, records deleted, timestamp)
  - Verification: Manual audit monthly (check deletion is working)
```

---

## 9. Launch Checklist (Go/No-Go Decision — Week 8)

**All items must be complete before pilot launch (Week 8, early April):**

### 9.1 Security Checklist

- [ ] AES-256 encryption at rest (RDS)
- [ ] TLS 1.3 enforcement (no fallback to older versions)
- [ ] OAuth 2.0 / JWT authentication implemented
- [ ] Rate limiting (100 req/min general, 10 req/min auth)
- [ ] SQL injection prevention (parameterized queries)
- [ ] Input validation (glucose, insulin, email, password)
- [ ] CORS policy configured
- [ ] Secrets management (AWS Secrets Manager, no hardcoded secrets)
- [ ] Audit logging (all data access logged)
- [ ] Certificate pinning (mobile app)
- [ ] Session invalidation (logout clears tokens)
- [ ] Security testing (OWASP Top 10 coverage)
- [ ] Dependency audit (npm audit, pip audit — no critical vulnerabilities)
- [ ] Code review (security-focused review done)
- [ ] Runbooks written (incident response, deployment, rollback)

### 9.2 Compliance Checklist

- [ ] Privacy Policy published + visible in app
- [ ] Medical Disclaimer visible (on launch screen, ToS, marketing)
- [ ] Terms of Service finalized + reviewed by legal
- [ ] GDPR consent flow implemented (user must opt-in before data collection)
- [ ] DPA template ready for pilot users to sign
- [ ] Data retention policy documented (90-day default)
- [ ] GDPR rights implemented (export CSV, delete account, rectify data)
- [ ] EU data residency verified (AWS Ireland or Frankfurt)
- [ ] Breach notification process documented
- [ ] Data Protection Officer contact published (privacy@)
- [ ] HIPAA design principles implemented (ready for Phase 3)
- [ ] Regulatory classification decision documented (not a device, Phase 1)
- [ ] No medical claims in app or marketing ("insights only", no "diagnose")
- [ ] Third-party API terms reviewed (Dexcom, Apple Health, AWS)

### 9.3 Legal Checklist

- [ ] Terms of Service approved by counsel
- [ ] Medical Disclaimer approved by counsel (or healthcare attorney)
- [ ] Privacy Policy approved by legal
- [ ] Liability waiver reviewed (or legal recommends against)
- [ ] Insurance: Cyber insurance policy in place (optional but recommended)
- [ ] Founder sign-off: Risk tolerance for regulatory pathway documented
- [ ] E-signature compliance (if terms require digital signature)
- [ ] Child safety (COPPA): If under-13 users possible, compliance implemented

### 9.4 Ops Checklist

- [ ] Monitoring + alerting in place (CloudWatch or equivalent)
- [ ] Backup schedule automated (daily automated, weekly manual snapshots)
- [ ] Restore testing completed (monthly practice restore successful)
- [ ] Rollback procedure documented + tested
- [ ] Incident response runbooks written
- [ ] On-call schedule established (who's on-call Week 1–8 pilot)
- [ ] Escalation contacts list populated
- [ ] Support email monitored (support@diabeticai.com)
- [ ] Security contact published (security@diabeticai.com)
- [ ] Infrastructure as Code version-controlled
- [ ] Cost monitoring set up (budget alerts)
- [ ] Data retention policy automated (cron job for deletions)
- [ ] Load testing performed (app handles 100 concurrent users)
- [ ] CDN configured (for static assets, fast content delivery)

### 9.5 Medical/Clinical Checklist

- [ ] No diagnostic claims in app or marketing
  - ❌ "Predict hypoglycemia" → ✅ "Based on patterns, low blood sugar typically follows..."
  - ❌ "Diagnose high blood sugar" → ✅ "Your data shows elevated readings typically after..."
- [ ] All insights labeled as observations ("Based on your data, we noticed...")
- [ ] Disclaimers visible for every insight/recommendation
- [ ] Medical emergency messaging: "If low blood sugar, check blood immediately; if high, follow your doctor's plan"
- [ ] Founder (Seb) review: As T1D user, validate no harmful recommendations
- [ ] No promises: App doesn't promise to improve A1C, reduce hypos, or any health outcome
- [ ] User responsibility: Clear that user makes all medical decisions

### 9.6 Data Quality & Testing

- [ ] Unit test coverage: >80% (security-critical code 100%)
- [ ] Integration tests: API ↔ Database ↔ Frontend
- [ ] Functional testing: Happy path (successful login, log glucose, view insights)
- [ ] Security testing: OWASP Top 10 checklist completed
- [ ] Load testing: 100 concurrent users, measure response times
- [ ] Mobile app testing: iOS + Android (if both shipped)
- [ ] CGM integration testing: Dexcom mock API, successful sync
- [ ] Data validation: Ensure glucose data is in expected range (0–600)
- [ ] Audit logging: Sample audit log entries verified
- [ ] Export functionality: CSV export tested + verified correct data

### 9.7 Launch Readiness Sign-Off

**Approval required from:**

- [ ] CEO: Product is ready for pilot
- [ ] MVP Engineer: Code is production-ready
- [ ] Ops Lead: Compliance, security, ops procedures done
- [ ] Founder: Risk tolerance + regulatory approach confirmed
- [ ] Legal Counsel (optional): T&S, Privacy Policy, Disclaimers approved

---

## 10. Key Dependencies & Blockers

### 10.1 External Dependencies

| Dependency | Owner | Impact | Due Date | Status |
|-----------|-------|--------|----------|--------|
| **Founder Risk Tolerance** | Founder | Affects legal language severity | Thu 20th | 🟡 In Progress |
| **Legal Review (ToS, Privacy)** | Legal Counsel | Blocks go-live if not approved | Thu 20th | 🔲 Not Started |
| **Pilot User Recruitment** | CEO | Needed for Week 3 launch | Wed 19th | 🟡 In Progress |
| **MVP Engineer Security Implementation** | MVP Eng | Blocks ops launch checklist | Fri 22nd | 🟡 In Progress |
| **AWS Account Setup** | Ops Lead | Blocks infrastructure deployment | Tue 18th | 🟡 In Progress |
| **Dexcom API Access** | CEO | Enables CGM integration testing | Fri 22nd | 🔲 Not Started |

### 10.2 Internal Blockers (Ops Lead can remove)

| Blocker | Current Status | Resolution | Timeline |
|---------|----------------|-----------|----------|
| Security.md not finalized | Not started | Draft & hand to MVP Eng | Wed 19th |
| DPA template not approved | Not started | Draft & submit to Legal | Thu 20th |
| Incident response procedures incomplete | Partial | Complete runbooks + templates | Fri 22nd |
| HIPAA BAA template not drafted | Not started | Draft for Phase 3 (informational) | Fri 22nd |

### 10.3 Escalation Criteria

**If any of these occur, escalate immediately:**

- Legal review blocks go-live with <1 week to deadline
- MVP Engineer cannot implement security spec within 2 days
- Founder does not provide risk tolerance decision by Thu 20th
- Cyber insurance not obtainable (investigate immediately)

---

## 11. Uncertainties & Questions for Founder

### 11.1 Risk Tolerance (CRITICAL — Due Thu 20th)

**Question 1: Regulatory Pathway Preference**

> Should Diabetic AI pursue an aggressive MVP approach (launch with strong disclaimers, minimal legal overhead, 8-week timeline) or a cautious approach (more legal review upfront, slower launch, 12-week timeline)?

**Implication:**
- **Aggressive:** Lighter legal language, faster to market, higher liability risk
- **Cautious:** Heavier legal review, slower to market, lower liability risk

**Recommendation:** Aggressive MVP + strong disclaimers is appropriate for Phase 1 non-device app. Cautious approach is overkill at this stage.

---

**Question 2: FDA/CE Marking Timeline (Phase 3)**

> Should Diabetic AI plan for FDA 510(k) SaMD submission (USA pathway) or CE Marking (EU pathway) or neither (stay as wellness app)?

**Implication:**
- **FDA 510(k):** 4–8 months, $100k–$500k, unlocks prescriber market
- **CE Marking:** 6–12 months, €50k–€200k, unlocks EU healthcare market
- **Stay wellness:** Indefinite disclaimers, simpler, DTC market only

**Recommendation:** Decision can wait until Phase 2 (18 months out), but Phase 1 design should support whichever path is chosen.

---

**Question 3: Insurance & Liability**

> Should Diabetic AI secure cyber insurance + professional liability insurance before pilot launch?

**Implication:**
- **Cyber Insurance:** $50–$500/month depending on coverage (usually covers breach costs, notification, forensics)
- **Professional Liability:** $200–$500/month depending on coverage (covers claims from users, may not cover medical devices)
- **Both:** Recommended for Phase 1, signals seriousness to users + investors

**Recommendation:** Yes, obtain both before pilot launch (Week 8). Cyber insurance especially critical given PHI data handling.

---

### 11.2 Open Legal Questions

**Question 1: Medical Device Classification in UK (MDR vs. MHRA vs. Other)**

> If Diabetic AI is used by NHS clinicians (future), does it automatically become a "medical device" under UK law? Or does disclaimer language override?

**Impact:** Affects Phase 2+ regulatory planning. Requires legal research or consultation with MHRA.

---

**Question 2: HIPAA Phase 3 Readiness**

> When Diabetic AI expands to USA (Phase 3), is a Business Associate Agreement (BAA) required for all users, or only if used by healthcare providers?

**Impact:** Design Phase 1 to support BAAs for Phase 3, but may not need to negotiate until USA expansion.

---

### 11.3 Operational Uncertainties

**Question 1: Incident Response Staffing**

> Who is on-call for security incidents during pilot (Week 1–8)? Can we handle critical incidents with current team?

**Answer:** Ops Lead + MVP Engineer on rotating on-call (1 week each). If incident occurs during off-hours, escalate to CEO.

---

**Question 2: Data Residency Constraints**

> Are there geographic restrictions on where Diabetic AI can store user data? (e.g., must be in UK, EU, USA only?)

**Answer:** Phase 1 uses AWS Ireland (EU). If future expansion to USA, will need USA region as well. Founder should clarify if there are geographic preferences.

---

## Summary & Next Steps

### Phase 1 Deliverables (By Friday 22nd March):

1. ✅ **This document:** WEEK_1_PLAN.md (compliance roadmap, security architecture, ops playbook)
2. ✅ **Security.md** (handed to MVP Engineer for implementation)
3. ✅ **Legal templates** (ToS, Privacy Policy, DPA, Medical Disclaimer)
4. ✅ **Incident response playbook** (runbooks, breach procedures)
5. ✅ **Operations manual** (deployment, monitoring, backups, escalation)

### Phase 1 Launch Checklist (By Friday 29th March, Week 8):

- All security specs implemented + tested
- All legal documents approved
- Monitoring + alerting in place
- Incident response team trained
- Pilot users recruited (5–10)
- No critical security or compliance blockers

### Immediate Actions (This Week):

1. **Founder sign-off:** Risk tolerance decision (Thu 20th)
2. **Legal review:** Submit ToS + Privacy Policy to legal counsel (Wed 19th)
3. **MVP Engineer:** Implement security.md specs (iterative, Fri 22nd)
4. **Ops Lead:** Finalize all templates + runbooks (Fri 22nd)
5. **CEO:** Launch pilot recruitment outreach (Thu 19th)

---

**Document Status:** Final Submission  
**Author:** Regulatory & Ops Lead  
**Date:** 2026-03-22  
**Next Review:** Week 2 (Reviewer feedback)

---

### Appendices

- **Appendix A:** Security.md (expanded implementation spec for MVP Engineer)
- **Appendix B:** API Security Specification (endpoint-by-endpoint requirements)
- **Appendix C:** Legal Templates (ToS, Privacy Policy, DPA, Disclaimers)
- **Appendix D:** Incident Response Runbooks (detailed procedures)
- **Appendix E:** Operations Runbooks (deployment, monitoring, scaling)

---

**END OF WEEK_1_PLAN.md**
