---
title: "Worksheet 12 — Three-Phase Wye and Delta Systems"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Labs 5–7 (October); supports transformer weeks 13–14 |
| **Read** | Delmar Unit 26 (Three-Phase Circuits); Unit 28 (Three-Phase Transformers) for connections |
| **Labs** | Lab 5: Three-Phase Wye System; Lab 6: Three-Phase Delta System; Lab 7: Three-Phase Circuit Calculations |
| **You should be able to** | Use the √3 relationships for wye and delta; calculate three-phase power; find wye neutral current for unbalanced loads; and recognize high-leg, harmonic-neutral, and phase-loss hazards. |

</div>

# 1. The Main Idea

A three-phase generator has three windings spaced 120° apart around its stator, so it produces **three sine waves 120° apart**. Compared with single-phase, three-phase delivers **constant (non-pulsing) total power**, produces a **rotating magnetic field** that starts motors without any help, and moves the same power with about **75% of the copper**. Nearly all generation, transmission, and industrial distribution is three-phase.

<figure><img src="figures/12_waves.png" style="width:80%"/><figcaption></figcaption></figure>

The three windings (or loads) can be connected two ways:

<figure><img src="figures/12_wye_delta.png" style="width:85%"/><figcaption>Wye: windings meet at a common neutral point. Delta: windings form a closed triangle.</figcaption></figure>

* **Wye (Y, star):** one end of each winding goes to a common point, the **neutral**. The **line** voltage (between two lines) is √3 times the **phase** voltage (line to neutral). Example: 208Y/120 V and 480Y/277 V.
* **Delta (Δ):** windings connected end to end in a loop. The line voltage equals the phase voltage, but each **line** current is √3 times the **phase** (winding) current. Example: 240 V or 480 V delta.

# 2. The Math

| Quantity | Wye | Delta |
|---|---|---|
| Line voltage | **E~L~ = √3 × E~ph~** (1.732) | E~L~ = E~ph~ |
| Line current | I~L~ = I~ph~ | **I~L~ = √3 × I~ph~** |
| Phase voltage | E~ph~ = E~L~ ÷ √3 | E~ph~ = E~L~ |
| Phase current | I~ph~ = I~L~ | I~ph~ = I~L~ ÷ √3 |
| Neutral current (balanced) | 0 | (no neutral) |

**Three-phase power (balanced, either connection):**

<div class="eq">VA = √3 × E<sub>L</sub> × I<sub>L</sub> &nbsp;&nbsp;&nbsp; W = √3 × E<sub>L</sub> × I<sub>L</sub> × PF &nbsp;&nbsp;&nbsp; VAR = √3 × E<sub>L</sub> × I<sub>L</sub> × sin θ</div>

Equivalent per-phase form: VA = 3 × E~ph~ × I~ph~. **Line current from power:** I~L~ = VA ÷ (√3 × E~L~) = W ÷ (√3 × E~L~ × PF).

**Unbalanced wye neutral current:** I~N~ = **I**~A~ + **I**~B~ + **I**~C~ (phasor sum). For resistive loads on a 120°-apart system:

<div class="eq">I<sub>N</sub> = √(I<sub>A</sub><sup>2</sup> + I<sub>B</sub><sup>2</sup> + I<sub>C</sub><sup>2</sup> − I<sub>A</sub>I<sub>B</sub> − I<sub>B</sub>I<sub>C</sub> − I<sub>C</sub>I<sub>A</sub>)</div>

**Balanced delta-to-wye load conversion:** Z~Y~ = Z~Δ~ ÷ 3, and Z~Δ~ = 3 × Z~Y~.

# 3. Going Deeper

<figure><img src="figures/12_phasors.png" style="width:42%"/><figcaption>Why √3: the line voltage is the phasor difference of two phase voltages 120° apart.</figcaption></figure>

**Where √3 comes from.** In a wye, the voltage between lines A and B is **E**~AN~ − **E**~BN~. Two phasors of length 1 that are 120° apart have a difference of length 2 × cos 30° = √3 = 1.732. The same geometry makes delta line currents √3 times the phase currents, because each line current is the difference of two winding currents. So 120 V × 1.732 = 208 V, and 277 V × 1.732 = 480 V.

**Why balanced neutral current is zero.** Three equal currents 120° apart sum to zero at every instant (draw them tip to tail and they close into a triangle). Unbalance leaves a residue that returns on the neutral.

**Triplen harmonics break the rule.** Electronic loads draw current pulses rich in the **3rd harmonic** (180 Hz) and other triplens (9th, 15th, …). For the 3rd harmonic, the three phase shifts of 120° become 360°: all three are **in phase**, so they **add** in the neutral instead of cancelling. A 208Y/120 V panel full of computers can have neutral current up to about 1.7 × phase current, with *balanced* loads. This is why NEC 310.15(E)(3) counts the neutral as current-carrying, and why "oversized neutral" panels and K-rated transformers exist (Worksheet 18).

# 4. Key Supporting Ideas

* **Phase sequence (rotation):** A-B-C vs. A-C-B. Swapping any two lines reverses a three-phase motor. Check with a phase-rotation meter before connecting a motor.
* **Common systems:** 208Y/120 V (commercial); 480Y/277 V (industrial and commercial lighting); 240 V Δ with a 120/240 V high leg; 480 V Δ (ungrounded or corner-grounded); 4,160 V and up for medium voltage.
* **Color conventions** (not NEC-mandated except the high leg and neutral; NEC 210.5(C) requires a posted identification scheme): 208/120: black, red, blue. 480/277: brown, orange, yellow. Neutral: white (120) or gray (277). High leg: **orange** (NEC 110.15).
* **Power is the same per phase in balanced systems,** so solve one phase and multiply by 3.

# 5. Worked Examples

<div class="keep">

**Example A — Balanced wye load: three 12 Ω heaters in wye on 208 V, 3Φ**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Phase voltage | E~ph~ = E~L~ ÷ √3 | 208 ÷ 1.732 | **120.09 V** |
| 2 | Phase current (each 12 Ω) | I~ph~ = E~ph~ ÷ R | 120.09 ÷ 12 | **10.01 A** |
| 3 | Line current | I~L~ = I~ph~ (wye) |  | **10.01 A** |
| 4 | Total power | W = √3 E~L~ I~L~ PF | 1.732 × 208 × 10.01 × 1 | **3,605 W** |
| 5 | Check: per phase × 3 | 3 × I²R | 3 × 10.01² × 12 | **3,605 W** |

</div>

<div class="keep">

**Example B — Same three 12 Ω heaters reconnected in delta on 208 V**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Phase voltage | E~ph~ = E~L~ (delta) |  | **208 V** |
| 2 | Phase current | I~ph~ = E~ph~ ÷ R | 208 ÷ 12 | **17.33 A** |
| 3 | Line current | I~L~ = √3 × I~ph~ | 1.732 × 17.33 | **30.02 A** |
| 4 | Total power | W = √3 E~L~ I~L~ | 1.732 × 208 × 30.02 | **10,816 W** |

*Delta gives 3× the power of wye with the same resistors (each gets √3 times the voltage, and P ∝ E²).*

</div>

<div class="keep">

**Example C — Unbalanced 208Y/120 V lighting: 20 A, 12 A, and 8 A (resistive)**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Phasor sum | I~N~ = I~A~∠0° + I~B~∠−120° + I~C~∠120° | 20∠0° + 12∠−120° + 8∠120° | **10.58 ∠ -19.11°** |
| 2 | Shortcut formula | √(ΣI² − I~A~I~B~ − I~B~I~C~ − I~C~I~A~) | √(400 + 144 + 64 − 240 − 96 − 160) | **10.58 A** |

</div>

<div class="keep">

**Example D — A 50 kW, 0.85 PF load on 480 V, 3Φ**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Line current | I~L~ = W ÷ (√3 E~L~ PF) | 50,000 ÷ (1.732 × 480 × 0.85) | **70.75 A** |
| 2 | kVA | kVA = √3 E~L~ I~L~ ÷ 1000 | 1.732 × 480 × 70.75 ÷ 1000 | **58.82 kVA** |
| 3 | kVAR | √(kVA² − kW²) | √(58.82² − 50²) | **30.99 kVAR** |

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Three-phase hazards**

* **High-leg (wild-leg) delta:** on a 120/240 V four-wire delta, the "B" phase measures **208 V to neutral**. It must be marked **orange** (NEC 110.15) and placed in the **B (center) position** of panelboards (NEC 408.3(E)). A 120 V load on it is destroyed.
* **Phase loss (single-phasing):** a blown fuse or open conductor leaves a three-phase motor running on two lines. Its current rises sharply and it overheats or won't restart. Overload relays in all three phases (NEC 430.37) and phase-loss monitors protect against this.
* **Neutral overheating from triplen harmonics** in 208Y/120 and 480Y/277 systems, even with balanced phase currents.
* **Ungrounded delta systems:** the first ground fault doesn't trip anything; a second fault on another phase is a line-to-line short. Ground detectors are required (NEC 250.21(B)).
* **Wrong rotation:** pumps, fans, and conveyors run backward, which can cause mechanical damage and injury. Verify rotation before coupling loads.
* **Arc flash** energy on 480 V three-phase gear is high. Read the label (NEC 110.16) and wear PPE per NFPA 70E.
:::

# 7. Exceptions to the Rule

* **√3 rules assume a balanced, symmetrical system.** With unbalanced loads, solve each phase separately and add the currents as phasors.
* **I~N~ = 0 only for balanced *linear* loads.** Triplen harmonics add in the neutral.
* **Open delta (V-V)** uses two transformers to supply three-phase at 57.7% of the three-transformer bank's capacity (Worksheet 18).
* **Corner-grounded delta:** one phase is intentionally grounded (identified like a neutral, white or gray). It is not a neutral, and its overcurrent rules differ (NEC 240.22, 430.36).

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* Using √3 on single-phase 120/240 V. The single-phase line-to-line voltage is 2 × 120 = 240 V.
* Putting √3 on the wrong side: in **wye** it's the **voltage**; in **delta** it's the **current**.
* Writing 3 × E~L~ × I~L~ for three-phase power. It is √3 × E~L~ × I~L~, or 3 × E~ph~ × I~ph~.
* Adding unbalanced wye currents arithmetically to get the neutral current.
* Using "220/440." Nominal voltages are 120/240, 208, 480 (NEC 220.5(A)).
:::

# 9. Easily Overlooked Points

* **Slash-rated breakers** (e.g., 480Y/277 V) may be used **only on solidly grounded wye** systems, not on corner-grounded or ungrounded delta (NEC 240.85).
* Two hots plus a neutral from a 208Y/120 V system (a common "single-phase 208 V" apartment service) have a neutral current that is not zero even when balanced (Worksheet 11, exception).
* Delta windings can circulate triplen-harmonic currents internally. This traps them, but it heats the transformer.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC 110.15:** high-leg marking (orange). **NEC 408.3(E)(1):** phase arrangement A, B, C (front to back, top to bottom, left to right); high leg in the B position.
* **NEC 210.5(C) and 215.12(C):** identification of ungrounded conductors (posted color scheme).
* **NEC 250.20(B), 250.21(B):** which systems must be grounded; ground detectors on ungrounded systems.
* **NEC 310.15(E)(3):** neutral counted as current-carrying in 4-wire wye circuits with major nonlinear loads.
* **NEC 240.85:** slash ratings. **NEC 430.37:** overload units in all three phases.
* **NEC 220.5(A):** nominal voltages. **NFPA 70E:** arc flash.
* **Vendor tools:** phase-rotation testers (Fluke 9040, Klein, Amprobe) and three-phase power-quality analyzers.
:::

<div class="pagebreak"></div>

# Practice Problems

Balanced loads unless stated. Use 1.732 for √3 (or the √ key).

<div class="prob"><span class="pn">1.</span> A 480Y/277 V system: find the phase voltage. A 208Y/120 V system: verify the line voltage from the phase voltage.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">2.</span> Three 20 Ω resistors are connected in **wye** to 480 V, 3Φ. Find E~ph~, I~ph~, I~L~, and total power.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">3.</span> The same three 20 Ω resistors are connected in **delta** to 480 V, 3Φ. Find I~ph~, I~L~, and total power. Compare with problem 2.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">4.</span> A 3Φ, 208 V motor draws 42 A at 0.82 PF. Find kVA, kW, and kVAR.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">5.</span> A 75 kVA three-phase transformer supplies 480 V. What is its full-load line current? At 208 V?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">6.</span> Find the neutral current on a 208Y/120 V system with resistive line-to-neutral loads of (a) 15, 15, 15 A (b) 30, 20, 10 A (c) 25, 0, 25 A.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">7.</span> A delta-connected motor winding carries 17.3 A per phase. What will a clamp-on ammeter read on each line?</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">8.</span> On a 120/240 V four-wire delta service, what is the voltage from the high leg to neutral? What color must it be, and where must it land in the panel?</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">9.</span> A balanced delta load has Z = 30 + j18 Ω per phase. Find the equivalent wye impedance per phase. If the line voltage is 480 V, find the line current.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">10.</span> A 208Y/120 V panel serves only computers, with balanced 40 A phase currents. The neutral measures 62 A. Explain how that is possible and what the NEC requires because of it.</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">11.</span> A three-phase pump motor is wired, and the pump runs backward. What is the fix? What should have been done first?</div>

<div style="height:0.5in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** 277.13 V; 207.85 V · **2.** 277.13 V, 13.86 A, 13.86 A, 11.52 kW · **3.** 24 A, 41.57 A, 34.56 kW (3× wye) · **4.** 15.13 kVA, 12.41 kW, 8.66 kVAR · **5.** 90.21 A; 208.18 A · **6.** 0.00 A; 17.32 A; 25.00 A · **7.** 30.0 A · **8.** ≈208 V; orange (110.15); B-phase position (408.3(E)) · **9.** 10 + j6 Ω; 23.76 A · **10.** Triplen harmonics add in the neutral · **11.** Swap any two lines

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | 480Y/277 phase voltage | E~ph~ = E~L~ ÷ √3 | 480 ÷ 1.732 | **277.13 V** |
| 2 | 208Y/120 line voltage | E~L~ = √3 × E~ph~ | 1.732 × 120 | **207.85 V** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | E~ph~ | E~L~ ÷ √3 | 480 ÷ 1.732 | **277.13 V** |
| 2 | I~ph~ = I~L~ | E~ph~ ÷ R | 277.13 ÷ 20 | **13.86 A** |
| 3 | Power | √3 E~L~ I~L~ | 1.732 × 480 × 13.86 | **11,520 W** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | I~ph~ | E~L~ ÷ R | 480 ÷ 20 | **24.00 A** |
| 2 | I~L~ | √3 × I~ph~ | 1.732 × 24 | **41.57 A** |
| 3 | Power | 3 × E~ph~ × I~ph~ | 3 × 480 × 24 | **34,560 W** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | kVA | √3 E~L~ I~L~ ÷ 1000 | 1.732 × 208 × 42 ÷ 1000 | **15.13 kVA** |
| 2 | kW | kVA × PF | 15.13 × 0.82 | **12.41 kW** |
| 3 | kVAR | kVA × sin θ | × sin(cos⁻¹ 0.82) | **8.66 kVAR** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | 480 V | I = VA ÷ (√3 E~L~) | 75,000 ÷ (1.732 × 480) | **90.21 A** |
| 2 | 208 V | I = VA ÷ (√3 E~L~) | 75,000 ÷ (1.732 × 208) | **208.18 A** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | 15, 15, 15 A | √(ΣI² − I~A~I~B~ − I~B~I~C~ − I~C~I~A~) |  | **0.00 A** |
| b | 30, 20, 10 A | √(ΣI² − I~A~I~B~ − I~B~I~C~ − I~C~I~A~) |  | **17.32 A** |
| c | 25, 0, 25 A | √(ΣI² − I~A~I~B~ − I~B~I~C~ − I~C~I~A~) |  | **25.00 A** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Line current | I~L~ = √3 × I~ph~ | 1.732 × 17.3 | **29.96 A** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | High-leg voltage | E = 240 × sin 60° = 120 × √3 | 120 × 1.732 | **207.85 V** |

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Z~Y~ | Z~Δ~ ÷ 3 | (30 + j18) ÷ 3 | **10 + j6 Ω** |
| 2 | Z~Y~ magnitude | √(10² + 6²) |  | **11.66 Ω** |
| 3 | Line current | I~L~ = (E~L~ ÷ √3) ÷ Z~Y~ | 277.13 ÷ 11.66 | **23.76 A** |

</div>

<div class="ans"><span class="pn">10.</span>

Computer power supplies draw **triplen (3rd) harmonic** current. The 3rd-harmonic currents of the three phases are **in phase** with each other, so they add in the neutral instead of cancelling. NEC 310.15(E)(3) requires counting that neutral as a **current-carrying conductor** for ampacity adjustment. Designers often use a **double-size neutral** and a **K-rated** transformer.

</div>

<div class="ans"><span class="pn">11.</span>

Swap **any two** of the three line conductors at the motor or the controller (load side), with power locked out. Before connecting, check phase rotation with a phase-rotation meter and bump-test the motor uncoupled where possible.

</div>
