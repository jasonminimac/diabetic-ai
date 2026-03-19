# Phase 1 Infrastructure Proposal — Diabetic AI
**Author:** Ops Lead  
**Date:** 2026-03-18  
**Updated:** 2026-03-19 (Founder Decision Applied)  
**Status:** Final (Local Docker Compose)  
**Scope:** Phase 1 only (single pilot user — Seb; minimal traffic; £0/month)

---

## Executive Summary

**FOUNDER DECISION (2026-03-19):** Infrastructure for Phase 1 is **local Docker Compose only**. Zero cloud costs. Phase 2 (multiple pilot users) migrates to AWS.

For Phase 1 (1 pilot user = Seb, 12-week MVP timeline), running all services locally via Docker Compose minimizes operational overhead and eliminates cloud spend. Seb runs the backend and database on his development machine or a local server. This is sufficient for validation and removes infrastructure concerns until real pilot scaling in Phase 2.

**HARD CONSTRAINTS met:**
- ✅ PostgreSQL (Docker container)
- ✅ £0/month (local infrastructure, zero cloud costs)
- ✅ Docker-based — same Docker Compose → AWS migration when Phase 2 scales
- ✅ Backend + DB + storage all running locally

---

## Section 1: Recommended Solution

### Platform Choice: Local Docker Compose

**Local Docker Compose** runs all Phase 1 services (backend, PostgreSQL) on Seb's development machine or a local server accessible to his iOS/Android device. No cloud provider needed.

### Why Local Docker Compose for Phase 1

| Consideration | Local Docker | Railway | AWS (Phase 2) |
|---|---|---|---|
| Setup time | 10 min | 20 min | 3–5 hours |
| Monthly cost | **£0** | £8–12 | £30–45 |
| Operations burden | Minimal (docker logs) | Near-zero | Moderate |
| Backup complexity | Manual dumps | Automated (7-day) | Automated (RDS) |
| Network setup | Local LAN or VPN | Public internet | Public internet |
| Suitable for | 1 pilot user | 5–50 users | 100+ users |

**For Phase 1 (1 pilot user = Seb), local Docker Compose is the **leanest possible setup**: no cloud bills, no external dependencies, and the founder can iterate rapidly on his own machine. When Phase 2 adds real pilot users (Week 13+), migration to AWS RDS/ECS is straightforward using the same Docker image and database dump.**

### Cost Breakdown (Phase 1)

| Component | Service | Monthly Cost (£) |
|---|---|---|
| Backend API | Docker container running locally | £0 |
| PostgreSQL | Docker container running locally | £0 |
| Static assets | GitHub Pages (free) or local | £0 |
| Secrets | Local .env file (development) | £0 |
| Monitoring | Local docker logs | £0 |
| **TOTAL** | | **£0/month** |

**Infrastructure cost for Phase 1: ZERO.**

### Hardware Requirements (Phase 1)

Assuming Seb runs Docker Compose on his development machine or a home server:

```
Minimum:
- 4GB RAM available
- 10GB free disk space
- Docker + Docker Compose installed (free)
- Dual-core CPU or better

Realistic for a developer:
- 8GB+ RAM (typical laptop/Mac)
- 50GB+ disk (typical)
- Already has Docker installed
```

**Seb's machine does this easily.**

---

## Section 2: Architecture Diagram

### Phase 1 Architecture (Local Docker Compose)

```
┌─────────────────────────────────────────────────────────────────┐
│                     MOBILE APP (iOS/Android)                    │
│           Running on Seb's iPhone/Android device                │
│                 (or testing on iOS Simulator)                   │
└──────────────────────────────┬──────────────────────────────────┘
                               │ HTTP (localhost) or LAN IP
                               │ ws://192.168.x.x:3000 or tunneling
                               ↓
┌──────────────────────────────────────────────────────────────────┐
│         DOCKER COMPOSE — LOCAL INFRASTRUCTURE                    │
│              Running on Seb's machine or home server             │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Backend API (Docker container)                          │   │
│  │  Node.js + Express on localhost:3000                    │   │
│  │  - Auth endpoints (/auth/*)                             │   │
│  │  - CGM sync (/cgm/sync)                                 │   │
│  │  - Data logging (/glucose/*, /insulin/*, etc.)          │   │
│  │  - Insights engine (/insights/*)                        │   │
│  │  - WebSocket (localhost:3000, ws protocol)              │   │
│  └────────────────┬────────────────────────────────────────┘   │
│                   │ localhost:5432 (internal Docker network)    │
│  ┌────────────────↓────────────────────────────────────────┐   │
│  │  PostgreSQL Database (Docker container)                 │   │
│  │  postgres:15 image                                      │   │
│  │  - All glucose readings, insulin, food, activity        │   │
│  │  - User profiles, personal rules, regimes              │   │
│  │  - Audit logs (required for GDPR compliance)           │   │
│  │  - Volume mount: ./data/postgres (/var/lib/postgresql) │   │
│  │  - Port: localhost:5432 (not publicly accessible)      │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                   │
│  Volume Mounts (on Seb's local filesystem):                      │
│  - ./data/postgres/          → PostgreSQL data files            │
│  - ./backups/                → Manual pg_dump exports           │
│  - .env                      → Secrets (JWT, API keys, etc.)    │
└──────────────────────────────────────────────────────────────────┘

Network Topology:
- If on same WiFi: App connects directly to docker-compose host IP (192.168.x.x:3000)
- If remote: Seb tunnels via SSH or ngrok (optional, for remote testing)
- HTTPS: Self-signed cert for localhost (browser warning is acceptable in dev/pilot)
```

### TimescaleDB

Standard PostgreSQL is sufficient for Phase 1. TimescaleDB extension is deferred to Phase 2 (when data volume justifies the complexity).

Rationale:
- For 1 user logging glucose every 5 minutes for 12 weeks: ~50,000 rows total
- Standard PostgreSQL with proper indexing handles this trivially
- TimescaleDB adds complexity (extension installation, query planning) not needed yet
- Phase 2 migration will include TimescaleDB when scaling to multiple users

---

## Section 3: Migration Path

### Phase 1 → Phase 2: Local Docker → AWS RDS/ECS

Migration occurs when Phase 1 completes (Week 12+) and Phase 2 begins with multiple pilot users.

#### Migration Trigger Points

Migrate to AWS when ANY of the following occur (likely Week 13+):
- **Users:** Adding 2–5 real pilot users beyond Seb (cannot be served from local docker compose)
- **Uptime requirement:** Need 24/7 availability (local server may be restarted for updates)
- **Network:** Need stable public URL (instead of localhost/VPN tunneling)
- **Data backup:** Need automated, redundant backups (not manual dumps)
- **Security:** Need production-grade encryption, secrets management
- **Compliance:** Real users need HIPAA/GDPR audit trails and compliance certifications

#### Data Export (Local Docker → AWS RDS)

```bash
# Step 1: Export from local PostgreSQL (running in Docker)
docker exec diabetic-ai-postgres pg_dump \
  --username admin \
  --format=custom \
  --verbose \
  --no-acl \
  --no-owner \
  diabetic_ai \
  > /backups/diabetic_ai_export_$(date +%Y%m%d).dump

# Step 2: Verify the dump (check file size, line count)
du -h diabetic_ai_export_*.dump
file diabetic_ai_export_*.dump

# Step 3: Create AWS RDS PostgreSQL instance (Terraform or AWS CLI)
aws rds create-db-instance \
  --db-instance-identifier diabetic-ai-prod \
  --db-engine postgres \
  --db-engine-version 15.2 \
  --db-instance-class db.t3.micro \
  --allocated-storage 20 \
  --master-username admin \
  --master-user-password $DB_PASSWORD \
  --security-group-ids sg-xxxxx

# Step 4: Wait for RDS to be available
aws rds wait db-instance-available --db-instance-identifier diabetic-ai-prod

# Step 5: Restore to AWS RDS
pg_restore \
  --host $AWS_RDS_ENDPOINT \
  --port 5432 \
  --username admin \
  --dbname diabetic_ai \
  --verbose \
  --no-owner \
  --no-acl \
  diabetic_ai_export_$(date +%Y%m%d).dump

# Step 6: Verify row counts match
psql postgresql://admin:$LOCAL_PASS@localhost:5432/diabetic_ai \
  -c "SELECT COUNT(*) as count FROM glucose_readings;"
  
psql postgresql://admin:$AWS_PASS@$AWS_RDS_ENDPOINT:5432/diabetic_ai \
  -c "SELECT COUNT(*) as count FROM glucose_readings;"
  
# Counts should match exactly
```

#### Zero-Downtime Strategy (Phase 2+)

For Phase 2 with multiple real users, use this approach:

```
1. Pre-migration (1 day before, notify all users):
   - Announce maintenance window (e.g., "Upgrade weekend, 2 hours")
   - Take full backup to S3: aws s3 cp diabetic_ai_export.dump s3://backup-bucket/
   - Test restore to staging AWS RDS (in parallel environment)

2. Migration morning:
   - Stop mobile app backend: Return 503 "Maintenance in progress"
   - Final pg_dump from local Docker
   - Full restore to AWS RDS (takes ~5–10 min for Phase 2 volume)
   - Update DATABASE_URL env vars in Docker service config to point to AWS
   - Redeploy backend to AWS ECS (or keep local and use AWS RDS remote connection)
   - Health check: curl https://api.diabetic-ai.com/health
   - Enable app frontend: Users reconnect automatically

3. Total downtime: 15–30 minutes (acceptable for pilot phase)

4. Rollback plan (if restore fails):
   - Keep local Docker PostgreSQL running during migration
   - If AWS restore has issues, rollback to local Docker within 5 minutes
   - No data loss (all writes are to the dump, not live DB)
```

#### Cost Comparison: Local vs AWS

| Phase | Infrastructure | Users | Monthly Cost |
|-------|---|---|---|
| **Phase 1 (current)** | Local Docker | 1 (Seb) | £0 |
| **Phase 2 (early)** | Local Docker OR AWS | 2–5 pilots | £0 or £30–45 |
| **Phase 2 (scale)** | AWS RDS + ECS | 10–50 | £50–100 |
| **Phase 3 (growth)** | AWS with auto-scaling | 100+ | £150–500 |

**Decision point:** When recruiting real Phase 2 users (Week 13+), founder decides whether to:
- Keep local Docker (if pilots commit to fixed testing windows, not 24/7 uptime)
- Migrate to AWS (for true prod-like stability and compliance)

The infrastructure is agnostic — same Docker image runs everywhere.

---

## Section 4: Deployment Instructions (Local Docker Compose)

### Step 1: Prerequisites

```bash
# Verify Docker and Docker Compose are installed
docker --version        # Should be v24+
docker-compose --version # Or: docker compose --version (new syntax)

# Verify sufficient disk space
df -h                   # Need 10GB+ free

# Create project directory
mkdir -p ~/diabetic-ai
cd ~/diabetic-ai
```

### Step 2: Docker Compose File

Create `docker-compose.yml` in the project root:

```yaml
version: '3.8'

services:
  postgres:
    image: postgres:15-alpine
    container_name: diabetic-ai-postgres
    environment:
      POSTGRES_USER: admin
      POSTGRES_PASSWORD: ${DB_PASSWORD:-secure_dev_password_change_in_prod}
      POSTGRES_DB: diabetic_ai
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init-db.sql:/docker-entrypoint-initdb.d/init.sql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U admin -d diabetic_ai"]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - diabetic-ai-net

  api:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: diabetic-ai-api
    depends_on:
      postgres:
        condition: service_healthy
    environment:
      NODE_ENV: development
      PORT: 3000
      DATABASE_URL: postgresql://admin:${DB_PASSWORD:-secure_dev_password_change_in_prod}@postgres:5432/diabetic_ai
      JWT_SECRET: ${JWT_SECRET:-dev_jwt_secret_change_in_prod}
      JWT_REFRESH_SECRET: ${JWT_REFRESH_SECRET:-dev_refresh_secret_change_in_prod}
      DEXCOM_CLIENT_ID: ${DEXCOM_CLIENT_ID:-sandbox}
      DEXCOM_CLIENT_SECRET: ${DEXCOM_CLIENT_SECRET:-sandbox}
      DEXCOM_SANDBOX_MODE: "true"
    ports:
      - "3000:3000"
    volumes:
      - ./backend:/app
      - /app/node_modules
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:3000/health"]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - diabetic-ai-net

volumes:
  postgres_data:

networks:
  diabetic-ai-net:
    driver: bridge
```

### Step 3: Environment Configuration

Create `.env` file in project root:

```bash
# Database
DB_PASSWORD=change_this_to_a_strong_password_in_production

# JWT Secrets (generate with: openssl rand -hex 32)
JWT_SECRET=your_jwt_secret_here_min_32_characters
JWT_REFRESH_SECRET=your_refresh_secret_here_min_32_characters

# Dexcom (sandbox for Phase 1)
DEXCOM_CLIENT_ID=4ImAYL7wlPKTbzGLoQmeqxMCZsZBfsBV
DEXCOM_CLIENT_SECRET=sandbox_secret_placeholder
DEXCOM_SANDBOX_MODE=true
DEXCOM_REDIRECT_URI=http://localhost:3000/auth/dexcom/callback

# Node environment
NODE_ENV=development
PORT=3000
```

**Important:** Add `.env` to `.gitignore` (do NOT commit secrets to Git).

```bash
echo ".env" >> .gitignore
git add .gitignore
git commit -m "Ignore .env file"
```

### Step 4: Database Initialization

Create `init-db.sql`:

```sql
-- Create extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "hstore";

-- Create user tables
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  diabetes_type VARCHAR(50) NOT NULL CHECK (diabetes_type IN ('type-1', 'type-2', 'gestational')),
  timezone VARCHAR(50) DEFAULT 'UTC',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create glucose readings table
CREATE TABLE glucose_readings (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  value_mg_dL DECIMAL(5,1) NOT NULL CHECK (value_mg_dL >= 0 AND value_mg_dL <= 600),
  recorded_at TIMESTAMP NOT NULL,
  source VARCHAR(50) CHECK (source IN ('cgm', 'manual', 'meter')),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  UNIQUE(user_id, recorded_at)
);

-- Create indexes for common queries
CREATE INDEX idx_glucose_user_time ON glucose_readings(user_id, recorded_at DESC);
CREATE INDEX idx_glucose_recorded_at ON glucose_readings(recorded_at DESC);

-- Audit log table (GDPR compliance)
CREATE TABLE audit_logs (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  user_id UUID REFERENCES users(id) ON DELETE SET NULL,
  action VARCHAR(255) NOT NULL,
  resource_type VARCHAR(100),
  resource_id UUID,
  changes JSONB,
  ip_address INET,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_audit_user ON audit_logs(user_id, created_at DESC);
CREATE INDEX idx_audit_action ON audit_logs(action, created_at DESC);
```

The Docker image will automatically run this on first startup.

### Step 5: Backend Dockerfile

Create `backend/Dockerfile`:

```dockerfile
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci

FROM node:20-alpine
WORKDIR /app
ENV NODE_ENV=production
COPY --from=builder /app/node_modules ./node_modules
COPY . .

EXPOSE 3000

HEALTHCHECK --interval=10s --timeout=5s --retries=3 \
  CMD npm run health || exit 1

CMD ["npm", "start"]
```

### Step 6: Start Services

```bash
# Start in background (daemonized)
docker-compose up -d

# View logs
docker-compose logs -f api
docker-compose logs -f postgres

# Verify health
curl http://localhost:3000/health
# Expected: { "status": "ok", "database": "connected", "version": "1.0.0" }

# Verify PostgreSQL is running
docker exec diabetic-ai-postgres psql -U admin -d diabetic_ai -c "\dt"
# Should list: users, glucose_readings, audit_logs
```

### Step 7: Connect Mobile App

**For iOS/Android simulator on same machine:**
```
API_URL=http://localhost:3000
WEBSOCKET_URL=ws://localhost:3000
```

**For real device on home WiFi:**
```
API_URL=http://192.168.x.x:3000  (replace x.x with your machine's LAN IP)
WEBSOCKET_URL=ws://192.168.x.x:3000
```

**For remote access (tunneling):**
```bash
# Use ngrok (free tier for dev)
ngrok http 3000
# Copy the generated HTTPS URL: https://xxxx-xx-xxx-xx.ngrok.io
# Use that as API_URL in the mobile app
```

### Step 8: Manual Backups

```bash
# Create backup
docker exec diabetic-ai-postgres pg_dump \
  -U admin \
  -d diabetic_ai \
  --format=custom \
  > ./backups/diabetic_ai_$(date +%Y%m%d_%H%M%S).dump

# Restore from backup (if needed)
docker exec -i diabetic-ai-postgres pg_restore \
  -U admin \
  -d diabetic_ai \
  < ./backups/diabetic_ai_20260319_120000.dump

# Export to CSV (for data sharing)
docker exec diabetic-ai-postgres psql \
  -U admin -d diabetic_ai \
  -c "COPY glucose_readings TO STDOUT WITH CSV HEADER" \
  > glucose_export.csv
```

### Step 9: Stopping Services

```bash
# Stop (preserves data)
docker-compose down

# Stop and remove volumes (DELETES DATA)
docker-compose down -v

# Stop specific service
docker-compose stop api
docker-compose stop postgres
```

---

## Section 5: Risks & Tradeoffs

### Uptime & Availability

**Local Docker:**
- Uptime depends on Seb's machine/server
- If machine restarts: services restart (but data is persistent in volumes)
- No automatic failover or redundancy
- Suitable for 1 pilot user; not suitable for production

**Mitigation (Phase 1):**
- Seb's machine must stay powered on during testing sessions
- Data is safe (persisted to disk volumes)
- If machine crashes, restart Docker Compose (`docker-compose up -d`) to resume
- No SLA expected for Phase 1 (Seb understands it's a development environment)

**When to migrate (Phase 2):**
- When recruiting real users who expect 24/7 availability
- Or when running background jobs that need constant uptime (e.g., daily summaries at specific times)

### Network Access

**Local Docker challenges:**

| Scenario | Solution | Notes |
|---|---|---|
| **Testing on same WiFi** | Use machine's LAN IP (192.168.x.x:3000) | No special setup needed |
| **Testing from different WiFi** | ngrok tunneling (free tier) | Generates temporary HTTPS URL |
| **Remote access over internet** | VPN to home network + ngrok | Higher latency; for testing only |
| **Production deployment** | Migrate to AWS (Phase 2) | Real URLs, proper DNS, etc. |

**Phase 1 acceptable:** Testing is local or via ngrok. No public internet exposure.

### Backup & Recovery

**Responsibility:**
- Seb manually runs `pg_dump` before major changes
- Backups stored locally and optionally synced to cloud storage (S3, GitHub, etc.)
- No automatic backups like Phase 2 AWS RDS provides

**Procedure:**
```bash
# Add this to a cron job or reminder (weekly)
docker exec diabetic-ai-postgres pg_dump \
  -U admin diabetic_ai \
  --format=custom \
  > ~/Dropbox/backups/diabetic_ai_$(date +%Y%m%d).dump
```

**Recovery:**
- If PostgreSQL volume is deleted: Restore from backup (1–2 min process)
- If Seb's machine dies: Backup is lost (no redundancy in Phase 1)

**Mitigations:**
- Store backups in 2–3 places (local external drive + cloud storage like Dropbox, S3, or GitHub)
- Weekly reminder to run backup

**Phase 2 improvement:** AWS RDS automatic backups (7-day retention, cross-region replication)

### Security

**Local Docker security posture:**

| Aspect | Phase 1 Status | Mitigation |
|---|---|---|
| **Network** | HTTP localhost, LAN IP only | No public internet exposure |
| **Database auth** | Single admin user with dev password | Acceptable for dev; must change for prod |
| **Secrets** | .env file (local disk) | Keep .env in .gitignore; don't commit |
| **Encryption at rest** | Docker volume (ext4 filesystem) | Data on disk is not encrypted (dev acceptable) |
| **TLS/HTTPS** | Self-signed cert on localhost | Acceptable for dev; Phase 2 uses prod certs |
| **Audit logs** | Written to PostgreSQL | Tracks all data modifications (GDPR compliance) |

**Phase 1 acceptable:** No external threat model. Seb's machine, trusted network.

**Phase 2 (real users) must include:**
- Encryption at rest (EBS volumes with AWS KMS)
- Real HTTPS certificates (AWS Certificate Manager)
- Multi-user auth with strong password policy
- Regular security audits
- HIPAA-compliant logging and monitoring

### Scalability

**Local Docker limitations:**

| Limit | Phase 1 Capacity | When to migrate |
|---|---|---|
| **CPU** | 1–2 cores | > 5 concurrent users |
| **RAM** | 8–16 GB | > 10 concurrent users |
| **Disk** | 50–100 GB | > 1 TB historical data |
| **Network** | Home/office internet | > 100 users |
| **Concurrent connections** | ~50 WebSocket | > 50 concurrent users |

**For Phase 1 (Seb only):** Zero scalability concerns. Single user, minimal traffic.

**Migration timing:** When Phase 2 adds real users (Week 13+), AWS infrastructure scales automatically.

---

## Section 6: Comparison Table

| Platform | Backend Hosting | Database | Total/mo (£) | Scalability | Suitable for Phase 1 |
|---|---|---|---|---|---|
| **Local Docker** ⭐⭐⭐ | Dev machine/home server | PostgreSQL container | **£0** | 1 user only | ✅ **YES** — Founder decision |
| **Railway** | Docker container (cloud) | PostgreSQL plugin | **£8–12** | 5–50 users | ✅ Alternative (if wanted uptime) |
| **Render** | Web service | PostgreSQL | **£10–14** | 5–50 users | ✅ Alternative |
| **Fly.io** | Micro VM | PostgreSQL | **£12–18** | Global regions | ✅ Alternative (overkill) |
| **AWS RDS+ECS** | ECS Fargate | RDS db.t3.micro | **£30–45** | 50+ users | ✅ Phase 2 target |

### Analysis

**Local Docker (SELECTED FOR PHASE 1):**
- **Pros:** Zero cost, full control, easy iteration, no external dependencies
- **Cons:** Requires Seb's machine to stay on, no automatic backups, not 24/7 uptime
- **Best for:** 1 founder pilot user who understands it's development
- **Migrate when:** Phase 2 adds real users needing constant availability

**Railway (NOT SELECTED, but valid alternative):**
- If uptime > cost was the concern
- Good failover from local Docker if development laptop fails
- Easy GitHub auto-deploy

**AWS (DEFERRED TO PHASE 2):**
- Real production readiness
- Enterprise compliance
- Suitable when 5+ real users + HIPAA requirements

---

## Implementation Recommendation

**Use Local Docker Compose for Phase 1. Migrate to AWS when Phase 2 begins.**

**Immediate actions (Week 1, 1–2 hours of work):**
1. MVP Engineer sets up docker-compose.yml in Git repo
2. MVP Engineer creates init-db.sql with schema
3. MVP Engineer configures .env (development secrets)
4. MVP Engineer and Seb test locally: `docker-compose up -d`
5. Verify `/health` endpoint responds
6. Connect mobile app to localhost:3000 (or LAN IP if remote)
7. Test Dexcom sandbox OAuth flow

**Migration trigger (Phase 1 → Phase 2):**
- Week 13: Phase 2 pilot recruitment starts
- Ops Lead plans AWS migration (RDS + ECS)
- Data is exported: `pg_dump` from local Docker → AWS RDS restore
- Timeline for Phase 2 AWS deployment: 1–2 weeks

**Cost savings (Phase 1):**
- Railway alternative: ~£100 over 12 weeks
- Local Docker: **£0** ✅
- **Total Phase 1 infrastructure cost: £0**

**When Phase 2 launches (Week 13+):**
- AWS costs begin: ~£50–100/month
- Funded by Phase 2 revenue model (to be determined)

---

## Deployment Checklist (MVP Engineer + Ops Lead)

- [ ] Docker + Docker Compose installed (v24+)
- [ ] `docker-compose.yml` created and tested locally
- [ ] `.env` file created (secrets configured)
- [ ] `init-db.sql` schema deployed
- [ ] PostgreSQL container starts and health-checks pass
- [ ] Backend API container starts and responds to `/health`
- [ ] Mobile app connects to `http://localhost:3000` (simulator) or LAN IP (device)
- [ ] Dexcom sandbox OAuth flow tested
- [ ] Manual backup script documented (`pg_dump` command in README)
- [ ] All team members have docker-compose.yml in Git repo
- [ ] `.env` added to `.gitignore` (secrets never committed)

---

*Document updated by Ops Lead (2026-03-19) to reflect founder decision: Local Docker Compose Phase 1, AWS migration Phase 2+.*
*All costs are estimates; actual infrastructure spend for Phase 1: £0.*
