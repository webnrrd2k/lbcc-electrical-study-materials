---
title: "Worksheet 4: Ratios, Currents, Multi-Tap Windings and Rounding"
subtitle: "ELECT 212 · Basic Transformers"
---

## One ratio does everything

For an ideal transformer, voltage and turns move **together**, and current moves **opposite**:

<div class="eq">a = N<sub>P</sub> ÷ N<sub>S</sub> = E<sub>P</sub> ÷ E<sub>S</sub> = I<sub>S</sub> ÷ I<sub>P</sub></div>

* The **high-voltage** side has **more turns** and **less current**.
* **Sanity check every answer.** If the voltage went up 100×, the turns went up 100× and the current went *down* 100×.

## Full-load current

<div class="eq">I<sub>FL</sub> = VA ÷ E</div>

Use the voltage of the side you are asking about. For a 240/120 V secondary, use **240 V** unless the question says otherwise.

## CT ratios and "wraps"

* A 3000 : 5 CT is 3000 ÷ 5 = **600 : 1**.
* Passing the conductor through the window **n times** makes the CT see n × the current. The effective primary rating becomes **rated ÷ n**. A 400 : 5 CT with 3 wraps is 133.33 : 5, which is 26.67 : 1.
* Primary current = meter reading × ratio-to-one.

## Multi-tap windings: volts per turn

Every turn on the core has the **same voltage**. Find volts per turn from the winding that has a known voltage across it, then multiply by the turns between any two points:

<div class="eq">E<sub>XY</sub> = E<sub>known</sub> × N<sub>XY</sub> ÷ N<sub>known</sub></div>

## Rounding rules (online quizzes mark these wrong)

1. **Do not round in the middle.** Keep the full value in the calculator (use the ANS key or memory). Rounding 120 ÷ 11,000 to 0.011 turned 32.73 into 33.00 (problem 8).
2. Write the problem as **one expression** when you can: 120 × 3000 ÷ 11,000.
3. Round only the final answer, to the number of decimal places the question asks for.
4. In an online answer blank, type **only the number**. Leave out units and ":1" if they are already printed outside the blank.

### Worked example: 112.5 kVA, 12 kV to 240/120 V

| Step | Quantity | Formula | Work | Result |
|---|---|---|---|---|
| 1 | Primary full-load current | I_P = VA ÷ E_P | 112,500 VA ÷ 12,000 V | **9.38 A** |
| 2 | Secondary full-load current | I_S = VA ÷ E_S | 112,500 VA ÷ 240 V | **468.75 A** |
| 3 | Ratio check | a = E_P ÷ E_S = I_S ÷ I_P | 12,000 ÷ 240 = 468.75 ÷ 9.375 | **50** both ways ✓ |

<div class="pagebreak"></div>

## Practice problems

*Give answers to two decimal places unless they come out exact.*

**1.** A 7200 V to 240/120 V transformer. What is the turns ratio to the full 240 V secondary? To one 120 V half?

<div class="space"></div>

**2.** A 50 kVA, 13,800 V to 240/120 V transformer. Find the full-load primary and secondary currents.

<div class="space"></div>

**3.** A step-up transformer turns 120 V into 15 kV. The primary has 400 turns. How many secondary turns?

<div class="space"></div>

**4.** A 1200 : 5 CT. (a) What is its ratio to one? (b) The ammeter reads 3.2 A. What is the primary current?

<div class="space"></div>

**5.** A 300 : 5 donut CT has the conductor wrapped through it **4 times**. (a) What is the new ratio, both : 5 and : 1? (b) The meter reads 4 A. What is the primary current?

<div class="space"></div>

**6.** A 4160 V to 240 V transformer has 200 A on the low side. What is the high-side current?

<div class="space"></div>

**7.** A winding has taps A–B = 3000 turns, B–C = 3000 turns and C–D = 5000 turns. 120 V is applied across A–D. Find V_AB, V_BD and V_CD.

<div class="space"></div>

**8.** Redo problem 7 for V_AB, but first round volts-per-turn to 0.011. How far off is it? Would an online quiz accept it?

<div class="pagebreak"></div>

## Answer key

| # | Step | Formula | Work | Result |
|---|---|---|---|---|
| 1 | a, full secondary | a = E_P ÷ E_S | 7200 V ÷ 240 V | **30 : 1** |
| 1 | a, half secondary | a = E_P ÷ E_S | 7200 V ÷ 120 V | **60 : 1** |
| 2 | I_P | I = VA ÷ E | 50,000 VA ÷ 13,800 V | **3.62 A** |
| 2 | I_S | I = VA ÷ E | 50,000 VA ÷ 240 V | **208.33 A** |
| 3 | a | a = E_S ÷ E_P | 15,000 V ÷ 120 V | **125** |
| 3 | N_S | N_S = N_P × a | 400 × 125 | **50,000 turns** |
| 4a | Ratio to one | a = 1200 ÷ 5 | n/a | **240 : 1** |
| 4b | I_P | I_P = I_meter × a | 3.2 A × 240 | **768 A** |
| 5a | New rating | I_rated ÷ wraps | 300 A ÷ 4 | **75 : 5 = 15 : 1** |
| 5b | I_P | I_P = I_meter × a | 4 A × 15 | **60 A** |
| 6 | I_HV | I_HV = I_LV × E_LV ÷ E_HV | 200 A × 240 V ÷ 4160 V | **11.54 A** |
| 7 | V_AB | E = 120 × 3000 ÷ 11,000 | n/a | **32.73 V** |
| 7 | V_BD | E = 120 × 8000 ÷ 11,000 | n/a | **87.27 V** |
| 7 | V_CD | E = 120 × 5000 ÷ 11,000 | n/a | **54.55 V** |
| 8 | V_AB, rounded early | E = 0.011 × 3000 | n/a | **33.00 V** (vs. 32.73 V, **wrong**) |

*Problem 8 shows the trap: rounding volts-per-turn to 0.011 moved the answer by 0.27 V. An online quiz marks that wrong.*
