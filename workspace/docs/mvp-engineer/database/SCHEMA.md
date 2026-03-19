# Database Schema v1 — Diabetic AI MVP

**Date:** 2026-03-17  
**Version:** 1.0  
**Status:** Phase 1 Design  
**Database:** PostgreSQL 15+ with TimescaleDB extension

---

## Overview

This document defines the PostgreSQL schema for Diabetic AI MVP. All tables include:
- UUID primary keys (using `uuid-ossp` extension)
- `createdAt` and `updatedAt` timestamps (UTC)
- Audit logging via triggers
- Encryption for sensitive fields (app-level or column-level)

---

## Schema Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER                                     │
│  id (PK), email (UNIQUE), passwordHash, timezone, etc.          │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ├─ 1 : N
                           ↓
┌──────────────────────────────────────────────────────────────────┐
│ GLUCOSE_READING (TimescaleDB Hypertable)                        │
│  id (PK), userId (FK), timestamp, value, source, ...            │
│  Indexes: (userId, timestamp DESC)                              │
└──────────────────────────────────────────────────────────────────┘

                           │
                           ├─ 1 : N ├─────────────────────────┐
                           ↓                                    ↓
┌──────────────────────────────────────────────────────────────────┐
│ INSULIN_EVENT                          │ FOOD_ENTRY             │
│  id (PK), userId (FK), timestamp,      │  id (PK), userId (FK),│
│  type, units, insulinName, ...         │  timestamp, carbs, ... │
└──────────────────────────────────────────────────────────────────┘
                           │
                           ├─ 1 : N ├─────────────────────────┐
                           ↓                                    ↓
┌──────────────────────────────────────────────────────────────────┐
│ ACTIVITY_ENTRY                         │ SLEEP_ENTRY            │
│  id (PK), userId (FK), timestamp,      │  id (PK), userId (FK),│
│  type, durationMinutes, intensity, ... │  date, bedtime, ...    │
└──────────────────────────────────────────────────────────────────┘

                           │
                           ├─ 1 : N
                           ↓
┌──────────────────────────────────────────────────────────────────┐
│ PERSONAL_RULE                                                    │
│  id (PK), userId (FK), ruleText, category, accuracy%, ...       │
└──────────────────────────────────────────────────────────────────┘

                           │
                           ├─ 1 : N
                           ↓
┌──────────────────────────────────────────────────────────────────┐
│ REGIME                                                           │
│  id (PK), userId (FK), name, mealsPerDay, mealTimings, ...      │
└──────────────────────────────────────────────────────────────────┘

                           │
                           ├─ 1 : N
                           ↓
┌──────────────────────────────────────────────────────────────────┐
│ AUDIT_LOG                                                        │
│  id (PK), userId (FK), action, resourceType, resourceId, ...    │
└──────────────────────────────────────────────────────────────────┘
```

---

## 1. TABLE: users

Stores user profiles, authentication, settings.

```sql
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  
  -- Authentication
  email VARCHAR(255) UNIQUE NOT NULL,
  passwordHash VARCHAR(255) NOT NULL, -- bcrypt
  
  -- Profile
  fullName VARCHAR(255) NOT NULL,
  timezone VARCHAR(50) NOT NULL DEFAULT 'UTC', -- IANA timezone
  diabetesType VARCHAR(20) NOT NULL CHECK (diabetesType IN ('type1', 'type2', 'gestational')),
  
  -- Settings
  targetGlucoseMin SMALLINT NOT NULL DEFAULT 80 CHECK (targetGlucoseMin BETWEEN 20 AND 600),
  targetGlucoseMax SMALLINT NOT NULL DEFAULT 140 CHECK (targetGlucoseMax BETWEEN 20 AND 600),
  insulinSensitivityFactor DECIMAL(5,2) NOT NULL DEFAULT 2.5 CHECK (insulinSensitivityFactor BETWEEN 0.5 AND 10),
  
  -- CGM Integration
  cgmProvider VARCHAR(50) CHECK (cgmProvider IN ('dexcom', 'freestyle', 'medtronic', 'abbott', NULL)),
  cgmAccessToken TEXT, -- encrypted (app-level or column-level)
  cgmRefreshToken TEXT, -- encrypted
  cgmLastSync TIMESTAMP WITH TIME ZONE,
  cgmTokenExpiresAt TIMESTAMP WITH TIME ZONE,
  
  -- Data Sharing Consent
  allowResearchData BOOLEAN NOT NULL DEFAULT false,
  allowAnalytics BOOLEAN NOT NULL DEFAULT true,
  
  -- Audit
  createdAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updatedAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
  lastLoginAt TIMESTAMP WITH TIME ZONE,
  
  -- Soft Delete (optional for Phase 1)
  deletedAt TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_createdAt ON users(createdAt DESC);
```

---

## 2. TABLE: glucose_readings

Time-series table (TimescaleDB hypertable) for glucose readings.

```sql
-- Enable TimescaleDB extension (if not already enabled)
CREATE EXTENSION IF NOT EXISTS timescaledb CASCADE;

CREATE TABLE glucose_readings (
  id UUID DEFAULT gen_random_uuid(),
  userId UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  timestamp TIMESTAMP WITH TIME ZONE NOT NULL,
  value SMALLINT NOT NULL CHECK (value BETWEEN 20 AND 600), -- mg/dL
  source VARCHAR(20) NOT NULL CHECK (source IN ('cgm', 'manual', 'estimated')),
  
  -- CGM Metadata
  cgmDeviceId VARCHAR(255), -- device serial/ID from CGM provider
  isCalibration BOOLEAN DEFAULT false,
  
  -- Audit
  createdAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
  
  PRIMARY KEY (id, timestamp)
);

-- Convert to hypertable (enables time-series optimization)
SELECT create_hypertable(
  'glucose_readings',
  'timestamp',
  'userId',
  4, -- 4-chunk intervals (e.g., hourly)
  if_not_exists => TRUE
);

-- Enable compression for older data (>7 days)
ALTER TABLE glucose_readings SET (
  timescaledb.compress,
  timescaledb.compress_segmentby = 'userId',
  timescaledb.compress_orderby = 'timestamp DESC'
);

SELECT add_compression_policy(
  'glucose_readings',
  INTERVAL '7 days',
  if_not_exists => TRUE
);

-- Indexes for common queries
CREATE INDEX idx_glucose_userId_timestamp ON glucose_readings (userId, timestamp DESC);
CREATE INDEX idx_glucose_source ON glucose_readings (source);
```

**Notes:**
- Hypertable partitioned by `timestamp` and `userId` for optimal query performance
- Auto-compression after 7 days reduces storage by ~90%
- Expected growth: ~288 readings/day per user (5-min intervals from CGM)

---

## 3. TABLE: insulin_events

Logs insulin administration.

```sql
CREATE TABLE insulin_events (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  userId UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  timestamp TIMESTAMP WITH TIME ZONE NOT NULL,
  type VARCHAR(20) NOT NULL CHECK (type IN ('rapid', 'short', 'intermediate', 'long', 'mixed')),
  units DECIMAL(5,2) NOT NULL CHECK (units BETWEEN 0.5 AND 50),
  insulinName VARCHAR(100) NOT NULL, -- e.g., "NovoLog", "Humalog", "Lantus"
  
  -- Relationships
  linkedFoodId UUID REFERENCES food_entries(id) ON DELETE SET NULL,
  
  -- Notes
  notes TEXT,
  
  -- Audit
  createdAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updatedAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_insulin_userId_timestamp ON insulin_events (userId, timestamp DESC);
CREATE INDEX idx_insulin_linkedFood ON insulin_events (linkedFoodId);
```

---

## 4. TABLE: food_entries

Logs food intake.

```sql
CREATE TABLE food_entries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  userId UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  timestamp TIMESTAMP WITH TIME ZONE NOT NULL,
  
  -- Food Details
  description TEXT NOT NULL,
  carbs DECIMAL(6,1) NOT NULL CHECK (carbs BETWEEN 0 AND 500),
  protein DECIMAL(6,1),
  fat DECIMAL(6,1),
  
  -- Nutrition Properties
  glycemicIndex SMALLINT CHECK (glycemicIndex BETWEEN 0 AND 100),
  glycemicLoad DECIMAL(6,2),
  
  -- Relationships
  linkedInsulinId UUID REFERENCES insulin_events(id) ON DELETE SET NULL,
  linkedActivityId UUID REFERENCES activity_entries(id) ON DELETE SET NULL,
  
  -- Notes
  notes TEXT,
  
  -- Audit
  createdAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updatedAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_food_userId_timestamp ON food_entries (userId, timestamp DESC);
CREATE INDEX idx_food_linkedInsulin ON food_entries (linkedInsulinId);
CREATE INDEX idx_food_linkedActivity ON food_entries (linkedActivityId);
```

---

## 5. TABLE: activity_entries

Logs physical activity.

```sql
CREATE TABLE activity_entries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  userId UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  timestamp TIMESTAMP WITH TIME ZONE NOT NULL,
  
  -- Activity Details
  type VARCHAR(20) NOT NULL CHECK (type IN ('walk', 'run', 'cycle', 'swim', 'gym', 'sport', 'other')),
  durationMinutes SMALLINT NOT NULL CHECK (durationMinutes BETWEEN 1 AND 1440),
  intensity VARCHAR(20) NOT NULL CHECK (intensity IN ('light', 'moderate', 'vigorous')),
  
  -- Calorie Estimation
  estimatedCaloriesBurned SMALLINT,
  
  -- Notes
  notes TEXT,
  
  -- Audit
  createdAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updatedAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_activity_userId_timestamp ON activity_entries (userId, timestamp DESC);
```

---

## 6. TABLE: sleep_entries

Logs sleep data (one entry per user per day).

```sql
CREATE TABLE sleep_entries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  userId UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  date DATE NOT NULL,
  
  -- Sleep Timing
  bedtimeUtc TIMESTAMP WITH TIME ZONE NOT NULL,
  wakeTimeUtc TIMESTAMP WITH TIME ZONE NOT NULL,
  durationMinutes SMALLINT GENERATED ALWAYS AS (
    EXTRACT(EPOCH FROM (wakeTimeUtc - bedtimeUtc))::INTEGER / 60
  ) STORED,
  
  -- Quality
  qualityScore SMALLINT NOT NULL CHECK (qualityScore BETWEEN 1 AND 10),
  restlessness SMALLINT CHECK (restlessness BETWEEN 0 AND 100),
  
  -- Notes
  notes TEXT,
  
  -- Audit
  createdAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updatedAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
  
  -- Constraint: one sleep entry per user per day
  UNIQUE (userId, date)
);

CREATE INDEX idx_sleep_userId_date ON sleep_entries (userId, date DESC);
```

---

## 7. TABLE: personal_rules

AI-discovered or user-created rules.

```sql
CREATE TABLE personal_rules (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  userId UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  -- Rule Details
  ruleText TEXT NOT NULL,
  category VARCHAR(50) NOT NULL CHECK (category IN ('food', 'activity', 'insulin', 'sleep', 'other')),
  
  -- Statistics
  occurrenceCount SMALLINT NOT NULL DEFAULT 1 CHECK (occurrenceCount >= 1),
  accuracyPercent SMALLINT NOT NULL DEFAULT 50 CHECK (accuracyPercent BETWEEN 0 AND 100),
  
  -- Status
  isActive BOOLEAN NOT NULL DEFAULT true,
  userConfidence SMALLINT CHECK (userConfidence BETWEEN 1 AND 10),
  
  -- Relationships (optional, for traceability)
  linkedDataId UUID, -- Reference to glucose, food, or activity entry
  
  -- Audit
  discoveredAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
  createdAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updatedAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_rules_userId ON personal_rules (userId);
CREATE INDEX idx_rules_category ON personal_rules (category);
CREATE INDEX idx_rules_isActive ON personal_rules (isActive);
```

---

## 8. TABLE: regimes

User's insulin and meal schedules.

```sql
CREATE TABLE regimes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  userId UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  -- Metadata
  name VARCHAR(255) NOT NULL,
  description TEXT,
  isActive BOOLEAN NOT NULL DEFAULT false,
  source VARCHAR(50) NOT NULL CHECK (source IN ('ai_suggested', 'user_created', 'template')) DEFAULT 'user_created',
  
  -- Schedule
  mealsPerDay SMALLINT NOT NULL CHECK (mealsPerDay BETWEEN 1 AND 10),
  mealTimings JSONB NOT NULL, -- e.g., ["07:00", "12:30", "18:00"]
  
  -- Insulin Schedule (stored as JSONB for flexibility)
  insulinSchedule JSONB NOT NULL, -- e.g., [{ mealIndex: 0, insulinRatio: 10, bolusType: "rapid" }, ...]
  
  -- Activity Recommendations
  recommendedActivities JSONB, -- e.g., ["walk", "gym"]
  
  -- AI Metadata (optional)
  aiSuggestionMeta JSONB, -- e.g., { confidenceScore: 0.87, reasonForSuggestion: "..." }
  
  -- Audit
  createdAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updatedAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_regime_userId ON regimes (userId);
CREATE INDEX idx_regime_isActive ON regimes (isActive);
```

**Note:** JSONB allows flexibility for Phase 1 and easy schema evolution in Phase 2.

Example `insulinSchedule`:
```json
[
  { "mealIndex": 0, "insulinRatio": 10, "bolusType": "rapid" },
  { "mealIndex": 1, "insulinRatio": 12, "bolusType": "rapid" },
  { "mealIndex": 2, "insulinRatio": 11, "bolusType": "rapid" }
]
```

---

## 9. TABLE: audit_logs

Comprehensive audit trail for GDPR/HIPAA compliance.

```sql
CREATE TABLE audit_logs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  userId UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  -- Action Metadata
  action VARCHAR(100) NOT NULL, -- e.g., "create_glucose", "update_insulin", "delete_food"
  resourceType VARCHAR(50) NOT NULL, -- e.g., "glucose", "insulin", "food"
  resourceId UUID, -- ID of modified resource
  
  -- Change Details
  changesSummary JSONB, -- e.g., { before: {...}, after: {...} }
  
  -- Request Metadata
  ipAddress INET,
  userAgent TEXT,
  
  -- Audit
  timestamp TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
  
  -- Retention: 7 years (healthcare compliance)
  -- Soft delete: deletionScheduledAt (Phase 2)
  deletionScheduledAt TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_audit_userId_timestamp ON audit_logs (userId, timestamp DESC);
CREATE INDEX idx_audit_resourceType ON audit_logs (resourceType);
CREATE INDEX idx_audit_action ON audit_logs (action);
```

---

## 10. TABLE: cgm_sync_logs

Track CGM sync history and errors.

```sql
CREATE TABLE cgm_sync_logs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  userId UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  -- Sync Details
  syncStartedAt TIMESTAMP WITH TIME ZONE NOT NULL,
  syncCompletedAt TIMESTAMP WITH TIME ZONE,
  status VARCHAR(20) NOT NULL CHECK (status IN ('in_progress', 'completed', 'failed')),
  
  -- Results
  readingsAdded SMALLINT DEFAULT 0,
  readingsSkipped SMALLINT DEFAULT 0,
  lastReadingTime TIMESTAMP WITH TIME ZONE,
  
  -- Error Handling
  errorMessage TEXT,
  errorCode VARCHAR(50),
  
  -- Audit
  createdAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_cgm_sync_userId_startedAt ON cgm_sync_logs (userId, syncStartedAt DESC);
CREATE INDEX idx_cgm_sync_status ON cgm_sync_logs (status);
```

---

## 11. TABLE: notifications (Phase 2, optional for MVP)

Push/email notifications queue.

```sql
CREATE TABLE notifications (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  userId UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  
  -- Notification Details
  type VARCHAR(50) NOT NULL, -- e.g., "spike_alert", "regime_reminder", "insights_digest"
  title VARCHAR(255) NOT NULL,
  message TEXT NOT NULL,
  
  -- Delivery
  channel VARCHAR(20) NOT NULL CHECK (channel IN ('push', 'email', 'sms')),
  sentAt TIMESTAMP WITH TIME ZONE,
  deliveredAt TIMESTAMP WITH TIME ZONE,
  readAt TIMESTAMP WITH TIME ZONE,
  
  -- Linked Data
  linkedResourceType VARCHAR(50),
  linkedResourceId UUID,
  
  -- Audit
  createdAt TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_notifications_userId ON notifications (userId);
CREATE INDEX idx_notifications_sentAt ON notifications (sentAt DESC);
```

---

## Migrations & Deployment

### Initial Schema Creation

Use Prisma or Flyway for schema versioning:

```bash
# Prisma
npx prisma migrate dev --name initial_schema

# Or Flyway
flyway migrate
```

### TimescaleDB Hypertable Setup

```sql
-- After table creation
SELECT create_hypertable(
  'glucose_readings',
  'timestamp',
  'userId',
  4,
  if_not_exists => TRUE
);

-- Enable compression
ALTER TABLE glucose_readings SET (timescaledb.compress, timescaledb.compress_segmentby = 'userId');
SELECT add_compression_policy('glucose_readings', INTERVAL '7 days');
```

### Backup & Recovery Strategy

- **RDS Automated Backups:** Daily snapshots (7-day retention)
- **WAL Archiving:** Continuous archiving to S3
- **Point-in-Time Recovery:** Restore to any time within 7 days
- **Cross-Region Replica:** Phase 2 (for disaster recovery)

---

## Data Encryption

### At Rest
- RDS encryption enabled (AES-256)
- Sensitive columns encrypted at application level:
  - `users.passwordHash` — bcrypt (one-way)
  - `users.cgmAccessToken` — AES-256 with user-specific key
  - `users.cgmRefreshToken` — AES-256 with user-specific key

### In Transit
- TLS 1.3 for all API calls
- Database connections via TLS (RDS parameter group)

---

## Query Examples

### Fetch 7-Day Glucose Trend
```sql
SELECT
  DATE(timestamp) AS date,
  AVG(value) AS avgGlucose,
  MIN(value) AS minGlucose,
  MAX(value) AS maxGlucose,
  COUNT(*) AS readingCount
FROM glucose_readings
WHERE userId = $1
  AND timestamp > NOW() - INTERVAL '7 days'
GROUP BY DATE(timestamp)
ORDER BY date DESC;
```

### Fetch Active Rules for User
```sql
SELECT id, ruleText, category, accuracyPercent, userConfidence
FROM personal_rules
WHERE userId = $1 AND isActive = true
ORDER BY userConfidence DESC, accuracyPercent DESC;
```

### Spike Detection (Simplified)
```sql
WITH ranked_readings AS (
  SELECT
    timestamp,
    value,
    LAG(value) OVER (ORDER BY timestamp) AS prevValue,
    (value - LAG(value) OVER (ORDER BY timestamp)) AS delta
  FROM glucose_readings
  WHERE userId = $1 AND timestamp > NOW() - INTERVAL '24 hours'
)
SELECT timestamp, value, delta
FROM ranked_readings
WHERE delta > 20; -- 20+ mg/dL jump indicates potential spike
```

---

## Performance Tuning

### Connection Pooling
- PgBouncer: max 100 connections, session pooling
- Prisma: max 10 connections per client

### Query Optimization
- TimescaleDB hypertables: vectorized queries for glucose (10x faster than Postgres)
- Prepared statements: prevent SQL injection + query plan caching
- Indexes: standard indexes on foreign keys + timestamp columns

### Monitoring
- CloudWatch metrics: connection count, query latency, active queries
- Slow query log: queries >1s (CloudWatch, Datadog)
- ANALYZE: weekly auto-analyze to update statistics

---

## Data Retention & GDPR Compliance

| Data | Retention | Notes |
|------|-----------|-------|
| Glucose readings | Indefinite | User-owned data; required for analytics |
| Insulin/food/activity | Indefinite | User-owned data |
| Audit logs | 7 years | Healthcare compliance (HIPAA) |
| CGM sync logs | 1 year | Operational logs |
| Notifications | 90 days | Operational; can be purged |
| Deleted user accounts | 30 days | Grace period for recovery; then anonymized |

---

## Security Considerations

1. **SQL Injection:** All queries use prepared statements (Prisma ORM)
2. **Foreign Key Constraints:** Prevent orphaned records
3. **Row-Level Security (Phase 2):** PostgreSQL RLS policies for multi-tenant isolation
4. **Column Encryption:** Sensitive fields encrypted app-side
5. **Audit Trail:** All mutations logged to `audit_logs`
6. **Soft Deletes:** User data marked deleted before purge (30-day grace)

---

## Prisma Schema (Initial)

```prisma
// prisma/schema.prisma
datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

generator client {
  provider = "prisma-client-js"
}

model User {
  id                    String      @id @default(dbgenerated("gen_random_uuid()")) @db.Uuid
  email                 String      @unique
  passwordHash          String
  fullName              String
  timezone              String      @default("UTC")
  diabetesType          String
  targetGlucoseMin      Int         @default(80)
  targetGlucoseMax      Int         @default(140)
  insulinSensitivityFactor Float    @default(2.5)
  cgmProvider           String?
  cgmAccessToken        String?
  cgmRefreshToken       String?
  cgmLastSync           DateTime?
  cgmTokenExpiresAt     DateTime?
  allowResearchData     Boolean     @default(false)
  allowAnalytics        Boolean     @default(true)
  createdAt             DateTime    @default(now())
  updatedAt             DateTime    @updatedAt
  lastLoginAt           DateTime?
  deletedAt             DateTime?

  // Relations
  glucoseReadings       GlucoseReading[]
  insulinEvents         InsulinEvent[]
  foodEntries           FoodEntry[]
  activityEntries       ActivityEntry[]
  sleepEntries          SleepEntry[]
  personalRules         PersonalRule[]
  regimes               Regime[]
  auditLogs             AuditLog[]
  cgmSyncLogs           CgmSyncLog[]
  notifications         Notification[]

  @@index([email])
  @@index([createdAt])
}

model GlucoseReading {
  id              String    @id @default(dbgenerated("gen_random_uuid()")) @db.Uuid
  userId          String    @db.Uuid
  timestamp       DateTime
  value           Int       @db.SmallInt
  source          String    // "cgm", "manual", "estimated"
  cgmDeviceId     String?
  isCalibration   Boolean?  @default(false)
  createdAt       DateTime  @default(now())

  user            User      @relation(fields: [userId], references: [id], onDelete: Cascade)

  @@id([id, timestamp])
  @@index([userId, timestamp(sort: Desc)])
  @@index([source])
}

// (... similar models for other tables ...)
```

---

**Authored by:** MVP Engineer  
**Status:** Ready for implementation  
**Last Updated:** 2026-03-17
