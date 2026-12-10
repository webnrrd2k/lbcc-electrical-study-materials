---
title: "Worksheet 09 — Parallel RL and Parallel RC Circuits"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 6 (10/5): Parallel RL circuits, parallel RC circuits |
| **Read** | Delmar Unit 18 (Resistive-Inductive Parallel Circuits) and Unit 22 (Resistive-Capacitive Parallel Circuits) |
| **Homework** | 212 Parallel RL Practice Problems No. 10; 212 Parallel RC Practice Problems No. 11 |
| **You should be able to** | Solve parallel R-L and R-C circuits using the current triangle; find Z correctly (it is NOT √(R² + X²)); and use conductance, susceptance, and admittance. |

</div>

# 1. The Main Idea

In a parallel circuit **every branch has the same voltage**, so voltage is the reference phasor. Each branch draws its own current:

* the **resistor** current I~R~ = E ÷ R is **in phase** with E;
* the **inductor** current I~L~ = E ÷ X~L~ **lags** E by 90°;
* the **capacitor** current I~C~ = E ÷ X~C~ **leads** E by 90°.

The branch currents are 90° apart, so the total current is their **phasor sum**: the hypotenuse of a **current triangle**.

<div style="text-align:center"><figure style="display:inline-block;width:42.8%;vertical-align:top;margin:0 0.8%"><img src="figures/09_rl.png" style="width:100%"/><figcaption>Parallel RL</figcaption></figure><figure style="display:inline-block;width:42.8%;vertical-align:top;margin:0 0.8%"><img src="figures/09_rc.png" style="width:100%"/><figcaption>Parallel RC</figcaption></figure></div>

<div class="eq">I<sub>T</sub> = √(I<sub>R</sub><sup>2</sup> + I<sub>L</sub><sup>2</sup>) &nbsp; or &nbsp; I<sub>T</sub> = √(I<sub>R</sub><sup>2</sup> + I<sub>C</sub><sup>2</sup>) &nbsp;&nbsp;&nbsp;&nbsp; Z = E ÷ I<sub>T</sub></div>

<div style="text-align:center"><figure style="display:inline-block;width:38.0%;vertical-align:top;margin:0 0.8%"><img src="figures/09_itri_l.png" style="width:100%"/><figcaption></figcaption></figure><figure style="display:inline-block;width:38.0%;vertical-align:top;margin:0 0.8%"><img src="figures/09_itri_c.png" style="width:100%"/><figcaption></figcaption></figure></div>

# 2. The Math

| Quantity | Parallel RL | Parallel RC |
|---|---|---|
| Branch currents | I~R~ = E ÷ R; I~L~ = E ÷ X~L~ | I~R~ = E ÷ R; I~C~ = E ÷ X~C~ |
| Total current | I~T~ = √(I~R~^2^ + I~L~^2^) | I~T~ = √(I~R~^2^ + I~C~^2^) |
| Impedance | Z = E ÷ I~T~ = (R × X~L~) ÷ √(R^2^ + X~L~^2^) | Z = E ÷ I~T~ = (R × X~C~) ÷ √(R^2^ + X~C~^2^) |
| Power factor | PF = I~R~ ÷ I~T~ = Z ÷ R = W ÷ VA | same |
| Angle | θ = cos^−1^(PF) = tan^−1^(I~L~ ÷ I~R~), current **lags** | θ = tan^−1^(I~C~ ÷ I~R~), current **leads** |
| Powers | W = E × I~R~; VARs = E × I~L~; VA = E × I~T~ | W = E × I~R~; VARs = E × I~C~; VA = E × I~T~ |

**Admittance method (optional but powerful).** Conductance G = 1/R, susceptance B = 1/X, admittance Y = 1/Z, all in siemens (S). Parallel admittances **add like series impedances**: Y = √(G^2^ + B^2^), and Z = 1/Y. In complex form Y = G − jB~L~ (inductive) or Y = G + jB~C~ (capacitive).

**Phasor product-over-sum (two branches):** Z = (Z~1~ × Z~2~) ÷ (Z~1~ + Z~2~). Multiply and divide in polar form, add in rectangular. Example: R = 30 Ω ∥ jX~L~ = j40 Ω gives (30∠0° × 40∠90°) ÷ (30 + j40) = 1200∠90° ÷ 50∠53.13° = **24∠36.87° Ω**.

# 3. Going Deeper

**The big trap: Z ≠ √(R^2^ + X^2^) in parallel.** That formula is for *series* circuits only. For R = 30 Ω in parallel with X~L~ = 40 Ω, the parallel impedance is 24 Ω, *smaller than either branch*, just as two parallel resistors give a total smaller than the smaller one. The safest method is always: **find each branch current, combine them with the triangle, then Z = E ÷ I~T~.**

**The triangles flip their role.** In series circuits the *voltage* triangle carries the angle. In parallel circuits it is the *current* triangle. The impedance "triangle" for a parallel circuit is really the admittance triangle (G, B, Y).

**PF behaves the opposite way.** In a series RL circuit, *more* R gives a better PF. In a parallel RL circuit, *more* R gives a *larger* resistive current and therefore a better PF too, but the PF formula becomes Z ÷ R (not R ÷ Z). Example: Z = 24 Ω and R = 30 Ω give PF = 0.80.

**This is how buildings are wired.** Every load on a branch circuit or feeder is in parallel. Lights (resistive), motors (RL), and capacitors (RC) all see the same voltage, and their currents add as phasors in the feeder. That is why a feeder's current can be *less* than the arithmetic sum of its load currents.

# 4. Key Supporting Ideas

* Branch currents are independent: changing one branch doesn't change another branch's current (with an ideal source).
* In parallel RL, the *smaller* of R or X~L~ carries the larger current and dominates the angle.
* A real coil (R and L in series) placed in parallel with other loads is a **series-parallel** circuit. Solve the coil branch first as a series RL (Worksheet 06), then combine the currents as phasors.
* Total true power = sum of the branch watts. Total VARs = sum of the branch VARs (L positive, C negative).

# 5. Worked Examples

<div class="keep">

**Example A — Parallel RL: E = 120 V, R = 30 Ω, X~L~ = 40 Ω**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 120 V ÷ 30 Ω | **4.000 A** |
| 2 | Current in L branch | I~L~ = E ÷ X~L~ | 120 V ÷ 40 Ω | **3.000 A** |
| 3 | Total current | I~T~ = √(I~R~² + I~L~²) | √(4.0000² + 3.0000²) | **5.000 A** |
| 4 | Impedance | Z = E ÷ I~T~ | 120 V ÷ 5.0000 A | **24.00 Ω** |
| 5 | Power factor | PF = I~R~ ÷ I~T~ | 4.0000 ÷ 5.0000 | **80.00 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.8000) | **36.87° lag** |
| 7 | Apparent power | VA = E × I~T~ | 120 V × 5.0000 A | **600.00 VA** |
| 8 | True power | W = E × I~R~ | 120 V × 4.0000 A | **480.00 W** |
| 9 | Reactive power | VARs~L~ = E × I~L~ | 120 × 3.0000 | **360.00 VAR** |

*Z = 24 Ω is less than both 30 Ω and 40 Ω. The series formula √(30² + 40²) = 50 Ω would be WRONG.*

</div>

<div class="keep">

**Example B — Parallel RC: E = 240 V, R = 48 Ω, X~C~ = 36 Ω**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 240 V ÷ 48 Ω | **5.000 A** |
| 2 | Current in C branch | I~C~ = E ÷ X~C~ | 240 V ÷ 36 Ω | **6.667 A** |
| 3 | Total current | I~T~ = √(I~R~² + I~C~²) | √(5.0000² + 6.6667²) | **8.333 A** |
| 4 | Impedance | Z = E ÷ I~T~ | 240 V ÷ 8.3333 A | **28.80 Ω** |
| 5 | Power factor | PF = I~R~ ÷ I~T~ | 5.0000 ÷ 8.3333 | **60.00 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.6000) | **53.13° lead** |
| 7 | Apparent power | VA = E × I~T~ | 240 V × 8.3333 A | **2,000.00 VA** |
| 8 | True power | W = E × I~R~ | 240 V × 5.0000 A | **1,200.00 W** |
| 9 | Reactive power | VARs~C~ = E × I~C~ | 240 × 6.6667 | **1,600.00 VAR** |

</div>

<div class="keep">

**Example C — Example A by admittance**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Conductance | G = 1 ÷ R | 1 ÷ 30 Ω | **33.333 mS** |
| 2 | Inductive susceptance | B~L~ = 1 ÷ X~L~ | 1 ÷ 40 Ω | **25.000 mS** |
| 3 | Admittance | Y = √(G² + B²) | √(33.333² + 25.000²) mS | **41.667 mS** |
| 4 | Impedance | Z = 1 ÷ Y | 1 ÷ 0.041667 S | **24.00 Ω** |
| 5 | Angle | θ = tan⁻¹(B ÷ G) | tan⁻¹(25 ÷ 33.33) | **36.87° lag** |

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Parallel paths keep things alive**

* Opening **one branch** does not de-energize the others. Lockout must be at the **source**, and you must test every conductor.
* **Multiple sources and backfeed:** generators, UPSs, PV inverters, and even a large motor coasting down can feed a parallel bus after the utility breaker opens. Test before touch on every source side.
* **Capacitor branches in parallel with motors:** if the capacitor is connected on the load side of the motor starter and sized above the motor's no-load magnetizing kVAR, the coasting motor can **self-excite**, producing dangerous overvoltage after the starter opens. That is why NEC 460.9 and motor makers limit capacitor size.
:::

# 7. Exceptions to the Rule

* **Ideal-source assumption.** Branch currents are independent only if the source voltage is stiff. On a weak source, a large motor starting in one branch dips the voltage for every branch (lights flicker).
* **Real inductors** have series resistance, so a "parallel RL" circuit built from a real coil is actually series-parallel. If the coil's Q is high (≥ 10), treating it as pure L is usually close enough.
* If R is open (removed), the circuit is purely reactive: PF = 0 and Z = X.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* **Z = √(R^2^ + X^2^) for a parallel circuit.** Wrong. Use Z = E ÷ I~T~ or the product-over-sum.
* **PF = R ÷ Z in parallel.** Wrong. Use **PF = Z ÷ R** (or I~R~ ÷ I~T~).
* Adding branch currents arithmetically (4 A + 3 A = 7 A instead of 5 A).
* Forgetting that capacitor current **leads** and inductor current **lags**: their triangles point opposite ways.
* Expecting I~T~ to be larger than every branch. It is larger than each branch, but less than their arithmetic sum.
:::

# 9. Easily Overlooked Points

* Watts come only from resistive branches: W = E × I~R~ (or ΣE^2^/R).
* The combined Z of a parallel RL is **smaller than the smallest** branch opposition, and its angle lies between 0° and 90°.
* A clamp meter on the feeder reads I~T~ (the phasor sum). A clamp on each branch reads the branch currents. Their arithmetic sum will be larger than the feeder reading, and that is normal.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC 220 (load calculations):** loads in parallel on a feeder are summed in **VA**. The NEC uses arithmetic VA addition as a conservative simplification, which is safe because the true phasor sum is never larger.
* **NEC 460.9:** capacitors on the load side of a motor controller; overload relay adjustment; the self-excitation concern.
* **NEC 430.24:** conductors supplying several motors are sized at 125% of the largest motor's FLC plus the sum of the others (arithmetic, again conservative).
* **NFPA 70E Article 120:** verify absence of voltage on **all** sources, including backfeed.
:::

<div class="pagebreak"></div>

# Practice Problems

For RL answers the current lags; for RC answers it leads.

<div class="prob"><span class="pn">1.</span> **Parallel RL:** E = 120 V, R = 20 Ω, X~L~ = 15 Ω. Find I~R~, I~L~, I~T~, Z, PF, θ, VA, W, and VARs.</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">2.</span> **Parallel RL:** E = 240 V, R = 60 Ω, X~L~ = 80 Ω. Find I~R~, I~L~, I~T~, Z, PF, θ, VA, W, and VARs.</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">3.</span> **Parallel RL:** E = 208 V, R = 26 Ω, X~L~ = 13 Ω. Find I~R~, I~L~, I~T~, Z, PF, θ, VA, W, and VARs.</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">4.</span> **Parallel RL:** E = 24 V, R = 1.2 kΩ, X~L~ = 1.8 kΩ. Find I~R~, I~L~, I~T~, Z, PF, θ, VA, W, and VARs.</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">5.</span> **Parallel RC:** E = 120 V, R = 40 Ω, X~C~ = 30 Ω. Find I~R~, I~C~, I~T~, Z, PF, θ, VA, W, and VARs.</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">6.</span> **Parallel RC:** E = 480 V, R = 96 Ω, X~C~ = 64 Ω. Find I~R~, I~C~, I~T~, Z, PF, θ, VA, W, and VARs.</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">7.</span> **Parallel RC:** E = 50 V, R = 2.2 kΩ, X~C~ = 1.5 kΩ. Find I~R~, I~C~, I~T~, Z, PF, θ, VA, W, and VARs.</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">8.</span> A 25 Ω resistor and a 40 µF capacitor are in parallel on 120 V, 60 Hz. Find X~C~, I~R~, I~C~, I~T~, Z, and PF.</div>

<div style="height:1.2in"></div>

<div class="prob"><span class="pn">9.</span> Use the phasor product-over-sum to find Z for R = 30 Ω in parallel with X~L~ = 40 Ω. Confirm it with Example A.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">10.</span> A student solves a parallel circuit with R = 60 Ω and X~L~ = 80 Ω and reports Z = 100 Ω and PF = 60%. Find the errors and give the correct answers (E = 240 V).</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">11.</span> A 120 V circuit supplies a 1,200 W heater and a motor that draws 8 A at 0.5 PF lagging. Find the total current. (Hint: split the motor current into its in-phase and 90° parts.)</div>

<div style="height:1.1in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** I~R~ = 6.000 A, I~L~ = 8.000 A, I~T~ = 10.000 A, Z = 12.00 Ω, PF = 60.00%, θ = 53.13°, 1,200.00 VA, 720.00 W, 960.00 VAR lag · **2.** I~R~ = 4.000 A, I~L~ = 3.000 A, I~T~ = 5.000 A, Z = 48.00 Ω, PF = 80.00%, θ = 36.87°, 1,200.00 VA, 960.00 W, 720.00 VAR lag · **3.** I~R~ = 8.000 A, I~L~ = 16.000 A, I~T~ = 17.889 A, Z = 11.63 Ω, PF = 44.72%, θ = 63.43°, 3,720.82 VA, 1,664.00 W, 3,328.00 VAR lag · **4.** I~R~ = 20.00 mA, I~L~ = 13.33 mA, I~T~ = 24.04 mA, Z = 998.46 Ω, PF = 83.21%, θ = 33.69°, 0.58 VA, 0.48 W, 0.32 VAR lag · **5.** I~R~ = 3.000 A, I~C~ = 4.000 A, I~T~ = 5.000 A, Z = 24.00 Ω, PF = 60.00%, θ = 53.13°, 600.00 VA, 360.00 W, 480.00 VAR lead · **6.** I~R~ = 5.000 A, I~C~ = 7.500 A, I~T~ = 9.014 A, Z = 53.25 Ω, PF = 55.47%, θ = 56.31°, 4,326.66 VA, 2,400.00 W, 3,600.00 VAR lead · **7.** I~R~ = 22.73 mA, I~C~ = 33.33 mA, I~T~ = 40.34 mA, Z = 1,239.34 Ω, PF = 56.33%, θ = 55.71°, 2.02 VA, 1.14 W, 1.67 VAR lead · **8.** X~C~ = 66.31 Ω; I~R~ = 4.800 A, I~C~ = 1.810 A, I~T~ = 5.130 A, Z = 23.39 Ω, PF = 93.57%, θ = 20.66°, 615.57 VA, 576.00 W, 217.15 VAR · **9.** 24.00 ∠ 36.87° Ω (matches 24 Ω, 80% PF) · **10.** Z = 48 Ω, PF = 80% · **11.** 15.62 A (not 18 A)

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 120 V ÷ 20 Ω | **6.000 A** |
| 2 | Current in L branch | I~L~ = E ÷ X~L~ | 120 V ÷ 15 Ω | **8.000 A** |
| 3 | Total current | I~T~ = √(I~R~² + I~L~²) | √(6.0000² + 8.0000²) | **10.000 A** |
| 4 | Impedance | Z = E ÷ I~T~ | 120 V ÷ 10.000 A | **12.00 Ω** |
| 5 | Power factor | PF = I~R~ ÷ I~T~ | 6.0000 ÷ 10.000 | **60.00 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.6000) | **53.13° lag** |
| 7 | Apparent power | VA = E × I~T~ | 120 V × 10.000 A | **1,200.00 VA** |
| 8 | True power | W = E × I~R~ | 120 V × 6.0000 A | **720.00 W** |
| 9 | Reactive power | VARs~L~ = E × I~L~ | 120 × 8.0000 | **960.00 VAR** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 240 V ÷ 60 Ω | **4.000 A** |
| 2 | Current in L branch | I~L~ = E ÷ X~L~ | 240 V ÷ 80 Ω | **3.000 A** |
| 3 | Total current | I~T~ = √(I~R~² + I~L~²) | √(4.0000² + 3.0000²) | **5.000 A** |
| 4 | Impedance | Z = E ÷ I~T~ | 240 V ÷ 5.0000 A | **48.00 Ω** |
| 5 | Power factor | PF = I~R~ ÷ I~T~ | 4.0000 ÷ 5.0000 | **80.00 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.8000) | **36.87° lag** |
| 7 | Apparent power | VA = E × I~T~ | 240 V × 5.0000 A | **1,200.00 VA** |
| 8 | True power | W = E × I~R~ | 240 V × 4.0000 A | **960.00 W** |
| 9 | Reactive power | VARs~L~ = E × I~L~ | 240 × 3.0000 | **720.00 VAR** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 208 V ÷ 26 Ω | **8.000 A** |
| 2 | Current in L branch | I~L~ = E ÷ X~L~ | 208 V ÷ 13 Ω | **16.000 A** |
| 3 | Total current | I~T~ = √(I~R~² + I~L~²) | √(8.0000² + 16.000²) | **17.889 A** |
| 4 | Impedance | Z = E ÷ I~T~ | 208 V ÷ 17.889 A | **11.63 Ω** |
| 5 | Power factor | PF = I~R~ ÷ I~T~ | 8.0000 ÷ 17.889 | **44.72 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.4472) | **63.43° lag** |
| 7 | Apparent power | VA = E × I~T~ | 208 V × 17.889 A | **3,720.82 VA** |
| 8 | True power | W = E × I~R~ | 208 V × 8.0000 A | **1,664.00 W** |
| 9 | Reactive power | VARs~L~ = E × I~L~ | 208 × 16.000 | **3,328.00 VAR** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 24 V ÷ 1,200 Ω | **20.00 mA** |
| 2 | Current in L branch | I~L~ = E ÷ X~L~ | 24 V ÷ 1,800 Ω | **13.33 mA** |
| 3 | Total current | I~T~ = √(I~R~² + I~L~²) | √(0.020000² + 0.013333²) | **24.04 mA** |
| 4 | Impedance | Z = E ÷ I~T~ | 24 V ÷ 0.024037 A | **998.46 Ω** |
| 5 | Power factor | PF = I~R~ ÷ I~T~ | 0.020000 ÷ 0.024037 | **83.21 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.8321) | **33.69° lag** |
| 7 | Apparent power | VA = E × I~T~ | 24 V × 0.024037 A | **0.58 VA** |
| 8 | True power | W = E × I~R~ | 24 V × 0.020000 A | **0.48 W** |
| 9 | Reactive power | VARs~L~ = E × I~L~ | 24 × 0.013333 | **0.32 VAR** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 120 V ÷ 40 Ω | **3.000 A** |
| 2 | Current in C branch | I~C~ = E ÷ X~C~ | 120 V ÷ 30 Ω | **4.000 A** |
| 3 | Total current | I~T~ = √(I~R~² + I~C~²) | √(3.0000² + 4.0000²) | **5.000 A** |
| 4 | Impedance | Z = E ÷ I~T~ | 120 V ÷ 5.0000 A | **24.00 Ω** |
| 5 | Power factor | PF = I~R~ ÷ I~T~ | 3.0000 ÷ 5.0000 | **60.00 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.6000) | **53.13° lead** |
| 7 | Apparent power | VA = E × I~T~ | 120 V × 5.0000 A | **600.00 VA** |
| 8 | True power | W = E × I~R~ | 120 V × 3.0000 A | **360.00 W** |
| 9 | Reactive power | VARs~C~ = E × I~C~ | 120 × 4.0000 | **480.00 VAR** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 480 V ÷ 96 Ω | **5.000 A** |
| 2 | Current in C branch | I~C~ = E ÷ X~C~ | 480 V ÷ 64 Ω | **7.500 A** |
| 3 | Total current | I~T~ = √(I~R~² + I~C~²) | √(5.0000² + 7.5000²) | **9.014 A** |
| 4 | Impedance | Z = E ÷ I~T~ | 480 V ÷ 9.0139 A | **53.25 Ω** |
| 5 | Power factor | PF = I~R~ ÷ I~T~ | 5.0000 ÷ 9.0139 | **55.47 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.5547) | **56.31° lead** |
| 7 | Apparent power | VA = E × I~T~ | 480 V × 9.0139 A | **4,326.66 VA** |
| 8 | True power | W = E × I~R~ | 480 V × 5.0000 A | **2,400.00 W** |
| 9 | Reactive power | VARs~C~ = E × I~C~ | 480 × 7.5000 | **3,600.00 VAR** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Current in R branch | I~R~ = E ÷ R | 50 V ÷ 2,200 Ω | **22.73 mA** |
| 2 | Current in C branch | I~C~ = E ÷ X~C~ | 50 V ÷ 1,500 Ω | **33.33 mA** |
| 3 | Total current | I~T~ = √(I~R~² + I~C~²) | √(0.022727² + 0.033333²) | **40.34 mA** |
| 4 | Impedance | Z = E ÷ I~T~ | 50 V ÷ 0.040344 A | **1,239.34 Ω** |
| 5 | Power factor | PF = I~R~ ÷ I~T~ | 0.022727 ÷ 0.040344 | **56.33 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.5633) | **55.71° lead** |
| 7 | Apparent power | VA = E × I~T~ | 50 V × 0.040344 A | **2.02 VA** |
| 8 | True power | W = E × I~R~ | 50 V × 0.022727 A | **1.14 W** |
| 9 | Reactive power | VARs~C~ = E × I~C~ | 50 × 0.033333 | **1.67 VAR** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 0 | X~C~ | 1 ÷ (2πfC) | 1 ÷ (2π × 60 × 40 µF) | **66.31 Ω** |
| 1 | Current in R branch | I~R~ = E ÷ R | 120 V ÷ 25 Ω | **4.800 A** |
| 2 | Current in C branch | I~C~ = E ÷ X~C~ | 120 V ÷ 66.315 Ω | **1.810 A** |
| 3 | Total current | I~T~ = √(I~R~² + I~C~²) | √(4.8000² + 1.8096²) | **5.130 A** |
| 4 | Impedance | Z = E ÷ I~T~ | 120 V ÷ 5.1298 A | **23.39 Ω** |
| 5 | Power factor | PF = I~R~ ÷ I~T~ | 4.8000 ÷ 5.1298 | **93.57 %** |

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Product | Z~1~ × Z~2~ | 30∠0° × 40∠90° | **1,200∠90°** |
| 2 | Sum | Z~1~ + Z~2~ | 30 + j40 | **50∠53.13°** |
| 3 | Divide | product ÷ sum | 1,200∠90° ÷ 50∠53.13° | **24.00 ∠ 36.87° Ω** |

</div>

<div class="ans"><span class="pn">10.</span>

The student used the **series** formulas. Correct method: I~R~ = 240/60 = 4 A, I~L~ = 240/80 = 3 A, I~T~ = √(4² + 3²) = 5 A, **Z = 240/5 = 48 Ω**, **PF = I~R~/I~T~ = 4/5 = 80%** (lagging). Check: PF = Z ÷ R = 48 ÷ 60 = 0.80 ✓.

</div>

<div class="ans"><span class="pn">11.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Heater current | I = W ÷ E | 1200 ÷ 120 | **10.00 A** |
| 2 | Motor in-phase part | I × PF | 8 × 0.5 | **4.00 A** |
| 3 | Motor reactive part | I × sin θ | 8 × 0.866 | **6.93 A** |
| 4 | Total current | √((10 + 4)² + 6.928²) |  | **15.62 A** |
| 5 | Total PF | 14 ÷ I~T~ |  | **89.6 % lag** |

</div>
