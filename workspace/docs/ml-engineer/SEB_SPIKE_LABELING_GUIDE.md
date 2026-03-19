# Spike Labeling Guide for Ground Truth Validation

**Date:** 2026-03-19  
**Audience:** Founder (Seb) — Manual glucose spike labeling  
**Purpose:** Standardized labeling criteria for 200 random glucose windows; creates gold standard for algorithm validation

---

## What is a "Spike" for This Study?

A spike is a **rapid, sustained rise in blood glucose** that meets these criteria:

### Clinical Definition (What You'll Feel)

- **Onset:** Glucose rises noticeably within 15 minutes (e.g., after eating bread or sugar)
- **Magnitude:** Rises to ≥150 mg/dL (well into "high" territory for Type 1)
- **Duration:** Stays elevated (≥130 mg/dL) for at least 20 minutes
- **Recovery:** Then comes back down toward baseline over 60–120 minutes

**Key Distinction:** We're looking for **sudden, sustained rises** — not gradual drifts or micro-fluctuations.

---

## Your Labeling Task

You'll review ~**200 random 30-minute glucose windows** from your past 4 weeks of CGM data.

For each window, answer:

**"Does this window show the START of a glucose spike?"**

- **YES** → This is where glucose begins to rise rapidly
- **NO** → Glucose is stable, declining, or very gradually drifting

---

## How to Label Each Window

### Example 1: Clear Spike Start ✅

```
Time (min)  | Glucose (mg/dL) | Your Decision
─────────────────────────────────────────────
0           | 98              | 
5           | 102             | ← Window starts here
10          | 115             |
15          | 128             | 
20          | 142             | ← Clear rise
25          | 155             |
30          | 165             |
```

**Label: YES (Spike)**

**Why:** Glucose rose 60 mg/dL in 25 minutes (from 105→165). This is rapid and sustained. You'd feel this rise and notice your insulin wasn't enough for whatever you ate.

---

### Example 2: Normal Variation (No Spike) ❌

```
Time (min)  | Glucose (mg/dL) | Your Decision
─────────────────────────────────────────────
0           | 118             | 
5           | 120             | ← Window starts here
10          | 118             |
15          | 122             | 
20          | 119             | ← Bouncing around
25          | 121             |
30          | 120             |
```

**Label: NO (Not a Spike)**

**Why:** Glucose is drifting ±2–4 mg/dL. This is sensor noise or normal glucose oscillation, not a spike.

---

### Example 3: Gradual Climb (Borderline) ⚠️

```
Time (min)  | Glucose (mg/dL) | Your Decision
─────────────────────────────────────────────
0           | 110             | 
5           | 115             | ← Window starts here
10          | 120             |
15          | 128             | 
20          | 135             | ← Steady climb
25          | 142             |
30          | 148             |
```

**Label: NO (Not Yet a Spike)**

**Why:** Rise is steady but gradual (1–2 mg/dL per minute). This is a "slow climb," not a spike. If it keeps rising fast after 30 min, the spike would start later, but not in this window.

**Note:** If this window had bigger jumps (e.g., 110→130→155), you'd label it YES.

---

### Example 4: Post-Recovery (No) ❌

```
Time (min)  | Glucose (mg/dL) | Your Decision
─────────────────────────────────────────────
0           | 165             | 
5           | 162             | ← Window starts here
10          | 158             | ← Coming down
15          | 152             |
20          | 145             | 
25          | 138             |
30          | 132             |
```

**Label: NO (Not a Spike Start)**

**Why:** You're already at the peak (165) and recovering. This is the **end** of a spike, not the start. The spike started 30–40 min earlier (not in this window).

---

## Decision Rules (Quick Checklist)

For each 30-minute window, check:

- [ ] **Does glucose rise ≥15 mg/dL in the first 15 minutes?** (rapid onset)
- [ ] **Does it reach ≥150 mg/dL during or after the window?** (clinically significant)
- [ ] **Does it stay elevated for ≥20 minutes?** (sustained, not transient)

**If YES to all three:** Label **YES (Spike)**  
**Otherwise:** Label **NO (Not a Spike)**

---

## Edge Cases

### Case A: Very Rapid Spike (90 mg/dL in 10 min)

```
Time  | Glucose | Label?
──────────────────────────
0     | 95      | 
5     | 150     | ← Extreme jump (sensor error?)
10    | 185     | 
```

**Decision:** Label as **YES**, but flag as "possible sensor error" if the jump seems unrealistic (e.g., you didn't eat anything).

---

### Case B: Overnight Slow Rise (Dawn Effect)

```
Time (hour)  | Glucose | Label?
──────────────────────────────────
22:00        | 110     | ← Midnight
22:30        | 115     | 
23:00        | 120     | 
23:30        | 128     | 
00:00        | 135     | ← Steady climb
```

**Decision:** If the rise is steady (~1 mg/dL/min), label **NO**. This is a slow drift, not a spike. However, if it suddenly jumped (e.g., 110→135 in 10 min), label **YES**.

---

### Case C: Sensor Dropout Then Sudden Reading

```
Time  | Glucose | Notes
──────────────────────────
5     | 110     | 
10    | (none)  | ← Sensor lost signal
15    | (none)  | 
20    | 185     | ← Sensor came back with high reading
```

**Decision:** Label **NO** — too much missing data to confirm a real spike. The sensor might have lost signal during a spike, or the reading might be a calibration error.

---

## Honesty & Trust

**Important:** Label based on **your lived experience** with your own glucose, not what you think the algorithm should detect.

- If you remember eating white bread and feeling the rise — that's a spike **YES**
- If glucose bounced ±5 mg/dL and you didn't notice anything — that's **NO**
- If you're unsure, mark it as "unsure" or "borderline" and we'll review together

This ground truth is how we'll validate the algorithm. If your labels are accurate, the algorithm will learn your patterns correctly.

---

## Process

1. **Download** 200 random 30-minute glucose windows (from your CGM data)
2. **Open** labeling spreadsheet (provided separately)
3. **For each window:** Ask "Does this show spike start?" → YES / NO / UNSURE
4. **Save** spreadsheet with your labels
5. **Submit** to ML Engineer (me) by **Friday March 22**
6. **Debrief:** We'll review any disagreements (algorithm vs. your labels) in Week 2

---

## FAQ

**Q: What if I genuinely don't remember whether I ate something in that window?**  
A: Look for clues in your insulin logs (did you bolus?) or activity notes. If you're still unsure, mark as "unsure" and we'll review.

**Q: Should I consider insulin-on-board (previous bolus still active)?**  
A: Label based on what you see (the glucose rise), not why it happened. If glucose rises, it's a spike start regardless of cause.

**Q: Can I label remotely / digitally?**  
A: Yes. We'll send a Google Sheet or CSV. Just add YES/NO/UNSURE in a column next to each window.

**Q: How long will this take?**  
A: ~30–45 minutes (200 windows × 10–15 sec per window).

---

## Contact

Questions about labeling? Reach out to ML Engineer (this week, before Friday 22nd).

---

**Labeling Start Date:** Wednesday March 20, 2026  
**Labeling Deadline:** Friday March 22, 2026 (17:00 GMT)  
**Debrief:** Monday March 25, 2026 (Quick call or Slack review)

---

**Thank you for contributing to the ground truth!**
