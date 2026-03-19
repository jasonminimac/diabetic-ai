# Operational Handbook — Developer Guidelines for PHI Handling

**Date:** 2026-03-17  
**Version:** 1.0  
**Audience:** All development and operations team members  
**Status:** Mandatory Reading Before Phase 1 Launch

---

## Executive Summary

This handbook establishes the ground rules for how the Diabetic AI team handles Protected Health Information (PHI) — glucose data, insulin logs, user health information.

**One Core Rule:** **PHI is sacred. Treat it like nuclear material. If you're unsure, ask.**

---

## 1. WHAT IS PHI (PROTECTED HEALTH INFORMATION)?

### 1.1 PHI Definition

**PHI is any information that can identify a user + reveals their health:**

- ✅ **DEFINITE PHI:** Glucose readings, insulin doses, food logs, activity, sleep, health assessments, personal rules
- ✅ **IDENTIFIABLE:** User email, name, date of birth, user ID, device ID
- ⚠️ **QUASI-IDENTIFIABLE:** Aggregated glucose patterns (location + age + glucose patterns might re-identify user)

### 1.2 PHI Examples

| Example | PHI? | Why |
|---------|------|-----|
| `user@example.com` | ✅ | Personal identifier |
| `150 mg/dL at 2026-03-17 10:00` | ✅ | Health data |
| `Average glucose: 120 mg/dL` (aggregated) | ⚠️ | Could be re-identified if combined with other data |
| `Insulin: 10 units Novo` | ✅ | Health data |
| `User ID: abc123` | ✅ | Identifies specific user |
| `Typical post-lunch glucose: 160-180 mg/dL` | ✅ | Health pattern |
| `"This user takes insulin type X"` | ✅ | Health inference |
| Total glucose readings in system | ❌ | Aggregate count (not identified) |

**When in doubt: TREAT IT AS PHI.** It's better to over-protect than under-protect.

---

## 2. GOLDEN RULES

### Rule 1: Never Log PHI to Console or Unencrypted Logs

❌ **BAD:**
```python
# DO NOT DO THIS
glucose_reading = 145.5
print(f"Storing glucose for user {user_id}: {glucose_reading}")  # PHI in console!

logger.info(f"Glucose: {glucose_reading}, User: {user_id}")  # PHI in logs!
```

✅ **GOOD:**
```python
# DO THIS
glucose_reading = 145.5
print(f"Storing glucose reading")  # No PHI

logger.info(f"Glucose reading stored for user {user_id[:8]}...")  # User ID obfuscated
logger.info(f"Value recorded: [REDACTED]")  # Actual value not logged
```

### Rule 2: Always Use Encryption in Transit (TLS 1.3)

❌ **BAD:**
```python
response = requests.get("http://api.diabeticai.com/glucose")  # Unencrypted!
```

✅ **GOOD:**
```python
response = requests.get("https://api.diabeticai.com/glucose")  # TLS encrypted
```

### Rule 3: Always Encrypt at Rest (AES-256)

❌ **BAD:**
```python
# Storing plaintext in database
db.execute("INSERT INTO glucose_readings (user_id, value) VALUES ('user123', 145.5)")
```

✅ **GOOD:**
```python
# ORM (SQLAlchemy) handles encryption automatically via KMS
glucose = GlucoseReading(user_id='user123', value=145.5)
db.add(glucose)
db.commit()  # Encrypted at DB layer via RDS KMS
```

### Rule 4: Audit Log Every Access to PHI

✅ **MANDATORY:**
```python
@app.get("/glucose/history")
async def get_glucose_history(user_id: str = Depends(verify_token)):
    # Log this access
    log_audit(
        user_id=user_id,
        action="READ",
        resource_type="GlucoseReading",
        timestamp=datetime.utcnow(),
        status="SUCCESS"
    )
    
    readings = db.query(GlucoseReading).filter_by(user_id=user_id).all()
    return readings
```

### Rule 5: Never Commit Credentials to Version Control

❌ **BAD:**
```python
# .gitignore says we ignore secrets, but you committed it anyway!
DB_PASSWORD = "super_secret_123"
DEXCOM_API_KEY = "dex_abc123xyz"
```

✅ **GOOD:**
```python
# Use environment variables or Secrets Manager
import os
db_password = os.getenv('DB_PASSWORD')  # Read from .env (not in git)
dexcom_key = get_secret("diabetic-ai/dexcom-api-key")  # From AWS Secrets Manager
```

**Git check before commit:**
```bash
# Before pushing, verify no secrets in code
git diff --cached | grep -i "password\|api_key\|secret" && echo "STOP! Don't commit secrets!"
```

### Rule 6: Validate All User Input

❌ **BAD:**
```python
# User sends malicious data; no validation
@app.post("/glucose/log")
async def log_glucose(reading: dict):
    glucose_value = reading['value']  # Could be negative, 10000, SQL injection
    db.execute(f"INSERT INTO glucose_readings VALUES ('{user_id}', {glucose_value})")
```

✅ **GOOD:**
```python
from pydantic import BaseModel, validator

class GlucoseLogInput(BaseModel):
    value: float
    timestamp: datetime
    
    @validator('value')
    def validate_glucose(cls, v):
        if not (0 <= v <= 600):
            raise ValueError('Glucose must be 0–600 mg/dL')
        return v

@app.post("/glucose/log")
async def log_glucose(reading: GlucoseLogInput, user_id: str = Depends(verify_token)):
    # Input validated by Pydantic
    glucose = GlucoseReading(user_id=user_id, value=reading.value)
    db.add(glucose)
    db.commit()
```

---

## 3. DATA HANDLING IN CODE

### 3.1 Working with PHI in Memory

**Minimize exposure:**

```python
# When processing user data, keep it minimal scope

@app.post("/glucose/log")
async def log_glucose(reading: GlucoseLogInput, user_id: str = Depends(verify_token)):
    # Create minimal object
    glucose = GlucoseReading(
        user_id=user_id,
        value=reading.value,
        timestamp=reading.timestamp
    )
    
    db.add(glucose)
    db.commit()
    
    # Immediately return success; don't hold PHI in memory
    return {"status": "success"}
    # glucose object goes out of scope; memory cleared
```

### 3.2 Batch Processing PHI

**When processing multiple user records (e.g., sync Dexcom data for all users):**

```python
# ❌ BAD: Load all users' data into memory at once
all_users_glucose = db.query(GlucoseReading).all()  # Could be millions of rows!

for reading in all_users_glucose:
    process_reading(reading)

# ✅ GOOD: Stream data in batches
batch_size = 1000
offset = 0

while True:
    batch = db.query(GlucoseReading).limit(batch_size).offset(offset).all()
    if not batch:
        break
    
    for reading in batch:
        process_reading(reading)
    
    offset += batch_size
    # Memory cleared between batches
```

### 3.3 API Responses (Don't Over-Share)

**Return only necessary data:**

```python
# ❌ BAD: Return all fields
@app.get("/user/profile")
async def get_profile(user_id: str = Depends(verify_token)):
    user = db.query(User).get(user_id)
    return user  # Exposes all fields: password hash, tokens, etc.

# ✅ GOOD: Return only needed fields
class UserProfileResponse(BaseModel):
    email: str
    name: str
    target_glucose_range: str

@app.get("/user/profile")
async def get_profile(user_id: str = Depends(verify_token)):
    user = db.query(User).get(user_id)
    return UserProfileResponse(
        email=user.email,
        name=user.name,
        target_glucose_range=f"{user.target_min}–{user.target_max}"
    )
    # Sensitive fields (password, tokens) not exposed
```

---

## 4. CODE REVIEW CHECKLIST (Security)

**Before any PR is merged, reviewers must check:**

### 4.1 Authentication & Authorization
- ✅ All endpoints require authentication (except login, register, public docs)
- ✅ User can only access their own data (not other users')
- ✅ Admin endpoints have role-based access control
- ✅ Tokens are validated on every request

### 4.2 Data Protection
- ✅ No PHI logged to console or unencrypted logs
- ✅ All passwords hashed (never stored plaintext)
- ✅ Credentials not hardcoded (use environment variables / Secrets Manager)
- ✅ Input validation on all user inputs
- ✅ SQL injection prevented (use ORM or parameterized queries, never string interpolation)
- ✅ XSS prevented (output encoded if applicable)

### 4.3 Encryption
- ✅ All requests use HTTPS (TLS 1.3)
- ✅ Sensitive data encrypted at-rest (KMS)
- ✅ Tokens encrypted when stored
- ✅ Backup data encrypted

### 4.4 Audit & Compliance
- ✅ PHI access logged (action, user, timestamp)
- ✅ Data modifications tracked (old value → new value)
- ✅ Audit logs immutable (cannot be edited)
- ✅ Retention policies followed

### 4.5 Error Handling
- ✅ No PHI in error messages
- ✅ Generic error messages to users ("Something went wrong")
- ✅ Detailed errors logged (for debugging, but not exposed to user)

### 4.6 Dependencies
- ✅ No known CVE vulnerabilities in dependencies
- ✅ Dependencies pinned to specific versions (not floating)
- ✅ Regular updates scheduled (e.g., monthly)

**Code Review Template:**
```markdown
## Security Checklist
- [ ] Authentication required
- [ ] Authorization enforced
- [ ] No PHI in logs
- [ ] Input validation complete
- [ ] No hardcoded credentials
- [ ] SQL injection prevented
- [ ] Audit logging added
- [ ] Error handling secure
- [ ] Dependencies scanned

## Approval
- [ ] Code review: OK
- [ ] Security review: OK
```

---

## 5. TESTING WITH REAL PHI

### 5.1 Development Environment (Synthetic Data Only)

❌ **Never copy production PHI to development environment.**

```
Production DB (encrypted, secured) 
↓
Sanitized, anonymized data
↓
Development DB (test data only)
```

### 5.2 Synthetic Test Data

```python
# Use realistic-but-fake data for testing
def create_test_user():
    return {
        "email": "test_user_001@test.diabeticai.com",
        "name": "Test User",
        "dob": "1990-01-01",  # Fake
        "diabetes_type": "Type 1"
    }

def create_synthetic_glucose_readings(user_id, count=100):
    readings = []
    for i in range(count):
        readings.append({
            "user_id": user_id,
            "value": random.randint(70, 200),  # Realistic range
            "timestamp": datetime.utcnow() - timedelta(hours=i)
        })
    return readings
```

### 5.3 Testing Sensitive Features

**When testing features that handle real PHI (e.g., data export):**

```python
def test_data_export():
    # Use test user with synthetic data
    test_user = create_test_user()
    create_synthetic_glucose_readings(test_user['id'], count=50)
    
    # Test export
    export_data = export_user_data(test_user['id'])
    
    # Verify format
    assert 'glucose_readings' in export_data
    assert len(export_data['glucose_readings']) == 50
    
    # Clean up
    delete_test_user(test_user['id'])
```

**Never test with:**
- Real user data (even anonymized)
- Production database exports
- Data from staging (if staging has real data)

---

## 6. DEPLOYMENT & INFRASTRUCTURE

### 6.1 Pre-Deployment Checklist

**Before deploying to production:**

- ✅ All tests passing (unit + integration)
- ✅ Security audit passed (code review, dependency check)
- ✅ No secrets in code (git secrets scanner)
- ✅ Database encryption enabled (KMS)
- ✅ Backups configured (encrypted, 30-day retention)
- ✅ Monitoring/alerting configured (CloudWatch)
- ✅ Incident response team notified (ready to respond)

### 6.2 Deployment Procedure

```bash
# 1. Tag release
git tag -a v1.0.0 -m "Phase 1 MVP Launch"
git push origin v1.0.0

# 2. Build Docker image (if containerized)
docker build -t diabeticai:v1.0.0 .

# 3. Push to registry
docker push 123456.dkr.ecr.us-east-1.amazonaws.com/diabeticai:v1.0.0

# 4. Deploy to staging first (test environment)
./deploy.sh staging v1.0.0

# 5. Run smoke tests
pytest tests/smoke_tests.py

# 6. Deploy to production
./deploy.sh production v1.0.0

# 7. Monitor
watch -n 5 'curl https://api.diabeticai.com/health'
```

### 6.3 Rollback Plan

**If production deployment causes issues:**

```bash
# Immediate rollback (within 5 minutes of detection)
./rollback.sh production <previous_version>

# Verify
curl https://api.diabeticai.com/health

# Incident response
# - Alert security team
# - Preserve logs for forensics
# - Document what went wrong
# - Post-mortem within 24 hours
```

---

## 7. INCIDENT RESPONSE PROTOCOL

### 7.1 Security Incident

**If a security incident is suspected:**

1. **STOP & ISOLATE** (1st minute)
   - Stop further activity if possible
   - Isolate affected system (disconnect from network if critical)
   - Preserve logs (don't clear history)

2. **ALERT** (1–5 minutes)
   - Notify security team: security@diabeticai.com
   - Notify legal: legal@diabeticai.com
   - Notify CEO: ceo@diabeticai.com

3. **INVESTIGATE** (5 minutes – 24 hours)
   - Determine scope: Which users? Which data?
   - Root cause: How did it happen?
   - Timeline: When did it start? When did we discover it?

4. **NOTIFY** (72 hours max)
   - ICO (if breach affects >250 users)
   - Affected users (email)
   - Public statement (if severe)

### 7.2 Data Loss

**If data is lost or corrupted:**

1. **IDENTIFY** (ASAP)
   - What data? How much? Which users?
   - Example: "1000 glucose readings deleted by accident"

2. **RESTORE** (within 1 hour if possible)
   - Restore from encrypted backup
   - Verify integrity (checksums match)
   - Resume service

3. **INVESTIGATE** (within 24 hours)
   - How did data loss occur?
   - Was it a system failure, human error, or malice?
   - Prevent recurrence

4. **NOTIFY** (if affected users)
   - Only if user lost access to their data
   - Transparent: "We lost data; here's what we recovered"

---

## 8. COMMON SECURITY MISTAKES (AND HOW TO AVOID THEM)

| Mistake | Why Bad | How to Avoid |
|---------|--------|-------------|
| **PHI in logs** | Data exposure; compliance violation | Use log redaction; never log sensitive values |
| **Hardcoded secrets** | Exposed if code leaked | Use environment variables + Secrets Manager |
| **No input validation** | SQL injection; XSS | Validate all inputs (use Pydantic) |
| **Plaintext passwords** | Compromised in breach | Always hash (bcrypt, Argon2) |
| **No HTTPS** | MITM attack; data interception | Always use TLS 1.3; enforce in code |
| **Weak access control** | Users access others' data | Verify user owns data before returning |
| **No audit logs** | Can't track who did what | Log all PHI access with timestamp |
| **Unencrypted backups** | Breach of backup server | Encrypt all backups (AES-256) |
| **No rate limiting** | Brute force attacks | Limit login attempts; rate limit API |
| **Exposing user IDs** | Can enumerate users | Use opaque tokens; don't expose auto-incremented IDs |

---

## 9. ON-CALL RUNBOOK

**When an incident occurs during on-call hours:**

### 9.1 Detection & Triage

```
Alert Triggered
↓
Log in to CloudWatch / monitoring dashboard
↓
Determine severity:
  - CRITICAL: Data breach, service down for >1% users
  - HIGH: Service degraded, non-data security issue
  - MEDIUM: Minor bug, slow response times
↓
Page on-call engineer + manager if CRITICAL/HIGH
```

### 9.2 CRITICAL: Data Breach

```
1. Isolate (NOW, within 1 min)
   - Stop suspicious activity
   - Preserve logs
   - Disable affected accounts if necessary

2. Investigate (5–15 min)
   - What data is exposed?
   - Which users affected?
   - How did it happen?

3. Alert (15 min)
   - security@diabeticai.com
   - legal@diabeticai.com
   - ceo@diabeticai.com
   - "Data breach confirmed. Investigating scope."

4. Contain (15–60 min)
   - Patch vulnerability
   - Rotate credentials if needed
   - Verify fix works

5. Notify (72 hours)
   - Update users, ICO, public
```

### 9.3 HIGH: Service Unavailable

```
1. Assess (1 min)
   - Is the database reachable?
   - Are servers responding?
   - Is it a network issue?

2. Recover (5 min)
   - Restart service
   - Check logs for errors
   - Failover to backup if needed

3. Root Cause (30 min)
   - What caused the outage?
   - Is it a deployment issue? Database? Network?
   - Can we fix it without rollback?

4. Restore (within 60 min)
   - Service restored to normal
   - Users can access data
   - Verify no data lost
```

---

## 10. PRIVACY BY DESIGN CHECKLIST

**When building a new feature, ask:**

- ✅ **Data Minimization:** Do we need to collect this data? Can we collect less?
- ✅ **Purpose Limitation:** Will we use this data only for stated purpose? Not sold/shared?
- ✅ **Retention:** How long do we keep it? Are we deleting when no longer needed?
- ✅ **User Control:** Can users see what we collect? Can they delete it? Opt-out?
- ✅ **Transparency:** Is it clearly explained in privacy policy?
- ✅ **Security:** Is it encrypted at-rest and in-transit?
- ✅ **Audit Trail:** Are accesses logged?
- ✅ **Compliance:** Have we checked GDPR implications?
- ✅ **Testing:** Have we tested with synthetic data? No real PHI in dev?

---

## 11. TEAM TRAINING & ONBOARDING

**All new team members must:**

1. ✅ Read this handbook (Operational Handbook)
2. ✅ Read security architecture spec
3. ✅ Read GDPR compliance checklist
4. ✅ Complete GDPR training (online course, e.g., IAPP)
5. ✅ Pass security quiz (20 questions, 80% passing)
6. ✅ Shadow experienced engineer (code review, deployment)
7. ✅ Sign NDA (confidentiality agreement)
8. ✅ Agree to security pledge (commit to following these rules)

**Security Pledge:**
```
I commit to:
- Never exposing PHI (glucose, insulin, health data)
- Encrypting all data in-transit and at-rest
- Validating all user input
- Logging all PHI access
- Reporting security issues immediately
- Following code review process
- Keeping credentials secure
- Asking when uncertain

Signed: ________________
Date: __________________
```

---

## 12. QUESTIONS?

**Always ask before acting on PHI:**

- "Is this data sensitive?" → Assume YES until proven otherwise
- "Should I log this value?" → NO if it's PHI
- "Is TLS required here?" → YES for all user data
- "Can I test with production data?" → NO, only synthetic data
- "Should we encrypt this field?" → YES if it's PHI

**When in doubt, reach out:**
- Security: security@diabeticai.com
- Legal: legal@diabeticai.com
- Privacy: privacy@diabeticai.com

---

**Document Owner:** Regulatory & Ops Lead  
**Last Updated:** 2026-03-17  
**Status:** Mandatory Reading — Acknowledgment Required Before Phase 1 Launch
