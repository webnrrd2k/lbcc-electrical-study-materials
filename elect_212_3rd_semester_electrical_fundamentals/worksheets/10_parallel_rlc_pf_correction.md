---
title: "Worksheet 10 — Parallel RLC Circuits and Power-Factor Correction"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 7 (10/12): Parallel RLC circuits; Week 8: Parallel RLC Lab Experiment No. 14 |
| **Read** | Delmar Unit 24 (Resistive-Inductive-Capacitive Parallel Circuits) |
| **Homework / labs / test** | 212 Parallel RLC Practice Problems No. 12; Lab 1 (RLC Parallel Circuits); Lab 2 (Power Factor Correction); Test No. 2 |
| **You should be able to** | Solve parallel R-L-C circuits; explain parallel (tank) resonance; and size capacitors to correct power factor in kVAR and µF. |

</div>

# 1. The Main Idea

In a parallel RLC circuit all three branches share the same voltage. The resistor current is in phase with E, the inductor current lags by 90°, and the capacitor current leads by 90°, so **I~L~ and I~C~ point in opposite directions and cancel each other partly.** The line supplies only the *difference* between them:

<div class="eq">I<sub>T</sub> = √(I<sub>R</sub><sup>2</sup> + (I<sub>L</sub> − I<sub>C</sub>)<sup>2</sup>) &nbsp;&nbsp;&nbsp;&nbsp; Z = E ÷ I<sub>T</sub></div>

<div style="text-align:center"><figure style="display:inline-block;width:47.5%;vertical-align:top;margin:0 0.8%"><img src="figures/10_circuit.png" style="width:100%"/><figcaption>Parallel RLC</figcaption></figure><figure style="display:inline-block;width:28.5%;vertical-align:top;margin:0 0.8%"><img src="figures/10_phasor.png" style="width:100%"/><figcaption>Phasors (I~L~ > I~C~ shown)</figcaption></figure></div>

That cancellation is the whole idea behind **power-factor correction**. An induction motor is a parallel R-L load: its working current I~R~ does the work, and its magnetizing current I~L~ does not. Add a capacitor in parallel and its leading current supplies the motor's magnetizing current *locally*. The supply line then carries mostly working current: **less current, same watts, better PF.**

# 2. The Math

| Quantity | Formula(s) |
|---|---|
| Branch currents | I~R~ = E/R; I~L~ = E/X~L~; I~C~ = E/X~C~ |
| Total current | I~T~ = √(I~R~^2^ + (I~L~ − I~C~)^2^) |
| Impedance | Z = E ÷ I~T~ |
| PF and angle | PF = I~R~ ÷ I~T~ = Z ÷ R; I~L~ > I~C~: lagging; I~C~ > I~L~: leading |
| Powers | W = E I~R~; VARs~L~ = E I~L~; VARs~C~ = E I~C~; net VARs = VARs~L~ − VARs~C~; VA = E I~T~ |
| Parallel resonance | X~L~ = X~C~ at f~r~ = 1 ÷ (2π√(LC)); I~L~ = I~C~ and I~T~ = I~R~ (minimum); Z = R (maximum) |

## Power-factor correction (PFC) formulas

<figure><img src="figures/10_pfc.png" style="width:42%"/><figcaption>Capacitor kVAR shrinks the triangle's vertical side; kW stays the same.</figcaption></figure>

| Step | Formula |
|---|---|
| 1. Existing kVAR | kVAR~1~ = kW × tan θ~1~ (θ~1~ = cos^−1^ PF~1~), or √(kVA^2^ − kW^2^) |
| 2. Target kVAR | kVAR~2~ = kW × tan θ~2~ (θ~2~ = cos^−1^ PF~2~) |
| 3. Capacitor kVAR | **kVAR~C~ = kW × (tan θ~1~ − tan θ~2~)** |
| 4. Capacitive reactance | X~C~ = E^2^ ÷ VAR~C~ |
| 5. Capacitance | **C = VAR~C~ ÷ (2πf × E^2^)** = 1 ÷ (2πf X~C~) |
| 6. New current | I~new~ = kW ÷ (E × PF~2~) (single-phase) |

# 3. Going Deeper

**Parallel resonance ("tank circuit").** When X~L~ = X~C~, the inductor and capacitor currents are equal and opposite. The source supplies only I~R~, yet a large current circulates back and forth between L and C. With ideal parts the impedance would be infinite. This is the **opposite** of series resonance, where Z is at its minimum (Worksheet 08). Tank circuits are used in radio tuners and induction heating. In power systems, a capacitor bank in parallel with the system's inductance forms a tank that can resonate at a harmonic frequency (see Dangerous Conditions).

**Why not correct to 100%?** As PF approaches 1.0, each extra kVAR of capacitors buys less current reduction. A capacitor bank sized for unity at full load will also make the PF **leading** whenever the load drops. Most facilities target **0.95 lagging**.

**Where to put the capacitors.** Capacitors at the motor (load side of the starter) reduce current in every upstream conductor and switch on and off with the motor. A central bank at the service is cheaper per kVAR but relieves only the service and utility; it needs automatic switching to avoid overcorrection at light load.

# 4. Key Supporting Ideas

* Adding a capacitor does **not** change the motor's own current or watts. It changes only the current from the supply.
* The parallel circuit's PF can be lagging, unity, or leading depending on whether I~L~ is greater than, equal to, or less than I~C~.
* Capacitor kVAR depends on **voltage squared**: a 480 V capacitor run at 240 V delivers only one-quarter of its rated kVAR.
* In Lab 2 you measured motor current before and after adding capacitors. The line current dropped while the motor's watts stayed about the same.

# 5. Worked Examples

<div class="keep">

**Example A — Parallel RLC: E = 120 V, R = 40 Ω, X~L~ = 30 Ω, X~C~ = 60 Ω**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 120 V ÷ 40 Ω | **3.000 A** |
| 2 | Current in L branch | I~L~ = E ÷ X~L~ | 120 V ÷ 30 Ω | **4.000 A** |
| 3 | Current in C branch | I~C~ = E ÷ X~C~ | 120 V ÷ 60 Ω | **2.000 A** |
| 4 | Total current | I~T~ = √(I~R~² + (I~L~ − I~C~)²) | √(3.0000² + (4.0000 − 2.0000)²) | **3.606 A** |
| 5 | Impedance | Z = E ÷ I~T~ | 120 V ÷ 3.6056 A | **33.28 Ω** |
| 6 | Power factor | PF = I~R~ ÷ I~T~ | 3.0000 ÷ 3.6056 | **83.21 %** |
| 7 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.8321) | **33.69° lag** |
| 8 | Apparent power | VA = E × I~T~ | 120 V × 3.6056 A | **432.67 VA** |
| 9 | True power | W = E × I~R~ | 120 V × 3.0000 A | **360.00 W** |
| 10 | Net reactive power | VARs = E × (I~L~ − I~C~) | 120 × 2.0000 | **240.00 VAR** |

*I~T~ = 3.606 A even though the inductor alone draws 4 A: the capacitor cancels half of it.*

</div>

<div class="keep">

**Example B — Correct a 15 kW, 240 V single-phase load from 0.70 to 0.95 PF lagging**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Existing kVAR | kVAR~1~ = kW × tan(cos⁻¹ PF~1~) | 15 × tan(45.57°) | **15.30 kVAR** |
| 2 | Target kVAR | kVAR~2~ = kW × tan(cos⁻¹ PF~2~) | 15 × tan(18.19°) | **4.93 kVAR** |
| 3 | Capacitor needed | kVAR~C~ = kVAR~1~ − kVAR~2~ | 15.30 − 4.93 | **10.37 kVAR** |
| 4 | Capacitance | C = VAR ÷ (2πfE²) | 10,373 ÷ (2π × 60 × 240²) | **477.7 µF** |
| 5 | Current before | I = W ÷ (E × PF~1~) | 15,000 ÷ (240 × 0.70) | **89.29 A** |
| 6 | Current after | I = W ÷ (E × PF~2~) | 15,000 ÷ (240 × 0.95) | **65.79 A** |
| 7 | Reduction | (I~1~ − I~2~) ÷ I~1~ |  | **26.3 %** |

</div>

<div class="keep">

**Example C — Parallel resonance: R = 100 Ω, L = 0.1 H, C = 70.36 µF on 120 V**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Resonant frequency | f~r~ = 1 ÷ (2π√(LC)) | 1 ÷ (2π√(0.1 × 70.36 µF)) | **60.00 Hz** |
| 2 | Branch current (L and C) | I~L~ = I~C~ = E ÷ X | 120 ÷ 37.70 | **3.183 A** |
| 3 | Line current | I~T~ = I~R~ = E ÷ R | 120 ÷ 100 | **1.200 A** |
| 4 | Impedance | Z = E ÷ I~T~ | 120 ÷ 1.2 | **100 Ω = R (maximum)** |

*3.18 A circulates between L and C while the line carries only 1.2 A.*

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Capacitor banks**

* **Stored energy:** discharge and verify (NEC 460.6, NFPA 70E Article 360). Automatic PFC banks can **switch steps in at any time**: lock out the bank itself, not just the load.
* **Motor self-excitation:** capacitors on the motor side of the starter, sized larger than the motor's no-load magnetizing kVAR, can keep a coasting motor generating voltage after the starter opens, causing overvoltage and dangerous restarts. Follow the motor maker's maximum-kVAR table (NEC 460.9).
* **Overcorrection** at light load raises voltage and gives a leading PF.
* **Harmonic resonance:** capacitor banks plus system inductance form a tank circuit. If it is tuned near the 5th or 7th harmonic, capacitor fuses blow and transformers overheat. Use detuned banks in plants with VFDs.
* **Switching transients:** energizing a capacitor bank causes high inrush and voltage spikes that can trip VFDs on overvoltage.
:::

# 7. Exceptions to the Rule

* **Capacitors can't fix harmonic (distortion) power factor.** They correct only displacement PF. Plants with many electronic loads need filters.
* **Motor-side capacitors and overloads:** with capacitors on the load side of the overload relay, the relay sees *less* current than the motor draws, so the overload setting must be reduced (460.9).
* **Synchronous motors** run overexcited can supply leading VARs and correct PF without capacitors (Worksheet 15).

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* Subtracting **PF values** instead of kVARs. The capacitor size comes from tan θ, not from 0.95 − 0.70.
* Using E instead of E^2^ in C = VAR ÷ (2πfE^2^).
* Expecting the motor current to drop. Only the **supply** current drops.
* Mixing up the resonance types: series resonance gives **minimum Z and maximum current**; parallel resonance gives **maximum Z and minimum line current**.
* Forgetting that kVAR scales with E^2^ when a capacitor runs below its rated voltage.
:::

# 9. Easily Overlooked Points

* Capacitor conductors must be rated **≥ 135%** of the capacitor's rated current (460.8(A)), because of overvoltage, tolerance, and harmonics.
* A capacitor bank needs a disconnect (460.8(C)) unless it is connected on the load side of a motor controller's disconnect.
* PF penalties are often based on the **monthly peak demand** interval. Correct the PF at peak load, not average.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC Article 460:** 460.6 (discharge), 460.8 (conductors ≥ 135%, overcurrent protection, disconnecting means), 460.9 (rating or setting of motor overload device with capacitors).
* **NEC 430.32:** motor overload protection (see 460.9 adjustment).
* **IEEE 18:** shunt capacitors. **IEEE 1036:** application guide for shunt capacitors. **IEEE 519:** harmonics.
* **NFPA 70B (2023):** maintenance of capacitor banks (infrared scans, capacitance checks).
* **Vendor tables:** motor manufacturers and capacitor makers (Eaton "Unipump," Schneider "VarSet," ABB) publish maximum kVAR per motor HP and speed to avoid self-excitation. For example, a 50 HP, 1800 RPM motor is often limited to about 12–15 kVAR.
:::

<div class="pagebreak"></div>

# Practice Problems

Assume 60 Hz and single-phase unless stated.

<div class="prob"><span class="pn">1.</span> E = 120 V, R = 30 Ω, X~L~ = 20 Ω, X~C~ = 40 Ω (all in parallel). Find I~R~, I~L~, I~C~, I~T~, Z, PF, θ, VA, W, and net VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">2.</span> E = 240 V, R = 48 Ω, X~L~ = 60 Ω, X~C~ = 40 Ω (all in parallel). Find I~R~, I~L~, I~C~, I~T~, Z, PF, θ, VA, W, and net VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">3.</span> E = 208 V, R = 52 Ω, X~L~ = 26 Ω, X~C~ = 104 Ω (all in parallel). Find I~R~, I~L~, I~C~, I~T~, Z, PF, θ, VA, W, and net VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">4.</span> E = 480 V, R = 160 Ω, X~L~ = 120 Ω, X~C~ = 120 Ω (all in parallel). Find I~R~, I~L~, I~C~, I~T~, Z, PF, θ, VA, W, and net VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">5.</span> A 240 V single-phase load uses 10 kW at 0.75 PF lagging. Find the capacitor kVAR and µF needed to raise the PF to 0.95, and the line current before and after.</div>

<div style="height:1.3in"></div>

<div class="prob"><span class="pn">6.</span> A 480 V single-phase load uses 40 kW at 0.80 PF lagging. What capacitor kVAR and µF would correct it to unity? Why is unity usually not the target?</div>

<div style="height:1.3in"></div>

<div class="prob"><span class="pn">7.</span> A load draws 50 kVA at 0.60 PF lagging. A 25 kVAR capacitor bank is added. Find the new kVA and PF.</div>

<div style="height:1.1in"></div>

<div class="prob"><span class="pn">8.</span> A 25 kVAR capacitor rated 480 V is connected to a 240 V system. How many kVAR does it actually supply?</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">9.</span> A parallel tank circuit has L = 0.5 H and C = 14.07 µF, with R = 500 Ω also in parallel, on 120 V. Find f~r~ and, at resonance, the L-branch current, the line current, and Z.</div>

<div style="height:1.1in"></div>

<div class="prob"><span class="pn">10.</span> (Lab 2 style.) A motor on 120 V draws 6.0 A and 450 W. A capacitor is added in parallel, and the line current drops to 4.1 A while the wattmeter still reads 450 W. Find the PF before and after, and the capacitor's VARs.</div>

<div style="height:1.2in"></div>

<div class="prob"><span class="pn">11.</span> True or False: (a) At parallel resonance the line current is at its maximum. (b) PF-correction capacitors reduce the current inside the motor. (c) Capacitors on the load side of an overload relay require the relay setting to be reduced. (d) Capacitors correct harmonic distortion.</div>

<div style="height:0.6in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** I~R~ = 4.000 A, I~L~ = 6.000 A, I~C~ = 3.000 A, I~T~ = 5.000 A, Z = 24.00 Ω, PF = 80.00%, θ = 36.87°, 600.00 VA, 480.00 W, 360.00 VAR lag · **2.** I~R~ = 5.000 A, I~L~ = 4.000 A, I~C~ = 6.000 A, I~T~ = 5.385 A, Z = 44.57 Ω, PF = 92.85%, θ = 21.80°, 1,292.44 VA, 1,200.00 W, 480.00 VAR lead · **3.** I~R~ = 4.000 A, I~L~ = 8.000 A, I~C~ = 2.000 A, I~T~ = 7.211 A, Z = 28.84 Ω, PF = 55.47%, θ = 56.31°, 1,499.91 VA, 832.00 W, 1,248.00 VAR lag · **4.** I~R~ = 3.000 A, I~L~ = 4.000 A, I~C~ = 4.000 A, I~T~ = 3.000 A, Z = 160.00 Ω, PF = 100.00%, θ = 0.00°, 1,440.00 VA, 1,440.00 W, 0.00 VAR (resonance) · **5.** 5.53 kVAR, 254.8 µF, 55.56 → 43.86 A · **6.** 30.00 kVAR, 345.4 µF, 104.17 → 83.33 A; leading PF at light load · **7.** 33.54 kVA, 89.4% · **8.** 6.25 kVAR · **9.** 60.01 Hz; 0.637 A; 0.24 A; 500 Ω · **10.** 62.5% → 91.5%; ≈363 VAR · **11.** F, F, T, F

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 120 V ÷ 30 Ω | **4.000 A** |
| 2 | Current in L branch | I~L~ = E ÷ X~L~ | 120 V ÷ 20 Ω | **6.000 A** |
| 3 | Current in C branch | I~C~ = E ÷ X~C~ | 120 V ÷ 40 Ω | **3.000 A** |
| 4 | Total current | I~T~ = √(I~R~² + (I~L~ − I~C~)²) | √(4.0000² + (6.0000 − 3.0000)²) | **5.000 A** |
| 5 | Impedance | Z = E ÷ I~T~ | 120 V ÷ 5.0000 A | **24.00 Ω** |
| 6 | Power factor | PF = I~R~ ÷ I~T~ | 4.0000 ÷ 5.0000 | **80.00 %** |
| 7 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.8000) | **36.87° lag** |
| 8 | Apparent power | VA = E × I~T~ | 120 V × 5.0000 A | **600.00 VA** |
| 9 | True power | W = E × I~R~ | 120 V × 4.0000 A | **480.00 W** |
| 10 | Net reactive power | VARs = E × (I~L~ − I~C~) | 120 × 3.0000 | **360.00 VAR** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 240 V ÷ 48 Ω | **5.000 A** |
| 2 | Current in L branch | I~L~ = E ÷ X~L~ | 240 V ÷ 60 Ω | **4.000 A** |
| 3 | Current in C branch | I~C~ = E ÷ X~C~ | 240 V ÷ 40 Ω | **6.000 A** |
| 4 | Total current | I~T~ = √(I~R~² + (I~L~ − I~C~)²) | √(5.0000² + (4.0000 − 6.0000)²) | **5.385 A** |
| 5 | Impedance | Z = E ÷ I~T~ | 240 V ÷ 5.3852 A | **44.57 Ω** |
| 6 | Power factor | PF = I~R~ ÷ I~T~ | 5.0000 ÷ 5.3852 | **92.85 %** |
| 7 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.9285) | **21.80° lead** |
| 8 | Apparent power | VA = E × I~T~ | 240 V × 5.3852 A | **1,292.44 VA** |
| 9 | True power | W = E × I~R~ | 240 V × 5.0000 A | **1,200.00 W** |
| 10 | Net reactive power | VARs = E × (I~L~ − I~C~) | 240 × -2.0000 | **480.00 VAR** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 208 V ÷ 52 Ω | **4.000 A** |
| 2 | Current in L branch | I~L~ = E ÷ X~L~ | 208 V ÷ 26 Ω | **8.000 A** |
| 3 | Current in C branch | I~C~ = E ÷ X~C~ | 208 V ÷ 104 Ω | **2.000 A** |
| 4 | Total current | I~T~ = √(I~R~² + (I~L~ − I~C~)²) | √(4.0000² + (8.0000 − 2.0000)²) | **7.211 A** |
| 5 | Impedance | Z = E ÷ I~T~ | 208 V ÷ 7.2111 A | **28.84 Ω** |
| 6 | Power factor | PF = I~R~ ÷ I~T~ | 4.0000 ÷ 7.2111 | **55.47 %** |
| 7 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.5547) | **56.31° lag** |
| 8 | Apparent power | VA = E × I~T~ | 208 V × 7.2111 A | **1,499.91 VA** |
| 9 | True power | W = E × I~R~ | 208 V × 4.0000 A | **832.00 W** |
| 10 | Net reactive power | VARs = E × (I~L~ − I~C~) | 208 × 6.0000 | **1,248.00 VAR** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 480 V ÷ 160 Ω | **3.000 A** |
| 2 | Current in L branch | I~L~ = E ÷ X~L~ | 480 V ÷ 120 Ω | **4.000 A** |
| 3 | Current in C branch | I~C~ = E ÷ X~C~ | 480 V ÷ 120 Ω | **4.000 A** |
| 4 | Total current | I~T~ = √(I~R~² + (I~L~ − I~C~)²) | √(3.0000² + (4.0000 − 4.0000)²) | **3.000 A** |
| 5 | Impedance | Z = E ÷ I~T~ | 480 V ÷ 3.0000 A | **160.00 Ω** |
| 6 | Power factor | PF = I~R~ ÷ I~T~ | 3.0000 ÷ 3.0000 | **100.00 %** |
| 7 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(1.0000) | **0.00°** |
| 8 | Apparent power | VA = E × I~T~ | 480 V × 3.0000 A | **1,440.00 VA** |
| 9 | True power | W = E × I~R~ | 480 V × 3.0000 A | **1,440.00 W** |
| 10 | Net reactive power | VARs = E × (I~L~ − I~C~) | 480 × 0 | **0.00 VAR** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | kVAR before | kW tan θ~1~ | 10 × tan(cos⁻¹ 0.75) | **8.82 kVAR** |
| 2 | kVAR after | kW tan θ~2~ | 10 × tan(cos⁻¹ 0.95) | **3.29 kVAR** |
| 3 | Capacitor kVAR | difference |  | **5.53 kVAR** |
| 4 | Capacitance | VAR ÷ (2πfE²) | 5,532 ÷ (2π × 60 × 240²) | **254.8 µF** |
| 5 | Current before/after | W ÷ (E × PF) |  | **55.56 A → 43.86 A** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | kVAR before | kW tan θ~1~ | 40 × tan(cos⁻¹ 0.8) | **30.00 kVAR** |
| 2 | kVAR after | kW tan θ~2~ | 40 × tan(cos⁻¹ 1.0) | **0.00 kVAR** |
| 3 | Capacitor kVAR | difference |  | **30.00 kVAR** |
| 4 | Capacitance | VAR ÷ (2πfE²) | 30,000 ÷ (2π × 60 × 480²) | **345.4 µF** |
| 5 | Current before/after | W ÷ (E × PF) |  | **104.17 A → 83.33 A** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | kW | kVA × PF | 50 × 0.6 | **30 kW** |
| 2 | kVAR before | √(kVA² − kW²) | √(50² − 30²) | **40 kVAR** |
| 3 | kVAR after | 40 − 25 |  | **15 kVAR** |
| 4 | New kVA | √(30² + 15²) |  | **33.54 kVA** |
| 5 | New PF | 30 ÷ kVA |  | **89.4 % lag** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | kVAR ∝ E² | kVAR~actual~ = kVAR~rated~ × (E~actual~ ÷ E~rated~)² | 25 × (240 ÷ 480)² | **6.25 kVAR** |

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | f~r~ | 1 ÷ (2π√(LC)) |  | **60.01 Hz** |
| 2 | X~L~ = X~C~ | 2πf~r~L |  | **188.51 Ω** |
| 3 | I~L~ (= I~C~) | E ÷ X~L~ |  | **0.637 A** |
| 4 | Line current | I~T~ = I~R~ | 120 ÷ 500 | **0.240 A** |
| 5 | Z | E ÷ I~T~ |  | **500 Ω** |

</div>

<div class="ans"><span class="pn">10.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | PF before | W ÷ (E × I) | 450 ÷ (120 × 6.0) | **62.5 %** |
| 2 | VARs before | √(VA² − W²) | √(720² − 450²) | **562.0 VAR** |
| 3 | PF after | W ÷ (E × I) | 450 ÷ (120 × 4.1) | **91.5 %** |
| 4 | VARs after | √(492² − 450²) |  | **198.9 VAR** |
| 5 | Capacitor VARs | difference |  | **363.1 VAR** |

</div>

<div class="ans"><span class="pn">11.</span>

\(a) **False**: line current is at its *minimum* (Z maximum). (b) **False**: they reduce only the supply current. (c) **True** (NEC 460.9). (d) **False**: they correct displacement PF only and can make harmonics worse.

</div>
