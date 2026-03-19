# Data Schema v1 — Diabetic AI MVP

**Version:** 1.0  
**Status:** Phase 1 Design (Ready for MVP Engineer Review)  
**Last Updated:** 2026-03-17

---

## Design Principles

1. **Flexible logging**: Support both CGM (automated) and manual glucose entries
2. **Correlation support**: Timestamp everything to enable pattern detection
3. **Confidence & confidence**: ML will add confidence scores; schema must support metadata
4. **User context**: Link every event to user state (location, stress, time of day, etc.)
5. **Privacy-first**: No data stored longer than necessary; hash sensitive fields where safe
6. **Versioning**: Enum values (insulin type, food name) should be versioned, not hard-coded

---

## Core Entities

### 1. User

**Purpose**: Account management, preferences, medical baseline

```sql
User:
  id (UUID, PK)
  email (string, unique)
  phone (string, optional)
  created_at (timestamp)
  updated_at (timestamp)
  
  -- Medical Profile
  diagnosis_type (enum: T1D, T2D)
  diagnosis_date (date)
  age (int)
  gender (enum: M, F, Other, Prefer not to say)
  
  -- Preferences
  timezone (string, e.g., "Europe/London")
  preferred_language (string, default "en")
  notification_enabled (bool, default true)
  notification_frequency (enum: none, daily_digest, real_time)
  
  -- Privacy & Compliance
  data_retention_days (int, default 365, user-configurable)
  allow_analytics (bool, default true)
  allow_anonymous_research (bool, default false)
  
  -- Onboarding Status
  onboarding_completed (bool)
  onboarding_step (int, for resuming)
  profile_completeness (int, 0–100)
```

**Indexes**: `email`, `created_at`, `diagnosis_type`

**Notes**:
- No storage of insulin regime details at user level (that goes to `UserRegime`)
- Age stored, not birthdate (privacy)
- Timezone critical for insights (3 PM coffee in London ≠ 3 PM coffee in NYC)

---

### 2. UserMedicalProfile

**Purpose**: Medical history, medications, complications risk (extensible for Phase 2)

```sql
UserMedicalProfile:
  id (UUID, PK)
  user_id (UUID, FK → User)
  created_at (timestamp)
  updated_at (timestamp)
  
  -- Medications
  current_medications (JSON, array of {name, dose, frequency})
    -- e.g., [{"name": "Metformin", "dose": "500mg", "frequency": "BID"}]
  
  -- Insulin History
  uses_insulin (bool)
  insulin_type (enum: None, Injections, Pump)
  insulin_pump_brand (enum: Medtronic, Tandem, Omnipod, None)
  insulin_pump_model (string, optional)
  
  -- CGM (Continuous Glucose Monitor)
  uses_cgm (bool)
  cgm_brand (enum: Dexcom, FreestyleLibre, Medtronic, Eversense, None)
  cgm_authorized (bool) -- OAuth connection active
  
  -- Target Glucose
  target_glucose_min (int, mg/dL, e.g., 80)
  target_glucose_max (int, mg/dL, e.g., 130)
  
  -- Comorbidities (extensible)
  hypertension (bool)
  kidney_disease (bool)
  neuropathy (bool)
  retinopathy (bool)
  
  -- Lifestyle
  exercise_frequency (enum: None, 1–2x/week, 3–4x/week, 5–6x/week, Daily)
  exercise_types (JSON array, e.g., ["running", "cycling", "swimming"])
  dietary_restrictions (JSON array, e.g., ["vegetarian", "gluten-free"])
  
  -- Clinician Info (Phase 2)
  primary_clinician_email (string, optional)
  clinic_name (string, optional)
  a1c_last_test (date, optional)
  a1c_last_value (float, optional)
```

**Indexes**: `user_id`, `cgm_brand`, `insulin_type`

---

### 3. GlucoseReading

**Purpose**: Store glucose measurements (CGM or manual)

```sql
GlucoseReading:
  id (UUID, PK)
  user_id (UUID, FK → User)
  created_at (timestamp)
  measured_at (timestamp) -- When the reading was taken
  
  -- Reading Value
  glucose_mg_dl (int) -- Standardize to mg/dL, store mmol/L in separate field if needed
  glucose_mmol_l (float, computed from glucose_mg_dl) -- For countries using mmol/L
  trend (enum: Steady, Falling, Rising, RapidlyFalling, RapidlyRising, None)
  
  -- Source
  source (enum: CGM, ManualMeter, MealEstimate)
  device_serial (string, optional) -- If from CGM, link to device
  
  -- Data Quality
  is_calibrated (bool, default false) -- If manual meter, did user calibrate CGM?
  accuracy_confidence (float, 0.0–1.0) -- ML confidence in reading
  flags (JSON array, e.g., ["sensor_error", "low_battery"]) -- CGM warnings
  
  -- Context (optional, user may not provide)
  user_notes (text, optional) -- "Felt shaky", "Woke up", etc.
```

**Indexes**: `user_id`, `measured_at`, `source`, `glucose_mg_dl`

**Notes**:
- CGM readings come in automatically (~288/day for Dexcom)
- Manual meter readings are infrequent but important (calibration, backup)
- Trend field from Dexcom; convert if other CGM used
- Accuracy confidence set by ML pipeline after validation

---

### 4. InsulinEvent

**Purpose**: Track insulin doses (injections or pump delivery)

```sql
InsulinEvent:
  id (UUID, PK)
  user_id (UUID, FK → User)
  created_at (timestamp)
  event_time (timestamp) -- When insulin was given
  
  -- Insulin Details
  insulin_type (enum: Humalog, NovoLog, Apidra, Fiasp, Lantus, Levemir, Tresiba, Other)
  dose_units (float) -- Insulin units given
  dose_type (enum: Basal, Bolus, Correction)
  
  -- Context
  related_food_id (UUID, FK → FoodEntry, optional) -- Link to meal (if bolus)
  related_activity_id (UUID, FK → ActivityEntry, optional) -- Link to activity (if exercise)
  manual_entry (bool) -- User manually entered (vs synced from pump)
  user_notes (text, optional) -- "Forgot morning dose", "Double-dosed by mistake", etc.
  
  -- Data Quality
  is_estimated (bool, default false) -- User estimated if pump sync failed
  was_corrected (bool, default false) -- User later corrected/adjusted entry
```

**Indexes**: `user_id`, `event_time`, `insulin_type`, `dose_type`

**Notes**:
- Synced from pump/Dexcom when possible (manual_entry = false)
- If pump sync fails, user can manually log
- Related food/activity links enable correlation ("bolus + exercise = longer IOB window")
- Basal insulin from pump uploaded as summary (once/day)

---

### 5. FoodEntry

**Purpose**: Track meals and nutrition for pattern detection

```sql
FoodEntry:
  id (UUID, PK)
  user_id (UUID, FK → User)
  created_at (timestamp)
  eaten_at (timestamp) -- When user ate
  
  -- Food Info
  food_name (string) -- "Salmon with rice", "Apple", "Protein bar"
  food_database_id (UUID, optional) -- FK to nutrition database (Phase 2)
  food_category (enum: Protein, Carb, Fat, Fruit, Vegetable, Snack, Beverage, Meal, Other)
  
  -- Nutrition (macros estimated from database or user-entered)
  estimated_carbs_grams (float)
  estimated_protein_grams (float)
  estimated_fat_grams (float)
  estimated_calories (float, optional)
  
  -- Entry Method
  entry_method (enum: Manual, Voice, Photo, Barcode, QuickPick)
  
  -- Context
  meal_type (enum: Breakfast, Lunch, Dinner, Snack, Unknown)
  location (enum: Home, Work, Restaurant, Social, Other)
  stress_level (enum: Low, Medium, High, Unknown) -- User-reported
  companions (string, optional) -- "Alone", "Family", "Friends"
  
  -- User Confidence
  carb_confidence (enum: Low, Medium, High, Verified) -- How confident user is in carb count
  user_notes (text, optional) -- "Ate too fast", "Very hungry", "Felt unusual"
```

**Indexes**: `user_id`, `eaten_at`, `food_category`, `meal_type`

**Notes**:
- Carbs are the critical metric (affects insulin)
- Protein/fat useful for satiety insights (Phase 2)
- Voice/photo methods require NLP/CV pipeline (Phase 2)
- Stress level critical for correlation (stress → poor glucose control)

---

### 6. ActivityEntry

**Purpose**: Track exercise and movement for correlation

```sql
ActivityEntry:
  id (UUID, PK)
  user_id (UUID, FK → User)
  created_at (timestamp)
  activity_start_time (timestamp)
  activity_end_time (timestamp)
  
  -- Activity Type
  activity_type (enum: Running, Cycling, Walking, Strength, Swimming, Sports, Gardening, Yoga, Other)
  intensity (enum: Light, Moderate, Vigorous)
  duration_minutes (int)
  
  -- Metrics
  distance_km (float, optional) -- If applicable (running, cycling)
  elevation_gain_m (float, optional) -- If applicable (hiking, cycling)
  estimated_calories_burned (float, optional)
  heart_rate_avg (int, optional) -- If wearable synced (Phase 2)
  
  -- Context
  location (enum: Home, Gym, Outdoors, Park, Track, Pool, Other)
  temperature_celsius (float, optional) -- Hot/cold affects glucose
  effort_rating (int, 1–10) -- User-perceived exertion
  user_notes (text, optional)
```

**Indexes**: `user_id`, `activity_start_time`, `activity_type`, `intensity`

**Notes**:
- Critical for understanding exercise-induced glucose changes
- Delayed hypo risk (hours after vigorous activity) needs flagging
- Wearable sync (Fitbit, Apple Watch, Garmin) deferred to Phase 2

---

### 7. SleepEntry

**Purpose**: Track sleep quantity/quality (affects glucose control)

```sql
SleepEntry:
  id (UUID, PK)
  user_id (UUID, FK → User)
  created_at (timestamp)
  sleep_start_time (timestamp) -- Bedtime
  sleep_end_time (timestamp) -- Wake time
  
  -- Sleep Metrics
  duration_minutes (int) -- Computed from start/end
  sleep_quality (enum: Poor, Fair, Good, Excellent)
  woke_times (int, optional) -- Number of wakings
  
  -- Context
  sleep_location (enum: Home, Travel, Hospital, Other)
  stress_before_bed (enum: Low, Medium, High)
  alcohol_consumed (bool)
  caffeine_after_2pm (bool)
  user_notes (text, optional) -- "Nightmares", "Restless", "Great sleep"
```

**Indexes**: `user_id`, `sleep_start_time`, `sleep_quality`

**Notes**:
- Poor sleep → poor glucose control (circadian effects)
- Critical for Phase 1: baseline sleep data before insights
- Wearable data (REM/deep sleep) deferred to Phase 2

---

### 8. Insight (Generated by ML Pipeline)

**Purpose**: Store ML-generated patterns and recommendations

```sql
Insight:
  id (UUID, PK)
  user_id (UUID, FK → User)
  created_at (timestamp)
  insight_type (enum: GlucosePattern, FoodCorrelation, ActivityEffect, SleepEffect, MedicationTiming, Other)
  
  -- Pattern Details
  pattern_headline (string) -- "High glucose after coffee"
  pattern_description (text) -- "82% of times you had coffee, glucose went above 150"
  
  -- Confidence & Evidence
  confidence_score (float, 0.0–1.0) -- ML confidence (0.6+ for display)
  supporting_events_count (int) -- How many data points back this up
  supporting_events_ids (JSON array of UUIDs) -- Links to evidence
  
  -- Recommendation
  recommended_action (string) -- "Try black coffee" or "Add 10g protein"
  action_category (enum: Dietary, Insulin, Activity, Sleep, Medication, Behavioral)
  rationale (text) -- Why we recommend this (for user transparency)
  
  -- User Response
  user_acknowledged (bool, default false)
  user_interested (bool, default null) -- "I'll try this", "Not relevant", null = unseen
  user_feedback (text, optional) -- "This isn't right", "Already knew this"
  tried_action (bool, default false) -- Did user attempt recommendation?
  
  -- Metadata
  ml_model_version (string) -- Which ML version generated this
  ml_model_confidence_metadata (JSON) -- Additional ML metadata for debugging
```

**Indexes**: `user_id`, `created_at`, `insight_type`, `confidence_score`

**Notes**:
- Only display insights with confidence_score >= 0.60
- Evidence links allow user to click "View the 5 times I had coffee"
- User feedback feeds back to ML pipeline for model improvement
- Insights are versioned (can be retracted/updated if confidence drops)

---

### 9. PersonalRule

**Purpose**: User-configured rules and preferences for insights

```sql
PersonalRule:
  id (UUID, PK)
  user_id (UUID, FK → User)
  created_at (timestamp)
  
  -- Rule Type
  rule_type (enum: FoodPreference, InsulinTiming, ActivityType, SleepGoal, TargetRange)
  
  -- Rule Definition
  rule_name (string) -- "I never eat gluten"
  rule_condition (JSON) -- {"food": "contains_gluten"} or {"activity": "running"}
  rule_action (enum: Exclude, Highlight, Track, Adjust)
  
  -- Context
  is_active (bool, default true)
  priority (int, 1–100) -- Higher = takes precedence in insights
  user_notes (text, optional)
```

**Example Rules**:
- "Don't recommend high-carb foods — I'm low-carb"
- "Highlight running impact on glucose"
- "Flag any insulin > 20 units (possible error)"

---

### 10. Regime

**Purpose**: Store user's current insulin/medication regime

```sql
Regime:
  id (UUID, PK)
  user_id (UUID, FK → User)
  created_at (timestamp)
  updated_at (timestamp)
  is_active (bool, default true)
  
  -- Regime Name
  regime_name (string) -- "Medtronic Pump + Humalog", "Lantus + NovoLog"
  
  -- Basal Insulin
  basal_insulin_type (enum: Lantus, Levemir, Tresiba, Pump)
  basal_insulin_units_per_day (float)
  basal_schedule (JSON, optional) -- Phase 2: hourly basal rates
  
  -- Bolus (Mealtime) Insulin
  bolus_insulin_type (enum: Humalog, NovoLog, Apidra, Fiasp)
  bolus_carb_ratio (float) -- "1 unit per 10g carbs"
  bolus_correction_factor (float, optional) -- "1 unit per 50 mg/dL above target"
  
  -- Insulin Action Time
  insulin_active_hours (int) -- 4–6 hours typical for rapid-acting
  
  -- Additional Medications
  additional_medications (JSON array) -- GLP-1, SGLT2i, etc.
```

**Notes**:
- Updated when user changes insulin or clinic adjusts regime
- Historical regimes kept (archive = is_active false)
- Basal schedule stored as JSON for Phase 2 pump tuning

---

### 11. Notification (User Preferences & History)

**Purpose**: Track notification delivery and user preferences

```sql
NotificationPreference:
  id (UUID, PK)
  user_id (UUID, FK → User)
  
  -- Notification Types
  glucose_alert_enabled (bool, default true)
  glucose_alert_threshold_high (int, default 180)
  glucose_alert_threshold_low (int, default 70)
  
  insight_notification_enabled (bool, default true)
  insight_notification_digest (enum: RealTime, DailyDigest, WeeklyDigest)
  
  logging_reminder_enabled (bool, default true)
  logging_reminder_times (JSON array, e.g., ["08:00", "12:00", "18:00", "21:00"])
  
  -- Do Not Disturb
  dnd_start_time (time, e.g., "22:00")
  dnd_end_time (time, e.g., "08:00")

NotificationLog:
  id (UUID, PK)
  user_id (UUID, FK → User)
  notification_type (enum: GlucoseAlert, Insight, LoggingReminder, DailyDigest)
  sent_at (timestamp)
  delivered_at (timestamp, nullable)
  opened_at (timestamp, nullable)
  channel (enum: Push, Email, SMS, InApp)
```

**Notes**:
- Granular control per persona (Alex wants real-time; Maria wants daily digest)
- Log delivery success for debugging

---

## Relationships & Cardinality

```
User (1) ──── (1) UserMedicalProfile
     ├──── (many) GlucoseReading
     ├──── (many) InsulinEvent
     ├──── (many) FoodEntry
     ├──── (many) ActivityEntry
     ├──── (many) SleepEntry
     ├──── (many) Insight
     ├──── (many) PersonalRule
     ├──── (many) Regime
     └──── (1) NotificationPreference

InsulinEvent (many) ──── (1) FoodEntry (optional)
InsulinEvent (many) ──── (1) ActivityEntry (optional)

Insight (many) references GlucoseReading (supporting_events_ids array)
Insight (many) references FoodEntry (supporting_events_ids array)
Insight (many) references ActivityEntry (supporting_events_ids array)
```

---

## Phase 1 Scope (MVP)

### Implemented
✓ User + UserMedicalProfile (accounts, medical baseline)
✓ GlucoseReading (CGM sync + manual entry)
✓ InsulinEvent (pump sync + manual entry)
✓ FoodEntry (quick-log, basic nutrition)
✓ ActivityEntry (basic activity tracking)
✓ Regime (simple basal + bolus settings)
✓ Insight (ML-generated patterns, low confidence threshold for early displays)
✓ Notification preferences (digest email, logging reminders)

### Phase 2 (Not in MVP)
- [ ] Basal schedule detail (hourly rates)
- [ ] Wearable integration (Fitbit, Apple Watch)
- [ ] Food database integration (barcode scan, detailed nutrition)
- [ ] Photo recognition for meals (ML model)
- [ ] Voice transcription for logging
- [ ] Community/peer features
- [ ] Clinician dashboard
- [ ] Pump settings export (Medtronic, Tandem APIs)
- [ ] SleepEntry detailed sleep metrics (REM, deep sleep)
- [ ] Advanced ML: A1C prediction, hypo risk alerts
- [ ] Payment/insurance integration

---

## Data Validation Rules (Phase 1)

```
GlucoseReading:
  - glucose_mg_dl: 20–600 mg/dL (physiological range)
  - measured_at: cannot be in future
  - Cannot have > 5 readings within 1 minute (sensor error)

InsulinEvent:
  - dose_units: 0.5–100 units (reasonable range)
  - event_time: cannot be in future
  - bolus + correction cannot exceed 50 units in 1 hour

FoodEntry:
  - estimated_carbs_grams: 0–500g (physiologically reasonable)
  - eaten_at: cannot be in future
  - Cannot have > 1 entry at exact same time

ActivityEntry:
  - duration_minutes: 1–600 minutes
  - activity_end_time >= activity_start_time
  - Cannot have overlapping activities

Insight:
  - confidence_score: 0.0–1.0
  - Only display if confidence_score >= 0.60
  - supporting_events_count >= 3 (minimum evidence)
```

---

## API Surface Area (for MVP Engineer)

### Write Endpoints
- `POST /users` (signup)
- `POST /users/{user_id}/glucose-readings` (manual entry or CGM sync)
- `POST /users/{user_id}/insulin-events` (manual or pump sync)
- `POST /users/{user_id}/food-entries` (logging)
- `POST /users/{user_id}/activity-entries` (logging)
- `POST /users/{user_id}/sleep-entries` (logging)
- `PUT /users/{user_id}/regime` (update insulin settings)

### Read Endpoints
- `GET /users/{user_id}` (profile)
- `GET /users/{user_id}/dashboard` (aggregated 7-day data)
- `GET /users/{user_id}/insights` (paginated insights list)
- `GET /users/{user_id}/glucose-readings?from=X&to=Y` (time range)
- `GET /users/{user_id}/insights/{insight_id}/evidence` (supporting events)

### Sync Endpoints
- `POST /users/{user_id}/sync/dexcom` (CGM data fetch)
- `POST /users/{user_id}/sync/pump` (pump data fetch)

---

## Notes for Implementation

1. **Timestamps**: Use UTC internally; convert to user timezone for display
2. **Soft deletes**: Don't hard-delete entries; mark with deleted_at timestamp
3. **Audit trail**: Log all changes to medical fields (compliance)
4. **Backups**: Daily backup of user data (HIPAA requirement)
5. **Privacy**: Encrypt sensitive fields at rest (insulin regimes, medical notes)
6. **Indexing**: Index on (user_id, timestamp) for fast range queries
7. **Bulk operations**: Support bulk insulin/glucose import (pump history)

---

## Success Criteria for Phase 1

- [ ] Schema accommodates all 5 personas' workflows
- [ ] ML team can run correlation analysis on food/glucose/activity data
- [ ] Insights can be generated and displayed with confidence scores
- [ ] API latency: < 200ms for dashboard queries (7-day range)
- [ ] Data integrity: No orphaned entries, referential constraints enforced
- [ ] Accessible for users with screen readers (all fields labeled)
