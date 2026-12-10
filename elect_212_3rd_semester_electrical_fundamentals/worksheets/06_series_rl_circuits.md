---
title: "Worksheet 06 — Series RL Circuits"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 4 (9/21): Series RL circuits |
| **Read** | Delmar Unit 17 (Resistive-Inductive Series Circuits) |
| **Homework** | 212 Series RL Practice Problems No. 6 |
| **You should be able to** | Solve a series R-L circuit completely (Z, I, E~R~, E~L~, PF, θ, VA, W, VARs); draw its impedance, voltage, and power triangles; and find a coil's R and L from measurements. |

</div>

# 1. The Main Idea

Put a resistor and an inductor in series and **the same current flows through both**. That current is the reference: it is the one thing the two parts share. Each part then develops its own voltage:

* the voltage across **R** (E~R~ = I × R) is **in phase** with the current;
* the voltage across **L** (E~L~ = I × X~L~) **leads** the current by **90°**.

Because these two voltages are 90° apart, **they add like the two legs of a right triangle**, not like ordinary numbers. The same is true of the oppositions: R and X~L~ combine into the **impedance, Z**, the hypotenuse of the **impedance triangle**.

<div style="text-align:center"><figure style="display:inline-block;width:41.8%;vertical-align:top;margin:0 0.8%"><img src="figures/06_circuit.png" style="width:100%"/><figcaption>Series RL circuit</figcaption></figure><figure style="display:inline-block;width:28.5%;vertical-align:top;margin:0 0.8%"><img src="figures/06_phasor.png" style="width:100%"/><figcaption>Phasor diagram</figcaption></figure></div>

<div class="eq">Z = √(R<sup>2</sup> + X<sub>L</sub><sup>2</sup>) &nbsp;&nbsp;&nbsp; E<sub>T</sub> = √(E<sub>R</sub><sup>2</sup> + E<sub>L</sub><sup>2</sup>) &nbsp;&nbsp;&nbsp; Z = R + jX<sub>L</sub></div>

# 2. The Math

<div style="text-align:center"><figure style="display:inline-block;width:29.4%;vertical-align:top;margin:0 0.8%"><img src="figures/06_imp.png" style="width:100%"/><figcaption></figcaption></figure><figure style="display:inline-block;width:29.4%;vertical-align:top;margin:0 0.8%"><img src="figures/06_volt.png" style="width:100%"/><figcaption></figcaption></figure><figure style="display:inline-block;width:29.4%;vertical-align:top;margin:0 0.8%"><img src="figures/06_pow.png" style="width:100%"/><figcaption></figcaption></figure></div>

All three triangles are the **same shape** (same angle θ). Multiply every side of the impedance triangle by I and you get the voltage triangle. Multiply again by I and you get the power triangle.

| Quantity | Formula(s) |
|---|---|
| Inductive reactance | X~L~ = 2πfL |
| Impedance | Z = √(R^2^ + X~L~^2^) = E~T~ ÷ I; polar: Z∠θ with θ = tan^−1^(X~L~ ÷ R) |
| Current (same everywhere) | I = E~T~ ÷ Z |
| Voltage drops | E~R~ = I × R; E~L~ = I × X~L~; E~T~ = √(E~R~^2^ + E~L~^2^) |
| Power factor | PF = R ÷ Z = E~R~ ÷ E~T~ = W ÷ VA = cos θ |
| Phase angle | θ = cos^−1^(PF) = tan^−1^(X~L~ ÷ R): current **lags** E~T~ by θ (0° < θ < 90°) |
| Powers | VA = E~T~ × I; W = I^2^R = E~R~ × I; VARs = I^2^X~L~ = E~L~ × I |
| Inductance | L = X~L~ ÷ (2πf) |

# 3. Going Deeper

**Voltmeter readings "don't add up," and that is correct.** In a lab you might measure E~R~ = 96 V and E~L~ = 72 V on a 120 V supply. That is 168 V of drops on a 120 V source. Nothing is wrong: the two drops peak at different instants, so at no moment do they add to 168 V. Their *phasor* sum is √(96^2^ + 72^2^) = 120 V. KVL still holds, but phasorially.

**Every real coil is a series RL circuit.** A motor winding, a contactor coil, a transformer primary, and a long feeder (NEC Chapter 9 Table 9 lists both R and X~L~ for conductors) all have resistance in series with inductance. To find a coil's two parts: measure its DC resistance with an ohmmeter (that is R). Measure its AC voltage and current (E ÷ I = Z). Then X~L~ = √(Z^2^ − R^2^) and L = X~L~ ÷ 2πf. This is the method used in the lab.

**Frequency moves the angle.** Raising f raises X~L~, which makes Z larger, I smaller, θ larger (more lagging), and PF lower. At DC, θ = 0° and the circuit is just R. At very high frequency θ approaches 90°.

# 4. Key Supporting Ideas

* The **current** is the reference phasor in a series circuit (it is common to all parts). In a parallel circuit the **voltage** is the reference (Worksheet 09).
* In a series RL circuit the **larger** of R or X~L~ takes the **larger** voltage and "wins" the angle. If X~L~ > R, then θ > 45°.
* PF can be found from **any** of the three triangles: R/Z, E~R~/E~T~, or W/VA. Use whichever values you have.
* **Q of a coil** = X~L~ ÷ R. A high-Q coil (Q ≥ 10) is nearly pure inductance (θ ≈ 84° or more).

# 5. Worked Examples

<div class="keep">

**Example A — E~T~ = 120 V, R = 12 Ω, X~L~ = 9 Ω (homework format)**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + X~L~²) | √(12² + 9²) | **15.00 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 120 V ÷ 15.000 Ω | **8.000 A** |
| 3 | Voltage across R | E~R~ = I × R | 8.0000 A × 12 Ω | **96.00 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 8.0000 A × 9 Ω | **72.00 V** |
| 5 | Power factor | PF = R ÷ Z | 12 ÷ 15.000 | **80.00 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.8000) | **36.87° lag** |
| 7 | Apparent power | VA = E × I | 120 V × 8.0000 A | **960.00 VA** |
| 8 | True power | W = I² × R | 8.0000² × 12 | **768.00 W** |
| 9 | Reactive power | VARs~L~ = I² × X~L~ | 8.0000² × 9 | **576.00 VAR** |

*Check: √(96² + 72²) = 120 V ✓  and  √(768² + 576²) = 960 VA ✓*

</div>

<div class="keep">

**Example B — Finding a coil's R and L: 120 V, 60 Hz gives 2.5 A; the ohmmeter reads 18 Ω**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = E ÷ I | 120 V ÷ 2.5 A | **48.00 Ω** |
| 2 | Resistance | measured with ohmmeter |  | **18.00 Ω** |
| 3 | Inductive reactance | X~L~ = √(Z² − R²) | √(48.00² − 18.00²) | **44.50 Ω** |
| 4 | Inductance | L = X~L~ ÷ (2πf) | 44.50 ÷ (2π × 60) | **118.0 mH** |
| 5 | Power factor | PF = R ÷ Z | 18.00 ÷ 48.00 | **37.5 %** |
| 6 | True power | W = I²R | 2.5² × 18.00 | **112.5 W** |

</div>

<div class="keep">

**Example C — Only the supply (120 V) and resistor (80 V) voltages are known**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Voltage across L | E~L~ = √(E~T~² − E~R~²) | √(120² − 80²) | **89.44 V** |
| 2 | Power factor | PF = E~R~ ÷ E~T~ | 80 ÷ 120 | **66.67 %** |
| 3 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.6667) | **48.19°** |

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Hazards specific to RL circuits**

* **Opening the circuit** produces inductive kick (Worksheet 02). Never open-circuit a coil you are holding the leads of, and use contacts rated for inductive loads.
* **Energized measurements:** the voltage-and-current method of finding Z requires live readings. Use CAT-rated leads, keep one hand away, and follow NFPA 70E Article 130.
* **Locked-rotor current:** a motor winding is an RL circuit whose effective impedance is very low at standstill. Starting current is typically 6–8× full-load current (the NEC code letter, 430.7(B)), which heats conductors and causes voltage dips.
:::

# 7. Exceptions to the Rule

* **Iron-core coils are not constant-L.** The measured Z depends on the voltage applied (saturation), so test at rated voltage.
* **AC resistance > DC resistance.** Skin effect and core losses make the "R" in the AC triangle larger than the ohmmeter reading. That is why the measured power is often higher than I^2^R~dc~ predicts.
* With **zero resistance** the circuit is purely inductive (θ = 90°). With **zero inductance** it is purely resistive (θ = 0°). Every real RL circuit lies between the two.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* **Z = R + X~L~** (arithmetic). Wrong. Z = √(R^2^ + X~L~^2^).
* **E~T~ = E~R~ + E~L~** (arithmetic). Wrong. Use the Pythagorean theorem.
* **PF = X~L~ ÷ Z**. That is sin θ. PF = **R ÷ Z** (cos θ).
* Using kΩ with A, or Ω with mA. Homework No. 6 uses kΩ and gives mA answers. Keep the units consistent.
* Calling the angle "leading." In an RL circuit the current **lags**.
* Rounding Z before dividing. Keep the full value in memory.
:::

# 9. Easily Overlooked Points

* **True power is consumed only in R.** W = I^2^R or E~R~ × I. Never W = E~T~ × I (that is VA).
* The current through the resistor, the inductor, and the source is **one** current. Homework tables ask for I~R~, I~L~, and I~total~: they are all the same number.
* In a series circuit the **voltage-divider rule** works with impedances in phasor form: E~L~ = E~T~ × X~L~ ÷ Z (magnitudes).

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC Chapter 9, Table 9:** R and X~L~ per 1,000 ft for conductors in PVC, aluminum, and steel raceway. A feeder *is* a series RL circuit. **Note 2** gives the effective Z for voltage drop: Z~e~ = R × PF + X~L~ × sin(cos^−1^ PF).
* **NEC 430.7(B) and Table 430.7(B):** locked-rotor kVA code letters for motors (the RL starting impedance).
* **NEC 210.19(A) and 215.2(A) Informational Notes:** 3% / 5% voltage-drop recommendations.
* **Vendor data:** contactor coil data sheets list sealed and inrush VA. Inrush VA can be 6–10× sealed VA because the coil's X~L~ is low until the armature closes (the air gap lowers L). Size control transformers on **inrush** VA (Worksheet 18).
:::

<div class="pagebreak"></div>

# Practice Problems

For each circuit find every value the homework asks for. Show the impedance triangle.

<div class="prob"><span class="pn">1.</span> E~T~ = 20 V, R = 10 kΩ, X~L~ = 6.5 kΩ. Find Z, PF, θ, I~R~, I~L~, I~T~, E~R~, E~L~, VA, W, and VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">2.</span> E~T~ = 45 V, R = 2.7 kΩ, X~L~ = 1.4 kΩ. Find Z, PF, θ, I~R~, I~L~, I~T~, E~R~, E~L~, VA, W, and VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">3.</span> E~T~ = 25 V, R = 3.3 kΩ, X~L~ = 2.5 kΩ. Find Z, PF, θ, I~R~, I~L~, I~T~, E~R~, E~L~, VA, W, and VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">4.</span> E~T~ = 240 V, R = 12 Ω, X~L~ = 8 Ω. Find Z, PF, θ, I~R~, I~L~, I~T~, E~R~, E~L~, VA, W, and VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">5.</span> E~T~ = 208 V, R = 16 Ω, X~L~ = 30 Ω. Find Z, PF, θ, I~R~, I~L~, I~T~, E~R~, E~L~, VA, W, and VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">6.</span> A 40 Ω resistor is in series with a 150 mH inductor on 120 V, 60 Hz. Find X~L~, Z, I, E~R~, E~L~, PF, and W.</div>

<div style="height:1.4in"></div>

<div class="prob"><span class="pn">7.</span> A coil draws 6 A from 240 V, 60 Hz. Its DC resistance is 22 Ω. Find Z, X~L~, L, PF, and true power.</div>

<div style="height:1.1in"></div>

<div class="prob"><span class="pn">8.</span> In a series RL circuit, E~T~ = 208 V and the voltage across the resistor is 150 V. Find E~L~, PF, and θ.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">9.</span> A series RL circuit has Z = 50 Ω at an angle of 30°. Find R and X~L~. Write Z in rectangular form.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">10.</span> A circuit with R = 30 Ω and L chosen so that X~L~ = 40 Ω at 60 Hz is moved to a 120 Hz supply (same 120 V). Compare Z, I, and PF at the two frequencies.</div>

<div style="height:1.1in"></div>

<div class="prob"><span class="pn">11.</span> A 240 V single-phase feeder of 1/0 copper in steel conduit runs 200 ft one way and carries 150 A at 0.85 PF. Table 9 gives R = 0.12 Ω and X~L~ = 0.055 Ω per 1,000 ft. Using Note 2 (Z~e~ = R cos θ + X~L~ sin θ), find Z~e~, the voltage drop, and the percent drop.</div>

<div style="height:1.1in"></div>

<div class="prob"><span class="pn">12.</span> A student measures E~R~ = 60 V and E~L~ = 80 V in a series RL circuit and concludes the supply must be 140 V. The supply meter reads 100 V. Who is right? Explain.</div>

<div style="height:0.6in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** Z = 11.93 kΩ, I = 1.677 mA, E~R~ = 16.77 V, E~L~ = 10.90 V, PF = 83.84%, θ = 33.02°, 33.54 mVA, 28.12 mW, 18.28 mVAR · **2.** Z = 3,041.38 Ω, I = 14.80 mA, E~R~ = 39.95 V, E~L~ = 20.71 V, PF = 88.78%, θ = 27.41°, 0.67 VA, 0.59 W, 0.31 VAR · **3.** Z = 4,140.05 Ω, I = 6.039 mA, E~R~ = 19.93 V, E~L~ = 15.10 V, PF = 79.71%, θ = 37.15°, 0.15 VA, 0.12 W, 91.16 mVAR · **4.** Z = 14.42 Ω, I = 16.641 A, E~R~ = 199.69 V, E~L~ = 133.13 V, PF = 83.21%, θ = 33.69°, 3,993.84 VA, 3,323.08 W, 2,215.38 VAR · **5.** Z = 34.00 Ω, I = 6.118 A, E~R~ = 97.88 V, E~L~ = 183.53 V, PF = 47.06%, θ = 61.93°, 1,272.47 VA, 598.81 W, 1,122.77 VAR · **6.** X~L~ = 56.55 Ω; Z = 69.27 Ω, I = 1.732 A, E~R~ = 69.30 V, E~L~ = 97.97 V, PF = 57.75%, θ = 54.73°, 207.89 VA, 120.06 W, 169.73 VAR · **7.** 40 Ω, 33.41 Ω, 88.6 mH, 55%, 792 W · **8.** 144.10 V, 72.12%, 43.85° · **9.** R = 43.30 Ω, X~L~ = 25 Ω · **10.** 50 Ω/2.4 A/60% → 85.44 Ω/1.404 A/35.1% · **11.** 0.1310 Ω/kft; 7.86 V; 3.27% · **12.** 100 V (phasor sum)

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + X~L~²) | √(10,000² + 6,500²) | **11.93 kΩ** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 20 V ÷ 11,927 Ω | **1.677 mA** |
| 3 | Voltage across R | E~R~ = I × R | 0.0016769 A × 10,000 Ω | **16.77 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 0.0016769 A × 6,500 Ω | **10.90 V** |
| 5 | Power factor | PF = R ÷ Z | 10,000 ÷ 11,927 | **83.84 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.8384) | **33.02° lag** |
| 7 | Apparent power | VA = E × I | 20 V × 0.0016769 A | **33.54 mVA** |
| 8 | True power | W = I² × R | 0.0016769² × 10,000 | **28.12 mW** |
| 9 | Reactive power | VARs~L~ = I² × X~L~ | 0.0016769² × 6,500 | **18.28 mVAR** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + X~L~²) | √(2,700² + 1,400²) | **3,041.38 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 45 V ÷ 3,041.4 Ω | **14.80 mA** |
| 3 | Voltage across R | E~R~ = I × R | 0.014796 A × 2,700 Ω | **39.95 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 0.014796 A × 1,400 Ω | **20.71 V** |
| 5 | Power factor | PF = R ÷ Z | 2,700 ÷ 3,041.4 | **88.78 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.8878) | **27.41° lag** |
| 7 | Apparent power | VA = E × I | 45 V × 0.014796 A | **0.67 VA** |
| 8 | True power | W = I² × R | 0.014796² × 2,700 | **0.59 W** |
| 9 | Reactive power | VARs~L~ = I² × X~L~ | 0.014796² × 1,400 | **0.31 VAR** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + X~L~²) | √(3,300² + 2,500²) | **4,140.05 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 25 V ÷ 4,140.0 Ω | **6.039 mA** |
| 3 | Voltage across R | E~R~ = I × R | 0.0060386 A × 3,300 Ω | **19.93 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 0.0060386 A × 2,500 Ω | **15.10 V** |
| 5 | Power factor | PF = R ÷ Z | 3,300 ÷ 4,140.0 | **79.71 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.7971) | **37.15° lag** |
| 7 | Apparent power | VA = E × I | 25 V × 0.0060386 A | **0.15 VA** |
| 8 | True power | W = I² × R | 0.0060386² × 3,300 | **0.12 W** |
| 9 | Reactive power | VARs~L~ = I² × X~L~ | 0.0060386² × 2,500 | **91.16 mVAR** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + X~L~²) | √(12² + 8²) | **14.42 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 240 V ÷ 14.422 Ω | **16.641 A** |
| 3 | Voltage across R | E~R~ = I × R | 16.641 A × 12 Ω | **199.69 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 16.641 A × 8 Ω | **133.13 V** |
| 5 | Power factor | PF = R ÷ Z | 12 ÷ 14.422 | **83.21 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.8321) | **33.69° lag** |
| 7 | Apparent power | VA = E × I | 240 V × 16.641 A | **3,993.84 VA** |
| 8 | True power | W = I² × R | 16.641² × 12 | **3,323.08 W** |
| 9 | Reactive power | VARs~L~ = I² × X~L~ | 16.641² × 8 | **2,215.38 VAR** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + X~L~²) | √(16² + 30²) | **34.00 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 208 V ÷ 34.000 Ω | **6.118 A** |
| 3 | Voltage across R | E~R~ = I × R | 6.1176 A × 16 Ω | **97.88 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 6.1176 A × 30 Ω | **183.53 V** |
| 5 | Power factor | PF = R ÷ Z | 16 ÷ 34.000 | **47.06 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.4706) | **61.93° lag** |
| 7 | Apparent power | VA = E × I | 208 V × 6.1176 A | **1,272.47 VA** |
| 8 | True power | W = I² × R | 6.1176² × 16 | **598.81 W** |
| 9 | Reactive power | VARs~L~ = I² × X~L~ | 6.1176² × 30 | **1,122.77 VAR** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 0 | Inductive reactance | X~L~ = 2πfL | 2π × 60 × 0.15 | **56.55 Ω** |
| 1 | Impedance | Z = √(R² + X~L~²) | √(40² + 56.549²) | **69.27 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 120 V ÷ 69.266 Ω | **1.732 A** |
| 3 | Voltage across R | E~R~ = I × R | 1.7325 A × 40 Ω | **69.30 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 1.7325 A × 56.549 Ω | **97.97 V** |
| 5 | Power factor | PF = R ÷ Z | 40 ÷ 69.266 | **57.75 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.5775) | **54.73° lag** |
| 8 | True power | W = I² × R | 1.7325² × 40 | **120.06 W** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = E ÷ I | 240 ÷ 6 | **40.00 Ω** |
| 2 | Reactance | X~L~ = √(Z² − R²) | √(40² − 22²) | **33.41 Ω** |
| 3 | Inductance | L = X~L~ ÷ 2πf | 33.41 ÷ 376.99 | **88.6 mH** |
| 4 | PF | R ÷ Z | 22 ÷ 40 | **55.00 %** |
| 5 | True power | W = I²R | 6² × 22 | **792 W** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | E~L~ | √(E~T~² − E~R~²) | √(208² − 150²) | **144.10 V** |
| 2 | PF | E~R~ ÷ E~T~ | 150 ÷ 208 | **72.12 %** |
| 3 | θ | cos⁻¹ PF |  | **43.85°** |

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | R | R = Z cos θ | 50 × cos 30° | **43.30 Ω** |
| 2 | X~L~ | X~L~ = Z sin θ | 50 × sin 30° | **25.00 Ω** |
| 3 | Rectangular | R + jX~L~ |  | **43.30 + j25.00 Ω** |

</div>

<div class="ans"><span class="pn">10.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Z at 60 Hz | √(30² + 40²) |  | **50.00 Ω** |
| 2 | I and PF at 60 Hz | E ÷ Z; R ÷ Z | 120 ÷ 50; 30 ÷ 50 | **2.400 A; 60.00 %** |
| 3 | X~L~ at 120 Hz | doubles | 2 × 40 | **80 Ω** |
| 4 | Z at 120 Hz | √(30² + 80²) |  | **85.44 Ω** |
| 5 | I and PF at 120 Hz | E ÷ Z; R ÷ Z | 120 ÷ 85.44; 30 ÷ 85.44 | **1.404 A; 35.11 %** |

</div>

<div class="ans"><span class="pn">11.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | sin θ | sin(cos⁻¹ 0.85) |  | **0.5268** |
| 2 | Effective Z | Z~e~ = R cos θ + X~L~ sin θ | 0.12 × 0.85 + 0.055 × 0.5268 | **0.1310 Ω/kft** |
| 3 | Voltage drop | VD = 2 × I × Z~e~ × L ÷ 1000 | 2 × 150 × 0.1310 × 200 ÷ 1000 | **7.86 V** |
| 4 | Percent | VD ÷ E × 100 | 7.86 ÷ 240 × 100 | **3.27 %** |

</div>

<div class="ans"><span class="pn">12.</span>

The **supply meter (100 V)** is right. E~R~ and E~L~ are 90° apart, so E~T~ = √(60^2^ + 80^2^) = **100 V**. Adding them arithmetically (140 V) ignores the phase difference.

</div>
