---
title: "Worksheet 08 — Series RLC Circuits and Resonance"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 5 (9/28): Series RLC circuits; Week 6: Series RLC Lab Experiment No. 9 |
| **Read** | Delmar Unit 23 (Resistive-Inductive-Capacitive Series Circuits) |
| **Homework / test** | 212 Series RLC Practice Problems No. 8; Test No. 1 (RLC Series Circuits) |
| **You should be able to** | Solve a series R-L-C circuit; recognize when it is inductive or capacitive; find the resonant frequency; and explain why E~L~ and E~C~ can exceed the supply voltage. |

</div>

# 1. The Main Idea

In a series RLC circuit, one current flows through all three parts. The inductor's voltage **leads** that current by 90° and the capacitor's voltage **lags** it by 90°, so **E~L~ and E~C~ point in exactly opposite directions and partly cancel.** Only their *difference* adds to the resistor voltage:

<div class="eq">X = X<sub>L</sub> − X<sub>C</sub> &nbsp;&nbsp;&nbsp; Z = √(R<sup>2</sup> + (X<sub>L</sub> − X<sub>C</sub>)<sup>2</sup>) &nbsp;&nbsp;&nbsp; E<sub>T</sub> = √(E<sub>R</sub><sup>2</sup> + (E<sub>L</sub> − E<sub>C</sub>)<sup>2</sup>)</div>

<div style="text-align:center"><figure style="display:inline-block;width:49.4%;vertical-align:top;margin:0 0.8%"><img src="figures/08_circuit.png" style="width:100%"/><figcaption>Series RLC circuit</figcaption></figure><figure style="display:inline-block;width:28.5%;vertical-align:top;margin:0 0.8%"><img src="figures/08_phasor.png" style="width:100%"/><figcaption>Phasors (X~L~ > X~C~ shown)</figcaption></figure></div>

* If **X~L~ > X~C~**, the circuit is **inductive** (net lagging).
* If **X~C~ > X~L~**, the circuit is **capacitive** (net leading).
* If **X~L~ = X~C~**, the reactances cancel completely. This is **resonance**: Z = R, current is at its maximum, and PF = 1.

# 2. The Math

| Quantity | Formula(s) |
|---|---|
| Net reactance | X = X~L~ − X~C~ (positive: inductive; negative: capacitive) |
| Impedance | Z = √(R^2^ + X^2^); rectangular Z = R + j(X~L~ − X~C~) |
| Current | I = E~T~ ÷ Z (same in R, L, and C) |
| Voltages | E~R~ = IR; E~L~ = IX~L~; E~C~ = IX~C~; E~T~ = √(E~R~^2^ + (E~L~ − E~C~)^2^) |
| PF and angle | PF = R ÷ Z; θ = tan^−1^(X ÷ R) |
| Powers | W = I^2^R; VARs~L~ = I^2^X~L~; VARs~C~ = I^2^X~C~; net VARs = VARs~L~ − VARs~C~; VA = E~T~I |
| **Resonant frequency** | **f~r~ = 1 ÷ (2π√(LC))** |
| Quality factor (series) | Q = X~L~ ÷ R (at f~r~); voltage across L or C at resonance = Q × E~T~ |
| Bandwidth | BW = f~r~ ÷ Q (between the half-power points) |

# 3. Going Deeper

**Voltage magnification.** At or near resonance, Z can be tiny (just R), so the current can be large. The capacitor and inductor each still have large reactances, so E~L~ = I × X~L~ and E~C~ = I × X~C~ can each be **many times the supply voltage**, even though they cancel each other in the total. With a Q of 10, a 120 V supply can put 1,200 V across the capacitor. This surprises people the first time they measure it, and it is a real hazard.

<figure><img src="figures/08_resonance.png" style="width:72%"/><figcaption>Current vs. frequency for a series RLC circuit. The peak is at f~r~; R sets how sharp it is.</figcaption></figure>

**Why it matters in the field.** Power systems are usually *not* meant to be near resonance at 60 Hz. However:

* **Harmonics** (multiples of 60 Hz from VFDs and electronics) can hit the resonant frequency formed by PF-correction capacitors and transformer or line inductance. The result is large harmonic currents, blown capacitor fuses, and overheated transformers.
* **Ferroresonance:** a lightly loaded transformer fed through cable capacitance, with one phase open (a single blown fuse or single-pole switching), can produce erratic overvoltages of 2–5× normal.
* **Useful resonance:** tuned harmonic filters, radio tuning, and induction heaters are designed to operate at resonance.

# 4. Key Supporting Ideas

* The circuit's character can **change with frequency**. Below f~r~, X~C~ > X~L~ (capacitive). Above f~r~, X~L~ > X~C~ (inductive).
* Series RLC is **lowest impedance** at resonance. Parallel LC is **highest impedance** at resonance (Worksheet 10).
* Because the reactances subtract, the net reactance can be smaller than either X~L~ or X~C~ alone, so adding a capacitor in series with an inductive load can *increase* the current.

# 5. Worked Examples

<div class="keep">

**Example A — E~T~ = 120 V, R = 30 Ω, X~L~ = 80 Ω, X~C~ = 40 Ω**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + (X~L~ − X~C~)²) | √(30² + (80 − 40)²) | **50.00 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 120 V ÷ 50.000 Ω | **2.400 A** |
| 3 | Voltage across R | E~R~ = I × R | 2.4000 A × 30 Ω | **72.00 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 2.4000 A × 80 Ω | **192.00 V** |
| 5 | Voltage across C | E~C~ = I × X~C~ | 2.4000 A × 40 Ω | **96.00 V** |
| 6 | Power factor | PF = R ÷ Z | 30 ÷ 50.000 | **60.00 %** |
| 7 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.6000) | **53.13° lag** |
| 8 | Apparent power | VA = E × I | 120 V × 2.4000 A | **288.00 VA** |
| 9 | True power | W = I² × R | 2.4000² × 30 | **172.80 W** |
| 10 | Net reactive power | VARs = I² × (X~L~ − X~C~) | 2.4000² × 40 | **230.40 VAR** |

*Check: √(72² + (192 − 96)²) = 120 V ✓. Notice E~L~ = 192 V is GREATER than the 120 V supply.*

</div>

<div class="keep">

**Example B — Resonance: L = 0.2 H, C = 35 µF, R = 10 Ω, 120 V supply**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Resonant frequency | f~r~ = 1 ÷ (2π√(LC)) | 1 ÷ (2π√(0.2 × 35 µF)) | **60.15 Hz** |
| 2 | X~L~ at f~r~ | X~L~ = 2πf~r~L | 2π × 60.15 × 0.2 | **75.59 Ω** |
| 3 | X~C~ at f~r~ | X~C~ = 1 ÷ (2πf~r~C) |  | **75.59 Ω (equal)** |
| 4 | Current at resonance | I = E ÷ R | 120 V ÷ 10 Ω | **12.00 A** |
| 5 | Q | Q = X~L~ ÷ R | 75.59 ÷ 10 | **7.56** |
| 6 | Voltage on C (and L) | E~C~ = I × X~C~ = Q × E~T~ | 12 × 75.59 | **907 V** |
| 7 | Bandwidth | BW = f~r~ ÷ Q | 60.15 ÷ 7.56 | **7.96 Hz** |

*A 120 V supply puts about 907 V across the capacitor. The capacitor must be rated for that.*

</div>

<div class="keep">

**Example C — Capacitive case: 240 V, R = 20 Ω, X~L~ = 25 Ω, X~C~ = 60 Ω**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + (X~L~ − X~C~)²) | √(20² + (25 − 60)²) | **40.31 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 240 V ÷ 40.311 Ω | **5.954 A** |
| 3 | Voltage across R | E~R~ = I × R | 5.9537 A × 20 Ω | **119.07 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 5.9537 A × 25 Ω | **148.84 V** |
| 5 | Voltage across C | E~C~ = I × X~C~ | 5.9537 A × 60 Ω | **357.22 V** |
| 6 | Power factor | PF = R ÷ Z | 20 ÷ 40.311 | **49.61 %** |
| 7 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.4961) | **60.26° lead** |
| 8 | Apparent power | VA = E × I | 240 V × 5.9537 A | **1,428.88 VA** |
| 9 | True power | W = I² × R | 5.9537² × 20 | **708.92 W** |
| 10 | Net reactive power | VARs = I² × (X~L~ − X~C~) | 5.9537² × -35 | **1,240.62 VAR** |

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Voltage magnification near resonance**

* E~L~ and E~C~ can greatly exceed the supply. Meters, capacitors, and insulation can be overstressed even on a "120 V" bench circuit. Set the meter to its highest range first and wear eye protection: an overvoltaged capacitor can rupture.
* **Harmonic resonance** between PF-correction capacitors and the system can overheat transformers and blow capacitor fuses. Before adding capacitors to a plant with VFDs, do a harmonic study or use **detuned (filtered) capacitor banks**.
* **Ferroresonance:** single-phasing a lightly loaded transformer fed by long cable can create damaging overvoltages. Utilities use gang-operated (three-pole) switching and load the transformer when energizing.
:::

# 7. Exceptions to the Rule

* If X~L~ = X~C~ exactly, Z = R, θ = 0°, and PF = 1, even though large reactive voltages are present inside the circuit.
* Real inductors have resistance. The coil's R adds to the circuit R and limits the resonant current and Q.
* Iron-core inductors change L with current, which shifts f~r~ (the root cause of ferroresonance's erratic behavior).

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* Adding X~L~ + X~C~. They **subtract**.
* Taking (X~C~ − X~L~)^2^ versus (X~L~ − X~C~)^2^: the square is the same either way, but you must still note which is larger to state leading or lagging.
* Thinking no component voltage can exceed the supply. In RLC circuits **E~L~ or E~C~ often does**.
* Using f~r~ = 1/(2πLC) and forgetting the square root.
* Treating VARs~L~ and VARs~C~ as additive. Net VARs = difference.
:::

# 9. Easily Overlooked Points

* KVL still works phasorially: E~T~ = E~R~ + jE~L~ − jE~C~.
* At resonance, VARs~L~ = VARs~C~: the inductor and capacitor trade energy with each other, and the source supplies only watts.
* Bandwidth and Q describe how *selective* the circuit is. A high-Q circuit responds sharply to frequencies near f~r~ only.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **IEEE 519:** harmonic limits at the point of common coupling. It is the reason harmonic resonance studies are done.
* **IEEE 18 and NEC Article 460:** capacitor ratings (capacitors are typically allowed 110% rms voltage and 135% kvar) and installation.
* **IEEE 1531:** application and specification of harmonic filters (tuned series LC branches).
* **Vendor practice:** capacitor bank makers (Eaton, ABB, Schneider) offer *detuned* banks with series reactors tuned near the 4.2th–4.7th harmonic (about 250–280 Hz), below the 5th, so the bank cannot resonate at a harmonic present in the system.
:::

<div class="pagebreak"></div>

# Practice Problems

<div class="prob"><span class="pn">1.</span> E~T~ = 120 V, R = 40 Ω, X~L~ = 70 Ω, X~C~ = 40 Ω. Find Z, I, E~R~, E~L~, E~C~, PF, θ (lead or lag), VA, W, and net VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">2.</span> E~T~ = 208 V, R = 15 Ω, X~L~ = 20 Ω, X~C~ = 45 Ω. Find Z, I, E~R~, E~L~, E~C~, PF, θ (lead or lag), VA, W, and net VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">3.</span> E~T~ = 240 V, R = 50 Ω, X~L~ = 120 Ω, X~C~ = 120 Ω. Find Z, I, E~R~, E~L~, E~C~, PF, θ (lead or lag), VA, W, and net VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">4.</span> E~T~ = 480 V, R = 25 Ω, X~L~ = 60 Ω, X~C~ = 20 Ω. Find Z, I, E~R~, E~L~, E~C~, PF, θ (lead or lag), VA, W, and net VARs.</div>

<div style="height:1.6in"></div>

<div class="prob"><span class="pn">5.</span> Find the resonant frequency of L = 50 mH and C = 20 µF. What is X~L~ (= X~C~) at that frequency?</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">6.</span> What capacitance will resonate with a 0.25 H inductor at 60 Hz?</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">7.</span> A 120 V, 60 Hz series circuit has R = 5 Ω, L = 0.4 H, and C = 17.6 µF. Find X~L~, X~C~, Z, I, and E~C~. Comment on the result.</div>

<div style="height:1.3in"></div>

<div class="prob"><span class="pn">8.</span> A series RLC circuit is resonant at 400 Hz. Is it inductive or capacitive at (a) 60 Hz and (b) 1 kHz? Explain.</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">9.</span> A series resonant circuit has f~r~ = 1,000 Hz, R = 8 Ω, and X~L~ = 200 Ω at f~r~. Find Q, the bandwidth, and the capacitor voltage if E~T~ = 5 V.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">10.</span> A plant adds a large fixed capacitor bank for PF correction. Soon after, capacitor fuses blow repeatedly and a transformer runs hot, though the plant's kW is unchanged. The plant has many VFDs. What is the likely cause, and what is the fix?</div>

<div style="height:0.6in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** Z = 50.00 Ω, I = 2.400 A, E~R~ = 96.00 V, E~L~ = 168.00 V, E~C~ = 96.00 V, PF = 80.00%, θ = 36.87°, 288.00 VA, 230.40 W, 172.80 VAR (lag) · **2.** Z = 29.15 Ω, I = 7.134 A, E~R~ = 107.02 V, E~L~ = 142.69 V, E~C~ = 321.05 V, PF = 51.45%, θ = 59.04°, 1,483.94 VA, 763.48 W, 1,272.47 VAR (lead) · **3.** Z = 50.00 Ω, I = 4.800 A, E~R~ = 240.00 V, E~L~ = 576.00 V, E~C~ = 576.00 V, PF = 100.00%, θ = 0.00°, 1,152.00 VA, 1,152.00 W, 0.00 VAR (resonance) · **4.** Z = 47.17 Ω, I = 10.176 A, E~R~ = 254.40 V, E~L~ = 610.56 V, E~C~ = 203.52 V, PF = 53.00%, θ = 57.99°, 4,884.47 VA, 2,588.76 W, 4,142.02 VAR (lag) · **5.** 159.15 Hz; 50.00 Ω · **6.** 28.14 µF · **7.** Z = 5.00 Ω, I = 24.00 A, E~C~ = 3,617 V: near resonance, so E~C~ is about 30× the supply · **8.** capacitive; inductive · **9.** 25; 40 Hz; 125 V · **10.** Harmonic resonance; detuned bank or filter

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + (X~L~ − X~C~)²) | √(40² + (70 − 40)²) | **50.00 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 120 V ÷ 50.000 Ω | **2.400 A** |
| 3 | Voltage across R | E~R~ = I × R | 2.4000 A × 40 Ω | **96.00 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 2.4000 A × 70 Ω | **168.00 V** |
| 5 | Voltage across C | E~C~ = I × X~C~ | 2.4000 A × 40 Ω | **96.00 V** |
| 6 | Power factor | PF = R ÷ Z | 40 ÷ 50.000 | **80.00 %** |
| 7 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.8000) | **36.87° lag** |
| 8 | Apparent power | VA = E × I | 120 V × 2.4000 A | **288.00 VA** |
| 9 | True power | W = I² × R | 2.4000² × 40 | **230.40 W** |
| 10 | Net reactive power | VARs = I² × (X~L~ − X~C~) | 2.4000² × 30 | **172.80 VAR** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + (X~L~ − X~C~)²) | √(15² + (20 − 45)²) | **29.15 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 208 V ÷ 29.155 Ω | **7.134 A** |
| 3 | Voltage across R | E~R~ = I × R | 7.1343 A × 15 Ω | **107.02 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 7.1343 A × 20 Ω | **142.69 V** |
| 5 | Voltage across C | E~C~ = I × X~C~ | 7.1343 A × 45 Ω | **321.05 V** |
| 6 | Power factor | PF = R ÷ Z | 15 ÷ 29.155 | **51.45 %** |
| 7 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.5145) | **59.04° lead** |
| 8 | Apparent power | VA = E × I | 208 V × 7.1343 A | **1,483.94 VA** |
| 9 | True power | W = I² × R | 7.1343² × 15 | **763.48 W** |
| 10 | Net reactive power | VARs = I² × (X~L~ − X~C~) | 7.1343² × -25 | **1,272.47 VAR** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + (X~L~ − X~C~)²) | √(50² + (120 − 120)²) | **50.00 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 240 V ÷ 50.000 Ω | **4.800 A** |
| 3 | Voltage across R | E~R~ = I × R | 4.8000 A × 50 Ω | **240.00 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 4.8000 A × 120 Ω | **576.00 V** |
| 5 | Voltage across C | E~C~ = I × X~C~ | 4.8000 A × 120 Ω | **576.00 V** |
| 6 | Power factor | PF = R ÷ Z | 50 ÷ 50.000 | **100.00 %** |
| 7 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(1.0000) | **0.00°** |
| 8 | Apparent power | VA = E × I | 240 V × 4.8000 A | **1,152.00 VA** |
| 9 | True power | W = I² × R | 4.8000² × 50 | **1,152.00 W** |
| 10 | Net reactive power | VARs = I² × (X~L~ − X~C~) | 4.8000² × 0 | **0.00 VAR** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Impedance | Z = √(R² + (X~L~ − X~C~)²) | √(25² + (60 − 20)²) | **47.17 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 480 V ÷ 47.170 Ω | **10.176 A** |
| 3 | Voltage across R | E~R~ = I × R | 10.176 A × 25 Ω | **254.40 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 10.176 A × 60 Ω | **610.56 V** |
| 5 | Voltage across C | E~C~ = I × X~C~ | 10.176 A × 20 Ω | **203.52 V** |
| 6 | Power factor | PF = R ÷ Z | 25 ÷ 47.170 | **53.00 %** |
| 7 | Phase angle | θ = cos⁻¹(PF) | cos⁻¹(0.5300) | **57.99° lag** |
| 8 | Apparent power | VA = E × I | 480 V × 10.176 A | **4,884.47 VA** |
| 9 | True power | W = I² × R | 10.176² × 25 | **2,588.76 W** |
| 10 | Net reactive power | VARs = I² × (X~L~ − X~C~) | 10.176² × 40 | **4,142.02 VAR** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | f~r~ | 1 ÷ (2π√(LC)) | 1 ÷ (2π√(0.05 × 20 × 10⁻⁶)) | **159.15 Hz** |
| 2 | X~L~ | 2πf~r~L | 2π × 159.15 × 0.05 | **50.00 Ω** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | C | C = 1 ÷ ((2πf)² × L) | 1 ÷ ((376.99)² × 0.25) | **28.14 µF** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 0a | X~L~ | 2πfL | 2π × 60 × 0.4 | **150.80 Ω** |
| 0b | X~C~ | 1 ÷ (2πfC) | 1 ÷ (2π × 60 × 17.6 µF) | **150.71 Ω** |
| 1 | Impedance | Z = √(R² + (X~L~ − X~C~)²) | √(5² + (150.80 − 150.71)²) | **5.00 Ω** |
| 2 | Current (I~T~ = I~R~ = I~L~ = I~C~) | I = E ÷ Z | 120 V ÷ 5.0007 Ω | **23.997 A** |
| 3 | Voltage across R | E~R~ = I × R | 23.997 A × 5 Ω | **119.98 V** |
| 4 | Voltage across L | E~L~ = I × X~L~ | 23.997 A × 150.80 Ω | **3,618.63 V** |
| 5 | Voltage across C | E~C~ = I × X~C~ | 23.997 A × 150.71 Ω | **3,616.68 V** |

</div>

<div class="ans"><span class="pn">8.</span>

\(a) **Capacitive.** Below f~r~, X~C~ is larger (X~C~ rises as f falls) and X~L~ is smaller. (b) **Inductive.** Above f~r~, X~L~ dominates.

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Q | X~L~ ÷ R | 200 ÷ 8 | **25** |
| 2 | BW | f~r~ ÷ Q | 1000 ÷ 25 | **40 Hz** |
| 3 | E~C~ | Q × E~T~ | 25 × 5 V | **125 V** |

</div>

<div class="ans"><span class="pn">10.</span>

**Harmonic resonance.** The capacitor bank and the system (transformer) inductance form a resonant circuit near one of the harmonics the VFDs produce (often the 5th or 7th). That harmonic current is magnified, overloading the capacitors and the transformer. **Fix:** replace the bank with a **detuned** bank (series reactors), or install a tuned harmonic filter or active filter after a harmonic study per IEEE 519.

</div>
