---
title: "Worksheet 3: 120/240 V Three-Wire Systems and the Open Neutral"
subtitle: "ELECT 212 · Basic Transformers"
---

## The setup

A center-tapped secondary gives three wires: **L1, N, L2**. Each half is 120 V (115 V in older texts), and L1 to L2 is 240 V (230 V).

* **120 V loads** connect L1–N or N–L2.
* **240 V loads**, such as motors and ranges, connect L1–L2. They never touch the neutral.

## Line and neutral currents

| Wire | Carries | Formula |
|---|---|---|
| **L1** | every load connected to L1 | I_L1 = I_(L1–N) + I_(L1–L2) |
| **L2** | every load connected to L2 | I_L2 = I_(N–L2) + I_(L1–L2) |
| **Neutral** | only the **imbalance** of the 120 V loads | I_N = \|I_(L1–N) − I_(N–L2)\| |

The two 120 V halves are 180° apart, so their neutral currents cancel. That is why **the neutral seldom carries as much current as either outside wire**.

## The open neutral

With the neutral intact, it holds each 120 V load at 120 V. **If the neutral opens, the two 120 V loads are connected in series across 240 V.** They then divide the 240 V by resistance, like any series circuit:

* the **lightly loaded** side, with **higher R**, gets **more than 120 V** and is damaged;
* the **heavily loaded** side, with **lower R**, gets **less than 120 V** and goes dim;
* **240 V loads are not affected**, because they never used the neutral.

![Open neutral](figures/open_neutral.png){width=85%}

### Method

1. Find each 120 V load's resistance: R = E ÷ I, or R = E² ÷ P.
2. Add them: R_T = R₁ + R₂.
3. Series current: I = 240 V ÷ R_T.
4. Each load's voltage: E = I × R.
5. Check that the two voltages add to 240 V.

### Worked example: 45 A and 18 A lighting loads, 120/240 V

| Step | Quantity | Formula | Work | Result |
|---|---|---|---|---|
| 1 | R, 45 A load | R₁ = E ÷ I | 120 V ÷ 45 A | **2.667 Ω** |
| 2 | R, 18 A load | R₂ = E ÷ I | 120 V ÷ 18 A | **6.667 Ω** |
| 3 | Series R | R_T = R₁ + R₂ | 2.667 Ω + 6.667 Ω | **9.333 Ω** |
| 4 | Series I | I = E ÷ R_T | 240 V ÷ 9.333 Ω | **25.71 A** |
| 5 | E, L1–N | E₁ = I × R₁ | 25.71 A × 2.667 Ω | **68.57 V** |
| 6 | E, N–L2 | E₂ = I × R₂ | 25.71 A × 6.667 Ω | **171.43 V** |

*Check: 68.57 + 171.43 = 240 V ✓. The smaller (18 A) load gets the larger voltage.*

<div class="pagebreak"></div>

## Practice problems

*Use 120/240 V unless the problem says otherwise.*

**1.** L1–N load 30 A, N–L2 load 10 A, 240 V load 20 A. Find I_L1, I_L2 and I_N.

<div class="space"></div>

**2.** For problem 1, the neutral opens. Find the voltage across each 120 V load. (The 240 V load does not change the answer. Why?)

<div class="space"></div>

**3.** L1–N load 25 A, N–L2 load 25 A. What is the neutral current? If the neutral opens, what voltage does each load get?

<div class="space"></div>

**4.** A 1200 W, 120 V heater is on L1–N and a 600 W, 120 V heater is on N–L2. The neutral opens.
(a) What voltage does each heater get?
(b) What power does the 600 W heater actually dissipate now?

<div class="space"></div>

**5.** L1–N load is 20 Ω, N–L2 load is 40 Ω, L1–L2 load is 24 Ω. Find the VA of each load, the total VA, and I_L1, I_L2 and I_N.

<div class="space"></div>

**6.** A 25 kVA 240/120 V transformer has 120 A on L1 and 90 A on L2. Is it overloaded? (Hint: compare each line current with the full-load current.)

<div class="pagebreak"></div>

## Answer key

| # | Step | Formula | Work | Result |
|---|---|---|---|---|
| 1 | I_L1 | I_L1 = I_(L1–N) + I_(L1–L2) | 30 A + 20 A | **50 A** |
| 1 | I_L2 | I_L2 = I_(N–L2) + I_(L1–L2) | 10 A + 20 A | **30 A** |
| 1 | I_N | I_N = \|I_(L1–N) − I_(N–L2)\| | \|30 A − 10 A\| | **20 A** |
| 2 | R₁ | R = E ÷ I | 120 V ÷ 30 A | **4 Ω** |
| 2 | R₂ | R = E ÷ I | 120 V ÷ 10 A | **12 Ω** |
| 2 | Series I | I = 240 V ÷ (R₁ + R₂) | 240 V ÷ 16 Ω | **15 A** |
| 2 | E₁ / E₂ | E = I × R | 15 A × 4 Ω / 15 A × 12 Ω | **60 V / 180 V** |
| 3 | I_N | \|25 A − 25 A\| | n/a | **0 A** |
| 3 | Open-neutral voltages | equal R, so equal split | 240 V ÷ 2 | **120 V each** (balanced loads don't notice) |
| 4 | R₁ | R = E² ÷ P | 120² ÷ 1200 W | **12 Ω** |
| 4 | R₂ | R = E² ÷ P | 120² ÷ 600 W | **24 Ω** |
| 4 | Series I | I = 240 V ÷ R_T | 240 V ÷ 36 Ω | **6.67 A** |
| 4a | E₁ / E₂ | E = I × R | 6.67 A × 12 Ω / 6.67 A × 24 Ω | **80 V / 160 V** |
| 4b | P, 600 W heater | P = E² ÷ R | 160² ÷ 24 Ω | **1066.7 W** (178 % of rating) |
| 5 | VA, L1–N | VA = E² ÷ R | 120² ÷ 20 Ω | **720 VA** |
| 5 | VA, N–L2 | VA = E² ÷ R | 120² ÷ 40 Ω | **360 VA** |
| 5 | VA, L1–L2 | VA = E² ÷ R | 240² ÷ 24 Ω | **2400 VA** |
| 5 | Total | VA_T = sum | 720 + 360 + 2400 | **3480 VA** |
| 5 | I_L1 | 120 V ÷ 20 Ω + 240 V ÷ 24 Ω | 6 A + 10 A | **16 A** |
| 5 | I_L2 | 120 V ÷ 40 Ω + 240 V ÷ 24 Ω | 3 A + 10 A | **13 A** |
| 5 | I_N | \|6 A − 3 A\| | n/a | **3 A** |
| 6 | Full-load I | I_FL = VA ÷ E | 25,000 VA ÷ 240 V | **104.17 A** |

**6.** L1 carries 120 A, which is more than the 104.17 A full-load rating, so **yes, it is overloaded** on the L1 half. This is true even though the average of the two lines (105 A) looks close to the rating. Balance the loads.

*Do the problem 2 check: 60 + 180 = 240 V ✓. The 240 V load does not change the answer because it connects L1–L2 and never used the neutral.*
