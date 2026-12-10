---
title: "Worksheet 04 — AC Power: Watts, VARs, VA, and Power Factor"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 3 (9/14): AC power |
| **Read** | Delmar Units 16 and 20 (power sections) and Unit 17 (power triangle) |
| **Homework** | 212 AC Power Calculations No. 3 |
| **You should be able to** | Tell true, reactive, and apparent power apart; solve the power triangle from any two values; find power factor and phase angle; handle leading versus lagging loads; and add loads correctly. |

</div>

# 1. The Main Idea

In a DC circuit, power is simply P = E × I. In an AC circuit with inductance or capacitance, current and voltage are out of step, so **E × I is no longer the power actually used.** AC has three kinds of power:

| Name | Symbol | Unit | What it is | Meter |
|---|:-:|:-:|---|---|
| **True power** (real, active) | P | watts (W) | Energy actually converted to heat, light, or motion. The only power that does work. | Wattmeter |
| **Reactive power** | Q | volt-amperes reactive (VAR) | Energy that sloshes back and forth between source and the L or C fields every cycle. Does no work but loads the wires. | VAR meter |
| **Apparent power** | S | volt-amperes (VA) | Simply E × I: what the source, wires, and transformers must carry. | Voltmeter × ammeter |

They are related by a right triangle, the **power triangle**. True power is the adjacent side, reactive power is the opposite side, and apparent power is the hypotenuse.

<div style="text-align:center"><figure style="display:inline-block;width:43.7%;vertical-align:top;margin:0 0.8%"><img src="figures/04_tri_lag.png" style="width:100%"/><figcaption>Inductive VARs are drawn upward.</figcaption></figure><figure style="display:inline-block;width:43.7%;vertical-align:top;margin:0 0.8%"><img src="figures/04_tri_lead.png" style="width:100%"/><figcaption>Capacitive VARs are drawn downward.</figcaption></figure></div>

**Power factor (PF)** is the fraction of the apparent power that is true power:

<div class="eq">PF = W ÷ VA = cos θ &nbsp;&nbsp;&nbsp;&nbsp; (expressed as a decimal or a percent)</div>

PF = 1 (100%) means pure resistance: every volt-ampere does work. PF = 0 means pure L or C: current flows but no work is done. Power factor is called **lagging** when the load is inductive (current lags) and **leading** when it is capacitive (current leads).

# 2. The Math

| To find | Formula | Alternate forms |
|---|---|---|
| Apparent power | VA = E × I | VA = √(W^2^ + VAR^2^) = W ÷ PF |
| True power | W = E × I × cos θ = VA × PF | W = I^2^R = E~R~^2^ ÷ R = √(VA^2^ − VAR^2^) |
| Reactive power | VAR = E × I × sin θ | VAR = I^2^X = √(VA^2^ − W^2^) = W × tan θ |
| Power factor | PF = W ÷ VA = cos θ | % PF = PF × 100 |
| Phase angle | θ = cos^−1^(PF) | θ = tan^−1^(VAR ÷ W) = sin^−1^(VAR ÷ VA) |
| Current | I = VA ÷ E | I = W ÷ (E × PF) |
| Net reactive power | VAR~net~ = VAR~L~ − VAR~C~ | Positive = lagging; negative = leading |

**Adding loads (Boucherot's rule):** add all the **watts** together, add all the **VARs** together (inductive +, capacitive −), and **then** find VA = √(W~T~^2^ + VAR~T~^2^). **Never add VA values directly** unless every load has the same power factor.

# 3. Going Deeper

<figure><img src="figures/04_power_rl.png" style="width:80%"/><figcaption>Instantaneous power p = e × i for a lagging load.</figcaption></figure>

**Where does reactive power go?** During part of each cycle the inductor's magnetic field (or the capacitor's electric field) is storing energy. During the next part it returns that energy to the source. In the graph, green is energy delivered and orange is energy sent back. The *net* (green minus orange) is the true power. The orange part is real current flowing in real wires: it heats conductors, uses up transformer capacity, and causes voltage drop, yet it does no useful work.

**Why the utility cares.** Generators, transformers, and conductors are sized by **current**, so by **VA**, not watts. That is why transformers are rated in **kVA**. A plant with 0.70 PF draws 1/0.70 = 1.43 times the current it would need at unity PF for the same work. Utilities bill large customers for kVA demand, or add a penalty when PF falls below about 0.90–0.95, which pays for capacitors fast (Worksheet 10).

**Inductive and capacitive VARs cancel** because they are 180° apart. An inductor absorbs energy during exactly the quarter-cycles when a capacitor is releasing it. Adding capacitors to an inductive load lets the reactive energy trade back and forth locally between them, instead of between the load and the distant generator.

# 4. Key Supporting Ideas

* Typical power factors: incandescent and heaters 1.0; fully loaded induction motors 0.80–0.90 lagging; lightly loaded motors 0.2–0.5 lagging; welders and older magnetic ballasts 0.5–0.6 lagging; overcorrected systems leading.
* The **same angle θ** appears in the impedance triangle (Z, R, X), the voltage triangle (series), the current triangle (parallel), and the power triangle. Find θ in any of them and you have PF everywhere.
* A **wattmeter** multiplies instantaneous e × i and averages it, so it reads true power directly. A clamp-on "power meter" or power quality analyzer shows W, VAR, VA, and PF together.
* "**kVA**," "**kW**," and "**kVAR**" are thousands. Watch what an online answer box wants.

# 5. Worked Examples

<div class="keep">

**Example A — 120 V, 50 A, 5,700 W (homework style)**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Apparent power | VA = E × I | 120 V × 50 A | **6,000 VA** |
| 2 | Power factor | PF = W ÷ VA | 5,700 ÷ 6,000 | **95.0 %** |
| 3 | Reactive power | VAR = √(VA² − W²) | √(6,000² − 5,700²) | **1,873.5 VAR** |
| 4 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.950) | **18.19°** |

</div>

<div class="keep">

**Example B — 4,160 V, 80 A, current LEADING by 36.9°; then a 5,000 VAR capacitor bank is added**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Apparent power | VA = E × I | 4,160 × 80 | **332.8 kVA** |
| 2 | True power | W = VA × cos θ | 332,800 × cos 36.9° | **266.14 kW** |
| 3 | Reactive (leading) | VAR~C~ = VA × sin θ | 332,800 × sin 36.9° | **199.82 kVAR** |
| 4 | Add 5 kVAR capacitors | VAR~C,new~ = VAR~C~ + 5,000 | 199,820 + 5,000 | **204.82 kVAR** |
| 5 | New apparent power | VA = √(W² + VAR²) | √(266,135² + 204,820²) | **335.83 kVA** |
| 6 | True power after | unchanged | capacitors use no watts | **266.14 kW** |

*The load is already capacitive (leading), so adding capacitors makes the VARs and the VA worse, not better. Capacitors only help a lagging load.*

</div>

<div class="keep">

**Example C — Adding loads: a 3 kW heater, a motor (4 kW + 3 kVAR inductive), and a 2 kVAR capacitor on 240 V**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Total watts | W~T~ = ΣW | 3,000 + 4,000 + 0 | **7,000 W** |
| 2 | Net VARs | VAR~T~ = VAR~L~ − VAR~C~ | 3,000 − 2,000 | **1,000 VAR (lag)** |
| 3 | Total VA | VA = √(W² + VAR²) | √(7,000² + 1,000²) | **7,071.1 VA** |
| 4 | Power factor | PF = W ÷ VA | 7,000 ÷ 7,071.1 | **99.0 % lag** |
| 5 | Line current at 240 V | I = VA ÷ E | 7,071.1 ÷ 240 | **29.46 A** |

*Wrong way: adding the VA values 3,000 + 5,000 + 2,000 = 10,000 VA overstates the load by about 40%.*

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Poor power factor overheats equipment that "looks" lightly loaded**

A wattmeter may show a feeder at half its kW capacity while the **current** (VA) is at the conductor's limit. Always size and check equipment by **amperes or VA**, not watts.
:::

::: {.box .danger}
**Correction capacitors can create overvoltage and resonance**

Too many fixed capacitors on a lightly loaded system give a **leading** PF and can raise the voltage. In plants with VFDs and other nonlinear loads, capacitors can resonate with the transformer inductance and amplify harmonic currents until fuses blow or capacitors fail. See Worksheet 10 and IEEE 519.
:::

::: {.box .danger}
**Taking measurements**

Power measurements on live equipment usually mean clamping CTs on energized conductors and connecting voltage leads to live bus. That is energized work under NFPA 70E (Article 130): justify it, wear the PPE on the arc-flash label, and use CAT-rated leads.
:::

# 7. Exceptions to the Rule

* **With harmonics, PF ≠ cos θ.** Electronic loads draw distorted current. *True PF* = W ÷ VA still holds, but it is lower than the *displacement PF* (cos θ of the 60 Hz parts alone). Capacitors fix displacement PF only.
* **Three-phase** power uses √3: VA = √3 × E~L~ × I~L~ (Worksheet 12).
* **DC circuits** have no reactive power: VA = W, PF = 1.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* Adding VAs from loads with different PFs. Add W and VAR separately.
* Forgetting the **sign** of capacitive VARs. Leading VARs subtract from lagging VARs.
* Using sin where cos belongs: **W uses cos θ; VAR uses sin θ.**
* Mixing decimal and percent PF (0.85 vs 85). Use the decimal in formulas.
* Thinking capacitors always "improve" PF. They improve only a **lagging** PF. On a leading load they make it worse (Example B).
* Online answer boxes: "Do not include units," and kVA versus VA. Read the question twice.
:::

# 9. Easily Overlooked Points

* Power-factor correction does **not** change the load's watts, and it does not change the current *inside* the motor. It reduces the current in the **supply conductors upstream** of the capacitor.
* A 25% improvement in PF does not cut current by 25%. Current ∝ 1/PF, so going from 0.70 to 0.95 reduces it by 1 − 0.70/0.95 = 26.3%.
* VA is always the **largest** side of the triangle. If you calculate W > VA, something is wrong.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC Article 220:** load calculations are done in **volt-amperes (VA)**, not watts, because conductors and transformers carry current regardless of PF.
* **NEC Article 430 / 430.6(A):** size motor conductors from the NEC FLC tables (430.248, 430.250), which already include typical motor PF and efficiency. Do not size them from watts.
* **NEC Article 460:** capacitors for PF correction; **460.9** covers capacitors on motor circuits and adjusting the overload setting.
* **IEEE 1459:** definitions of active, reactive, and apparent power under sinusoidal and non-sinusoidal conditions.
* **Utility tariffs:** many utilities apply a PF adjustment below 0.90 or 0.95 lagging. Check the local rate schedule.
:::

<div class="pagebreak"></div>

# Practice Problems

Assume single-phase unless stated. Give PF as a percentage where asked.

<div class="prob"><span class="pn">1.</span> A 240 V circuit has a load current of 143 A and draws 24,000 W. Find VA, VARs, PF (%), and θ.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">2.</span> A 240 V circuit has a load current of 20 A at 90% PF lagging. Find VA, W, VAR, and θ.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">3.</span> A 480 V single-phase load draws 65 A. A phase-angle meter shows the current lagging by 28°. Find kVA, kW, kVAR, and PF.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">4.</span> A load uses 7.5 kW at 0.75 PF lagging from a 240 V supply. Find the current, kVA, and kVAR.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">5.</span> A load has 9 kW of true power and 12 kVAR of inductive reactive power. Find kVA, PF, and θ.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">6.</span> (Homework style.) A 4,160 V circuit has an 80 A load, and the current **leads** the voltage by 36.9°. (a) Find the kVA. (b) A 5,000 VAR capacitor bank is added (watts unchanged). Find the new kVA and the kW.</div>

<div style="height:1.2in"></div>

<div class="prob"><span class="pn">7.</span> Three loads share a 240 V circuit: a 5 kW heater (PF 1), a motor drawing 8 kVA at 0.80 PF lagging, and a welder drawing 2.4 kVA at 0.50 PF lagging. Find total W, VAR, VA, PF, and line current. Then show why adding the VAs gives the wrong answer.</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">8.</span> A motor draws 30 A at 0.70 PF lagging from a 240 V supply. Capacitors raise the PF to 0.95 lagging (watts unchanged). Find the new supply current and the percentage reduction.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">9.</span> How is true power calculated in a DC circuit? Why is that formula not complete for an AC motor circuit?</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">10.</span> A transformer is rated 25 kVA at 240 V. (a) What is its rated current? (b) How many kW can it supply to a 0.80 PF load? (c) To a unity-PF load? (d) Why is it rated in kVA, not kW?</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">11.</span> True or False: (a) VARs can be measured with a wattmeter. (b) A load with leading PF is capacitive. (c) Watts can never exceed VA. (d) Adding capacitors to a leading load improves PF.</div>

<div style="height:0.6in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** 34,320 VA, 24,532.9 VAR, 69.93%, 45.63° · **2.** 4,800 VA, 4,320 W, 2,092.3 VAR, 25.84° · **3.** 31.20 kVA, 27.55 kW, 14.65 kVAR, 88.3% · **4.** 41.67 A, 10 kVA, 6.614 kVAR · **5.** 15 kVA, 60%, 53.13° · **6.** 332.8 kVA; 335.83 kVA and 266.14 kW · **7.** 12,600 W, 6,878.5 VAR, 14,355.3 VA, 87.8%, 59.81 A · **8.** 22.11 A; 26.3% less · **9.** P = E × I; AC needs × cos θ · **10.** 104.17 A; 20 kW; 25 kW; heating depends on current (VA), not on the load's PF · **11.** F, T, T, F

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Apparent power | VA = E × I | 240 × 143 | **34,320 VA** |
| 2 | Reactive power | VAR = √(VA² − W²) | √(34,320² − 24,000²) | **24,532.9 VAR** |
| 3 | Power factor | PF = W ÷ VA | 24,000 ÷ 34,320 | **69.93 %** |
| 4 | Angle | θ = cos⁻¹ PF | cos⁻¹ 0.6993 | **45.63°** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Apparent power | VA = E × I | 240 × 20 | **4,800 VA** |
| 2 | True power | W = VA × PF | 4,800 × 0.90 | **4,320 W** |
| 3 | Angle | θ = cos⁻¹ 0.90 |  | **25.84°** |
| 4 | Reactive power | VAR = VA × sin θ | 4,800 × sin 25.84° | **2,092.3 VAR** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Apparent power | VA = E × I | 480 × 65 | **31.20 kVA** |
| 2 | True power | W = VA cos θ | 31,200 × cos 28° | **27.55 kW** |
| 3 | Reactive | VAR = VA sin θ | 31,200 × sin 28° | **14.65 kVAR** |
| 4 | PF | PF = cos θ | cos 28° | **88.3 % lag** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Apparent power | VA = W ÷ PF | 7,500 ÷ 0.75 | **10,000 VA** |
| 2 | Current | I = VA ÷ E | 10,000 ÷ 240 | **41.67 A** |
| 3 | Reactive | VAR = √(VA² − W²) | √(10,000² − 7,500²) | **6,614.4 VAR** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Apparent | VA = √(W² + VAR²) | √(9² + 12²) k | **15 kVA** |
| 2 | PF | PF = W ÷ VA | 9 ÷ 15 | **60.0 % lag** |
| 3 | Angle | θ = tan⁻¹(VAR ÷ W) | tan⁻¹(12 ÷ 9) | **53.13°** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | Apparent power | VA = E × I | 4,160 × 80 | **332.8 kVA** |
| b1 | Watts | W = VA cos θ | 332,800 × cos 36.9° | **266.14 kW** |
| b2 | Leading VARs | VAR = VA sin θ | 332,800 × sin 36.9° | **199.82 kVAR** |
| b3 | New leading VARs | VAR~C~ + 5,000 | 199,820 + 5,000 | **204.82 kVAR** |
| b4 | New VA | √(W² + VAR²) | √(266,135² + 204,820²) | **335.83 kVA** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Motor W, VAR | W = VA × PF; VAR = VA × sin θ | 8,000 × 0.8; 8,000 × 0.6 | **6,400 W; 4,800 VAR** |
| 2 | Welder W, VAR | same | 2,400 × 0.5; 2,400 × 0.866 | **1,200 W; 2,078.5 VAR** |
| 3 | Totals | ΣW; ΣVAR | 5,000 + 6,400 + 1,200; 0 + 4,800 + 2,078.5 | **12,600 W; 6,878.5 VAR** |
| 4 | Total VA | √(W² + VAR²) | √(12,600² + 6,878.5²) | **14,355.3 VA** |
| 5 | PF | W ÷ VA | 12,600 ÷ 14,355.3 | **87.8 % lag** |
| 6 | Current | I = VA ÷ E | 14,355.3 ÷ 240 | **59.81 A** |
| 7 | Wrong method | ΣVA | 5,000 + 8,000 + 2,400 | **15,400 VA (too high)** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Watts | W = E I PF | 240 × 30 × 0.70 | **5,040 W** |
| 2 | New VA | VA = W ÷ PF | 5,040 ÷ 0.95 | **5,305.3 VA** |
| 3 | New current | I = VA ÷ E | 5,305.3 ÷ 240 | **22.11 A** |
| 4 | Reduction | (I~old~ − I~new~) ÷ I~old~ | (30 − 22.11) ÷ 30 | **26.3 %** |

</div>

<div class="ans"><span class="pn">9.</span>

**P = E × I.** In AC, E × I gives **apparent power (VA)**. When there is inductance or capacitance, current and voltage are out of phase, so true power is **P = E × I × cos θ** (VA × PF).

</div>

<div class="ans"><span class="pn">10.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | Rated current | I = VA ÷ E | 25,000 ÷ 240 | **104.17 A** |
| b | kW at 0.80 PF | W = VA × PF | 25 × 0.80 | **20 kW** |
| c | kW at 1.0 PF | W = VA × PF | 25 × 1.0 | **25 kW** |

</div>

<div class="ans"><span class="pn">11.</span>

\(a) **False**: a wattmeter reads true power only. (b) **True.** (c) **True**: W = VA × PF and PF ≤ 1. (d) **False**: it makes the PF more leading (worse).

</div>
