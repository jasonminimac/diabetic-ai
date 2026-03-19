# Phase 1 Wireframes & Screen Specs

**Status**: Phase 1 Design (Ready for implementation, Figma TBD)  
**Format**: ASCII wireframes + detailed specs (Figma link to be added)

---

## Navigation Architecture (Mobile-First)

```
┌─────────────────────────────────┐
│      Dashboard                  │
│                                 │
│  Glucose trend chart            │
│  Quick stats                    │
│  Insights feed                  │
│  [Log button]                   │
│                                 │
│                                 │
│ ┌─ Dashboard                   │
│ ├─ Log (Quick-Log Modal)       │
│ ├─ Insights                    │
│ └─ Settings                    │
└─────────────────────────────────┘
```

**Bottom Tab Bar** (Always visible)
- **Dashboard**: Home, glucose trends, quick stats
- **Log**: Quick-log for food, insulin, activity, sleep
- **Insights**: Pattern feed, recommendations, evidence
- **Settings**: Profile, medical setup, notifications, CGM sync

---

## 1. DASHBOARD SCREEN

### Purpose
Give user 7-second summary: "What's my glucose now? How am I trending?"

### Layout

```
┌─────────────────────────────────────────────┐
│  DiabetesAI                    ⚙️  👤      │ ← Header: Logo, settings, profile
├─────────────────────────────────────────────┤
│                                             │
│  📊 GLUCOSE OVERVIEW                        │
│  ─────────────────────────────────────────  │
│                                             │
│  Current: 127 mg/dL ↗️                      │ ← Live CGM reading + trend arrow
│  Last updated: 3 min ago                    │
│  Target: 80–130 mg/dL                      │
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│  📈 7-DAY TREND CHART                       │
│  ─────────────────────────────────────────  │
│                                             │
│         Mon Tue Wed Thu Fri Sat Sun         │
│  200│               ╱╲                      │
│  150│              ╱  ╲                     │
│  100│   ╱╲╱╲     ╱    ╲                    │
│   70│──────────────────╲────                │ ← Line chart with target zone shaded
│      │                                       │
│  In Range: 73%  |  Avg: 118  |  Lows: 2    │ ← Key metrics
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│  💡 LATEST INSIGHT                          │
│  ─────────────────────────────────────────  │
│                                             │
│  ✨ High Glucose After Coffee               │ ← Insight headline
│  82% of the time, 15–30 min after coffee   │ ← Pattern description
│  your glucose goes above 150 mg/dL.         │
│                                             │
│  💡 Suggestion: Try black coffee or        │ ← Actionable recommendation
│  take a short walk.                         │
│                                             │
│  [View Evidence] [I'll Try This]            │ ← CTA buttons
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│     ┌──────────────────────────────────┐   │
│     │  📝 Log Food/Insulin/Activity   │   │ ← Prominent CTA
│     └──────────────────────────────────┘   │
│                                             │
└─────────────────────────────────────────────┘
```

### Key Elements

| Element | Spec |
|---------|------|
| **Current Glucose** | Font 48px, bold, green (safe), yellow (caution), red (high) |
| **Trend Arrow** | ↗️ Rising, ↑ Rapidly Rising, → Steady, ↘ Falling, ↓ Rapidly Falling |
| **Trend Chart** | Line chart, 7-day window, target zone shaded (light green) |
| **Metrics Row** | 3 key numbers: In-Range %, Average, # of Lows |
| **Latest Insight Card** | Headline + description + suggestion + CTA buttons |
| **Log Button** | Large, bottom-aligned, tap opens Quick-Log Modal |

### Interactions

- **Tap glucose value**: Show detailed reading (timestamp, source, notes)
- **Tap trend chart**: Navigate to detailed analytics (Phase 2)
- **Tap insight card**: Open insight detail page with evidence
- **Swipe left/right on chart**: Navigate through weeks (Phase 2)
- **Tap "View Evidence"**: Show list of supporting glucose readings

### Accessibility (WCAG 2.1 AA)

- [ ] High contrast: Glucose value text black on white, with color alone not indicating meaning
- [ ] Trend arrows paired with text ("Rising" not just ↗️)
- [ ] Chart has data table alternative (for screen readers)
- [ ] Touch targets ≥ 48×48 px (Log button, insight card)
- [ ] Dark mode: Invert colors (white text on dark bg)

---

## 2. QUICK-LOG MODAL

### Purpose
Log food, insulin, activity, sleep in < 15 seconds total

### Layout (Tabbed Modal)

```
┌─────────────────────────────────┐
│  ✕  Log Entry          Close    │ ← Header with close
├─────────────────────────────────┤
│  🍽️  🩺  🏃  😴               │ ← Tab bar: Food, Insulin, Activity, Sleep
├─────────────────────────────────┤
│                                 │
│  🍽️  FOOD ENTRY                │ ← Selected tab
│                                 │
│  What did you eat?              │
│  ┌──────────────────────────────┐│
│  │ [🔍] Salmon with rice     [🎤]││ ← Search + voice icon
│  └──────────────────────────────┘│
│                                 │
│  ────────────────────────────── │
│  Estimated carbs: 35g           │ ← System-suggested value
│  ────────────────────────────── │
│                                 │
│  [← Low] [35g] [High →]         │ ← Adjustment slider
│                                 │
│  Confidence: ●●●●○ (Medium)     │ ← User's carb estimate confidence
│                                 │
│  ────────────────────────────── │
│                                 │
│  Add notes (optional)           │
│  ┌──────────────────────────────┐│
│  │ Ate too fast, felt rushed   ││
│  └──────────────────────────────┘│
│                                 │
│                                 │
│         ┌─────────────────────┐  │
│         │  ✓ LOG FOOD        │  │ ← Submit button
│         └─────────────────────┘  │
│                                 │
└─────────────────────────────────┘
```

### Tab 2: Insulin Entry

```
│  🩺  INSULIN ENTRY              │
│                                 │
│  Insulin Type: Humalog (default)│ ← Pre-filled from regime
│                                 │
│  Dose (units):                  │
│  ┌──────────────────────────────┐│
│  │ 6.5                       ↕️  ││ ← Number input + spinner
│  └──────────────────────────────┘│
│                                 │
│  Dose Type:                     │
│  [◉ Bolus] [ ] Correction [·]  │ ← Radio buttons
│                                 │
│  Related to meal? [No ▼]        │ ← Link to food if applicable
│                                 │
│         ┌─────────────────────┐  │
│         │  ✓ LOG INSULIN      │  │
│         └─────────────────────┘  │
```

### Tab 3: Activity Entry

```
│  🏃 ACTIVITY ENTRY              │
│                                 │
│  Activity Type: [Running ▼]     │ ← Dropdown
│  Duration: [30] min             │ ← Number input
│  Intensity: [Moderate ▼]        │
│                                 │
│  Distance (optional): [5.2] km  │
│                                 │
│         ┌─────────────────────┐  │
│         │  ✓ LOG ACTIVITY     │  │
│         └─────────────────────┘  │
```

### Tab 4: Sleep Entry

```
│  😴 SLEEP ENTRY                 │
│                                 │
│  Bedtime: [22:30 ▼]             │ ← Time pickers
│  Wake time: [07:00 ▼]           │
│                                 │
│  Duration: 8h 30min (calculated)│ ← Read-only
│                                 │
│  Sleep Quality: [Good ▼]        │
│                                 │
│         ┌─────────────────────┐  │
│         │  ✓ LOG SLEEP        │  │
│         └─────────────────────┘  │
```

### Key Interactions

- **Voice Input** (🎤): Tap to record "pizza with cheese", transcribed & parsed
- **Barcode Scan** (future): Tap camera icon → scan food barcode → auto-fill nutrition
- **Adjustment Slider**: User can adjust carb estimate up/down
- **Related Insulin Link**: When logging food, suggest linking to insulin if synced
- **Submit**: Toast notification "✓ Logged at 12:45 PM" then close modal

### Accessibility

- [ ] All tabs keyboard-navigable (arrow keys, Tab)
- [ ] Voice input alternative to text entry
- [ ] Screen reader: "Food tab, search field, estimated carbs 35g, low-medium-high buttons"
- [ ] Dark mode support

---

## 3. INSIGHTS SCREEN

### Purpose
Show user-relevant patterns discovered by ML, with evidence and actions

### Layout

```
┌─────────────────────────────────────────────┐
│  💡 INSIGHTS                    ⚙️         │ ← Header
├─────────────────────────────────────────────┤
│  Newest | Confidence | Category ▼          │ ← Filter/sort
├─────────────────────────────────────────────┤
│                                             │
│  ✨ 1. High Glucose After Coffee            │ ← Insight 1
│     ────────────────────────────────────     │
│     Confidence: ████████░░ 82%               │ ← Visual confidence bar
│     Pattern: 4 out of 5 times (over 2 weeks)│
│     Your glucose went above 150 mg/dL.      │
│                                             │
│     💡 Try: Black coffee or add a walk      │ ← Recommendation
│                                             │
│     [View 5 Instances] [I'll Try] [Skip]    │ ← CTAs
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│  ✨ 2. Better Control After Exercise       │ ← Insight 2
│     ────────────────────────────────────    │
│     Confidence: ██████░░░░ 62%              │
│     Pattern: 5 out of 6 runs resulted       │
│     in more stable glucose (< 20 mg/dL      │
│     variation) for 3+ hours.                │
│                                             │
│     💡 Try: Add 2 more runs next week       │
│                                             │
│     [View 6 Instances] [I'll Try] [Skip]    │
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│  ℹ️ 3. Limited Data Yet                    │ ← Low-confidence placeholder
│     ────────────────────────────────────    │
│     Come back in 2 days for more insights   │
│     (Need 15+ logs, you have 12)            │
│                                             │
└─────────────────────────────────────────────┘
```

### Insight Detail Page (Tap "View Instances")

```
┌─────────────────────────────────────────────┐
│  ← High Glucose After Coffee        📎      │ ← Back button, share
├─────────────────────────────────────────────┤
│                                             │
│  Pattern Details                           │
│  ────────────────────────────────────────  │
│  Headline: High glucose after coffee       │
│  Confidence: 82%                            │
│  Found: 4 out of 5 instances (over 14 days)│
│  Avg glucose spike: +45 mg/dL               │
│  Typical timing: 15–30 min after coffee     │
│                                             │
│  Supporting Evidence                       │
│  ────────────────────────────────────────  │
│                                             │
│  ✓ Monday 3/10, 9:15 AM                    │
│    Coffee (black) → Glucose 145             │
│    (before: 110, peak: 160, 30 min)        │
│                                             │
│  ✓ Wednesday 3/12, 9:00 AM                 │
│    Coffee (black) → Glucose 155             │
│    (before: 125, peak: 168, 20 min)        │
│                                             │
│  ✓ Friday 3/14, 9:45 AM                    │
│    Coffee (black) → Glucose 138             │
│    (before: 112, peak: 155, 25 min)        │
│                                             │
│  ✓ Saturday 3/15, 10:00 AM                 │
│    Coffee (with cream) → Glucose 132       │
│    (before: 118, peak: 148, 18 min)        │
│                                             │
│  ✗ Sunday 3/16, 9:30 AM                    │
│    Coffee (black) → Glucose 118             │
│    (before: 115, peak: 128, no spike)      │
│    [Why not?] — Added protein with coffee?│
│                                             │
│  ────────────────────────────────────────  │
│                                             │
│  Your Feedback                              │
│  ┌──────────────────────────────────────┐  │
│  │ [ ] This pattern seems accurate       │  │
│  │ [ ] I don't think this is real       │  │
│  │ [ ] Already knew this                │  │
│  └──────────────────────────────────────┘  │
│                                             │
│  ────────────────────────────────────────  │
│                                             │
│  Next Step                                  │
│  💡 Try: Black coffee or add a walk        │
│  [I'll Try This] [Not relevant] [Skip]     │
│                                             │
└─────────────────────────────────────────────┘
```

### Key Elements

| Element | Spec |
|---------|------|
| **Confidence Bar** | Visual: █████░ (filled/empty), text: 82% |
| **Evidence Cards** | Timestamp, related event (food/activity), glucose reading, context |
| **Counter-Evidence** | Fade out false positives; ask why (e.g., "Added protein?") |
| **User Feedback** | Checkboxes, free-text notes — feeds ML retraining |

### Interactions

- **Tap evidence card**: Show glucose graph around that time
- **Tap "View Details"**: Expand timeline showing all relevant data (glucose, food, activity)
- **Feedback checkboxes**: Update insight relevance, improves future insights

### Accessibility

- [ ] Confidence bar has text label (not color-alone)
- [ ] Evidence cards have clear timestamps, readable fonts (16px+)
- [ ] Dark mode: Light text on dark bg

---

## 4. SETTINGS SCREEN

### Purpose
User can configure medical settings, CGM auth, notifications

### Layout

```
┌─────────────────────────────────────────────┐
│  ⚙️  SETTINGS                       👤     │
├─────────────────────────────────────────────┤
│                                             │
│  👤 PROFILE                                 │
│  ────────────────────────────────────────  │
│  Name: [Alex Chen                        ] │
│  Age: [28                                ] │
│  Diagnosis: [Type 1              ▼]        │
│  [Edit Profile]                            │
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│  🩺 MEDICAL SETTINGS                        │
│  ────────────────────────────────────────  │
│  Target Glucose: [80–130 mg/dL]            │
│  Insulin Type: [Humalog           ▼]       │
│  Uses Pump: [Medtronic 780G       ▼]       │
│  Uses CGM: [Dexcom                ▼]       │
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│  🔗 DATA CONNECTIONS                        │
│  ────────────────────────────────────────  │
│  Dexcom: [✓ Connected] [Disconnect]        │ ← OAuth status
│  Last sync: 5 min ago                      │
│                                             │
│  Nightscout: [Not connected] [Connect]     │ ← Fallback option
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│  🔔 NOTIFICATIONS                           │
│  ────────────────────────────────────────  │
│  High Glucose Alert (> 180): [ON  ◎  OFF]  │ ← Toggle
│  Low Glucose Alert (< 70): [ON  ◎  OFF]    │
│  Logging Reminders: [ON  ◎  OFF]           │
│  Insight Alerts: [Digest ▼]                │
│                                             │
│  Quiet Hours:                              │
│  From: [22:00 ▼] To: [08:00 ▼]             │
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│  🔒 PRIVACY & DATA                          │
│  ────────────────────────────────────────  │
│  Data Retention: [365 days         ▼]      │
│  Allow Analytics: [ON  ◎  OFF]             │
│  Share Anonymized Data: [OFF ◎ ON]         │ ← Opt-in research
│                                             │
│  [Download My Data] [Delete Account]       │
│                                             │
├─────────────────────────────────────────────┤
│                                             │
│  ℹ️  About                                  │
│  ────────────────────────────────────────  │
│  App Version: 1.0.0                         │
│  Privacy Policy  |  Terms of Service        │
│                                             │
└─────────────────────────────────────────────┘
```

### Key Interactions

- **Edit Profile**: Navigate to edit form
- **Dexcom Authorize**: Tap [Connect] → OAuth login → return to settings with status
- **Toggle switches**: Real-time update (no save button needed)
- **Data Retention dropdown**: Set how long to keep logs (GDPR compliance)

### Accessibility

- [ ] All labels paired with inputs (for screen readers)
- [ ] Toggle switches keyboard-accessible (Space to toggle)
- [ ] Links underlined (not color-alone)

---

## 5. ONBOARDING SCREENS (Sign-Up → Settings)

### Screen 1: Welcome

```
┌─────────────────────────────────────────────┐
│                                             │
│              🩺 DiabetesAI                  │
│                                             │
│  Understand Your Patterns.                  │
│  Take Control of Your Health.               │
│                                             │
│                                             │
│      ┌──────────────────────────────┐      │
│      │  Get Started                │      │
│      └──────────────────────────────┘      │
│                                             │
│      Already have an account?               │
│      [Sign In]                              │
│                                             │
└─────────────────────────────────────────────┘
```

### Screen 2: Sign-Up Form

```
┌─────────────────────────────────────────────┐
│  Create Your Account                        │
├─────────────────────────────────────────────┤
│                                             │
│  Email:                                    │
│  ┌──────────────────────────────────────┐  │
│  │ you@example.com                     │  │
│  └──────────────────────────────────────┘  │
│                                             │
│  Password:                                 │
│  ┌──────────────────────────────────────┐  │
│  │ ••••••••••                           │  │
│  └──────────────────────────────────────┘  │
│                                             │
│  Age:                                      │
│  ┌──────────────────────────────────────┐  │
│  │ 28                                   │  │
│  └──────────────────────────────────────┘  │
│                                             │
│  Diagnosis Type:                           │
│  [◉ Type 1] [ ] Type 2                    │
│                                             │
│  Diagnosed (years ago):                    │
│  ┌──────────────────────────────────────┐  │
│  │ 12                                   │  │
│  └──────────────────────────────────────┘  │
│                                             │
│  ┌──────────────────────────────────────┐  │
│  │  Sign Up                             │  │
│  └──────────────────────────────────────┘  │
│                                             │
│  ✓ I agree to the Privacy Policy           │
│  ✓ Send me tips & research updates (optional)
│                                             │
└─────────────────────────────────────────────┘
```

### Screen 3: CGM Authorization

```
┌─────────────────────────────────────────────┐
│  Connect Your CGM                           │
├─────────────────────────────────────────────┤
│                                             │
│  Which CGM do you use?                      │
│                                             │
│  [◉ Dexcom] [ ] Freestyle Libre             │
│  [ ] Medtronic [ ] Eversense                │
│  [ ] None / Manual Testing [ ]              │
│                                             │
│  ────────────────────────────────────────  │
│                                             │
│  We'll securely access your glucose readings│
│  from Dexcom (last 30 days). You can       │
│  disconnect anytime.                       │
│                                             │
│  ┌──────────────────────────────────────┐  │
│  │  Authorize with Dexcom              │  │ ← Opens OAuth window
│  └──────────────────────────────────────┘  │
│                                             │
│  Or [skip for now]                         │
│                                             │
└─────────────────────────────────────────────┘
```

### Screen 4: Insulin Setup

```
┌─────────────────────────────────────────────┐
│  Set Your Insulin                           │
├─────────────────────────────────────────────┤
│                                             │
│  Rapid-Acting Insulin:                      │
│  [Humalog              ▼]                   │ ← Dropdown
│                                             │
│  Background Insulin:                       │
│  [Lantus               ▼]                   │
│                                             │
│  Daily Basal (units):                      │
│  ┌──────────────────────────────────────┐  │
│  │ 20                                   │  │ ← User's baseline
│  └──────────────────────────────────────┘  │
│                                             │
│  Target Glucose Range:                     │
│  ┌──────────────────────────────────────┐  │
│  │ 80 mg/dL  ────────  130 mg/dL       │  │ ← Slider
│  └──────────────────────────────────────┘  │
│                                             │
│  [Learn about carb ratios] (optional)       │
│                                             │
│  ┌──────────────────────────────────────┐  │
│  │  Next                                │  │
│  └──────────────────────────────────────┘  │
│                                             │
└─────────────────────────────────────────────┘
```

### Screen 5: Onboarding Complete

```
┌─────────────────────────────────────────────┐
│                                             │
│          ✓ You're All Set!                  │
│                                             │
│  Your account is ready. Here's what to do   │
│  next:                                      │
│                                             │
│  1. Start logging your meals (dashboard)    │
│  2. We'll analyze your patterns (5–7 days)  │
│  3. First insights appear (dashboard)       │
│                                             │
│  💡 Tip: Regular logging helps us find     │
│  better insights faster.                    │
│                                             │
│  ┌──────────────────────────────────────┐  │
│  │  Go to Dashboard                     │  │
│  └──────────────────────────────────────┘  │
│                                             │
└─────────────────────────────────────────────┘
```

---

## Figma Prototype

**Status**: To be created  
**Link**: [TBD — UX Team to create Figma file with all screens above]

**Figma Components to Define**:
- Button (primary, secondary, danger)
- Input field (text, number, password, search)
- Toggle switch
- Confidence bar (visual + text)
- Glucose reading card
- Insight card
- Evidence card
- Tab bar
- Modal

**Prototype Flow**: 
- Onboarding (sign-up → CGM auth → insulin setup)
- Dashboard (view glucose → log food → view insight)
- Settings (configure medical settings)

---

## Mobile & Responsive Design Notes

### Phone (375–480px)
- Single-column layout
- Bottom tab navigation
- Full-width modals
- Large touch targets (48×48 px minimum)

### Tablet (768–1024px) — Phase 2
- Side navigation panel
- Two-column dashboard
- Landscape support
- Larger charts

---

## Dark Mode

**Implementation**: CSS variables, user preference toggle in settings

```css
/* Light Mode (default) */
--bg-primary: #FFFFFF
--text-primary: #1A1A1A
--glucose-safe: #2ECC71 (green)
--glucose-high: #E74C3C (red)

/* Dark Mode */
--bg-primary: #1A1A1A
--text-primary: #FFFFFF
--glucose-safe: #27AE60 (darker green)
--glucose-high: #C0392B (darker red)
```

---

## Success Metrics for Phase 1

- [ ] Onboarding: < 5 min to first log
- [ ] Dashboard load time: < 1 second
- [ ] Quick-log: < 15 seconds to log a meal
- [ ] User retention (Day 7): > 60%
- [ ] Logging compliance: > 10 logs in first week
- [ ] First insight shown by Day 5 (> 80% users)
- [ ] Accessibility: WCAG 2.1 AA compliance verified

---

## Next Steps

1. **Figma Design**: Create high-fidelity mockups from wireframes above
2. **Prototype**: Interactive prototype for user testing
3. **User Testing**: 3–5 users per persona, task-based testing
4. **Iteration**: Refine based on feedback
5. **Dev Handoff**: Ready for MVP Engineer implementation
