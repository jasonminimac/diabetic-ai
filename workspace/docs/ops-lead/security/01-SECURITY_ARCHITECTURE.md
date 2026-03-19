# Security Architecture & Implementation Spec — Diabetic AI

**Date:** 2026-03-17  
**Version:** 1.0  
**Audience:** MVP Engineer, Infra Lead, Security Team  
**Status:** Ready for Implementation

---

## Executive Summary

This document defines the security architecture for Diabetic AI Phase 1 (MVP). The design prioritizes **encryption by default, audit trails, and role-based access control** to ensure health data is protected from day 1.

**Key Principles:**
- 🔒 **Encryption at rest (AES-256) and in transit (TLS 1.3)**
- 🔐 **Zero-trust access controls:** Role-based (RBAC), MFA for admins
- 📋 **Comprehensive audit logging:** All data access, modification, deletion tracked
- 🛡️ **Secure API design:** Rate limiting, input validation, secure token management
- 🚨 **Incident response:** Breach notification, containment, forensics

---

## 1. Infrastructure Overview

### 1.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        MOBILE APP (iOS/Android)                   │
│  - Client-side encryption (optional TLS pinning)                 │
│  - Biometric auth (Face ID, Touch ID)                            │
│  - Secure storage (Keychain, Keystore)                           │
└──────────────────────────┬──────────────────────────────────────┘
                           │ TLS 1.3 + Certificate Pinning
                           ↓
┌──────────────────────────────────────────────────────────────────┐
│                  API GATEWAY & LOAD BALANCER                      │
│  - TLS termination (1.3 only)                                    │
│  - Rate limiting (per-user, per-IP)                              │
│  - DDoS protection (Cloudflare / AWS Shield)                     │
│  - WAF (Web Application Firewall)                                │
└──────────┬──────────────────────────────────────────┬────────────┘
           │                                          │
           ↓                                          ↓
┌──────────────────────────┐          ┌──────────────────────────┐
│   BACKEND API SERVERS    │          │   AUTH / TOKEN SERVICE   │
│  - OAuth 2.0 + OIDC      │          │  - JWT tokens (1h expiry)│
│  - API key validation    │          │  - Refresh tokens (30d)  │
│  - Request logging       │          │  - MFA (TOTP/SMS)        │
│  - Rate limiting         │          │  - Password hashing      │
│  - Input validation      │          └──────────┬───────────────┘
└──────────┬───────────────┘                     │
           │                                     │
           └─────────────────┬───────────────────┘
                             │
                    ┌────────↓──────────┐
                    │  SECRETS VAULT    │
                    │  - API keys       │
                    │  - DB credentials │
                    │  - Encryption key │
                    │  (AWS Secrets Mgr)│
                    └───────────────────┘
                             │
                             ↓
        ┌────────────────────────────────────────┐
        │    ENCRYPTED DATA STORAGE (Primary)    │
        │                                         │
        │  PostgreSQL + Encryption-at-rest       │
        │  ┌────────────────────────────────────┐│
        │  │ User Profiles                       ││
        │  │ Glucose Readings (encrypted)        ││
        │  │ Insulin Events (encrypted)          ││
        │  │ Food Logs (encrypted)               ││
        │  │ Activity Logs (encrypted)           ││
        │  │ Sleep Data (encrypted)              ││
        │  │ Personal Rules (encrypted)          ││
        │  │ Audit Logs (immutable)              ││
        │  └────────────────────────────────────┘│
        │                                         │
        │  Backups: Encrypted S3 + Cross-region  │
        └────────────────────────────────────────┘
                             │
                             ↓
        ┌────────────────────────────────────────┐
        │  MONITORING & ALERTING                 │
        │  - CloudWatch / DataDog                │
        │  - Security alerts (failed auth, etc)  │
        │  - Performance monitoring              │
        │  - Anomaly detection                   │
        └────────────────────────────────────────┘
```

### 1.2 Deployment Environment

**Phase 1 Hosting:** AWS (or equivalent cloud provider)

| Component | Service | Configuration |
|-----------|---------|----------------|
| **Mobile Backend** | API Gateway + Lambda / EC2 | Multi-AZ, auto-scaling |
| **Database** | RDS PostgreSQL | Encrypted, Multi-AZ, automated backups |
| **Secrets** | AWS Secrets Manager | Encrypted, rotation every 90 days |
| **File Storage** | S3 (for exports, backups) | Encrypted, versioning enabled |
| **CDN** | CloudFront | TLS 1.3, geo-restriction if needed |
| **Monitoring** | CloudWatch + SNS | Alerts for errors, security events |

---

## 2. Encryption & Key Management

### 2.1 Data at Rest

#### Database Encryption

**PostgreSQL Encryption:**
- ✅ **Algorithm:** AES-256 (AWS RDS KMS or Transparent Data Encryption)
- ✅ **Implementation:** AWS KMS (Key Management Service)
- ✅ **Key Rotation:** Automatic every 90 days (AWS default)
- ✅ **Scope:** All databases (primary + replicas) encrypted

**SQL Configuration:**
```sql
-- Enable encryption in PostgreSQL (or rely on RDS KMS at the volume level)
-- RDS KMS encryption is transparent to application
-- No application-level changes needed; encryption happens at storage layer
```

**Backup Encryption:**
- ✅ **S3 Backups:** AES-256 encryption enabled
- ✅ **Retention:** 30-day retention (at-rest encrypted)
- ✅ **Cross-region replication:** Encrypted in-flight (TLS) and at-rest

#### Application-Level Encryption (Sensitive Fields)

For ultra-sensitive fields (e.g., plaintext insulin doses before aggregation), implement **field-level encryption** in addition to database encryption.

**Implementation:**
```python
# Python example using cryptography library
from cryptography.fernet import Fernet
from django.conf import settings

class EncryptedCharField(models.CharField):
    def get_prep_value(self, value):
        if value is None:
            return value
        cipher = Fernet(settings.ENCRYPTION_KEY)
        return cipher.encrypt(value.encode()).decode()
    
    def from_db_value(self, value, expression, connection):
        if value is None:
            return value
        cipher = Fernet(settings.ENCRYPTION_KEY)
        return cipher.decrypt(value.encode()).decode()

# Usage in User model:
class User(models.Model):
    email = models.EmailField()
    insulin_sensitivity_factor = EncryptedCharField()  # Encrypted at DB level + app level
```

**Scope:** Optional for Phase 1 (RDS KMS sufficient). Implement if additional security required.

### 2.2 Data in Transit

#### TLS Configuration

**Requirements:**
- ✅ **TLS Version:** 1.3 only (1.2 acceptable for backward compatibility, but prefer 1.3)
- ✅ **Certificate:** Wildcard or SANs covering all domains
- ✅ **Provider:** AWS Certificate Manager (ACM) — free, auto-renewed
- ✅ **Ciphersuites:** Only strong ciphers (ChaCha20-Poly1305, AES-256-GCM)

**API Gateway / Load Balancer Configuration:**

```yaml
# AWS ALB / API Gateway
SecurityPolicy: "ELBSecurityPolicy-TLS13-1-2-2021-06"

# Disable:
# - TLS 1.0, 1.1, 1.2 (prefer 1.3)
# - Weak ciphers (export-grade, MD5, RC4)

# Enable:
# - TLS 1.3
# - ChaCha20-Poly1305
# - AES-256-GCM
# - ECDHE (Elliptic Curve Diffie-Hellman)
```

**Certificate Pinning (Optional for Mobile):**

Pin the certificate in the mobile app to prevent MITM attacks even if device CA is compromised.

```swift
// iOS example using Alamofire + Certifi
let configuration = URLSessionConfiguration.default
let delegate = ServerTrustManager(evaluators: ["api.diabeticai.com": PinnedCertificatesTrustEvaluator()])
let session = Session(configuration: configuration, serverTrustManager: delegate)
```

#### Secure Communication Protocols

| Protocol | Use Case | Requirements |
|----------|----------|--------------|
| **HTTPS (TLS 1.3)** | Mobile ↔ API | All traffic; no exceptions |
| **HTTPS + mTLS (Mutual TLS)** | Backend ↔ Third-party (Dexcom API) | Client certificate required |
| **WebSocket (WSS)** | Real-time glucose updates | TLS 1.3; token-based auth |

---

## 3. Authentication & Authorization

### 3.1 Authentication Methods

#### Mobile App Authentication

**Method:** OAuth 2.0 + OpenID Connect (OIDC)

**Flow:**
```
1. User opens app
2. App redirects to OAuth provider (custom backend or Auth0)
3. User enters email + password (or biometric)
4. Backend validates credentials; issues JWT token
5. App stores token in secure storage (Keychain/Keystore)
6. App includes token in all API requests
```

**Implementation:**
```python
# Backend (FastAPI example)
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
import jwt
from datetime import datetime, timedelta

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def create_jwt_token(user_id: str, expires_in: int = 3600):
    payload = {
        "sub": user_id,
        "iat": datetime.utcnow(),
        "exp": datetime.utcnow() + timedelta(seconds=expires_in)
    }
    token = jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")
    return token

def verify_token(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token")
        return user_id
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
```

**Token Configuration:**
- ✅ **Type:** JWT (JSON Web Token)
- ✅ **Expiration:** 1 hour (short-lived)
- ✅ **Refresh token:** 30 days (long-lived, stored securely)
- ✅ **Scope:** `read:glucose`, `write:insulin`, `read:profile`, etc.

#### Admin / Backend Authentication

**Method:** Multi-factor authentication (MFA) + API keys

**Admin MFA:**
```
1. Admin logs in with email + password
2. System sends TOTP code (Google Authenticator, Authy)
3. Admin enters code; gains session token
4. Session valid for 8 hours; requires re-auth for sensitive ops
```

**API Keys (for backend-to-backend communication):**
```
- Generated by admin; rotated every 90 days
- Stored in AWS Secrets Manager (encrypted)
- Include IP whitelisting (optional)
- Scoped to specific endpoints
```

**Example:**
```python
@app.post("/auth/admin-login")
def admin_login(email: str, password: str):
    user = authenticate_user(email, password)
    if not user.has_2fa_enabled:
        raise HTTPException(status_code=400, detail="2FA required")
    
    totp_secret = user.totp_secret
    # Verify TOTP code sent by user
    # ...
    
    session_token = create_session_token(user_id=user.id, expires_in=8*3600)
    return {"session_token": session_token}
```

### 3.2 Authorization (Role-Based Access Control)

**Role Definitions:**

| Role | Permissions | Use Case |
|------|-----------|----------|
| **User** | Read own data; write own logs; export data; delete account | Regular app user |
| **Admin** | Read all user data (auditing only); manage support cases; view analytics | Internal support, compliance |
| **Ops** | Create accounts, reset passwords; view system health; manage server config | Operational support |
| **Data Scientist** | Read anonymized cohort data (no PII); develop ML models | Analytics team |
| **API Client** | Read/write specific endpoints (scoped) | Third-party integrations (e.g., CGM API sync) |

**Implementation:**

```python
from functools import wraps
from enum import Enum

class Role(str, Enum):
    USER = "user"
    ADMIN = "admin"
    OPS = "ops"
    DATA_SCIENTIST = "data_scientist"

def require_role(required_roles: list):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, user_id: str = Depends(verify_token), **kwargs):
            user = get_user(user_id)
            if user.role not in required_roles:
                raise HTTPException(status_code=403, detail="Insufficient permissions")
            return await func(*args, user_id=user_id, **kwargs)
        return wrapper
    return decorator

@app.get("/admin/users")
@require_role([Role.ADMIN])
async def list_all_users(user_id: str = Depends(verify_token)):
    # Only admin can call this
    users = db.query(User).all()
    return users
```

---

## 4. API Security

### 4.1 Input Validation & Sanitization

**All inputs must be validated before processing.**

```python
# FastAPI automatic validation
from pydantic import BaseModel, validator

class GlucoseReadingInput(BaseModel):
    timestamp: datetime
    value_mg_dL: float
    source: str  # "cgm" or "manual"
    
    @validator('value_mg_dL')
    def glucose_range_valid(cls, v):
        if not (0 <= v <= 600):
            raise ValueError('Glucose must be between 0–600 mg/dL')
        return v
    
    @validator('source')
    def source_valid(cls, v):
        if v not in ['cgm', 'manual']:
            raise ValueError('Invalid glucose source')
        return v

@app.post("/glucose/log")
async def log_glucose(reading: GlucoseReadingInput, user_id: str = Depends(verify_token)):
    # Input already validated by Pydantic
    # Proceed with save
    db.add(GlucoseReading(
        user_id=user_id,
        timestamp=reading.timestamp,
        value_mg_dL=reading.value_mg_dL,
        source=reading.source
    ))
    db.commit()
```

### 4.2 Rate Limiting

**Protect against abuse (brute force, DoS).**

```python
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)

@app.post("/auth/login")
@limiter.limit("5/minute")  # 5 attempts per minute per IP
async def login(email: str, password: str):
    user = authenticate_user(email, password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return create_jwt_token(user.id)

@app.get("/glucose/history")
@limiter.limit("100/hour")  # 100 requests per hour per user
async def get_glucose_history(user_id: str = Depends(verify_token)):
    readings = db.query(GlucoseReading).filter_by(user_id=user_id).all()
    return readings
```

### 4.3 CORS & CSRF Protection

**Allow only trusted origins.**

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://app.diabeticai.com"],  # Whitelist specific origin
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)
```

**CSRF tokens (if web UI):**
```python
# Include CSRF token in POST/PUT/DELETE requests
# Verify token server-side before processing
```

---

## 5. Audit Logging & Data Integrity

### 5.1 Comprehensive Audit Trail

**Log all data access and modifications.**

```python
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Integer

class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(String, index=True)  # Who performed the action
    action = Column(String)  # "READ", "CREATE", "UPDATE", "DELETE"
    resource_type = Column(String)  # "GlucoseReading", "User", etc.
    resource_id = Column(String)  # ID of affected record
    old_value = Column(String, nullable=True)  # Previous value (if UPDATE)
    new_value = Column(String, nullable=True)  # New value (if CREATE/UPDATE)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    ip_address = Column(String)
    status = Column(String)  # "SUCCESS", "FAILURE"
    
class GlucoseReading(Base):
    __tablename__ = "glucose_readings"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(String, ForeignKey("users.id"))
    timestamp = Column(DateTime)
    value_mg_dL = Column(Float)
    source = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# Middleware to log all actions
@app.middleware("http")
async def audit_middleware(request: Request, call_next):
    user_id = extract_user_from_token(request.headers.get("authorization"))
    ip_address = request.client.host
    
    response = await call_next(request)
    
    # Log successful requests
    if response.status_code < 400:
        log_audit(
            user_id=user_id,
            action=request.method,
            resource_type=parse_resource_type(request.url),
            timestamp=datetime.utcnow(),
            ip_address=ip_address,
            status="SUCCESS"
        )
    
    return response
```

**Audit Log Retention:**
- ✅ **Retention:** 3 years (for GDPR audit rights)
- ✅ **Immutability:** Audit logs cannot be modified (prevent tampering)
- ✅ **Access Control:** Only authorized admins can view audit logs

### 5.2 Data Integrity Checks

**Detect tampering or corruption.**

```python
# Use checksums for critical fields
import hashlib

class GlucoseReading(Base):
    # ... fields ...
    checksum = Column(String)  # SHA-256 of timestamp + value
    
    def compute_checksum(self):
        data = f"{self.timestamp}{self.value_mg_dL}".encode()
        self.checksum = hashlib.sha256(data).hexdigest()
    
    def verify_integrity(self):
        expected = hashlib.sha256(
            f"{self.timestamp}{self.value_mg_dL}".encode()
        ).hexdigest()
        return self.checksum == expected
```

---

## 6. Secrets & Credentials Management

### 6.1 Secrets Storage

**Never hardcode secrets. Use AWS Secrets Manager.**

```python
import boto3
import json

client = boto3.client('secretsmanager', region_name='us-east-1')

def get_secret(secret_name):
    try:
        response = client.get_secret_value(SecretId=secret_name)
        return json.loads(response['SecretString'])
    except Exception as e:
        raise Exception(f"Could not retrieve secret: {str(e)}")

# Usage
db_credentials = get_secret("diabetic-ai/db/prod")
db_password = db_credentials['password']

dexcom_api_key = get_secret("diabetic-ai/dexcom-api-key")
```

**Secrets to manage:**
- 🔐 Database credentials (username, password)
- 🔐 JWT signing key
- 🔐 Third-party API keys (Dexcom, Stripe, SendGrid)
- 🔐 Encryption key (if application-level encryption used)
- 🔐 OAuth client secret

### 6.2 Secrets Rotation

**Rotate credentials every 90 days.**

```yaml
# AWS Secrets Manager rotation
SecretRotation:
  RotationRules:
    AutomaticallyAfterDays: 90
  RotationLambda:
    # Custom Lambda function to rotate DB credentials
    # 1. Generate new password
    # 2. Update RDS user
    # 3. Verify new credentials work
    # 4. Update secret in Secrets Manager
```

---

## 7. Third-Party API Integration (CGM APIs)

### 7.1 Dexcom API Integration

**Secure OAuth flow for Dexcom data:**

```
1. User selects "Connect Dexcom" in app
2. App redirects to: https://api.dexcom.com/oauth/authorize?client_id=...&redirect_uri=...
3. User logs into Dexcom; grants permission
4. Dexcom redirects back with authorization code
5. Backend exchanges code for access_token + refresh_token
6. Backend stores encrypted tokens; syncs glucose data every 5 minutes
```

**Implementation:**

```python
@app.get("/cgm/dexcom/authorize")
async def dexcom_authorize(code: str, user_id: str = Depends(verify_token)):
    # Exchange code for tokens
    token_response = requests.post(
        "https://api.dexcom.com/oauth/token",
        json={
            "grant_type": "authorization_code",
            "code": code,
            "client_id": settings.DEXCOM_CLIENT_ID,
            "client_secret": settings.DEXCOM_CLIENT_SECRET,
            "redirect_uri": settings.DEXCOM_REDIRECT_URI
        },
        headers={"Content-Type": "application/json"}
    )
    
    tokens = token_response.json()
    
    # Store encrypted tokens
    user = get_user(user_id)
    user.dexcom_access_token = encrypt_token(tokens['access_token'])
    user.dexcom_refresh_token = encrypt_token(tokens['refresh_token'])
    user.dexcom_last_sync = datetime.utcnow()
    db.commit()
    
    return {"status": "success", "message": "Dexcom connected"}

# Periodic sync (every 5 minutes)
@app.on_event("startup")
async def start_sync_task():
    while True:
        await asyncio.sleep(300)  # 5 minutes
        await sync_all_dexcom_readings()

async def sync_all_dexcom_readings():
    users = db.query(User).filter(User.dexcom_access_token.isnot(None)).all()
    for user in users:
        await fetch_and_store_dexcom_readings(user)

async def fetch_and_store_dexcom_readings(user: User):
    access_token = decrypt_token(user.dexcom_access_token)
    
    response = requests.get(
        "https://api.dexcom.com/v2/users/self/egvs",
        headers={"Authorization": f"Bearer {access_token}"},
        params={"startDate": user.dexcom_last_sync.isoformat()}
    )
    
    readings = response.json()
    for reading in readings:
        glucose_record = GlucoseReading(
            user_id=user.id,
            timestamp=parse_datetime(reading['systemTime']),
            value_mg_dL=reading['value'],
            source="dexcom"
        )
        db.add(glucose_record)
    
    user.dexcom_last_sync = datetime.utcnow()
    db.commit()
```

**Security:**
- ✅ Tokens encrypted at-rest (AWS Secrets Manager or encrypted DB field)
- ✅ Tokens never logged or exposed in error messages
- ✅ Scope limiting: Request only `readings:read`, not full profile access
- ✅ Token refresh: Auto-refresh when expired (before making request)

---

## 8. Security Incident Response

### 8.1 Breach Detection & Response

**If data breach suspected:**

```
1. IMMEDIATE (within 1 hour):
   - Disable affected user accounts (prevent further access)
   - Isolate compromised system (stop further data exfiltration)
   - Preserve logs (forensics)
   - Contact security team & legal

2. SHORT-TERM (24 hours):
   - Determine scope: Which users affected? Which data?
   - Understand root cause: Hacked credentials? SQL injection? 
   - Containment: Fix vulnerability; upgrade security

3. NOTIFICATION (72 hours):
   - If >250 users affected: Notify ICO (UK GDPR requirement)
   - Notify affected users: What happened, what we're doing
   - Transparent communication: Be honest, avoid blame-shifting

4. LONG-TERM:
   - Incident post-mortem: What did we learn?
   - Security improvements: Never let this happen again
   - User support: Offer credit monitoring, password reset assistance
```

**Incident Response Team Roles:**
- **Incident Commander:** Coordinates response, makes decisions
- **Security Engineer:** Forensics, vulnerability patching
- **Legal Counsel:** Regulatory notifications, liability
- **Communications Lead:** User notifications, public statements

---

## 9. Regular Security Reviews

### 9.1 Annual Security Audit Checklist

- ✅ **Penetration Testing:** External + internal tests; vulnerabilities fixed
- ✅ **Code Review:** All code reviewed for security (SQLi, XSS, etc.)
- ✅ **Dependency Scanning:** Check libraries for known CVEs
- ✅ **Access Control Review:** Verify RBAC is correct; revoke unused accounts
- ✅ **Secrets Audit:** All hardcoded secrets removed; rotation verified
- ✅ **Encryption Audit:** Keys managed correctly; rotation working
- ✅ **Backup Testing:** Restore from backup; verify data integrity
- ✅ **Incident Log Review:** Any security incidents? Lessons learned?

### 9.2 Continuous Monitoring

**Real-time alerts:**

```
- Failed login attempts (>5 per hour per account) → Alert
- Unusual API activity (e.g., bulk data export) → Alert
- Certificate expiration (< 30 days) → Alert
- Database backup failure → Alert
- Secrets Manager access → Alert
- S3 bucket permission change → Alert
- Any error 500 rate spike → Alert
```

---

## 10. Implementation Roadmap

### Phase 1 (MVP — Must Have)
- ✅ **Week 1–2:** Set up AWS infrastructure (RDS, Secrets Manager, KMS)
- ✅ **Week 2–3:** Implement authentication (OAuth 2.0, JWT)
- ✅ **Week 3–4:** Database encryption (KMS), TLS, rate limiting
- ✅ **Week 4–5:** Audit logging, RBAC, API validation
- ✅ **Week 5–6:** Incident response plan, security testing

### Phase 1.5 (Before MVP Launch)
- ✅ **Penetration test** (internal or contractor)
- ✅ **Security audit** (review checklist, fix issues)
- ✅ **Legal sign-off** (ToS, Privacy Policy reviewed)

### Phase 2 (Hardening — Nice to Have)
- 🔄 **Application-level encryption** (field-level encryption for ultra-sensitive data)
- 🔄 **Certificate pinning** (mobile app MITM protection)
- 🔄 **DDoS protection upgrade** (AWS Shield Advanced)
- 🔄 **SIEM integration** (centralized logging for forensics)
- 🔄 **Third-party security audit** (annual, independent verification)

---

## 11. Configuration Examples

### AWS RDS Setup (PostgreSQL)

```hcl
# Terraform example
resource "aws_db_instance" "diabetic_ai" {
  identifier            = "diabetic-ai-prod"
  engine               = "postgres"
  engine_version       = "15.3"
  instance_class       = "db.t3.medium"
  
  allocated_storage    = 100
  storage_type         = "gp3"
  storage_encrypted    = true
  kms_key_id          = aws_kms_key.database.arn
  
  db_name              = "diabetic_ai"
  username             = "postgres"
  password             = random_password.db_password.result
  
  multi_az             = true  # High availability
  backup_retention_days = 30
  backup_window        = "03:00-04:00"
  
  skip_final_snapshot  = false
  final_snapshot_identifier = "diabetic-ai-final-snapshot"
  
  publicly_accessible  = false
  vpc_security_group_ids = [aws_security_group.rds.id]
  db_subnet_group_name = aws_db_subnet_group.private.name
  
  tags = {
    Environment = "production"
    Compliance  = "GDPR"
  }
}
```

### Application Secrets (Stored in AWS Secrets Manager)

```json
{
  "db_host": "diabetic-ai-prod.c3q4u5i7c9qv.us-east-1.rds.amazonaws.com",
  "db_user": "postgres",
  "db_password": "...",
  "db_name": "diabetic_ai",
  "jwt_secret": "...",
  "encryption_key": "...",
  "dexcom_client_id": "...",
  "dexcom_client_secret": "...",
  "sendgrid_api_key": "..."
}
```

---

## 12. References

- **NIST Cybersecurity Framework:** [NIST CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.04212024.pdf)
- **OWASP Top 10:** [OWASP Top 10 2021](https://owasp.org/Top10/)
- **AWS Security Best Practices:** [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/)
- **PostgreSQL Security:** [PostgreSQL Documentation](https://www.postgresql.org/docs/current/sql-syntax.html)
- **JWT Best Practices:** [JWT.io](https://jwt.io/)

---

**Document Owner:** Regulatory & Ops Lead  
**Last Updated:** 2026-03-17  
**Status:** Ready for MVP Engineer Review & Implementation
