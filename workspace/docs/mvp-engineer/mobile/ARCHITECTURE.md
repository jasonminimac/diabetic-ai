# Mobile App Architecture — Diabetic AI MVP

**Date:** 2026-03-17  
**Version:** 1.0  
**Status:** Phase 1 Design  
**Framework:** React Native (iOS + Android)  
**Target Platforms:** iOS 14+, Android 11+

---

## 1. Project Structure

```
diabetic-ai-mobile/
├── app/
│   ├── screens/
│   │   ├── auth/
│   │   │   ├── LoginScreen.tsx
│   │   │   ├── RegisterScreen.tsx
│   │   │   ├── ForgotPasswordScreen.tsx
│   │   │   └── SplashScreen.tsx
│   │   │
│   │   ├── dashboard/
│   │   │   ├── DashboardScreen.tsx (main entry point after auth)
│   │   │   ├── GlucoseTrendScreen.tsx (7d/30d graphs)
│   │   │   ├── InsightsScreen.tsx (AI-generated insights feed)
│   │   │   └── SettingsScreen.tsx
│   │   │
│   │   └── logging/
│   │       ├── QuickLogScreen.tsx (main logging interface)
│   │       ├── GlucoseLogScreen.tsx
│   │       ├── InsulinLogScreen.tsx
│   │       ├── FoodLogScreen.tsx
│   │       ├── ActivityLogScreen.tsx
│   │       ├── SleepLogScreen.tsx
│   │       └── ReviewLogScreen.tsx
│   │
│   ├── components/
│   │   ├── common/
│   │   │   ├── Button.tsx
│   │   │   ├── Card.tsx
│   │   │   ├── Input.tsx
│   │   │   ├── Modal.tsx
│   │   │   ├── LoadingSpinner.tsx
│   │   │   └── DatePicker.tsx
│   │   │
│   │   ├── glucose/
│   │   │   ├── GlucoseChart.tsx (7d trend line chart)
│   │   │   ├── GlucoseGauge.tsx (circular display: low/target/high)
│   │   │   ├── GlucoseHistoryList.tsx (scrollable readings)
│   │   │   └── TimeInRangeCard.tsx (TIR percentage)
│   │   │
│   │   ├── logging/
│   │   │   ├── QuickLogButtons.tsx (insulin, food, activity, sleep)
│   │   │   ├── RecentLogsWidget.tsx (last 5 entries)
│   │   │   └── ConfirmationOverlay.tsx
│   │   │
│   │   ├── insights/
│   │   │   ├── InsightCard.tsx
│   │   │   ├── RuleCard.tsx
│   │   │   └── InsightsList.tsx
│   │   │
│   │   └── settings/
│   │       ├── ProfileSection.tsx
│   │       ├── CGMAuthSection.tsx
│   │       ├── TargetRangeSection.tsx
│   │       └── PreferencesSection.tsx
│   │
│   ├── navigation/
│   │   ├── RootNavigator.tsx (auth vs. app stack)
│   │   ├── AppNavigator.tsx (bottom tab navigation)
│   │   ├── AuthNavigator.tsx
│   │   └── types.ts (navigation type definitions)
│   │
│   ├── store/ (Redux)
│   │   ├── configureStore.ts
│   │   ├── slices/
│   │   │   ├── userSlice.ts (auth, profile, settings)
│   │   │   ├── glucoseSlice.ts (glucose readings)
│   │   │   ├── loggingSlice.ts (pending logs, offline queue)
│   │   │   ├── insightsSlice.ts (cached insights)
│   │   │   └── uiSlice.ts (UI state: modals, tabs, loading)
│   │   └── middleware/
│   │       ├── authMiddleware.ts (token refresh)
│   │       └── syncMiddleware.ts (offline queue sync)
│   │
│   ├── services/
│   │   ├── api.ts (Axios instance + base config)
│   │   ├── auth.ts (login, register, logout, token refresh)
│   │   ├── glucose.ts (glucose endpoints)
│   │   ├── insulin.ts (insulin endpoints)
│   │   ├── food.ts (food endpoints)
│   │   ├── activity.ts (activity endpoints)
│   │   ├── sleep.ts (sleep endpoints)
│   │   ├── cgm.ts (CGM authorization, sync)
│   │   ├── insights.ts (fetch insights)
│   │   ├── websocket.ts (real-time glucose updates)
│   │   └── storage.ts (AsyncStorage: tokens, cache)
│   │
│   ├── hooks/
│   │   ├── useAuth.ts (auth state + methods)
│   │   ├── useGlucose.ts (fetch, cache, real-time updates)
│   │   ├── useLogging.ts (create entries, sync queue)
│   │   ├── useInsights.ts (fetch insights, refresh)
│   │   ├── useOfflineQueue.ts (offline entry management)
│   │   └── useWebSocket.ts (WebSocket lifecycle)
│   │
│   ├── utils/
│   │   ├── formatting.ts (dates, glucose values, timestamps)
│   │   ├── validation.ts (input validation, ranges)
│   │   ├── localStorage.ts (AsyncStorage helpers)
│   │   ├── glucose.ts (unit conversion: mg/dL ↔ mmol/L)
│   │   └── constants.ts (colors, sizes, magic numbers)
│   │
│   ├── styles/
│   │   ├── theme.ts (colors, typography, spacing)
│   │   └── globalStyles.ts
│   │
│   ├── App.tsx (root component)
│   └── index.ts (entry point)
│
├── ios/
│   ├── Podfile
│   ├── DiabeticAI.xcodeproj
│   └── DiabeticAI/
│       ├── Info.plist
│       └── [native code]
│
├── android/
│   ├── app/
│   │   ├── build.gradle
│   │   ├── src/
│   │   │   └── main/
│   │   │       ├── AndroidManifest.xml
│   │   │       └── [native code]
│   │   └── [config]
│   └── gradle.properties
│
├── __tests__/
│   ├── unit/
│   │   ├── auth.test.ts
│   │   ├── glucose.test.ts
│   │   └── validation.test.ts
│   └── integration/
│       ├── logging.test.ts
│       └── offline-sync.test.ts
│
├── .env.example
├── package.json
├── tsconfig.json
├── jest.config.js
└── README.md
```

---

## 2. Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Framework** | React Native 0.75+ | Cross-platform (iOS + Android) |
| **Language** | TypeScript | Type safety, DX |
| **State Management** | Redux Toolkit | Global state (auth, glucose, insights) |
| **Navigation** | React Navigation 6.x | Stack + tab navigation |
| **HTTP** | Axios | API calls with interceptors |
| **Real-time** | WebSocket (ws library) | Live glucose updates |
| **Storage** | AsyncStorage | Local caching + tokens |
| **UI** | React Native Paper | Material Design components |
| **Forms** | React Hook Form + Zod | Form handling + validation |
| **Charts** | react-native-svg + victory-native | Glucose trend visualization |
| **Testing** | Jest + React Native Testing Library | Unit + integration tests |
| **Build** | EAS Build (Expo) or native CLI | iOS/Android builds |
| **Analytics** | Sentry | Error tracking |

---

## 3. Navigation Structure

```
RootNavigator
├── AuthNavigator (when user unauthenticated)
│   ├── SplashScreen
│   ├── LoginScreen
│   ├── RegisterScreen
│   └── ForgotPasswordScreen
│
└── AppNavigator (when user authenticated)
    └── BottomTabNavigator
        ├── DashboardStack
        │   ├── DashboardScreen
        │   ├── GlucoseTrendScreen
        │   └── InsightsScreen
        │
        ├── LoggingStack
        │   ├── QuickLogScreen
        │   ├── DetailedLogFlow (insulin, food, etc.)
        │   └── ReviewLogScreen
        │
        ├── HistoryStack
        │   ├── HistoryScreen
        │   └── FilteredHistoryScreen
        │
        └── SettingsStack
            ├── SettingsScreen
            ├── ProfileScreen
            ├── CGMAuthScreen
            └── AboutScreen
```

---

## 4. Core Screens & Features

### 4.1 Authentication Flow

**SplashScreen**
- Auto-loads stored token on app launch
- Validates token (refresh if expired)
- Routes to Dashboard or Login based on auth state

**LoginScreen**
- Email + password input
- Error handling (invalid credentials, network error)
- "Forgot password" link
- "Don't have an account?" → RegisterScreen

**RegisterScreen**
- Email, password, full name, timezone, diabetes type
- Password strength indicator
- Email validation
- Confirmation (→ auto-login + Dashboard)

---

### 4.2 Dashboard Screen (Main Entry Point)

**Layout:**
```
┌─────────────────────────────────────────┐
│  📊 Dashboard                    ⚙️      │  ← Header
├─────────────────────────────────────────┤
│                                         │
│  ┌─ Glucose Gauge ──────────────────┐  │
│  │  145 mg/dL                       │  │
│  │  (green = target, red = high)    │  │
│  └─────────────────────────────────┘  │
│                                         │
│  ┌─ 7-Day Trend ────────────────────┐  │
│  │  [Line chart: day-over-day]      │  │
│  │  Avg: 135 | TIR: 62%            │  │
│  └─────────────────────────────────┘  │
│                                         │
│  ┌─ Quick Log Buttons ───────────────┐  │
│  │  [+Insulin] [+Food] [+Activity]   │  │
│  │  [+Sleep]   [View History]        │  │
│  └─────────────────────────────────┘  │
│                                         │
│  ┌─ Recent Logs ─────────────────────┐  │
│  │  • 8:00 AM: 145 mg/dL (CGM)      │  │
│  │  • 8:05 AM: +8.5 units insulin   │  │
│  │  • 8:10 AM: Breakfast             │  │
│  └─────────────────────────────────┘  │
│                                         │
└─────────────────────────────────────────┘
         ┌─────┬─────┬─────┬─────┐
         │ 📊  │  ✏️ │  📋 │ ⚙️  │  ← Tab Nav
         └─────┴─────┴─────┴─────┘
```

**Components:**
- `GlucoseGauge`: Circular display (target min/max, current value)
- `GlucoseChart`: 7-day trend (line chart, X-axis: days, Y-axis: mg/dL)
- `QuickLogButtons`: 4 buttons to log insulin, food, activity, sleep
- `RecentLogsWidget`: Last 5 entries (timestamp, type, value)
- `TimeInRangeCard`: Percentage of time in target range + badge

**Interactions:**
- Tap gauge → GlucoseTrendScreen (drill into detailed history)
- Tap chart → GlucoseTrendScreen
- Tap quick log button → detailed logging screen
- Swipe up → InsightsScreen (top insights feed)

---

### 4.3 Quick Log Screen

**Purpose:** Minimal-friction data entry (insulin, food, activity, sleep)

**Flow:**
1. User taps "Quick Log" button on Dashboard
2. Presented with 4 options: Insulin, Food, Activity, Sleep
3. Taps one option → detailed logging screen
4. Enters data + taps "Save"
5. Returns to Dashboard with confirmation toast

**DetailedLogScreens:**

**InsulinLogScreen:**
```
┌─────────────────────────────────────────┐
│  ➕ Log Insulin                   ✕     │
├─────────────────────────────────────────┤
│                                         │
│  Time:        [14:35]                  │
│  Type:        [Dropdown: Rapid ▼]      │
│  Units:       [8.5]                    │
│  Insulin:     [Dropdown: NovoLog ▼]    │
│  Linked Food: [Search: (optional)]     │
│  Notes:       [Breakfast bolus]        │
│                                         │
│  ┌────────────────────────────────┐   │
│  │         SAVE                   │   │
│  └────────────────────────────────┘   │
│                                         │
└─────────────────────────────────────────┘
```

**FoodLogScreen:**
```
┌─────────────────────────────────────────┐
│  ➕ Log Food                       ✕     │
├─────────────────────────────────────────┤
│                                         │
│  Time:          [13:00]                │
│  Description:   [2 slices toast, ...]  │
│  Carbs (g):     [42]                   │
│  Protein (g):   [12]                   │
│  Fat (g):       [16]                   │
│  Glycemic Index:[65]                   │
│  Linked Insulin:[Dropdown (opt)]       │
│  Notes:         [Breakfast]            │
│                                         │
│  ┌────────────────────────────────┐   │
│  │         SAVE                   │   │
│  └────────────────────────────────┘   │
│                                         │
└─────────────────────────────────────────┘
```

**ActivityLogScreen:**
```
┌─────────────────────────────────────────┐
│  ➕ Log Activity                   ✕     │
├─────────────────────────────────────────┤
│                                         │
│  Time:         [14:00]                 │
│  Type:         [Dropdown: Walk ▼]      │
│  Duration:     [30] minutes            │
│  Intensity:    [○ Light ● Moderate ○ Vigorous] │
│  Calories:     [150] (optional)        │
│  Notes:        [Post-lunch walk]       │
│                                         │
│  ┌────────────────────────────────┐   │
│  │         SAVE                   │   │
│  └────────────────────────────────┘   │
│                                         │
└─────────────────────────────────────────┘
```

**SleepLogScreen:**
```
┌─────────────────────────────────────────┐
│  ➕ Log Sleep                      ✕     │
├─────────────────────────────────────────┤
│                                         │
│  Date:         [2026-03-17]            │
│  Bedtime:      [00:30]                 │
│  Wake Time:    [08:15]                 │
│  Duration:     [7h 45m] (auto-calc)    │
│  Quality:      [8] / 10 [━━━━━━━━━]    │
│  Restlessness: [25] / 100              │
│  Notes:        [Good sleep]            │
│                                         │
│  ┌────────────────────────────────┐   │
│  │         SAVE                   │   │
│  └────────────────────────────────┘   │
│                                         │
└─────────────────────────────────────────┘
```

**Validation:**
- All timestamps within last 24 hours
- Glucose: 20–600 mg/dL
- Insulin units: 0.5–50
- Carbs/protein/fat: 0–500g
- Activity duration: 1–1440 min

**Offline Handling:**
- If no network, save to local queue (AsyncStorage)
- Background sync when online
- UI indicator: "📡 Syncing..." badge

---

### 4.4 Glucose Trend Screen

**Purpose:** Detailed glucose history + statistics

**Layout:**
```
┌─────────────────────────────────────────┐
│  📈 Glucose Trends                  ✕   │
├─────────────────────────────────────────┤
│  Time Range: [7d] [30d] [90d]          │
├─────────────────────────────────────────┤
│                                         │
│  ┌─ Stats Box ───────────────────────┐ │
│  │ Avg: 135 mg/dL                    │ │
│  │ Min/Max: 68 / 312 mg/dL           │ │
│  │ Time in Range: 62%                │ │
│  │ Hypo Events: 3                    │ │
│  │ Hyper Events: 18                  │ │
│  └───────────────────────────────────┘ │
│                                         │
│  ┌─ Trend Graph ─────────────────────┐ │
│  │ (Line chart, scrollable)          │ │
│  │ Y-axis: 0–400 mg/dL (auto-scale) │ │
│  │ X-axis: Time                      │ │
│  │ Target zone: shaded green area    │ │
│  └───────────────────────────────────┘ │
│                                         │
│  ┌─ Detailed List ───────────────────┐ │
│  │ 14:35 - 145 mg/dL (CGM)          │ │
│  │ 14:30 - 142 mg/dL (CGM)          │ │
│  │ 14:25 - 139 mg/dL (CGM)          │ │
│  │ ... (scrollable)                  │ │
│  └───────────────────────────────────┘ │
│                                         │
└─────────────────────────────────────────┘
```

**Components:**
- `GlucoseChart`: Line chart with target zone highlighting
- `StatsBox`: Avg, min/max, TIR, hypo/hyper count
- `GlucoseHistoryList`: Scrollable list of readings

**Interactions:**
- Tap time range button → re-fetch and re-render
- Tap on specific reading → modal with details (source, notes)
- Pull-to-refresh → fetch latest from server

---

### 4.5 Insights Screen

**Purpose:** Display AI-generated insights and patterns

**Layout:**
```
┌─────────────────────────────────────────┐
│  💡 Insights                        ✕   │
├─────────────────────────────────────────┤
│                                         │
│  ┌─ Insight Card 1 ─────────────────┐ │
│  │ 🔥 Spike Pattern Detected        │ │
│  │ Pasta causes delayed spikes      │ │
│  │ You spiked 2-3 hours after       │ │
│  │ eating pasta 6 times this month  │ │
│  │ Confidence: 92%                  │ │
│  │ → Try bolusing 20 min earlier   │ │
│  │                         [Dismiss] │ │
│  └───────────────────────────────────┘ │
│                                         │
│  ┌─ Insight Card 2 ─────────────────┐ │
│  │ ✅ Evening Walks Help            │ │
│  │ Your glucose is more stable      │ │
│  │ after evening walks              │ │
│  │ Avg: 92 mg/dL (walk days)        │ │
│  │ vs. 145 mg/dL (no-walk days)     │ │
│  │ Confidence: 78%                  │ │
│  │                         [Dismiss] │ │
│  └───────────────────────────────────┘ │
│                                         │
│  ┌─ Personal Rules ──────────────────┐ │
│  │ • 4g carbs + 15-min walk → ↓40   │ │
│  │   Confidence: 91% | You: 9/10    │ │
│  │ • Pasta = delayed spike          │ │
│  │   Confidence: 87% | You: 8/10    │ │
│  └───────────────────────────────────┘ │
│                                         │
└─────────────────────────────────────────┘
```

**Components:**
- `InsightCard`: Displays individual insight (type, description, confidence)
- `RuleCard`: Personal rule with accuracy + user confidence
- `InsightsList`: Scrollable feed of all insights

**Actions:**
- Dismiss insight → moves to archive
- Tap insight → detailed view (history, linked data)
- Pull-to-refresh → fetch latest from server

---

### 4.6 Settings Screen

**Purpose:** User profile, preferences, integrations

**Layout:**
```
┌─────────────────────────────────────────┐
│  ⚙️  Settings                       ✕   │
├─────────────────────────────────────────┤
│                                         │
│  👤 Profile Section                    │
│  ├─ Full Name: John Doe               │
│  ├─ Email: john@example.com           │
│  ├─ Timezone: Europe/London            │
│  └─ Diabetes Type: Type 1              │
│                                         │
│  🩺 Health Settings                    │
│  ├─ Target Glucose: 80–140 mg/dL      │
│  ├─ Insulin Sensitivity: 2.5           │
│  └─ [Edit]                            │
│                                         │
│  📡 CGM Integration                    │
│  ├─ Provider: Dexcom                  │
│  ├─ Last Sync: 5 minutes ago          │
│  ├─ Status: ✅ Connected              │
│  └─ [Disconnect] [Sync Now]           │
│                                         │
│  📊 Preferences                         │
│  ├─ ☑ Glucose unit: mg/dL             │
│  ├─ ☐ Research Data Sharing           │
│  ├─ ☑ Analytics                       │
│  └─ ☑ Push Notifications (Phase 2)    │
│                                         │
│  ℹ️ App Info                           │
│  ├─ Version: 1.0.0                    │
│  ├─ [View Privacy Policy]             │
│  ├─ [View Terms of Service]           │
│  └─ [Logout]                          │
│                                         │
└─────────────────────────────────────────┘
```

**Sections:**
- **Profile:** Display-only (edit in separate screen if needed)
- **Health Settings:** Editable glucose targets, insulin sensitivity
- **CGM Integration:** Connection status, last sync, disconnect/sync buttons
- **Preferences:** Toggles for data sharing, units, notifications
- **App Info:** Version, links, logout button

---

## 5. State Management (Redux)

### User Slice
```typescript
// store/slices/userSlice.ts
export interface UserState {
  currentUser: User | null;
  accessToken: string | null;
  refreshToken: string | null;
  isLoading: boolean;
  error: string | null;
  isAuthenticated: boolean;
}

// Actions
userSlice.actions.setUser
userSlice.actions.setTokens
userSlice.actions.logout
userSlice.actions.updateProfile
```

### Glucose Slice
```typescript
export interface GlucoseState {
  readings: GlucoseReading[];
  stats: GlucoseStats | null;
  isLoading: boolean;
  error: string | null;
  selectedRange: '7d' | '30d' | '90d';
  lastFetch: number; // timestamp
}

// Actions
glucoseSlice.actions.setReadings
glucoseSlice.actions.addReading
glucoseSlice.actions.setStats
glucoseSlice.actions.setRange
```

### Logging Slice (Offline Queue)
```typescript
export interface LoggingState {
  pendingLogs: (GlucoseReading | InsulinEvent | FoodEntry | ActivityEntry | SleepEntry)[];
  syncStatus: 'idle' | 'syncing' | 'error';
  syncError: string | null;
}

// Actions
loggingSlice.actions.queueLog
loggingSlice.actions.removeFromQueue
loggingSlice.actions.syncQueue
```

### Insights Slice
```typescript
export interface InsightsState {
  insights: Insight[];
  rules: PersonalRule[];
  isLoading: boolean;
  error: string | null;
  lastRefresh: number;
}

// Actions
insightsSlice.actions.setInsights
insightsSlice.actions.setRules
insightsSlice.actions.dismissInsight
```

---

## 6. Network & Offline Handling

### Offline Queue

When network unavailable:
1. Log entry saved to `AsyncStorage` with `syncPending: true`
2. Redux action queues log
3. UI displays "📡 Syncing pending..." badge
4. When online detected (NetInfo), background sync triggered
5. Sync succeeds → remove from queue, update Redux
6. Sync fails → retry with exponential backoff (1s, 2s, 4s, 8s, 16s)

### Real-Time Glucose Updates (WebSocket)

```typescript
// services/websocket.ts
const subscribeToGlucose = (userId: string, accessToken: string) => {
  const ws = new WebSocket(
    `wss://api.diabetic-ai.com/ws/glucose/${userId}`,
    ['Authorization', `Bearer ${accessToken}`]
  );
  
  ws.onmessage = (event) => {
    const { type, reading } = JSON.parse(event.data);
    if (type === 'glucose_update') {
      dispatch(glucoseSlice.actions.addReading(reading));
      // Animate new reading into dashboard
    }
  };
};
```

**Behavior:**
- Open WebSocket on app launch (if authenticated)
- Receive 5-min glucose updates in real-time
- Update dashboard gauge + chart instantly
- Reconnect on network change (Expo NetInfo)

---

## 7. API Integration Patterns

### Example: Glucose Logging

```typescript
// services/glucose.ts
export const postGlucoseReading = async (reading: Omit<GlucoseReading, 'id' | 'createdAt'>) => {
  const response = await apiClient.post('/glucose', reading);
  return response.data as GlucoseReading;
};

// hooks/useLogging.ts
export const useLogging = () => {
  const dispatch = useDispatch();
  
  const logGlucose = async (value: number, source: 'manual' | 'cgm', notes?: string) => {
    const timestamp = new Date();
    
    if (!isOnline) {
      // Queue for later
      dispatch(loggingSlice.actions.queueLog({
        type: 'glucose',
        data: { value, source, notes, timestamp },
        syncPending: true
      }));
      return;
    }
    
    try {
      const reading = await postGlucoseReading({ value, source, notes, timestamp });
      dispatch(glucoseSlice.actions.addReading(reading));
      showToast('Glucose logged');
    } catch (error) {
      showToast('Failed to log glucose');
    }
  };
  
  return { logGlucose };
};
```

### Example: Fetch Glucose Readings

```typescript
// hooks/useGlucose.ts
export const useGlucose = () => {
  const dispatch = useDispatch();
  const { readings, selectedRange } = useSelector(state => state.glucose);
  
  const fetchGlucose = async (days: 7 | 30 | 90 = 7) => {
    dispatch(glucoseSlice.actions.setLoading(true));
    try {
      const endTime = new Date();
      const startTime = new Date(endTime.getTime() - days * 24 * 60 * 60 * 1000);
      
      const { readings, stats } = await getGlucoseReadings({
        startTime: startTime.toISOString(),
        endTime: endTime.toISOString(),
        limit: 1000
      });
      
      dispatch(glucoseSlice.actions.setReadings(readings));
      dispatch(glucoseSlice.actions.setStats(stats));
    } catch (error) {
      dispatch(glucoseSlice.actions.setError(error.message));
    }
  };
  
  useEffect(() => {
    // Fetch on mount
    fetchGlucose();
    
    // Refresh every 5 minutes
    const interval = setInterval(() => fetchGlucose(), 5 * 60 * 1000);
    return () => clearInterval(interval);
  }, [selectedRange]);
  
  return { readings, isLoading, error, fetchGlucose };
};
```

---

## 8. Error Handling & UX

### Network Errors
- Display toast: "No internet connection"
- Queue logs for later
- Show offline indicator in header
- Disable features that require network (CGM sync, insights)

### Validation Errors
- Inline error messages below inputs
- Highlight invalid fields in red
- Show password strength indicator
- Confirm before submitting forms with errors

### Server Errors
- 401: Clear tokens → route to login
- 429: Rate limit toast ("Too many requests, try again in 30s")
- 500+: Generic error toast + retry button

---

## 9. Testing Strategy

### Unit Tests
```typescript
// __tests__/unit/validation.test.ts
describe('Glucose Validation', () => {
  it('accepts valid glucose (20–600)', () => {
    expect(validateGlucose(145)).toBe(true);
    expect(validateGlucose(19)).toBe(false);
    expect(validateGlucose(601)).toBe(false);
  });
});

// __tests__/unit/formatting.test.ts
describe('Date Formatting', () => {
  it('formats ISO timestamp to "HH:MM"', () => {
    const iso = '2026-03-17T14:35:00Z';
    expect(formatTime(iso)).toBe('14:35');
  });
});
```

### Integration Tests
```typescript
// __tests__/integration/logging.test.ts
describe('Glucose Logging Flow', () => {
  it('logs glucose, updates Redux, refreshes dashboard', async () => {
    // 1. Render dashboard
    const { getByText } = render(<DashboardScreen />);
    
    // 2. Tap "Quick Log" → InsulinLogScreen
    fireEvent.press(getByText('+Glucose'));
    
    // 3. Enter value (145) + save
    fireEvent.changeText(getByPlaceholderText('Value'), '145');
    fireEvent.press(getByText('SAVE'));
    
    // 4. Assert glucose reading added to Redux + API called
    // 5. Assert dashboard updates with new value
  });
});
```

---

## 10. Build & Deployment

### Local Development
```bash
# Install dependencies
npm install

# iOS (Xcode)
npx react-native run-ios

# Android (Android Studio)
npx react-native run-android

# Start Metro bundler
npm start
```

### EAS Build (Expo)
```bash
# Build for iOS
eas build --platform ios --profile preview

# Build for Android
eas build --platform android --profile preview

# Submit to app stores
eas submit --platform ios
eas submit --platform android
```

### Release Build
```bash
# Test release build locally
npx react-native run-android --variant=release
npx react-native run-ios --configuration Release

# Production build (optimized, code-split, minified)
eas build --platform ios --profile production
eas build --platform android --profile production
```

---

## 11. Performance Optimizations (Phase 1)

1. **Lazy Load Screens:** Don't render all tab screens upfront; load on demand
2. **Memoize Components:** Use `React.memo` for expensive components (charts)
3. **Virtual List:** Use `FlatList` for long lists (glucose history)
4. **Image Caching:** Cache profile photos locally
5. **Debounce Input:** Debounce search/filter inputs (500ms)
6. **Background Sync:** Sync offline queue on app backgrounding

---

## 12. Security Considerations

1. **Token Storage:** AsyncStorage (not secure for production; use Expo SecureStore or native keychain)
2. **API Communication:** HTTPS + certificate pinning (Phase 2)
3. **Input Validation:** Client-side + server-side validation
4. **Sensitive Data:** Clear tokens on logout; don't log sensitive data
5. **Biometric Auth:** Optional (Phase 2); Face ID / Touch ID for unlock

---

## 13. Accessibility (WCAG 2.1 AA)

- Text contrast: ≥4.5:1
- Touch targets: ≥44pt diameter
- Screen reader support: All interactive elements labeled
- Color not sole information source (e.g., also use icons)
- Keyboard navigation: All screens fully keyboard accessible

---

## Next Steps

1. ✅ Architecture approved
2. **Scaffold project:** `npx react-native init DiabeticAI --template typescript`
3. **Setup Redux + navigation:** Add packages, configure store
4. **Implement auth screens:** SplashScreen, LoginScreen, RegisterScreen
5. **Implement dashboard:** DashboardScreen, GlucoseChart, QuickLogButtons
6. **Implement logging screens:** QuickLogScreen, detailed logging screens
7. **Integrate API:** Connect to backend endpoints
8. **WebSocket:** Setup real-time glucose updates
9. **Testing:** Unit + integration tests
10. **QA + polish:** UX refinements, performance optimization

---

**Authored by:** MVP Engineer  
**Status:** Ready for implementation  
**Last Updated:** 2026-03-17
