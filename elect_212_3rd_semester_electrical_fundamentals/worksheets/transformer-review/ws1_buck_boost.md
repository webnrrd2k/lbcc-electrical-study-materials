---
title: "Worksheet 1: Buck-Boost (Autotransformer) Connections"
subtitle: "ELECT 212 · Basic Transformers"
---

## The idea in one sentence

Take an ordinary isolation transformer and **wire its small low-voltage winding in series with the line**. The load then gets the source voltage **plus** that small voltage (**boost**) or **minus** it (**buck**).

![Same transformer, two ways](figures/isolation_vs_auto.png){width=88%}

## How it works

1. The **high-voltage winding (H1–H2)** is connected across the source, as usual. This winding creates the magnetic field.
2. The field induces a small voltage in the **low-voltage winding (X1–X2)**, as usual.
3. Instead of sending X1–X2 to a separate load, you **jumper one X terminal to one H terminal**. The other X terminal becomes the load's supply wire. Load current now flows *through* the X winding on its way to the load.
4. The X winding's voltage either **adds to** or **subtracts from** the line voltage. Which one depends on **which X terminal you jumper**.

## Choosing the jumper: polarity

H1 and X1 are **like-polarity** terminals: at any instant they are both "+" or both "−". In a series loop, voltages add when you go from − to + through each winding in the same direction.

| Jumper | Load connects between | Result |
|---|---|---|
| **H2 – X1** | X2 and H1 | **Boost**: E_load = E_H + E_X |
| **H1 – X2** | X1 and H2 | **Boost**: E_load = E_H + E_X |
| **H2 – X2** | X1 and H1 | **Buck**: E_load = E_H − E_X |
| **H1 – X1** | X2 and H2 | **Buck**: E_load = E_H − E_X |

> **Memory hook:** jumper **unlike** numbers (H2–X1, H1–X2) to **boost**. Jumper **like** numbers (H2–X2, H1–X1) to **buck**. *Unlike adds up.*
>
> **Check:** the load must **never** connect directly to the jumper point. If it does, the X winding is out of the circuit and you get only the source voltage.

![Boost connection](figures/boost_240_32.png){width=75%}

## The math

* **The X voltage scales with the actual input.** A 120 : 12 transformer (10 : 1) fed 108 V produces 10.8 V, not 12 V.
  E_X = E_in ÷ a, where a = E_H,rated ÷ E_X,rated
* **Boost:** E_load = E_in + E_X. **Buck:** E_load = E_in − E_X. (These assume the H winding is across the **source**. In Lab 12B's buck circuit the H winding is across the **load**, so E_load = E_in ÷ (1 + 1/a); see Problem 2.)
* **Transformer size:** the transformer only *transforms* the buck/boost portion, so VA_xfmr = E_X × I_load. This is why a small transformer can serve a large load.
* **Line current, ignoring losses:** I_line = VA_load ÷ E_in.

### Worked example: boost 240 V to 272 V for a 10 A load (240 : 32 transformer)

| Step | Quantity | Formula | Work | Result |
|---|---|---|---|---|
| 1 | Load voltage | E_load = E_in + E_X | 240 V + 32 V | **272 V** |
| 2 | Load VA | VA_load = E_load × I_load | 272 V × 10 A | **2720 VA** |
| 3 | Transformer VA needed | VA_xfmr = E_X × I_load | 32 V × 10 A | **320 VA** |
| 4 | Source line current | I_line = VA_load ÷ E_in | 2720 VA ÷ 240 V | **11.33 A** |
| 5 | Current in H winding | I_H = VA_xfmr ÷ E_H | 320 VA ÷ 240 V | **1.33 A** |

*Check: I_line = I_load + I_H = 10 A + 1.33 A = 11.33 A. ✓ A 320 VA transformer is serving a 2720 VA load.*

<div class="pagebreak"></div>

## Practice problems

*Use a transformer rated **120 V : 12 V** (H1–H2 : X1–X2) unless the problem says otherwise. Show the formula, the work and the result.*

**1.** The 120 : 12 V transformer is connected for **boost** and fed **108 V**. What is the X winding voltage, and what is the load voltage?

<div class="space"></div>

**2.** The same transformer is connected for **buck** the way Lab 12B (Fig. 2) wires it, and fed **132 V**. The 132 V goes across the **whole series string** (H winding + X winding). The lamps connect across the **H winding only**. What is the load voltage, and what is the X winding voltage? (Careful: the input is not across the H winding here.)

<div class="space"></div>

**3.** A **240 : 24 V** transformer has the source across H1–H2 at rated voltage. Jumper **H2 to X2**. The load connects between **X1 and H1**. Is this buck or boost? What is the load voltage?

<div class="space"></div>

**4.** Same transformer. Jumper **H1 to X2**. The load connects between **X1 and H2**. Buck or boost? Load voltage?

<div class="space"></div>

**5.** A 240 V source must feed a 25 A load at about 272 V, using a 240 : 32 V transformer connected for boost.
(a) What VA rating must the transformer have, at minimum? (b) What is the load VA? (c) What current does the source supply?

<div class="space"></div>

**6.** Describe, terminal by terminal, how to connect a 240 : 24 V transformer to **buck** a 240 V source down to 216 V. Name all four terminals and say what each connects to. State the load voltage.

<div class="space"></div>

**7.** A classmate connects the 240 : 32 V transformer like this: source line 1 to H2, source line 2 to H1, **jumper H1 to X2**, load across **H2 and H1**. What does the load see, and why?

<div class="space"></div>

**8.** True or false: a buck-boost connection gives the load the same isolation from the source as a normal isolation transformer. Explain in one sentence.

<div class="pagebreak"></div>

## Answer key

| # | Step | Formula | Work | Result |
|---|---|---|---|---|
| 1 | X voltage | E_X = E_in ÷ a | 108 V ÷ 10 | **10.8 V** |
| 1 | Load voltage | E_load = E_in + E_X | 108 V + 10.8 V | **118.8 V** |
| 2 | Series-string ratio | E_in = E_H + E_X = E_H × (1 + 1/a) | 1 + 1/10 | **1.1** |
| 2 | Load voltage (= E_H) | E_load = E_in ÷ 1.1 | 132 V ÷ 1.1 | **120 V** |
| 2 | X voltage | E_X = E_in − E_load | 132 V − 120 V | **12 V** |
| 3 | Type | like numbers jumpered (H2–X2) | n/a | **Buck** |
| 3 | Load voltage | E_load = E_H − E_X | 240 V − 24 V | **216 V** |
| 4 | Type | unlike numbers jumpered (H1–X2) | n/a | **Boost** |
| 4 | Load voltage | E_load = E_H + E_X | 240 V + 24 V | **264 V** |
| 5a | Transformer VA | VA = E_X × I_load | 32 V × 25 A | **800 VA** (use a 1 kVA unit) |
| 5b | Load VA | VA = E_load × I_load | 272 V × 25 A | **6800 VA** |
| 5c | Source current | I = VA_load ÷ E_in | 6800 VA ÷ 240 V | **28.33 A** |

*Problem 2: in Lab 12B the H winding is across the **load**, so the load gets E_in ÷ 1.1 = 120 V. If instead the 132 V were across the H winding (the connection used in Problems 3–6), the X winding would make 132 ÷ 10 = 13.2 V and the load would get 132 − 13.2 = 118.8 V. Always check which winding the input is across.*

**6.** Source line 1 → **H2**. Source line 2 → **H1**. **Jumper H2 to X2** (like numbers, so buck). Load between **X1** and **H1**. The load sees 240 − 24 = **216 V**. (Equally correct: jumper H1–X1, load between X2 and H2.)

**7.** The load sees **240 V**. The load is connected straight across the source (H2 to H1), so the X winding is not in the load's current path. It adds nothing. *This is the most common buck-boost mistake: the load must connect to the **free** X terminal.*

**8.** **False.** The windings are wired together, so the load is electrically connected to the source. An autotransformer gives no isolation and does not create a new separately derived neutral.
