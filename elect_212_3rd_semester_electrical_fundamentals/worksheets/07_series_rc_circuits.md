---
title: "Worksheet 07 — Series RC Circuits"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 5 (9/28): Series RC circuits |
| **Read** | Delmar Unit 21 (Resistive-Capacitive Series Circuits) |
| **Homework** | 212 Series RC Practice Problems No. 7 |
| **You should be able to** | Solve a series R-C circuit completely; draw its triangles (pointing down); explain why current leads; and apply RC circuits (snubbers, filters, capacitive dividers). |

</div>

# 1. The Main Idea

A series RC circuit works exactly like the series RL circuit of Worksheet 06, with one change: **the capacitor's voltage lags the current by 90°** instead of leading it. Put another way, the **current leads** the supply voltage, which is why RC circuits have a *leading* power factor.

* E~R~ is in phase with I.
* E~C~ = I × X~C~ is 90° **behind** I, so it is drawn pointing **down** (−j).
* E~T~ is the phasor sum, so the triangles point downward and θ is negative.

<div style="text-align:center"><figure style="display:inline-block;width:41.8%;vertical-align:top;margin:0 0.8%"><img src="figures/07_circuit.png" style="width:100%"/><figcaption>Series RC circuit</figcaption></figure><figure style="display:inline-block;width:28.5%;vertical-align:top;margin:0 0.8%"><img src="figures/07_phasor.png" style="width:100%"/><figcaption>Phasor diagram</figcaption></figure></div>

<div class="eq">Z = √(R<sup>2</sup> + X<sub>C</sub><sup>2</sup>) &nbsp;&nbsp;&nbsp; E<sub>T</sub> = √(E<sub>R</sub><sup>2</sup> + E<sub>C</sub><sup>2</sup>) &nbsp;&nbsp;&nbsp; Z = R − jX<sub>C</sub></div>

# 2. The Math

<div style="text-align:center"><figure style="display:inline-block;width:29.4%;vertical-align:top;margin:0 0.8%"><img src="figures/07_imp.png" style="width:100%"/><figcaption></figcaption></figure><figure style="display:inline-block;width:29.4%;vertical-align:top;margin:0 0.8%"><img src="figures/07_volt.png" style="width:100%"/><figcaption></figcaption></figure><figure style="display:inline-block;width:29.4%;vertical-align:top;margin:0 0.8%"><img src="figures/07_pow.png" style="width:100%"/><figcaption></figcaption></figure></div>

| Quantity | Formula(s) |
|---|---|
| Capacitive reactance | X~C~ = 1 ÷ (2πfC) |
| Impedance | Z = √(R^2^ + X~C~^2^); polar Z∠−θ with θ = tan^−1^(X~C~ ÷ R) |
| Current (same everywhere) | I = E~T~ ÷ Z |
| Voltage drops | E~R~ = I × R; E~C~ = I × X~C~; E~T~ = √(E~R~^2^ + E~C~^2^) |
| Power factor | PF = R ÷ Z = E~R~ ÷ E~T~ = W ÷ VA (**leading**) |
| Powers | VA = E~T~ × I; W = I^2^R; VARs~C~ = I^2^X~C~ = E~C~ × I |
| Capacitance | C = 1 ÷ (2πfX~C~) |
| Time constant (DC) | τ = R × C |

# 3. Going Deeper

**Frequency works the opposite way.** Raising f *lowers* X~C~, so Z falls, I rises, θ gets smaller, and PF moves toward 1. At DC the capacitor blocks completely (I = 0 after charging). This frequency dependence is the basis of **filters**. Take the output across C and the circuit passes low frequencies (low-pass). Take it across R and it passes high frequencies (high-pass). The *corner frequency*, where X~C~ = R and θ = 45°, is f~c~ = 1 ÷ (2πRC).

**Where you meet series RC in the field:**

* **RC snubbers** across relay contacts, SCRs, and contactor coils absorb the inductive kick (Worksheet 02).
* **Capacitive voltage dividers** in high-voltage bushings and **CCVTs** (coupling-capacitor voltage transformers) step transmission voltages down for metering and relaying.
* **Capacitive "dropper" power supplies** in cheap LED bulbs and timers use a series capacitor instead of a transformer. They are *not isolated* from the line.
* The **start capacitor of a capacitor-start motor** is in series with the start winding, which makes an R-L-C series circuit (Worksheets 08 and 14).

# 4. Key Supporting Ideas

* The phase angle of an RC circuit is between 0° and −90°. Current **leads** E~T~ by θ.
* In a series RC circuit the larger of R and X~C~ takes the larger voltage.
* Capacitive VARs are "negative" VARs: on a power triangle they point down, and they cancel inductive VARs.
* The impedance, voltage, and power triangles have the **same angle**, so PF can be found from any of them.

# 5. Worked Examples

<div class="keep">

**Example A — E~T~ = 120 V, R = 30 Ω, X~C~ = 40 Ω**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + X~C~²) | √(30² + 40²) | **50.00 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 120 V ÷ 50.000 Ω | **2.400 A** |
| 3 | Voltage across R | E~R~ = I × R | 2.4000 A × 30 Ω | **72.00 V** |
| 4 | Voltage across C | E~C~ = I × X~C~ | 2.4000 A × 40 Ω | **96.00 V** |
| 5 | Power factor | PF = R ÷ Z | 30 ÷ 50.000 | **60.00 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.6000) | **53.13° lead** |
| 7 | Apparent power | VA = E × I | 120 V × 2.4000 A | **288.00 VA** |
| 8 | True power | W = I² × R | 2.4000² × 30 | **172.80 W** |
| 9 | Reactive power | VARs~C~ = I² × X~C~ | 2.4000² × 40 | **230.40 VAR** |

*Check: √(72² + 96²) = 120 V ✓*

</div>

<div class="keep">

**Example B — 100 Ω in series with 15 µF on 120 V, 60 Hz**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 0 | Capacitive reactance | X~C~ = 1 ÷ (2πfC) | 1 ÷ (2π × 60 × 15 µF) | **176.84 Ω** |
| 1 | Impedance | Z = √(R² + X~C~²) | √(100² + 176.84²) | **203.16 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 120 V ÷ 203.16 Ω | **0.591 A** |
| 3 | Voltage across R | E~R~ = I × R | 0.59068 A × 100 Ω | **59.07 V** |
| 4 | Voltage across C | E~C~ = I × X~C~ | 0.59068 A × 176.84 Ω | **104.46 V** |
| 5 | Power factor | PF = R ÷ Z | 100 ÷ 203.16 | **49.22 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.4922) | **60.51° lead** |
| 7 | Apparent power | VA = E × I | 120 V × 0.59068 A | **70.88 VA** |
| 8 | True power | W = I² × R | 0.59068² × 100 | **34.89 W** |
| 9 | Reactive power | VARs~C~ = I² × X~C~ | 0.59068² × 176.84 | **61.70 VAR** |

</div>

<div class="keep">

**Example C — RC low-pass filter: R = 4.7 kΩ, C = 0.1 µF**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Corner frequency | f~c~ = 1 ÷ (2πRC) | 1 ÷ (2π × 4.7 kΩ × 0.1 µF) | **338.6 Hz** |
| 2 | X~C~ at f~c~ | X~C~ = 1 ÷ (2πf~c~C) |  | **4,700 Ω (= R)** |
| 3 | Output across C at f~c~ | E~C~ = E~in~ × X~C~ ÷ Z | 1 × 4700 ÷ (4700√2) | **0.707 × E~in~** |

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Stored charge and non-isolated circuits**

* After power is removed, the capacitor in an RC circuit discharges only through R. If R is open or large, the capacitor can stay charged for a long time. Discharge it and verify zero before touching (NEC 460.6, NFPA 70E Article 360).
* **Capacitive-dropper supplies** (LED lamps, small timers) connect the low-voltage circuit directly to the line through a capacitor. Every part of the "low-voltage" side can be at line potential.
* An **RC snubber across an open contact** passes a small AC current. A load that "should be off" can show voltage or glow, and you can get a shock from a circuit you believe is open. Verify absence of voltage downstream of the device, not just its OFF position.
:::

::: {.box .danger}
**Capacitor voltage in series circuits**

In a series RC circuit E~C~ < E~T~. But once inductance is added (Worksheet 08), E~C~ can far **exceed** the supply voltage. Motor start capacitors see more than line voltage for this reason, which is why a 120 V motor's start capacitor is rated 125–330 VAC or more.
:::

# 7. Exceptions to the Rule

* **On DC** (after 5τ), I = 0 and E~C~ = E~T~: the whole supply voltage is across the capacitor and none is across R.
* **Electrolytic and film capacitors have ESR**, so their angle is slightly less than 90°. For most problems, treat them as ideal.
* When R ≫ X~C~ the circuit is almost purely resistive. When X~C~ ≫ R it is almost purely capacitive.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* Adding E~R~ + E~C~ arithmetically, or R + X~C~.
* Calling an RC circuit's PF "lagging." It is **leading**.
* Using the series *resistor* rule on capacitors: the series *capacitance* goes down, while series *X~C~* adds.
* Computing X~C~ with µF left as a whole number (forgetting × 10^−6^).
* Forgetting that X~C~ falls as frequency rises (the opposite of X~L~).
:::

# 9. Easily Overlooked Points

* The capacitor consumes **no** true power. All watts are in R: W = I^2^R.
* Leakage through **EMI-filter capacitors** (line-to-ground RC networks in electronics) adds up. Many filters on one GFCI-protected circuit can cause nuisance trips, since GFCIs trip at 4–6 mA.
* Doubling C halves X~C~. Doubling f also halves X~C~.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC Article 460:** capacitor discharge (460.6) and conductor sizing (460.8).
* **NEC 210.8 and UL 943:** GFCI protection; Class A GFCIs trip at 4–6 mA of ground-fault (or leakage) current.
* **NFPA 70E Article 360:** capacitor safety.
* **IEEE C93.1:** power-line carrier coupling capacitors and **CCVTs**. **IEEE C57.13:** instrument transformers (including capacitive VTs).
* **Vendor practice:** relay and contactor makers sell RC snubber modules (often 0.1–0.47 µF with 47–220 Ω) to clip transients. The "Quencharc" style networks are common examples.
:::

<div class="pagebreak"></div>

# Practice Problems

Answer leading/lagging for every angle.

<div class="prob"><span class="pn">1.</span> E~T~ = 24 V, R = 2.2 kΩ, X~C~ = 3.3 kΩ. Find Z, PF, θ, I, E~R~, E~C~, VA, W, and VARs.</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">2.</span> E~T~ = 120 V, R = 15 Ω, X~C~ = 20 Ω. Find Z, PF, θ, I, E~R~, E~C~, VA, W, and VARs.</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">3.</span> E~T~ = 240 V, R = 8 Ω, X~C~ = 6 Ω. Find Z, PF, θ, I, E~R~, E~C~, VA, W, and VARs.</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">4.</span> E~T~ = 50 V, R = 1.5 kΩ, X~C~ = 2.7 kΩ. Find Z, PF, θ, I, E~R~, E~C~, VA, W, and VARs.</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">5.</span> A 75 Ω resistor is in series with a 25 µF capacitor on 208 V, 60 Hz. Find X~C~, Z, I, E~R~, E~C~, PF, and W.</div>

<div style="height:1.3in"></div>

<div class="prob"><span class="pn">6.</span> In a series RC circuit on 120 V, the resistor voltage is 45 V. Find E~C~, PF, and θ. Is the current leading or lagging?</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">7.</span> A series RC circuit has Z = 100∠−60° Ω at 60 Hz. Find R, X~C~, and C.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">8.</span> R = 50 Ω and C is chosen so X~C~ = 100 Ω at 60 Hz. Find I and PF at 60 Hz and at 120 Hz (120 V supply both times). Which way did θ move?</div>

<div style="height:1.1in"></div>

<div class="prob"><span class="pn">9.</span> Find the corner frequency of an RC filter with R = 10 kΩ and C = 0.022 µF. At that frequency, what fraction of the input appears across C?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">10.</span> An RC series circuit (R = 1 MΩ, C = 4.7 µF) is connected to 100 V DC. Find τ, the capacitor voltage after 1τ, and the time to charge fully. What is the current after full charge?</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">11.</span> A contactor has been turned OFF, but a voltmeter from the load terminal to neutral still reads about 70 V, and an LED pilot light on the load glows faintly. An RC snubber is across the contact. Explain.</div>

<div style="height:0.6in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** Z = 3,966.11 Ω, I = 6.051 mA, E~R~ = 13.31 V, E~C~ = 19.97 V, PF = 55.47%, θ = 56.31°, 0.15 VA, 80.56 mW, 0.12 VAR · **2.** Z = 25.00 Ω, I = 4.800 A, E~R~ = 72.00 V, E~C~ = 96.00 V, PF = 60.00%, θ = 53.13°, 576.00 VA, 345.60 W, 460.80 VAR · **3.** Z = 10.00 Ω, I = 24.000 A, E~R~ = 192.00 V, E~C~ = 144.00 V, PF = 80.00%, θ = 36.87°, 5,760.00 VA, 4,608.00 W, 3,456.00 VAR · **4.** Z = 3,088.69 Ω, I = 16.19 mA, E~R~ = 24.28 V, E~C~ = 43.71 V, PF = 48.56%, θ = 60.95°, 0.81 VA, 0.39 W, 0.71 VAR · **5.** X~C~ = 106.10 Ω; Z = 129.93 Ω, I = 1.601 A, E~R~ = 120.06 V, E~C~ = 169.85 V, PF = 57.72%, θ = 54.75°, 332.97 VA, 192.19 W, 271.90 VAR · **6.** 111.24 V, 37.5%, 67.98° leading · **7.** 50 Ω, 86.60 Ω, 30.63 µF · **8.** 1.073 A/44.7% → 1.697 A/70.7%; θ moved toward 0° (from 63.4° to 45°) · **9.** 723.4 Hz; 0.707 · **10.** 4.7 s, 63.2 V, 23.5 s, 0 A · **11.** Leakage through the snubber; circuit is not dead

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + X~C~²) | √(2,200² + 3,300²) | **3,966.11 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 24 V ÷ 3,966.1 Ω | **6.051 mA** |
| 3 | Voltage across R | E~R~ = I × R | 0.0060513 A × 2,200 Ω | **13.31 V** |
| 4 | Voltage across C | E~C~ = I × X~C~ | 0.0060513 A × 3,300 Ω | **19.97 V** |
| 5 | Power factor | PF = R ÷ Z | 2,200 ÷ 3,966.1 | **55.47 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.5547) | **56.31° lead** |
| 7 | Apparent power | VA = E × I | 24 V × 0.0060513 A | **0.15 VA** |
| 8 | True power | W = I² × R | 0.0060513² × 2,200 | **80.56 mW** |
| 9 | Reactive power | VARs~C~ = I² × X~C~ | 0.0060513² × 3,300 | **0.12 VAR** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + X~C~²) | √(15² + 20²) | **25.00 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 120 V ÷ 25.000 Ω | **4.800 A** |
| 3 | Voltage across R | E~R~ = I × R | 4.8000 A × 15 Ω | **72.00 V** |
| 4 | Voltage across C | E~C~ = I × X~C~ | 4.8000 A × 20 Ω | **96.00 V** |
| 5 | Power factor | PF = R ÷ Z | 15 ÷ 25.000 | **60.00 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.6000) | **53.13° lead** |
| 7 | Apparent power | VA = E × I | 120 V × 4.8000 A | **576.00 VA** |
| 8 | True power | W = I² × R | 4.8000² × 15 | **345.60 W** |
| 9 | Reactive power | VARs~C~ = I² × X~C~ | 4.8000² × 20 | **460.80 VAR** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + X~C~²) | √(8² + 6²) | **10.00 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 240 V ÷ 10.000 Ω | **24.000 A** |
| 3 | Voltage across R | E~R~ = I × R | 24.000 A × 8 Ω | **192.00 V** |
| 4 | Voltage across C | E~C~ = I × X~C~ | 24.000 A × 6 Ω | **144.00 V** |
| 5 | Power factor | PF = R ÷ Z | 8 ÷ 10.000 | **80.00 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.8000) | **36.87° lead** |
| 7 | Apparent power | VA = E × I | 240 V × 24.000 A | **5,760.00 VA** |
| 8 | True power | W = I² × R | 24.000² × 8 | **4,608.00 W** |
| 9 | Reactive power | VARs~C~ = I² × X~C~ | 24.000² × 6 | **3,456.00 VAR** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + X~C~²) | √(1,500² + 2,700²) | **3,088.69 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 50 V ÷ 3,088.7 Ω | **16.19 mA** |
| 3 | Voltage across R | E~R~ = I × R | 0.016188 A × 1,500 Ω | **24.28 V** |
| 4 | Voltage across C | E~C~ = I × X~C~ | 0.016188 A × 2,700 Ω | **43.71 V** |
| 5 | Power factor | PF = R ÷ Z | 1,500 ÷ 3,088.7 | **48.56 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.4856) | **60.95° lead** |
| 7 | Apparent power | VA = E × I | 50 V × 0.016188 A | **0.81 VA** |
| 8 | True power | W = I² × R | 0.016188² × 1,500 | **0.39 W** |
| 9 | Reactive power | VARs~C~ = I² × X~C~ | 0.016188² × 2,700 | **0.71 VAR** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 0 | Capacitive reactance | X~C~ = 1 ÷ (2πfC) | 1 ÷ (2π × 60 × 25 µF) | **106.10 Ω** |
| 1 | Impedance | Z = √(R² + X~C~²) | √(75² + 106.10²) | **129.93 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 208 V ÷ 129.93 Ω | **1.601 A** |
| 3 | Voltage across R | E~R~ = I × R | 1.6008 A × 75 Ω | **120.06 V** |
| 4 | Voltage across C | E~C~ = I × X~C~ | 1.6008 A × 106.10 Ω | **169.85 V** |
| 5 | Power factor | PF = R ÷ Z | 75 ÷ 129.93 | **57.72 %** |
| 6 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.5772) | **54.75° lead** |
| 8 | True power | W = I² × R | 1.6008² × 75 | **192.19 W** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | E~C~ | √(E~T~² − E~R~²) | √(120² − 45²) | **111.24 V** |
| 2 | PF | E~R~ ÷ E~T~ | 45 ÷ 120 | **37.50 %** |
| 3 | θ | cos⁻¹ PF |  | **67.98° (leading)** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | R | Z cos θ | 100 × cos 60° | **50.00 Ω** |
| 2 | X~C~ | Z sin θ | 100 × sin 60° | **86.60 Ω** |
| 3 | C | 1 ÷ (2πfX~C~) | 1 ÷ (2π × 60 × 86.60) | **30.63 µF** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | 60 Hz: Z | √(50² + 100²) |  | **111.80 Ω** |
| 2 | 60 Hz: I, PF | E ÷ Z; R ÷ Z |  | **1.073 A, 44.72 %** |
| 3 | 120 Hz: X~C~ | halves | 100 ÷ 2 | **50 Ω** |
| 4 | 120 Hz: Z | √(50² + 50²) |  | **70.71 Ω** |
| 5 | 120 Hz: I, PF | E ÷ Z; R ÷ Z |  | **1.697 A, 70.71 %** |

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | f~c~ | 1 ÷ (2πRC) | 1 ÷ (2π × 10 kΩ × 0.022 µF) | **723.4 Hz** |
| 2 | Fraction | X~C~ ÷ Z with X~C~ = R | 1 ÷ √2 | **0.707 (70.7%)** |

</div>

<div class="ans"><span class="pn">10.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | τ | RC | 1 MΩ × 4.7 µF | **4.7 s** |
| 2 | E~C~ after 1τ | 0.632 × E | 0.632 × 100 | **63.2 V** |
| 3 | Full charge | 5τ | 5 × 4.7 | **23.5 s** |
| 4 | Final current | capacitor blocks DC |  | **0 A** |

</div>

<div class="ans"><span class="pn">11.</span>

The snubber's capacitor passes a small AC current around the open contact (its X~C~ is large but not infinite). With a high-impedance load such as a voltmeter or LED, that small current produces a noticeable voltage. The circuit is **not de-energized**. Open the disconnect upstream and verify absence of voltage before working.

</div>
