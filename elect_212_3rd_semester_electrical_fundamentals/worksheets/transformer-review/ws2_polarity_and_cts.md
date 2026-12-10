---
title: "Worksheet 2: Polarity Marks and Current Transformers"
subtitle: "ELECT 212 · Basic Transformers"
---

## What polarity marks tell you

A polarity mark (a dot, a "+", or the **H1 / X1** labels) marks the terminals that are **positive at the same instant**. The current rule follows from that:

> **Current flows IN at the primary mark and OUT at the secondary mark, at the same instant.**

This happens because the primary is a *load* on the line, so current enters its + terminal. The secondary is a *source* for its own load, so current leaves its + terminal. The same rule applies to CTs.

## Additive vs. subtractive

Stand facing the **low-voltage** side, with **H1 on your left**.

| Polarity | Where X1 is | Polarity test reading* | Typical use |
|---|---|---|---|
| **Subtractive** | X1 directly across from H1 (**same side**) | E_H − E_X | Most distribution transformers above 200 kVA or above 8660 V |
| **Additive** | X1 **diagonally opposite** H1 | E_H + E_X | Smaller distribution transformers (≤ 200 kVA, ≤ 8660 V) |

*\*Polarity test: jumper H1 to the adjacent X terminal. Apply a low voltage across H1–H2. Measure from H2 to the other X terminal. A reading **lower** than the applied voltage means subtractive. A reading **higher** means additive.*

## Two windings in series: aiding or opposing

* **Aiding** (connect one winding's unmarked end to the other's marked end): E_total = E₁ + E₂.
* **Opposing** (connect marked end to marked end): E_total = |E₁ − E₂|. With two equal windings this is **0 V**.
* **In parallel**, connect marks to marks. If you parallel them backwards, the two windings drive into a dead short against each other.

## Current transformers

* A CT's secondary is rated **5 A** at full primary current (some are 1 A).
* **Ratio:** a = I_pri,rated ÷ I_sec,rated. A 400 : 5 CT is 80 : 1.
* **Secondary current:** I_sec = I_pri ÷ a.
* **Never open a CT secondary while primary current flows.** With no secondary current to oppose it, the primary current drives the core hard and dangerously high voltage appears across the open terminals. Short the secondary before removing the meter.

### Worked example: two 200 : 5 CTs on one 120 A conductor

| Step | Quantity | Formula | Work | Result |
|---|---|---|---|---|
| 1 | CT ratio | a = I_pri ÷ I_sec (rated) | 200 A ÷ 5 A | **40 : 1** |
| 2 | Each CT's secondary current | I_sec = I_pri ÷ a | 120 A ÷ 40 | **3.0 A** |
| 3 | Meters 1 and 2 (each CT's own loop) | I = I_sec | n/a | **3.0 A** |
| 4 | Meter 3 (shared wire), secondary marks mirrored | I₃ = I_CT1 + I_CT2 | 3.0 A + 3.0 A | **6.0 A** |
| 4′ | Meter 3, secondary marks on the same side | I₃ = I_CT1 − I_CT2 | 3.0 A − 3.0 A | **0 A** |

![Two CTs sharing a return wire](figures/ct_pair_example.png){width=85%}

**Method for any shared-wire meter:** draw an arrow *out of* each secondary mark. Follow both arrows to the shared wire. If they arrive pointing the **same** way through that wire, add them. If they point **opposite** ways, subtract.

<div class="pagebreak"></div>

## Practice problems

**1.** True or false: current entering the H1 terminal means current is entering the X1 terminal at the same instant.

<div class="space"></div>

**2.** A 240 : 120 V transformer gets a polarity test. 120 V is applied to H1–H2, H1 is jumpered to the adjacent X terminal, and the meter from H2 to the other X terminal reads **180 V**. Additive or subtractive? What would it read if it were the other kind?

<div class="space"></div>

**3.** You face the low-voltage side. H1 is on your left and X1 is on your right. Additive or subtractive?

<div class="space"></div>

**4.** A transformer has two 120 V secondary windings. What voltage do you get if they are connected in series (a) aiding and (b) opposing?

<div class="space"></div>

**5.** A 24 V winding and a 12 V winding are connected in series **opposing**. What is the output voltage?

<div class="space"></div>

**6.** A 600 : 5 CT has 450 A flowing in the primary. What does the ammeter read?

<div class="space"></div>

**7.** Two **600 : 5** CTs are on one conductor carrying **480 A**, wired like the worked example (meter 1 on CT1, meter 2 on CT2, meter 3 in the shared wire).
(a) What do meters 1 and 2 read?
(b) What does meter 3 read if the secondary marks are mirror images (CT1's on the left, CT2's on the right)?
(c) What does meter 3 read if both secondary marks are on the left?

<div class="space"></div>

**8.** A CT ammeter has to be replaced while the motor is running. What must you do first, and why?

<div class="space"></div>

**9.** Two identical secondaries are paralleled, but X1 of one is connected to X2 of the other. What happens?

<div class="pagebreak"></div>

## Answer key

**1.** **False.** Current enters H1 and **leaves** X1.
**2.** The X winding gives 120 V ÷ 2 = 60 V. A reading of 120 + 60 = 180 V is higher than applied, so it is **additive**. If it were subtractive it would read 120 − 60 = **60 V**.
**3.** X1 is diagonally opposite H1, so it is **additive**.
**4.** \(a) **240 V**; \(b) **0 V**
**5.** 24 − 12 = **12 V**

| # | Step | Formula | Work | Result |
|---|---|---|---|---|
| 6 | CT ratio | a = 600 ÷ 5 | 600 A ÷ 5 A | **120 : 1** |
| 6 | Ammeter | I_sec = I_pri ÷ a | 450 A ÷ 120 | **3.75 A** |
| 7a | Each CT | I_sec = I_pri ÷ a | 480 A ÷ 120 | **4.0 A** (meters 1 and 2) |
| 7b | Meter 3, mirrored marks | I₃ = I₁ + I₂ | 4.0 A + 4.0 A | **8.0 A** |
| 7c | Meter 3, same-side marks | I₃ = I₁ − I₂ | 4.0 A − 4.0 A | **0 A** |

**8.** **Short the CT secondary terminals first** (most CT circuits have a shorting block for this). An open CT secondary can develop dangerously high voltage and overheat the CT.
**9.** The two windings drive current into each other through almost zero resistance. That is a **short circuit**: very high circulating current, which trips the protection or burns the windings.
