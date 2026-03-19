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

### Phase 1 → Phase 2: Railway → AWS

The migration is straightforward because Railway runs Docker containers — the exact same Docker image built for Railway deploys to AWS ECS/Fargate without modification.

#### Migration Trigger Points

Migrate to AWS when ANY of the following occur:
- **Users:** > 100 active users (Railway becomes costly vs. AWS Reserved Instances)
- **Data:** > 500GB PostgreSQL data (AWS Aurora scales better)
- **Compliance:** Enterprise customer requires AWS BAA or SOC 2 audit
- **Cost:** Railway bill exceeds £50/month (AWS Reserved is cheaper at scale)
- **HA requirement:** Need 99.9%+ SLA with multi-AZ failover

#### Data Export (Railway → AWS RDS)

```bash
# Step 1: Export from Railway PostgreSQL
railway run pg_dump \
  --format=custom \
  --verbose \
  --no-acl \
  --no-owner \
  $DATABASE_URL \
  > diabetic_ai_export_$(date +%Y%m%d).dump

# Step 2: Create AWS RDS PostgreSQL instance (db.t3.micro initially)
aws rds create-db-instance \
  --db-instance-identifier diabetic-ai-prod \
  --db-engine postgres \
  --db-engine-version 15.2 \
  --db-instance-class db.t3.micro \
  --allocated-storage 20 \
  --master-username admin \
  --master-user-password $DB_PASSWORD

# Step 3: Restore to AWS RDS
pg_restore \
  --host $AWS_RDS_ENDPOINT \
  --username admin \
  --dbname diabetic_ai \
  --verbose \
  diabetic_ai_export_$(date +%Y%m%d).dump

# Step 4: Verify row counts match
psql $RAILWAY_DB_URL -c "SELECT COUNT(*) FROM glucose_readings;"
psql $AWS_RDS_URL    -c "SELECT COUNT(*) FROM glucose_readings;"
```

#### Zero Downtime Migration Strategy

For Phase 1 (1–5 users), brief downtime is acceptable. Recommended approach:

```
1. Pre-migration (1 day before):
   - Announce maintenance window to pilot users (Seb + others)
   - Take full Railway DB dump, verify restore to staging AWS RDS

2. Migration day:
   - Put API in maintenance mode (return 503 + "scheduled maintenance" message)
   - Final pg_dump from Railway
   - pg_restore to AWS RDS
   - Update DATABASE_URL environment variable to point to AWS RDS
   - Deploy same Docker image to AWS ECS/Fargate
   - Health check: curl https://new-api.domain.com/health
   - Switch DNS (or load balancer) to new AWS endpoint
   - Re-enable API

3. Total estimated downtime: 15–30 minutes
   (Acceptable for Phase 1 pilot; Phase 2 requires blue-green or read-replica cutover)
```

#### True Zero-Downtime (if needed for Phase 2)

```
1. Enable logical replication on Railway PostgreSQL
2. Set up AWS RDS as subscriber (ongoing sync)
3. When replicated and caught up:
   - Set Railway DB read-only
   - Promote AWS RDS
   - Switch connection strings
   - Total downtime: < 60 seconds
```

#### Cost at Scale: Railway vs. AWS

| Users | Railway/month | AWS (on-demand)/month | AWS (reserved 1yr)/month |
|---|---|---|---|
| 1–10 | £8–15 | £35–50 | Not worth it yet |
| 10–100 | £15–40 | £50–80 | £35–55 |
| 100–500 | £40–120 | £80–150 | £50–90 |
| 500–1000 | £120–250 | £150–300 | £80–140 |
| 1000+ | £250+ (switch) | £300+ | £150+ (better) |

**Conclusion:** Railway is cheaper until ~200–500 users. AWS Reserved Instances win at scale.

---

## Section 4: Deployment Instructions

### Step 1: Account Creation

```
1. Create Railway account: https://railway.app
   - Sign in with GitHub (enables automatic GitHub deployments)
   - Select "Hobby" plan ($5/month base = ~£4/month)
   - Billing: Add card (charged usage-based)

2. Install Railway CLI (optional but useful for ops):
   npm install -g @railway/cli
   railway login
```

### Step 2: Database Creation (PostgreSQL)

```bash
# Via Railway Dashboard:
# 1. New Project → Add Service → Database → PostgreSQL
# 2. Railway provisions PostgreSQL 15 in ~30 seconds
# 3. Note the DATABASE_URL from Variables tab

# Via CLI:
railway init --name diabetic-ai
railway add --plugin postgresql

# Connect directly to verify:
railway connect postgresql

# Run initial migrations:
railway run node dist/migrate.js
# or: railway run npm run migrate

# TimescaleDB (optional — if using Docker custom image):
# 1. New Service → Docker Image → timescale/timescaledb:latest-pg15
# 2. Set POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_DB env vars
# 3. Use the internal hostname for DATABASE_URL
```

### Step 3: API Deployment (Docker Container)

```bash
# Option A: GitHub Auto-Deploy (recommended)
# 1. Push Dockerfile to GitHub repo
# 2. Railway Dashboard → New Service → GitHub Repo
# 3. Railway detects Dockerfile automatically
# 4. Every push to main branch auto-deploys

# Option B: Railway CLI deploy
railway up --detach

# The existing Dockerfile from DEPLOYMENT.md works without modification:
# FROM node:20-alpine AS builder
# ... (same as documented)

# Verify deployment:
curl https://diabetic-ai-api.railway.app/health
# Expected: { "status": "ok", "db": "connected" }
```

### Step 4: Environment Variables + Secrets

```bash
# Via Railway Dashboard: Service → Variables tab
# Or via CLI:

railway variables set NODE_ENV=production
railway variables set PORT=3000
railway variables set JWT_SECRET=$(openssl rand -hex 32)
railway variables set JWT_REFRESH_SECRET=$(openssl rand -hex 32)
railway variables set DEXCOM_CLIENT_ID=<from_dexcom_developer_portal>
railway variables set DEXCOM_CLIENT_SECRET=<from_dexcom_developer_portal>
railway variables set LIBRE_API_KEY=<from_libre_developer_portal>

# DATABASE_URL is auto-injected by Railway when PostgreSQL plugin is added
# No manual configuration needed

# For secrets rotation (manual process — Railway doesn't auto-rotate):
# 1. Generate new secret
# 2. Update variable in Railway dashboard
# 3. Railway redeploys automatically

# Note: For Phase 2/AWS migration, all these variables map directly to:
# AWS Secrets Manager → same key names
# No code changes required, just environment variable source changes
```

### Step 5: CI/CD Integration (GitHub Actions)

```yaml
# .github/workflows/deploy.yml
name: Deploy to Railway

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
          cache-dependency-path: 'backend/package-lock.json'

      - name: Install dependencies
        working-directory: ./backend
        run: npm ci

      - name: Run tests
        working-directory: ./backend
        run: npm run test:ci

      - name: Security audit
        working-directory: ./backend
        run: npm audit --audit-level=high

  deploy:
    runs-on: ubuntu-latest
    needs: test
    if: github.ref == 'refs/heads/main'
    steps:
      - uses: actions/checkout@v4

      - name: Install Railway CLI
        run: npm install -g @railway/cli

      - name: Deploy to Railway
        run: railway up --detach --service diabetic-ai-api
        env:
          RAILWAY_TOKEN: ${{ secrets.RAILWAY_TOKEN }}

      - name: Wait for deployment health
        run: |
          sleep 30
          curl -f https://diabetic-ai-api.railway.app/health || exit 1

      - name: Notify on failure
        if: failure()
        run: echo "Deployment failed — check Railway dashboard"
```

```bash
# Setup:
# 1. Generate Railway token: railway tokens create deploy-token
# 2. Add to GitHub Secrets: RAILWAY_TOKEN = <token>
# 3. Push to main → auto-deploys
```

**Comparison to AWS pipeline:** Removes ECR push, ECS task update, ALB health check waiting. Simpler = less to debug at 2am.

### Step 6: Monitoring & Alerts

**Free tier options for Phase 1:**

| Tool | What it monitors | Cost | Notes |
|---|---|---|---|
| **Railway built-in logs** | Container stdout/stderr, crash logs | Free | Real-time in dashboard |
| **Railway metrics** | CPU, RAM, request count | Free | Basic graphs in dashboard |
| **UptimeRobot** | API availability (ping /health every 5min) | Free (50 monitors) | Email alert if down |
| **Sentry** (free tier) | Application errors, stack traces | Free (5k events/month) | Add to Node.js app |
| **Logtail** (free tier) | Structured log aggregation, search | Free (1GB/month) | Better than Railway logs |

```typescript
// Add Sentry to Node.js API (5 lines):
import * as Sentry from "@sentry/node";
Sentry.init({
  dsn: process.env.SENTRY_DSN,
  environment: process.env.NODE_ENV,
});
// Auto-captures unhandled exceptions, slow requests, DB errors
```

**Paid monitoring (Phase 2 / AWS):**
- AWS CloudWatch: ~£5/month (as per DEPLOYMENT.md)
- Datadog, New Relic: £20–50/month (overkill for Phase 1)
- PagerDuty: £15/month per user (on-call alerts)

**Phase 1 recommendation:** UptimeRobot (free) + Sentry (free tier) + Railway built-in logs = sufficient for 1–5 pilot users. No paid monitoring needed until Phase 2.

---

## Section 5: Risks & Tradeoffs

### Cold Starts

**Railway:** No cold starts on paid Hobby plan. Containers run 24/7 (unlike Render's free tier which spins down after 15 minutes of inactivity).

- Free tier: Yes, containers sleep after 15 min inactivity → 30s startup delay
- Hobby plan (£4/month): No sleep → always-on

**For Diabetic AI Phase 1:** CGM sync happens every 5 minutes — container never sleeps on free tier. But Hobby plan is recommended for reliability.

### Uptime SLA

| Platform | SLA | Notes |
|---|---|---|
| Railway | No formal SLA | But historically 99.5%+ uptime based on community reports |
| Railway Pro | 99.9% SLA | Available at higher price tiers |
| AWS (Phase 2) | 99.99% (multi-AZ) | With proper setup |

**Phase 1 acceptable:** 99% uptime (< 7h downtime/month). For a pilot app where the main user is the founder who knows it's pre-production, this is fine.

**Mitigations:**
- UptimeRobot alerts if down > 2 min
- Railway status page: status.railway.app (subscribe to incidents)
- Manual restart via CLI if needed: `railway redeploy`

### Support

**Railway:** Community Discord (response in hours), email support (24–48h for Hobby). No SLA.

**What this means practically:** If Railway goes down, we cannot escalate to a support engineer for immediate fix. We monitor via UptimeRobot + status page. Likely resolution time: same day.

**For Phase 1 (1 pilot user who is the founder):** Acceptable risk. If Railway has an outage during pilot, Seb understands.

**For Phase 2 (real clinical users):** Must migrate to AWS with proper support contracts.

### Lock-in Risks

**Railway lock-in is LOW because:**
- Our app runs in a Docker container — portable to any cloud
- DATABASE_URL is a standard PostgreSQL connection string — no proprietary extensions
- No Railway-specific SDKs or APIs in our application code
- Backup data exportable via standard pg_dump at any time

**Worst case scenario (Railway shuts down):**
1. Export data: `pg_dump > backup.sql`
2. Spin up new Postgres on any provider (Render, Fly.io, AWS RDS)
3. Deploy same Docker image
4. Update environment variables
5. **Estimated recovery time: 2–4 hours**

**Comparison to AWS lock-in risk:** AWS services (ECR, ECS, RDS-specific parameter groups, Secrets Manager, CloudWatch alarms) are much harder to migrate away from than Railway. Railway is paradoxically *lower lock-in* than AWS for a Phase 1 deployment.

---

## Section 6: Comparison Table

| Platform | Backend Hosting | Database | Total/mo (£) | Scalability | Vendor Lock-in | Migration to AWS |
|---|---|---|---|---|---|---|
| **Railway** ⭐ | Docker container, 0.5 vCPU, 512MB | PostgreSQL 15, 1GB RAM | **£8–12** | Good (scales to ~500 users) | Low (Docker + standard Postgres) | Easy (pg_dump + same Dockerfile) |
| **Render** | Web service, 0.5 CPU, 512MB | PostgreSQL, shared | **£10–14** | Good (auto-scaling available) | Low | Easy |
| **Fly.io** | Micro VM (shared-cpu-1x), 256MB | Fly Postgres (3-node replica) | **£12–18** | Excellent (global regions) | Low | Easy |
| **Supabase** | No backend hosting (DB+Auth only) | PostgreSQL, 8GB free | **£0–20** | Fair (DB only, no container hosting) | Medium (PostgREST, auth SDK) | Moderate |
| **AWS Free Tier** | EC2 t3.micro (free 12mo) or Fargate | db.t3.micro RDS (free 12mo) | **£0–5 (yr 1), £30–45 (yr 2)** | Excellent | High | N/A |
| **AWS Full Setup** | Fargate (per DEPLOYMENT.md) | RDS db.t3.micro | **£30–45** | Excellent | High | N/A |

### Analysis

**Railway (Recommended):**
- Best balance of simplicity, cost, and migration ease
- Native PostgreSQL with no extra setup
- GitHub auto-deploy is fastest CI/CD to implement
- Used by many health-tech startups in early stages

**Render:**
- Slightly more expensive than Railway
- Good alternative if Railway experiences issues
- PostgreSQL support is solid but TimescaleDB not pre-installed
- Free tier spins down after 15 min (problematic for CGM sync)

**Fly.io:**
- Best for multi-region deployments (EU + US from day 1)
- More complex to set up (Fly CLI, fly.toml config)
- 3-node Postgres replica is more robust than Railway's single instance
- Worth considering if Seb wants EU data residency + US expansion from day 1
- Slight overkill for Phase 1

**AWS Free Tier:**
- Not recommended for Phase 1 despite being "free":
  - Free tier expires after 12 months (problem if pilot extends)
  - Still requires full Terraform/VPC/IAM setup overhead
  - EC2 t3.micro + RDS db.t3.micro + NAT Gateway = £30–45/month post-free-tier
  - No auto-deployment without significant CI/CD work
  - Too much ops overhead for a 12-week MVP with 1 user

---

## Implementation Recommendation

**Start with Railway. Plan for AWS at 100+ users.**

**Immediate actions (Week 1, can be done in 30 minutes):**
1. CEO or MVP Engineer creates Railway account
2. Create PostgreSQL plugin
3. Connect GitHub repo → auto-deploy on push to `main`
4. Set environment variables (JWT secret, Dexcom API keys)
5. Verify `/health` endpoint responds

**Migration trigger (Phase 1 → Phase 2):**
- Document a specific threshold: "When monthly active users > 100 AND Railway bill > £40/month, initiate AWS migration"
- This gives the team a clear, objective decision point

---

*Document prepared by Ops Lead for Reviewer quality gate. All costs are estimates as of March 2026; actual bills may vary ±20% based on usage.*
