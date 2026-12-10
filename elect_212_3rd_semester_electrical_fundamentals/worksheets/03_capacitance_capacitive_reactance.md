---
title: "Worksheet 03 — Capacitance and Capacitive Reactance"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 3 (9/14): Capacitors, capacitance, capacitive reactance |
| **Read** | Delmar Unit 19 (Capacitors) and Unit 20 (Capacitance in AC Circuits) |
| **Homework** | 212 Capacitive Reactance Practice No. 2 |
| **You should be able to** | Explain how a capacitor stores charge; calculate X~C~, current, and VARs; combine capacitors in series and parallel; describe the 90° lead; calculate RC time constants; and discharge a capacitor safely. |

</div>

# 1. The Main Idea

A **capacitor** is two conducting plates separated by an insulator called the **dielectric**. Connect it to a voltage and electrons pile up on one plate and leave the other, so the capacitor **stores charge** in the electric field between the plates. Disconnect it and the charge stays: a capacitor can hold a dangerous voltage long after the power is off.

<figure><img src="figures/03_construction.png" style="width:52%"/><figcaption>A capacitor: two plates and a dielectric. More area, less spacing, or a better dielectric gives more capacitance.</figcaption></figure>

**Capacitance (C)** is the ability to store charge, measured in **farads (F)**. Practical capacitors are measured in µF, nF, and pF. A capacitor **opposes any change in voltage**: to change its voltage you must move charge on or off its plates, which takes current and time.

On **DC**, a capacitor charges up and then current stops. It **blocks DC**. On **AC**, the voltage keeps reversing, so the capacitor keeps charging, discharging, and recharging the other way. Current flows back and forth in the circuit continuously, even though no electrons cross the dielectric. The opposition to that AC current is **capacitive reactance, X~C~**:

<div class="eq">X<sub>C</sub> = 1 ÷ (2πfC)</div>

Notice the **reciprocal**. Higher frequency or more capacitance means *less* opposition, which is the opposite of an inductor.

<div style="text-align:center"><figure style="display:inline-block;width:45.6%;vertical-align:top;margin:0 0.8%"><img src="figures/03_xc_vs_f.png" style="width:100%"/><figcaption>X~C~ is inversely proportional to frequency.</figcaption></figure><figure style="display:inline-block;width:45.6%;vertical-align:top;margin:0 0.8%"><img src="figures/03_ice.png" style="width:100%"/><figcaption>Current leads; voltage lags.</figcaption></figure></div>

# 2. The Math

| Quantity | Formula | Notes |
|---|---|---|
| Capacitive reactance | X~C~ = 1 ÷ (2πfC) | C in **farads** (µF × 10^−6^) |
| Capacitance from X~C~ | C = 1 ÷ (2πfX~C~) | |
| Current | I = E ÷ X~C~ | |
| Reactive power | VARs~C~ = E × I = I^2^X~C~ = E^2^ ÷ X~C~ | Zero true power for an ideal capacitor |
| Charge | Q = C × E | coulombs |
| Construction | C = ε × A ÷ d | Area up or spacing down gives more C |
| **Parallel capacitors** | C~T~ = C~1~ + C~2~ + … | **Add**, like series resistors |
| **Series capacitors** | 1/C~T~ = 1/C~1~ + 1/C~2~ + … | **Reciprocals**, like parallel resistors |
| Reactances | Series: X~CT~ = ΣX~C~; parallel: reciprocals | X~C~ combines like resistance |
| Series voltage split | E~x~ = E~T~ × C~T~ ÷ C~x~ | **Smallest C gets the largest voltage** |
| Time constant | τ = R × C | 63.2% charged in 1τ; essentially full in 5τ |
| Stored energy | W = ½CE^2^ | joules |

**Phase.** In a pure capacitor, current **leads** voltage by **90°**. Memory aid: ELI the **ICE** man. In a capacitor (C), I comes before E.

# 3. Going Deeper

**Why does current lead?** Capacitor current is proportional to how fast the voltage changes: i = C × Δe/Δt. A sine wave changes fastest as it crosses zero, so the current is largest when the voltage is zero and is zero when the voltage peaks. The current therefore reaches its peak a quarter-cycle *before* the voltage does.

**Energy sloshes, just as in an inductor, but on the opposite quarter-cycles.** While the capacitor charges it stores energy in its electric field. While it discharges it returns that energy. The average true power is zero, and the back-and-forth flow is reactive power. Because capacitive VARs peak exactly when inductive VARs reverse, **a capacitor can supply the reactive power an inductive load needs.** That is power-factor correction (Worksheet 10).

**Combining capacitors is "backward."** Putting plates in parallel adds plate area, so the capacitances add. Putting capacitors in series is like increasing the plate spacing, so the total capacitance goes down. Reactance, though, combines like resistance: series reactances add.

# 4. Key Supporting Ideas

* **Dielectric constant (k)** describes how much a material increases C compared with air: air ≈ 1, paper ≈ 2–4, mica ≈ 5–7, ceramic from about 10 up to thousands.
* **Voltage rating** is the highest voltage the dielectric can withstand. In AC service it must exceed the **peak** voltage with margin.
* **Types:** film (polypropylene) for motor-run and PF correction; non-polarized electrolytic for motor-start (intermittent duty only); polarized electrolytic for DC (power supplies, VFD DC bus); ceramic for small values.
* **Real capacitors** have some leakage and an *equivalent series resistance (ESR)*, so their phase angle is slightly less than 90°. Film capacitors are very close to ideal.

# 5. Worked Examples

<div class="keep">

**Example A — A 26.5 µF capacitor on 120 V, 60 Hz**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Capacitive reactance | X~C~ = 1 ÷ (2πfC) | 1 ÷ (2π × 60 × 26.5 × 10⁻⁶) | **100.10 Ω** |
| 2 | Current | I = E ÷ X~C~ | 120 V ÷ 100.10 Ω | **1.199 A** |
| 3 | Reactive power | VARs~C~ = E × I | 120 × 1.1988 | **143.86 VAR** |
| 4 | X~C~ at 120 Hz | X~C~ ∝ 1/f | 100.10 ÷ 2 | **50.05 Ω** |
| 5 | Peak voltage on C | E~p~ = 1.414 × E | 1.414 × 120 V | **169.71 V** |

*A capacitor rated at least 200 VAC (motor-run capacitors are typically 370 or 440 VAC) is needed here.*

</div>

<figure><img src="figures/03_series_C.png" style="width:52%"/><figcaption>Example B: series capacitors</figcaption></figure>

<div class="keep">

**Example B — 20 µF and 30 µF in series on 240 V, 60 Hz**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Total capacitance | C~T~ = C~1~C~2~ ÷ (C~1~ + C~2~) | (20 × 30) ÷ (20 + 30) µF | **12.00 µF** |
| 2 | Total reactance | X~CT~ = 1 ÷ (2πfC~T~) | 1 ÷ (2π × 60 × 12 µF) | **221.05 Ω** |
| 3 | Current | I = E ÷ X~CT~ | 240 ÷ 221.05 | **1.086 A** |
| 4 | Voltage on C~1~ (20 µF) | E~1~ = E~T~ × C~T~ ÷ C~1~ | 240 × 12 ÷ 20 | **144.00 V** |
| 5 | Voltage on C~2~ (30 µF) | E~2~ = E~T~ × C~T~ ÷ C~2~ | 240 × 12 ÷ 30 | **96.00 V** |

*The SMALLER capacitor takes the LARGER voltage (144 V vs 96 V). Check: 144 + 96 = 240 V.*

</div>

<div class="keep">

**Example C — Discharging a 470 µF capacitor charged to 400 V through a 10 kΩ bleeder**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Time constant | τ = RC | 10 kΩ × 470 µF | **4.7 s** |
| 2 | Time to discharge | ≈ 5τ | 5 × 4.7 s | **23.5 s** |
| 3 | Voltage after 1τ | e = E × 0.368 | 400 V × 0.368 | **147.2 V** |
| 4 | Voltage after 5τ | e = E × e^−5^ | 400 V × 0.00674 | **2.70 V** |
| 5 | Stored energy at 400 V | W = ½CE² | 0.5 × 470 µF × 400² | **37.6 J** |

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Capacitors stay charged after the power is off**

* Motor start and run capacitors, power-factor-correction banks, and VFD/UPS DC bus capacitors can hold **lethal voltage for minutes**, and longer if the bleeder resistor has failed.
* **Procedure:** de-energize, wait the time on the label, then discharge with a **resistor discharge tool** (not a screwdriver: the dead short can weld or explode things and throw molten metal), then **verify zero with a meter**. Leave a shorting jumper on large capacitors while you work.
* **Dielectric absorption:** a large capacitor that was discharged and then left open can "recover" a significant voltage. Re-check before touching.
:::

::: {.box .danger}
**Overvoltage, polarity, and failure**

* A **polarized electrolytic** capacitor connected backward, or on AC, can vent or explode.
* Exceeding the voltage rating punctures the dielectric, which can mean a short circuit and fire. On AC remember the **peak**.
* A failed (shorted) motor capacitor puts full line current through the start winding and quickly burns it out.
* Power-factor capacitors left on a lightly loaded system can raise the voltage. They can also *resonate* with system inductance and magnify harmonics (Worksheets 08 and 10).
:::

# 7. Exceptions to the Rule

* **On DC, after charging, X~C~ is effectively infinite** and current stops (only leakage flows). During charging, though, current flows, and the initial inrush into a discharged capacitor is limited only by the circuit resistance.
* **Electrolytic capacitors are not exact.** Tolerances of −10%/+50% are common, so calculated values are approximate. Motor-run film capacitors are typically ±5–6%.
* **Series capacitors don't share voltage exactly** on DC. Leakage, not capacitance, sets the split, so designers add equalizing resistors across each one.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* Combining series and parallel capacitors with the resistor rules. **Capacitors are backward:** parallel adds, series uses reciprocals.
* Forgetting µF → F (× 10^−6^). 1/(2π × 60 × 26.5) gives 0.0001 Ω, which is obviously wrong.
* Thinking X~C~ rises with frequency. It **falls**.
* Mixing up the phase: capacitor current **leads**, inductor current **lags**.
* Thinking current flows *through* the dielectric. It does not. Charge moves onto one plate and off the other, so the *circuit* current is real while the dielectric only polarizes.
:::

# 9. Easily Overlooked Points

* In series capacitors, the **smallest capacitor has the largest X~C~ and therefore the largest voltage.** Check its voltage rating.
* Capacitive VARs and inductive VARs **cancel** each other (they are 180° apart). This one fact explains PF correction and resonance.
* Replacing a motor-run capacitor with "something close" changes the motor's current and torque. Match **µF** (±5%) and use an **equal or higher voltage rating**.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC Article 460 (Capacitors):** 460.6 requires a discharge means that reduces residual voltage to **50 V or less within 1 minute** (installations of 1000 V or less). 460.8(A) sizes capacitor conductors at **≥ 135%** of rated capacitor current. 460.9 covers motor PF capacitors and adjusting the motor overload setting.
* **NFPA 70E Article 360:** safety-related requirements for capacitors (stored-energy hazards, discharge, grounding).
* **IEEE 18:** shunt power capacitors (overvoltage and over-kvar tolerance). **UL 810:** capacitors.
* **Vendor practice:** motor-run capacitors are labeled with µF ±%, VAC (370 or 440), and a protection rating (for example "P2": internally protected against case rupture). Start capacitors are intermittent duty and often have a bleeder resistor across the terminals.
:::

<div class="pagebreak"></div>

# Practice Problems

Assume 60 Hz and ideal capacitors unless stated. 1 µF = 1 × 10⁻⁶ F.

<div class="prob"><span class="pn">1.</span> Find X~C~ for a 10 µF capacitor at (a) 60 Hz, (b) 120 Hz, (c) 1 kHz.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">2.</span> What capacitance gives 50 Ω of reactance at 60 Hz?</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">3.</span> A 35 µF motor-run capacitor is connected to 240 V, 60 Hz. Find X~C~, I, and VARs. What is the peak voltage it must withstand?</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">4.</span> Find the total capacitance of 10 µF, 15 µF, and 30 µF (a) in parallel and (b) in series.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">5.</span> A 4 µF and a 12 µF capacitor are in series across 480 V, 60 Hz. Find C~T~, X~CT~, I, and the voltage across each capacitor. Would a 370 VAC rating be adequate for the 4 µF capacitor?</div>

<div style="height:1.2in"></div>

<div class="prob"><span class="pn">6.</span> Three capacitive reactances of 30 Ω, 60 Ω, and 90 Ω are connected in series to 120 V. Find X~CT~, I, and the voltage across the 90 Ω reactance.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">7.</span> A capacitor draws 1.5 A from 120 V, 60 Hz. What current will it draw at 50 Hz? Explain why the answer is the opposite of what an inductor would do.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">8.</span> A 2,200 µF filter capacitor in a 24 V DC supply has a 1 kΩ bleeder resistor. Find τ and the time to fully discharge. How much energy is stored at 34 V?</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">9.</span> NEC 460.6 requires a capacitor's residual voltage to fall to 50 V or less within 1 minute. A 100 µF PF capacitor is charged to a peak of 679 V. What is the largest discharge resistance that meets this? (Hint: e = E × e^−t/τ^, so τ = t ÷ ln(E/50).)</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">10.</span> True or False: (a) Capacitors block DC once charged. (b) Capacitive reactance increases with frequency. (c) Capacitors in parallel add like resistors in series. (d) In a pure capacitor, current lags voltage.</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">11.</span> You are replacing a 45/5 µF, 440 VAC dual run capacitor on an A/C condenser. The supply house has 45/5 µF in 370 VAC and 45/7.5 µF in 440 VAC. Which do you choose, and why?</div>

<div style="height:0.8in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** 265.26, 132.63, 15.92 Ω · **2.** 53.05 µF · **3.** 75.79 Ω, 3.167 A, 760.01 VAR, 339.41 V · **4.** 55 µF; 5 µF · **5.** 3 µF; 884.19 Ω; 0.5429 A; 360 V and 120 V; marginal (no margin for high line) · **6.** 180 Ω, 0.6667 A, 60 V · **7.** 1.25 A (X~C~ rises as f falls) · **8.** 2.2 s, 11 s, 1.272 J · **9.** ≈230 kΩ · **10.** T, F, T, F · **11.** Neither; get 45/5 µF ≥ 440 VAC

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | X~C~ at 60 Hz | 1 ÷ (2πfC) | 1 ÷ (2π × 60 × 10 µF) | **265.26 Ω** |
| b | X~C~ at 120 Hz | 1 ÷ (2πfC) | 1 ÷ (2π × 120 × 10 µF) | **132.63 Ω** |
| c | X~C~ at 1 kHz | 1 ÷ (2πfC) | 1 ÷ (2π × 1000 × 10 µF) | **15.92 Ω** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Capacitance | C = 1 ÷ (2πfX~C~) | 1 ÷ (2π × 60 × 50) | **53.05 µF** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Reactance | X~C~ = 1 ÷ (2πfC) | 1 ÷ (2π × 60 × 35 µF) | **75.79 Ω** |
| 2 | Current | I = E ÷ X~C~ | 240 ÷ 75.79 | **3.167 A** |
| 3 | VARs | VARs = E × I | 240 × 3.1667 | **760.01 VAR** |
| 4 | Peak voltage | E~p~ = 1.414 × E | 1.414 × 240 | **339.41 V** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | Parallel | C~T~ = ΣC | 10 + 15 + 30 µF | **55 µF** |
| b | Series | C~T~ = 1 ÷ Σ(1/C) | 1 ÷ (1/10 + 1/15 + 1/30) | **5.00 µF** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Total C | C~T~ = C~1~C~2~ ÷ (C~1~ + C~2~) | (4 × 12) ÷ 16 µF | **3 µF** |
| 2 | Reactance | X~CT~ = 1 ÷ (2πfC~T~) | 1 ÷ (2π × 60 × 3 µF) | **884.19 Ω** |
| 3 | Current | I = E ÷ X~CT~ | 480 ÷ 884.19 | **0.5429 A** |
| 4 | E on 4 µF | E = E~T~ × C~T~ ÷ C~1~ | 480 × 3 ÷ 4 | **360 V** |
| 5 | E on 12 µF | E = E~T~ × C~T~ ÷ C~2~ | 480 × 3 ÷ 12 | **120 V** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Total X~C~ | X~CT~ = ΣX~C~ | 30 + 60 + 90 | **180 Ω** |
| 2 | Current | I = E ÷ X~CT~ | 120 ÷ 180 | **0.6667 A** |
| 3 | E on 90 Ω | E = I × X~C~ | 0.6667 × 90 | **60 V** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | X~C~ at 60 Hz | X~C~ = E ÷ I | 120 ÷ 1.5 | **80 Ω** |
| 2 | X~C~ at 50 Hz | X~C~ ∝ 1/f | 80 × 60/50 | **96 Ω** |
| 3 | I at 50 Hz | I = E ÷ X~C~ | 120 ÷ 96 | **1.25 A** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Time constant | τ = RC | 1000 × 0.0022 | **2.2 s** |
| 2 | Discharge time | ≈ 5τ | 5 × 2.2 s | **11 s** |
| 3 | Energy | W = ½CE² | 0.5 × 0.0022 × 34² | **1.272 J** |

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Required τ | τ = t ÷ ln(E~0~ ÷ 50) | 60 s ÷ ln(679 ÷ 50) | **23.00 s** |
| 2 | Max resistance | R = τ ÷ C | 23.001 ÷ 100 µF | **230.0 kΩ** |

</div>

<div class="ans"><span class="pn">10.</span>

\(a) **True.** (b) **False**: X~C~ decreases with frequency. (c) **True.** (d) **False**: current **leads** by 90°.

</div>

<div class="ans"><span class="pn">11.</span>

Neither is ideal. The voltage rating may go **up but not down**, and the µF must match within about ±5–6%. The 370 VAC part is lower than the original 440 VAC rating, and the 7.5 µF fan section is 50% too large (the fan motor would draw the wrong current and run hot). Get the correct 45/5 µF, 440 VAC part (or two separate 45 µF and 5 µF capacitors rated ≥ 440 VAC).

</div>
