# User Journey Maps — Phase 1

## Journey 1: Alex (Type 1, Tech-Forward) — Sign-Up to First Insight

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ PHASE: Onboarding → First Week → First Insight                              │
└─────────────────────────────────────────────────────────────────────────────┘

STAGE 1: DISCOVERY & SIGN-UP (5 min)
─────────────────────────────────────
Touch: Mobile app store / Web landing
Action: Download, open, sign up with email
Entry Point: "AI-powered diabetes insights — understand your patterns"

User Needs:
  • Quick signup (not asking for full medical history yet)
  • Privacy assurance (where does my CGM data go?)
  • Clear value prop

Acceptance Criteria:
  ✓ Sign-up < 2 min
  ✓ Can proceed with email OR Apple ID
  ✓ Privacy notice visible (not overwhelming)
  ✓ Skip optional fields; collect only: email, age, diagnosis type
  ✓ Clear next step (choose CGM brand)

Pain Points to Avoid:
  ✗ Not asking for insurance, cost info (deferral to Phase 2)
  ✗ Not forcing "upload medical records" (optional)

─────────────────────────────────────────────────────────────────────────────

STAGE 2: CGM CONFIGURATION (3–5 min)
─────────────────────────────────────
Touch: In-app onboarding flow
Action: Select CGM brand (Dexcom, Freestyle Libre, Medtronic, etc.)
        Authorize API connection (OAuth to Dexcom/Nightscout)
        Confirm current pump type (Medtronic, Tandem, manual injections)

User Needs:
  • OAuth "sign in with Dexcom" (not manual token entry)
  • Clear step-by-step auth (what are we accessing?)
  • Fallback: manual data entry if auth fails

Acceptance Criteria:
  ✓ "Authorize Dexcom" button opens Dexcom login in-app
  ✓ Redirect back to app with successful connection message
  ✓ Display: "We'll sync your glucose readings every 5 min"
  ✓ If user has no CGM: offer manual logging option
  ✓ Show estimated data volume ("~288 readings/day from your CGM")

Pain Points to Avoid:
  ✗ Asking for Dexcom email/password (use OAuth)
  ✗ Unclear what we're accessing (be specific: "Last 30 days of readings")

─────────────────────────────────────────────────────────────────────────────

STAGE 3: INSULIN SETUP (2–3 min)
─────────────────────────────────
Touch: In-app form
Action: Set insulin type(s) (basal, rapid-acting)
        Set target glucose range (80–130 mg/dL typical for Alex)
        Set daily baseline insulin

User Needs:
  • Pre-filled defaults based on diagnosis type
  • Ability to change later (don't lock in)
  • Link to education ("Why your target range?")

Acceptance Criteria:
  ✓ Dropdown: Insulin type (Humalog, NovoLog, Fiasp, etc.)
  ✓ Slider: Target glucose range (60–180 mg/dL, with defaults)
  ✓ Text input: Daily basal insulin (units/day)
  ✓ Checkbox: "I use a pump — pull settings automatically" (Phase 2)
  ✓ Button: "I'll adjust this later"

Pain Points to Avoid:
  ✗ Asking for precise basal schedule (too complex; defer to Phase 2)
  ✗ Forcing clinical data entry before user sees value

─────────────────────────────────────────────────────────────────────────────

STAGE 4: DASHBOARD WALKTHROUGH (1–2 min)
──────────────────────────────────────────
Touch: Guided tour overlay
Action: Show dashboard with live CGM data
        Point out: Glucose trend chart, quick stats, quick-log button

User Needs:
  • Confidence the app is working ("I see my glucose data!")
  • One clear action: log food/insulin

Acceptance Criteria:
  ✓ Dashboard shows live CGM reading (or "Last reading: 15 min ago")
  ✓ 7-day trend chart visible
  ✓ Quick stats: Current BG, avg (7-day), in-range %
  ✓ "Log Food" button is prominent and clear
  ✓ Overlay highlights each element: "This is your glucose trend"
  ✓ Skip option on every screen

─────────────────────────────────────────────────────────────────────────────

STAGE 5: FIRST LOG (2–3 min)
─────────────────────────────
Touch: Dashboard quick-log button
Action: Log a meal (lunch)
        Log insulin (already synced from pump/Dexcom, but let user confirm)
        Add activity (optional)

User Needs:
  • Fast entry (< 30 sec if food already in app database)
  • Confidence: "Did the app understand what I logged?"

Acceptance Criteria:
  ✓ Quick-log modal opens
  ✓ User enters food: type search or barcode scan
  ✓ System suggests carbs ("Chicken sandwich: 45g carbs")
  ✓ User can adjust manually
  ✓ Insulin pre-filled from pump (if synced)
  ✓ User taps "Log" → confirmation toast ("Logged at 12:45 PM")
  ✓ Option: Add notes ("Ate at desk, stressed")

Pain Points to Avoid:
  ✗ Requiring manual carb calculation (use database if possible)
  ✗ Modal doesn't close quickly (friction)

─────────────────────────────────────────────────────────────────────────────

STAGE 6: INSIGHTS WAIT (2–7 days)
──────────────────────────────────
Touch: Dashboard notification / email
Action: System collects data (readings, logs, activity)
        ML pipeline runs daily
        First insights ready

User Needs:
  • Reassurance the system is working ("Check back in 3 days for insights")
  • Continued motivation to log

Acceptance Criteria:
  ✓ After first log: "We'll analyze your patterns in 3–7 days"
  ✓ Daily digest email: "You've logged X meals, X insulins"
  ✓ Progress bar on dashboard: "Collecting insights" → percentage filled
  ✓ Encourage logging: "Log 2 more meals for faster insights"

Pain Points to Avoid:
  ✗ Radio silence (user feels abandoned)
  ✗ Over-promise ("Instant insights" — build trust gradually)

─────────────────────────────────────────────────────────────────────────────

STAGE 7: FIRST INSIGHT (Day 5–7)
─────────────────────────────────
Touch: In-app notification + email
Action: User opens "Insights" tab
        Sees: "High Glucose After Coffee — 82% Consistent"

User Needs:
  • Aha moment: "I didn't know that about my body!"
  • Actionable next step: "What should I do about this?"

Acceptance Criteria:
  ✓ Insight card shows:
    - Pattern headline: "High Glucose After Coffee"
    - Confidence: "82% of the time, 15–30 min after coffee"
    - Data: "4 out of 5 times your glucose went above 150"
    - Suggestion: "Try black coffee next time or add a walk"
    - Evidence: "View the 5 instances"
  ✓ Clickable: "View instances" shows the 5 coffees + glucose response
  ✓ Button: "I'll try that" (logs intention)
  ✓ Button: "This doesn't seem right" (user feedback)

Pain Points to Avoid:
  ✗ Insight without confidence (loses trust)
  ✗ Suggestion without reasoning ("Just reduce carbs")
  ✗ No way to dismiss false positives

─────────────────────────────────────────────────────────────────────────────

EMOTION ARC:
  Sign-up: Hope ("This app might help!")
  Config:  Confidence ("Easy to set up")
  Log:     Momentum ("I'm logging, it's simple")
  Wait:    Patience ("System is working in background")
  Insight: Delight ("I learned something about myself!")
  
RETENTION GOAL: By day 7, user has seen 1 insight and logged 10+ events.

```

---

## Journey 2: Maria (Type 2, Low Tech) — Sign-Up to First Insight

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ PHASE: Onboarding → First Week → First Insight                              │
│ Persona: Busy, low tech comfort, wants simple, non-judgmental guidance      │
└─────────────────────────────────────────────────────────────────────────────┘

STAGE 1: DISCOVERY (5 min)
──────────────────────────
Touch: Recommendation from doctor / word-of-mouth
Action: Open app
Entry: "Simple diabetes management — for people who prefer simplicity"

User Needs:
  • Not intimidated by tech
  • Clear that this isn't medical advice (but helps her understand her body)
  • Large, readable text from the start

Acceptance Criteria:
  ✓ Sign-up form: Large fonts (18px+)
  ✓ High contrast (WCAG AAA)
  ✓ Simple language ("How long have you had diabetes?" not "T2DM duration")
  ✓ Skip optional fields freely
  ✓ Reassurance: "We won't judge your logging"

─────────────────────────────────────────────────────────────────────────────

STAGE 2: GLUCOSE TESTING SETUP (2 min)
───────────────────────────────────────
Touch: In-app form
Action: Select testing method: Manual (finger-stick), No CGM

User Needs:
  • Clarity: "How often should I test?"
  • Not forced to buy CGM

Acceptance Criteria:
  ✓ Radio buttons: "I test with a glucose meter (1–2 times/day)"
  ✓ Option: "I don't test regularly, just want to log meals"
  ✓ Education tip: "Testing after meals helps us understand your patterns"
  ✓ No pressure to upgrade

─────────────────────────────────────────────────────────────────────────────

STAGE 3: MEDICATION & LIFESTYLE (2–3 min)
──────────────────────────────────────────
Touch: In-app form
Action: Select medication: Metformin, None, Other
        Select activities: Walking, Swimming, Gardening, None

User Needs:
  • Recognize her actual life (not insulin-pumper life)
  • See her medication reflected in insights
  • Celebrate what she's already doing

Acceptance Criteria:
  ✓ Medications: Dropdown (Metformin, GLP-1, SGLT2i, etc.) or "none"
  ✓ Activities: Checkboxes (no predefined list; "Other" open-text)
  ✓ Target glucose: Option to skip (use defaults) or set
  ✓ Message: "Your current approach: Metformin + Lifestyle" (reflection)

─────────────────────────────────────────────────────────────────────────────

STAGE 4: QUICK-LOG TUTORIAL (3–4 min)
──────────────────────────────────────
Touch: Guided walkthrough
Action: Show 3 logging methods:
  1. Photo: Take picture of meal
  2. Voice: "I just ate a bagel and eggs"
  3. Text: Search "salmon dinner"

User Needs:
  • At least one method feels easy
  • Confidence she can log quickly

Acceptance Criteria:
  ✓ Screen shows 3 buttons: "📸 Photo", "🎤 Voice", "🔍 Search"
  ✓ User chooses method (e.g., Voice)
  ✓ Demo: "Say what you ate" → system recognizes "bagel and eggs"
  ✓ System shows: "Bagel with eggs — ~45g carbs. Sound right?"
  ✓ User confirms, closes modal

─────────────────────────────────────────────────────────────────────────────

STAGE 5: FIRST MANUAL LOG (5 min)
──────────────────────────────────
Touch: Dashboard quick-log
Action: User tests logging method of choice (voice or photo)
        Add glucose reading manually if she tested

User Needs:
  • Success feeling: "I logged something!"
  • Visual confirmation (not confusing)

Acceptance Criteria:
  ✓ Voice log: Tap mic, say "had toast and coffee", get confirmed meal
  ✓ Photo log: Take photo, system recognizes → "Toast with butter?"
  ✓ Optional: Manual glucose entry (if she tested)
  ✓ Confirmation: "✓ Logged at 8:15 AM — Thanks!"
  ✓ Encourage: "Log 4 more meals this week"

─────────────────────────────────────────────────────────────────────────────

STAGE 6: DAILY DIGEST EMAIL (Days 1–3)
────────────────────────────────────────
Touch: Email
Action: Simple daily summary sent to her

User Needs:
  • Reminder to log (gentle, not pushy)
  • See progress without opening app

Acceptance Criteria:
  ✓ Daily email: "Hi Maria, you logged 2 meals today. Great job!"
  ✓ Optional glucose reading if provided: "Test reading: 115 (good!)"
  ✓ Encourage: "Log one more meal tomorrow to help our insights"
  ✓ Unsubscribe link (respect her choice)

─────────────────────────────────────────────────────────────────────────────

STAGE 7: PATTERN INSIGHT (Day 5–7)
───────────────────────────────────
Touch: In-app notification + email
Action: After 5+ meal logs, first insight appears

User Needs:
  • Simple, actionable: "You feel better after walks"
  • Not scary ("Your glucose is too high")
  • Motivation, not guilt

Acceptance Criteria:
  ✓ Insight: "You tend to feel energized after walks"
  ✓ Data: "On days you walked, you logged feeling good 3 out of 3 times"
  ✓ Suggestion: "Could you walk 2–3 more times next week?"
  ✓ Tone: Encouraging, not prescriptive
  ✓ Button: "I'll try that" (tracks intention)

Pain Points to Avoid:
  ✗ Insights that require technical diabetes knowledge
  ✗ Guilt language ("You ate too many carbs")
  ✗ Overwhelming with options

─────────────────────────────────────────────────────────────────────────────

EMOTION ARC:
  Sign-up: Hopeful ("Maybe this will help")
  Setup:   Comfortable ("They get my situation")
  Log:     Easy ("I can do this")
  Wait:    Engaged ("Daily emails remind me")
  Insight: Motivated ("I didn't realize walking helped!")
  
RETENTION GOAL: By day 7, user has logged 10+ meals, feels "this works for me."

```

---

## Journey 3: Jordan (Type 1, Newly Diagnosed) — Sign-Up to First Insight

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ PHASE: Onboarding → First Week → First Insight                              │
│ Persona: New, overwhelmed, needs education + motivation                     │
└─────────────────────────────────────────────────────────────────────────────┘

STAGE 1: SIGNUP WITH EDUCATION (5 min)
───────────────────────────────────────
Touch: Mobile app
Action: Sign up, indicate "Newly diagnosed (< 1 year)"

User Needs:
  • Validation: "You're not alone — lots of people manage this"
  • Simple education: "Here's what you need to know"

Acceptance Criteria:
  ✓ If diagnosis < 1 year: Show onboarding variation
  ✓ Message: "Welcome! We'll help you understand your insulin, one step at a time"
  ✓ Offer: "Want a quick intro to carb counting? (3 min video)"
  ✓ Skip option: "I know this already"

─────────────────────────────────────────────────────────────────────────────

STAGE 2: INSULIN SETUP WITH EDUCATION (5 min)
──────────────────────────────────────────────
Touch: In-app educational flow
Action: Select insulin type
        Learn: "Rapid-acting insulin works 10–15 min after injection"
        Set baseline if known

User Needs:
  • Learn _why_ insulin matters
  • Not feel stupid for not knowing
  • Practical: "What numbers should I aim for?"

Acceptance Criteria:
  ✓ Insulin selection: Dropdown with brief descriptions
    - "Humalog (NovoLog) — Fast acting, covers meals"
    - "Lantus — Long-lasting background insulin"
  ✓ Interactive: "Click to learn about your insulin"
  ✓ Video: "Carb Counting 101" (2 min, optional)
  ✓ Target range: Defaults for age (teens often aim higher: 90–150)
  ✓ "Your pump doctor set this — we'll use it as a starting point"

─────────────────────────────────────────────────────────────────────────────

STAGE 3: FIRST CARB COUNTING (5–10 min)
────────────────────────────────────────
Touch: Interactive training
Action: User logs first meal with guided carb counting

User Needs:
  • Build confidence: "I can do this"
  • Error tolerance: System helps if they guess wrong
  • Quick feedback: "That sounds right"

Acceptance Criteria:
  ✓ Guided flow: "What did you eat?"
  ✓ User enters: "Pizza slice"
  ✓ System shows: "Medium pizza slice: ~25g carbs. Sound right? You can adjust."
  ✓ User adjusts if needed: "I had 2 slices — 50g"
  ✓ Confirmation: "✓ Logged 50g carbs. 2 units of insulin?"
  ✓ Educational tip: "Rapid-acting insulin works best on meals with carbs"
  ✓ Success: "Great! One of many logs to come"

─────────────────────────────────────────────────────────────────────────────

STAGE 4: PUMP/CGM SYNC (If Applicable) (3 min)
────────────────────────────────────────────────
Touch: In-app
Action: Option to sync Freestyle Libre (if he has it)
        Or manual glucose entry

User Needs:
  • Know if data is being pulled automatically
  • Fallback: Manual entry is fine

Acceptance Criteria:
  ✓ "Do you use Freestyle Libre? (We can sync automatically)"
  ✓ If yes: OAuth connection to Libre account
  ✓ If no: "You can enter readings manually when you test"
  ✓ Reassurance: "We'll track your glucose over time"

─────────────────────────────────────────────────────────────────────────────

STAGE 5: LOGGING HABIT BUILDING (Days 1–3)
───────────────────────────────────────────
Touch: Dashboard + mobile notifications
Action: Gentle reminders to log meals
        Celebrate milestones

User Needs:
  • Motivation to build habit
  • Community feeling ("Others are doing this too")
  • Avoid shame

Acceptance Criteria:
  ✓ Notification: "Time for lunch? Log when you eat, we'll help with carbs"
  ✓ Milestone: After 5 logs → "5 logs! You're on a roll 🔥"
  ✓ Milestone: After 7 days → "1 week in — you're learning fast"
  ✓ Social proof: "500 other newly diagnosed people using DiabetesAI"
  ✓ Tone: Encouraging, not pushy

─────────────────────────────────────────────────────────────────────────────

STAGE 6: FIRST PATTERN (Day 5–7)
─────────────────────────────────
Touch: In-app insight + celebration
Action: System detects first pattern

User Needs:
  • Proof he's learning his body
  • Motivation to continue
  • Early win

Acceptance Criteria:
  ✓ Insight: "You usually feel better after eating protein"
  ✓ Data: "3 out of 3 times you logged protein, you felt less shaky"
  ✓ Suggestion: "Try adding protein to 2–3 meals next week"
  ✓ Celebration: "🎉 You're starting to understand your body!"
  ✓ Progress: "A1C estimates in 2 weeks (once we have more data)"

─────────────────────────────────────────────────────────────────────────────

STAGE 7: COMMUNITY NUDGE (Day 7)
─────────────────────────────────
Touch: In-app + email
Action: Suggest optional community or resources

User Needs:
  • Feel less alone
  • Know there's support available

Acceptance Criteria:
  ✓ Optional: "Join community stories" (other young T1D people)
  ✓ Optional: "Connect with a diabetes educator" (Phase 2)
  ✓ Resource: "Your first A1C will be in ~3 months — here's what to expect"
  ✓ No pressure to join

─────────────────────────────────────────────────────────────────────────────

EMOTION ARC:
  Sign-up: Overwhelm → Reassurance
  Setup:   Confusion → Education
  Log:     Anxiety → Confidence
  Wait:    Uncertainty → Momentum
  Pattern: Blind spot → Aha moment
  
RETENTION GOAL: By day 7, user has logged 15+ meals, seen 1 pattern, feels "I'm getting this."

```

---

## Cross-Journey Insights

### Mobile-First Assumption
All three journeys are phone-first because:
- Logging happens at mealtime (on phone, not desktop)
- Glucose readings arrive as push notifications
- Dark mode is essential (eye fatigue, night use)

### Timing Expectations
| Stage | Alex | Maria | Jordan |
|-------|------|-------|--------|
| Sign-up to first log | Day 1 | Day 1 | Day 1 |
| Logging momentum | Days 2–3 | Days 2–4 | Days 2–5 |
| First insight | Day 5–7 | Day 5–7 | Day 5–7 |
| Retention (1 month) | ~70% | ~50% | ~60% |

### Retention Hooks (Phase 1)
1. **Quick log** (< 15 sec) — Compliance over perfection
2. **First insight** (Day 5–7) — Aha moment, motivation
3. **Daily digest** (email/push) — Gentle reminder
4. **Milestone celebrations** (5 logs, 1 week, etc.) — Dopamine hits
5. **Next insight preview** ("Check back tomorrow") — Anticipation

### Accessibility Check
- [ ] All journeys readable at 18px+ font
- [ ] High contrast text (AAA WCAG)
- [ ] No color-only indicators
- [ ] Voice input option for all text fields (Phase 1+)
- [ ] Offline capability for logging (Phase 2)

---

## Design Implications for UX Team

1. **Variant Onboarding**: Different flows for Type 1 vs Type 2, new vs experienced
2. **Educational Content**: 2–3 min videos embedded in setup flow
3. **Microinteractions**: Celebration animations, quick feedback on log success
4. **Mobile Navigation**: Bottom tab bar (Dashboard, Log, Insights, Settings)
5. **Push Notifications**: Gentle logging reminders, insight alerts (user-controlled)

Next: Wireframes for each screen type (Dashboard, Quick-Log, Insights, etc.)
