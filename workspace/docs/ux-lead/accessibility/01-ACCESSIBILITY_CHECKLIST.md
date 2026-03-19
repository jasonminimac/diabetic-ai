# Accessibility Checklist — WCAG 2.1 AA Compliance

**Target Standard**: WCAG 2.1 Level AA  
**Scope**: Phase 1 (MVP)  
**Responsibility**: UX Lead (audit), MVP Engineer (implementation), QA (testing)  
**Last Updated**: 2026-03-17

---

## Overview

Accessibility is **not a Phase 2 feature**. We design for it from day 1:

1. **Screen readers** (VoiceOver on iOS, TalkBack on Android)
2. **Keyboard navigation** (no mouse required)
3. **Color contrast** (AAA for critical elements, AA minimum)
4. **Large text support** (18px+)
5. **Captions & alt text** (for videos, images)
6. **Motor control** (touch targets ≥ 48×48 px)

**Why?** 
- Diabetes affects ~400M people globally; many have comorbidities (blindness, arthritis)
- Accessible design = better UX for everyone
- Legal requirement (ADA in US, AODA in Canada, EN 301 549 in EU)

---

## WCAG 2.1 AA Checklist (Organized by Principle)

### ✓ PRINCIPLE 1: PERCEIVABLE

#### 1.1 Text Alternatives (For Images & Non-Text Content)

| Requirement | Phase 1? | Status | Notes |
|-------------|----------|--------|-------|
| All images have alt text | YES | [ ] | Chart: "7-day glucose trend, average 118 mg/dL, 73% in range" |
| Icons paired with text labels | YES | [ ] | 📊 "Dashboard", 🩺 "Insulin" (not icon-only) |
| SVG icons have `<title>` or `aria-label` | YES | [ ] | e.g., `<svg aria-label="High glucose alert">` |
| Graphs/charts have text summary | YES | [ ] | Below chart: "Glucose was in range 73% of the time" |
| Color-coded indicators have text fallback | YES | [ ] | Green circle + "In Range", Red circle + "High" (not color alone) |

**Tasks for MVP Engineer**:
- [ ] Add alt text to all images (check CMS/design files)
- [ ] Add aria-label to SVG icons
- [ ] Add aria-describedby for complex charts

**Tasks for UX Lead**:
- [ ] Review all screens for unlabeled icons
- [ ] Document alt text for each image in Figma

---

#### 1.3 Adaptable (Content adaptable to different presentations)

| Requirement | Phase 1? | Status | Notes |
|-------------|----------|--------|-------|
| Content logical reading order without CSS | YES | [ ] | HTML source order = visual order |
| Meaningful sequences preserved on mobile | YES | [ ] | No left-to-right tables that collapse into 1 column |
| Instructions don't rely on color alone | YES | [ ] | "Red = high" + icon or text |
| Visual labels paired with input fields | YES | [ ] | `<label for="email">` paired to `<input id="email">` |

**Tasks for MVP Engineer**:
- [ ] Verify semantic HTML: `<form>`, `<label>`, `<button>`, `<nav>`
- [ ] Test with CSS disabled (browser dev tools): content readable?
- [ ] Test on mobile: all content accessible at 320px width

**Tasks for UX Lead**:
- [ ] Audit Figma for color-only instructions
- [ ] Update wireframes to include text labels for all inputs

---

#### 1.4 Distinguishable (Foreground/background contrast)

| Requirement | Phase 1? | Status | Notes |
|-------------|----------|--------|-------|
| Text contrast ≥ 4.5:1 (AA standard) | YES | [ ] | Body text, labels, buttons |
| Large text contrast ≥ 3:1 | YES | [ ] | Text > 18pt or 14pt bold |
| No reliance on color alone | YES | [ ] | Links underlined, buttons have shape + text |
| Avoid color combinations that fail for colorblind users | YES | [ ] | Avoid red-green only; use blue-orange, blue-yellow |
| Text resize up to 200% without loss of function | YES | [ ] | All content readable at 200% zoom |

**Contrast Tests**:
```
Light Mode (Default):
- Text on white: Black (#000) = 21:1 ✓ (AAA)
- Text on light gray: Dark gray (#333) = 17:1 ✓ (AAA)
- Link on white: Blue (#0066CC) = 7:1 ✓ (AA)
- Button on white: Green (#2ECC71) + white text = 4.5:1 ✓ (AA)

Dark Mode:
- Text on dark gray (#1A1A1A): White (#FFF) = 21:1 ✓ (AAA)
- Link on dark: Light blue (#66CCFF) = 6:1 ✓ (AA)

High-Contrast Mode (Future Phase 2):
- All text: Black on white, 7:1+ minimum
```

**Tasks for MVP Engineer**:
- [ ] Use WebAIM contrast checker for all colors
- [ ] Test text resize (browser Settings > Accessibility > Text Size)
- [ ] Check zoom (pinch to 200% on mobile, Ctrl+2 on desktop)

**Tasks for UX Lead**:
- [ ] Define color palette with contrast ratios
- [ ] Test Figma designs with color-blind simulation tool
- [ ] Document color-blind safe palette in design system

**Tools for Testing**:
- WebAIM Contrast Checker: https://webaim.org/resources/contrastchecker/
- Colour Blindness Simulator: https://www.color-blindness.com/coblis-color-blindness-simulator/

---

### ✓ PRINCIPLE 2: OPERABLE

#### 2.1 Keyboard Accessible

| Requirement | Phase 1? | Status | Notes |
|-------------|----------|--------|-------|
| All functionality available via keyboard | YES | [ ] | No mouse-only interactions |
| Keyboard focus visible (outline/highlight) | YES | [ ] | Tab through form, see focus ring |
| Tab order logical (top-to-bottom, left-to-right) | YES | [ ] | No jumping focus |
| No keyboard trap (can tab out of any element) | YES | [ ] | Modal has focus trap (intentional), but closable |
| Skip link to main content | YES | [ ] | For keyboard + screen reader users |

**Keyboard Navigation Test**:
```
1. Onboarding flow:
   - Tab through sign-up form (email → password → age → submit)
   - Enter key submits form
   - Arrow keys work in dropdowns

2. Dashboard:
   - Tab through: Glucose card → Chart → Insight → Log button
   - Enter on insight card = navigate to detail
   - Escape closes modals

3. Quick-Log Modal:
   - Tab through: Food tab → search input → adjustment slider → [Log] button
   - Escape closes modal
   - Tab through tabs doesn't wrap (accessible tablist)

4. Settings:
   - Tab through: All toggle switches, inputs, buttons
   - Enter/Space toggles switches
```

**Tasks for MVP Engineer**:
- [ ] Add focus outline (outline: 2px solid #0066CC) to all interactive elements
- [ ] Test keyboard navigation on all screens (Chrome DevTools → Accessibility)
- [ ] Implement skip links: `<a href="#main-content" class="skip-link">Skip to main</a>`
- [ ] Use semantic HTML buttons/links (not `<div onclick>`)
- [ ] Test with WebAIM Keyboard Accessibility Guidelines

**Tasks for UX Lead**:
- [ ] Wireframes show focus states (focus outline style)
- [ ] Document tab order in Figma

---

#### 2.2 No Seizures (Avoid animated content that could trigger seizures)

| Requirement | Phase 1? | Status | Notes |
|-------------|----------|--------|-------|
| No animation flashing > 3 times/second | YES | [ ] | Glucose chart animations, loading spinners |
| No large flashing areas | YES | [ ] | Avoid full-screen animations |
| Reduced motion respected | YES | [ ] | If user enables "Reduce Motion" in OS, animations are subtle |

**Animation Guidelines**:
- Load animations: ≤ 2 seconds, fade-in preferred over blink
- Glucose chart: Smooth line draw (2–3 second duration)
- Loading spinner: ≤ 1 rotation per second

**Tasks for MVP Engineer**:
- [ ] Check all CSS animations (duration, frequency)
- [ ] Add `@media (prefers-reduced-motion: reduce)` rule
- [ ] Test on iOS Settings > Accessibility > Display & Text Size > Reduce Motion

---

#### 2.3 Navigable (Help users find & navigate content)

| Requirement | Phase 1? | Status | Notes |
|-------------|----------|--------|-------|
| Purpose of each link/button is clear | YES | [ ] | "Log Food" not "Click Here" |
| Consistent navigation across app | YES | [ ] | Bottom tab bar always in same location |
| Page title indicates purpose | YES | [ ] | Browser title: "Dashboard – DiabetesAI" |
| Focus order logical | YES | [ ] | See Keyboard section above |

**Tasks for UX Lead**:
- [ ] Audit all button/link labels (avoid "Click Here", "More", "Learn")
- [ ] Wireframes show consistent navigation (tab bar)

**Tasks for MVP Engineer**:
- [ ] Set page titles / screen names for analytics
- [ ] Implement breadcrumbs for Phase 2 (optional)

---

### ✓ PRINCIPLE 3: UNDERSTANDABLE

#### 3.1 Readable (Text is readable & understandable)

| Requirement | Phase 1? | Status | Notes |
|-------------|----------|--------|-------|
| Language of content defined | YES | [ ] | HTML: `<html lang="en">` |
| No jargon or complex terminology | YES | [ ] | Avoid "IOB" (insulin-on-board), use "Active insulin" |
| Help text for complex concepts | YES | [ ] | "Confidence: How often this pattern occurs" |
| Acronyms explained on first use | YES | [ ] | "CGM (Continuous Glucose Monitor)" |
| Text readable without specialized knowledge | YES | [ ] | For Type 1 and Type 2 personas |

**Plain Language Audit**:
- [ ] Review all UI text for jargon
- [ ] Add tooltips/help text for: Confidence score, Bolus, Carb ratio, IOB
- [ ] User personas test (Type 2 user, newly diagnosed user, elderly user)

**Tasks for UX Lead**:
- [ ] Create "Glossary" doc (diabetes terms → plain language)
- [ ] Add help icons (?) with tooltips in Figma wireframes

**Tasks for MVP Engineer**:
- [ ] Implement tooltip component (accessible: aria-label, keyboard-accessible)
- [ ] Add `<abbr>` tags for acronyms: `<abbr title="Continuous Glucose Monitor">CGM</abbr>`

---

#### 3.2 Predictable (Content & navigation behave consistently)

| Requirement | Phase 1? | Status | Notes |
|-------------|----------|--------|-------|
| Consistent navigation across all pages | YES | [ ] | Bottom tab bar always present |
| Consistent UI components | YES | [ ] | Buttons look the same everywhere |
| No unexpected context changes | YES | [ ] | Tapping a link doesn't open new tab without warning |
| Form behavior is predictable | YES | [ ] | Submit button submits; no auto-submit |

**Tasks for UX Lead**:
- [ ] Design system: Button states (default, hover, focus, active, disabled)
- [ ] All screens use same tab bar, header, footer

**Tasks for MVP Engineer**:
- [ ] Reuse button/form component across app
- [ ] Warn on navigation that opens new window: "Opens in new tab"

---

#### 3.3 Input Assistance (Forms help users avoid & correct mistakes)

| Requirement | Phase 1? | Status | Notes |
|-------------|----------|--------|-------|
| Form fields labeled clearly | YES | [ ] | `<label>` paired to inputs |
| Input validation clear & helpful | YES | [ ] | "Please enter a valid email (xxx@example.com)" |
| Errors explained in plain language | YES | [ ] | Not "400: Invalid request" |
| Suggestions provided on error | YES | [ ] | "Carbs must be 0–500g. Did you mean 35?" |
| Confirmation before submission (for critical actions) | YES | [ ] | "Delete Account" requires confirmation |

**Form Validation Example**:
```
User enters glucose: "-50"

Error message (current, inaccessible):
❌ "Invalid input"

Error message (accessible, helpful):
✓ "Glucose must be 20–600 mg/dL. Please try again."

Suggestion:
✓ "Did you mean 150 mg/dL instead of 1500?"
```

**Tasks for MVP Engineer**:
- [ ] Form validation with clear error messages
- [ ] Display errors at top of form (focused for screen reader)
- [ ] Autocorrect suggestions where safe (carb estimates)

---

### ✓ PRINCIPLE 4: ROBUST

#### 4.1 Compatible (Works with assistive technologies)

| Requirement | Phase 1? | Status | Notes |
|-------------|----------|--------|-------|
| Valid HTML (no major errors) | YES | [ ] | No unclosed tags, proper nesting |
| ARIA roles/labels used correctly | YES | [ ] | `role="tablist"`, `aria-label="Close modal"` |
| ARIA live regions for dynamic content | YES | [ ] | Insights feed updates: `aria-live="polite"` |
| Semantic HTML used where possible | YES | [ ] | `<button>`, `<nav>`, `<form>`, `<label>` not `<div>` |

**ARIA Implementation Examples**:

```html
<!-- Tab Bar -->
<nav role="tablist" aria-label="App navigation">
  <button role="tab" aria-selected="true" aria-controls="dashboard">
    Dashboard
  </button>
  <button role="tab" aria-selected="false" aria-controls="log">
    Log
  </button>
</nav>

<!-- Insight Confidence -->
<div aria-label="Confidence: 82 percent">
  <div style="width: 82%; background: green;"></div>
  <span>82%</span>
</div>

<!-- Glucose Reading (Real-Time Update) -->
<div aria-live="polite" aria-label="Current glucose">
  127 mg/dL (Last updated 3 minutes ago)
</div>

<!-- Modal (Focus Trap) -->
<div role="dialog" aria-modal="true" aria-labelledby="modal-title">
  <h2 id="modal-title">Log Food</h2>
  ...
</div>

<!-- Button with Icon -->
<button aria-label="Close">
  <span aria-hidden="true">✕</span>
</button>
```

**Tasks for MVP Engineer**:
- [ ] Run HTML validator (W3C): https://validator.w3.org/
- [ ] Use axe DevTools (Chrome plugin) on every screen
- [ ] Screen reader testing (VoiceOver, TalkBack)
- [ ] Test with JAWS or NVDA (desktop screen readers, Phase 2)

**Tasks for UX Lead**:
- [ ] Document all ARIA labels needed in design specs

---

## Testing & Validation Plan

### Phase 1 Testing Strategy

#### 1. Automated Testing (Required)
```
Tools:
- axe DevTools (Chrome extension)
- WAVE (WebAIM)
- Lighthouse (Chrome DevTools)

Process:
1. Open app in Chrome
2. Run axe DevTools → Export report
3. Run WAVE → Check for errors/contrast issues
4. Run Lighthouse → Check accessibility score (target: 90+)
5. Fix issues, re-test
```

#### 2. Manual Testing (Required)

**Screen Reader Testing (iOS)**:
```
1. iPhone with VoiceOver enabled (Settings > Accessibility > VoiceOver)
2. Test all key flows:
   - Onboarding (sign-up, medical setup, CGM auth)
   - Dashboard (read glucose, understand chart)
   - Quick-log (log food, insulin, activity)
   - Insights (read pattern, view evidence)
3. Document: Any confusing or missing labels
4. Fix and re-test
```

**Screen Reader Testing (Android)**:
```
1. Android phone with TalkBack enabled
2. Same flows as iOS
3. Test accessibility services: Voice Control, Switch Control
```

**Keyboard Navigation Testing**:
```
1. Connect external keyboard to phone (Bluetooth)
2. Tab through all screens
3. Use arrow keys in dropdowns, sliders
4. Verify focus visible at all times
5. Verify no keyboard trap
```

**Color Contrast Testing**:
```
1. Use WebAIM contrast checker for all text/backgrounds
2. Test with Protanopia (red-blind) simulator
3. Test with Deuteranopia (green-blind) simulator
4. Verify all important info readable in all modes
```

**Mobile Usability Testing**:
```
1. Test at 200% zoom (Ctrl++ on desktop, pinch on mobile)
2. Verify no horizontal scroll
3. Verify touch targets ≥ 48×48 px
4. Test with large system font (18px+)
```

#### 3. User Testing with People with Disabilities

**Recruit** (Phase 1):
- 1–2 blind or low-vision users → Test with screen reader
- 1–2 users with arthritis → Test with large text, keyboard nav
- 1–2 elderly users (70+) → Test with contrast, large text

**Tasks**:
- Onboarding flow (sign-up to first log)
- Dashboard navigation (find current glucose, tap to log)
- Quick-log (log a meal)

**Document findings** → Iterate design/code

---

## Accessibility Bugs & Severity Levels

### Critical (Block Release)
- Screen reader announces nothing on dashboard
- Keyboard cannot navigate onboarding form
- Text contrast < 4.5:1 on critical elements (glucose reading, submit button)
- Page title missing (browser title)

### Major (Fix Before Beta)
- Form labels missing for text inputs
- Focus outline not visible
- ARIA role misused (e.g., `role="button"` on `<div>` without keyboard support)
- Images lack alt text

### Minor (Nice to Have)
- Tooltip not keyboard-accessible
- Color palette not optimal for colorblind users (but still readable)
- Error message could be clearer

---

## Accessibility Audit Checklist (Pre-Release)

### Before Beta Launch
- [ ] **WCAG 2.1 AA audit passed** (auto + manual)
- [ ] **Screen reader testing completed** (VoiceOver on iOS, TalkBack on Android)
- [ ] **Keyboard navigation tested** on all flows
- [ ] **Color contrast verified** (WebAIM checker)
- [ ] **No keyboard traps**
- [ ] **Text resize tested** (200% zoom works)
- [ ] **Semantic HTML** (no divs as buttons)
- [ ] **ARIA labels** used correctly
- [ ] **Focus visible** on all interactive elements
- [ ] **Images have alt text**
- [ ] **Form validation** provides clear error messages
- [ ] **Links underlined** or otherwise distinguishable
- [ ] **No auto-playing audio/video**
- [ ] **Captions available** (if any videos included)
- [ ] **Reduced motion respected** (if animations present)
- [ ] **Accessibility doc** provided to users

### Post-Launch Monitoring
- [ ] User feedback on accessibility issues
- [ ] Monthly automated scans (axe DevTools CI integration)
- [ ] Quarterly manual audit (with disabled user testers)
- [ ] Update accessibility statement (AODA in Canada, ADA in US)

---

## Accessibility Resources

### Standards & Guidelines
- WCAG 2.1 AA: https://www.w3.org/WAI/WCAG21/quickref/
- WebAIM: https://webaim.org/
- Inclusive Components: https://inclusive-components.design/

### Testing Tools
- axe DevTools: https://www.deque.com/axe/devtools/
- WAVE: https://wave.webaim.org/
- Lighthouse: https://developers.google.com/web/tools/lighthouse
- Screen readers: VoiceOver (iOS/macOS), TalkBack (Android), JAWS (Windows), NVDA (Windows)
- Color tools: https://www.color-blindness.com/, https://webaim.org/resources/contrastchecker/

### Diabetes-Specific Accessibility
- Vision loss + diabetes: https://www.diabetes.co.uk/diabetes-and-eye-care/
- Accessibility for diabetes: https://www.accessible-diabetes.org/ (example resource)

---

## Glossary for Accessibility Terms

| Term | Meaning | Example |
|------|---------|---------|
| **WCAG** | Web Content Accessibility Guidelines | Standard for web accessibility |
| **ARIA** | Accessible Rich Internet Applications | Labels & roles for dynamic content |
| **Screen Reader** | Software that reads content aloud | VoiceOver, JAWS, NVDA |
| **Focus** | Which element is currently interactive | Blue outline around a button |
| **Semantic HTML** | HTML that describes meaning (not just appearance) | `<button>`, `<nav>`, `<label>` |
| **Contrast** | Difference in color between text & background | 4.5:1 for normal text (AA standard) |
| **Alt Text** | Description of an image | "7-day glucose trend chart" |
| **Keyboard Trap** | Cannot exit an element with keyboard alone | Rare but critical bug |
| **Colorblind Simulator** | Tool that shows how colorblind users see colors | Protanopia (red-blind), Deuteranopia (green-blind) |

---

## Sign-Off

**UX Lead**: [Responsible for audit plan, user testing recruitment]  
**MVP Engineer**: [Responsible for implementation, automated testing]  
**QA**: [Responsible for manual testing, bug reporting]  
**CEO**: [Approve accessibility commitment]

Accessibility Audit Date: [TBD — Pre-beta launch]  
Target Compliance: WCAG 2.1 AA (minimum)  
Estimated Effort: 20–40 engineer hours + 10–20 QA hours

---

## Appendix: Before & After Examples

### Example 1: Form Label

**Before (Not Accessible)**:
```html
<input type="email" placeholder="Enter email">
<!-- Problem: Placeholder is not a label; not announced by screen reader -->
```

**After (Accessible)**:
```html
<label for="email">Email Address</label>
<input id="email" type="email" placeholder="you@example.com">
<!-- Screen reader announces: "Email Address, Edit text" -->
```

---

### Example 2: Icon-Only Button

**Before (Not Accessible)**:
```html
<button>⚙️</button>
<!-- Problem: Screen reader announces "button" with no context -->
```

**After (Accessible)**:
```html
<button aria-label="Settings">⚙️</button>
<!-- Screen reader announces: "Settings, button" -->
```

---

### Example 3: Color-Only Information

**Before (Not Accessible)**:
```html
<div style="color: red;">Your glucose is too high</div>
<!-- Problem: Colorblind users see only "Your glucose is too high" without knowing it's urgent -->
```

**After (Accessible)**:
```html
<div style="color: red;">
  ⚠️ Your glucose is too high (155 mg/dL)
</div>
<!-- Icon + text communicates urgency for everyone -->
```

---

### Example 4: Confidence Score

**Before (Not Accessible)**:
```html
<div style="background: green; width: 82%; height: 20px;"></div>
<!-- Problem: Only visual; screen reader sees nothing -->
```

**After (Accessible)**:
```html
<div aria-label="Confidence: 82 percent">
  <div style="background: green; width: 82%; height: 20px;"></div>
  <span>82%</span>
</div>
<!-- Screen reader announces: "Confidence: 82 percent" -->
```

---

## End of Accessibility Checklist
