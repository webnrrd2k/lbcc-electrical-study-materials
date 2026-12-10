---
title: "Worksheet 01 — AC Fundamentals and Resistive Loads"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 1 (8/31): Resistive loads in AC circuits |
| **Read** | Delmar Unit 15 (Alternating Current) |
| **Homework / labs** | Foundation for Inductance Reactive Practice No. 1 and every later assignment |
| **You should be able to** | Convert between peak, peak-to-peak, RMS, and average; relate frequency, period, and degrees; find instantaneous values; and solve resistive AC circuits. |

</div>

# 1. The Main Idea

**Direct current (DC)** flows one way at a steady value. **Alternating current (AC)** keeps reversing direction. In North America it completes 60 full back-and-forth cycles every second, which is **60 hertz (Hz)**. Utility AC has the shape of a **sine wave**. That shape is not an accident: it is what a coil produces when it rotates at constant speed through a magnetic field, because the voltage induced at each instant is proportional to the sine of the coil's angle.

<figure><img src="figures/01_generator.png" style="width:78%"/><figcaption>A conductor rotating in a magnetic field produces a voltage proportional to sin θ.</figcaption></figure>

AC won the "war of the currents" for one main reason: **a transformer can raise or lower AC voltage efficiently, and it cannot do that with DC.** High voltage means low current for the same power, so transmission lines can be thinner and lose less energy (I^2^R losses).

A sine wave has no single "voltage," so we use several measures of it:

<figure><img src="figures/01_sine_values.png" style="width:92%"/><figcaption>The values used to describe one sine wave (a 120 V RMS residential circuit).</figcaption></figure>

# 2. The Math

| Value | Symbol | Relation to peak | Used for |
|---|---|---|---|
| Peak (maximum) | E~max~, E~p~ | 1 × peak | insulation stress, capacitor ratings, scope readings |
| Peak-to-peak | E~p-p~ | 2 × peak | oscilloscope screens |
| **RMS (effective)** | E, E~rms~ | **0.707 × peak** (= peak ÷ √2) | **everything else: nameplates, meters, power, Ohm's law** |
| Average (half-cycle) | E~avg~ | 0.637 × peak (= 2/π × peak) | rectifier (DC) output |

<div class="eq">E<sub>rms</sub> = 0.707 × E<sub>peak</sub> &nbsp;&nbsp;&nbsp; E<sub>peak</sub> = 1.414 × E<sub>rms</sub> &nbsp;&nbsp;&nbsp; E<sub>avg</sub> = 0.637 × E<sub>peak</sub> = 0.9 × E<sub>rms</sub></div>

**Frequency and period** are reciprocals: **f = 1 ÷ T** and **T = 1 ÷ f**. At 60 Hz, T = 16.67 ms. One cycle = 360 electrical degrees, so at 60 Hz each degree lasts 16.67 ms ÷ 360 = 46.3 µs.

**Instantaneous value.** At any angle θ in the cycle:

<div class="eq">e = E<sub>max</sub> × sin θ &nbsp;&nbsp;&nbsp;&nbsp; i = I<sub>max</sub> × sin θ</div>

**Generator frequency:** f = (P × S) ÷ 120, where P is the number of poles and S is the speed in RPM. A 2-pole generator at 3,600 RPM gives 60 Hz.

**Angular velocity:** ω = 2πf (radians per second). At 60 Hz, ω = 377 rad/s. You will see 2πf again in every reactance formula.

**Resistive AC circuits** follow Ohm's law and the series and parallel rules exactly as DC does, **as long as you use RMS values.** Current is in phase with voltage, so power factor = 1 and P = E × I = I^2^R = E^2^ ÷ R.

<figure><img src="figures/01_in_phase.png" style="width:80%"/><figcaption>Pure resistance: e and i cross zero and peak at the same instants.</figcaption></figure>

# 3. Going Deeper

**Why RMS?** "Root-mean-square" is the value of DC that would make the same heat in the same resistor. Power in a resistor is p = i^2^R. Square the sine wave, take its mean (average) over a cycle, then take the square root: for a sine this gives peak ÷ √2 = 0.707 × peak. So 120 V RMS AC heats a toaster exactly as much as 120 V DC would. That is why nameplates and ordinary meters show RMS. Unless a problem says otherwise, **any AC voltage or current you are given is RMS.**

**Power in a resistor pulses.** Because p = e × i and both reverse sign together, the product is always positive. It pulses at 120 Hz (twice line frequency) between zero and E~max~ × I~max~, and its average is half that peak, which equals E~rms~ × I~rms~. The figure below shows this. In Week 3 you will see that inductors and capacitors make p go *negative* for part of each cycle: energy flows back to the source. That returning energy is reactive power.

<figure><img src="figures/01_power_resistive.png" style="width:78%"/><figcaption>Instantaneous power in a resistive load.</figcaption></figure>

# 4. Key Supporting Ideas

* **Phase angle** is how far apart (in electrical degrees) two waves of the same frequency are. Resistive: 0°. Pure inductor: current lags voltage by 90°. Pure capacitor: current leads by 90°.
* **Resistive loads** in practice include incandescent lamps, electric heat, water-heater elements, and toasters.
* **Nominal system voltages** (NEC 220.5(A)) are the values used in calculations: 120, 120/240, 208Y/120, 240, 347, 480Y/277, 480, 600Y/347, and 600 V. Actual voltages vary (ANSI C84.1 Range A allows about ±5% at the service).
* **Sinusoidal vs. non-sinusoidal.** Electronic loads (LED drivers, computer power supplies, VFDs) draw non-sinusoidal currents full of *harmonics* (multiples of 60 Hz). The 0.707 and 0.637 factors are true **only for pure sine waves.**

# 5. Worked Examples

<div class="keep">

**Example A — A 120 V outlet**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Peak | E~p~ = 1.414 × E~rms~ | 1.414 × 120 V | **169.71 V** |
| 2 | Peak-to-peak | E~p-p~ = 2 × E~p~ | 2 × 169.71 V | **339.41 V** |
| 3 | Average (half cycle) | E~avg~ = 0.637 × E~p~ | 0.637 × 169.71 V | **108.04 V** |

*An oscilloscope on a 120 V outlet shows about 340 V peak-to-peak. Nothing is wrong with the outlet.*

</div>

<div class="keep">

**Example B — Instantaneous value of a 240 V sine (E~max~ = 339.4 V) at θ = 30°**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Instantaneous voltage | e = E~max~ × sin θ | 339.4 V × sin 30° | **169.70 V** |
| 2 | RMS value | E = 0.707 × E~max~ | 0.707 × 339.4 V | **240.0 V** |
| 3 | Time to reach 30° at 60 Hz | t = (θ ÷ 360) × T | (30 ÷ 360) × 16.67 ms | **1.389 ms** |

</div>

<div class="keep">

**Example C — Two heating elements in series on 240 V**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Total resistance | R~T~ = R~1~ + R~2~ | 9.6 + 14.4 Ω | **24.00 Ω** |
| 2 | Current (RMS) | I = E ÷ R~T~ | 240 V ÷ 24 Ω | **10.00 A** |
| 3 | Peak current | I~p~ = 1.414 × I | 1.414 × 10 A | **14.14 A** |
| 4 | Voltage on 9.6 Ω | E~1~ = I × R~1~ | 10 A × 9.6 Ω | **96.00 V** |
| 5 | True power | P = E × I | 240 V × 10 A | **2,400 W** |
| 6 | Power factor | PF = cos 0° | pure resistance | **1.00 (100%)** |

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**The peak is what breaks insulation and stops hearts**

* A "120 V" circuit actually swings to ±170 V. A "480 V" circuit peaks at 679 V, and "600 V" at 849 V. Insulation, capacitors, and surge devices must withstand the **peak**, plus transients on top of it.
* A capacitor charged from an AC line can hold the **peak** voltage after the power is removed. Discharge and verify before touching (NEC 460.6 requires discharge circuits on power capacitors).
* AC at 50–60 Hz is especially dangerous to the heart, and it causes muscle tetany (you cannot let go). Treat every circuit as live until you have tested it. NFPA 70E Article 120 describes how to establish an electrically safe work condition.
:::

::: {.box .danger}
**Arc flash**

Fault currents on AC systems can reach tens of thousands of amperes. An arc fault releases enormous energy in milliseconds. Before you open energized equipment, check the arc-flash label required by NEC 110.16 and the PPE required by NFPA 70E Article 130.
:::

# 7. Exceptions to the Rule

* **The 0.707 factor is for sine waves only.** A square wave has RMS = peak. A triangle wave has RMS = 0.577 × peak. Harmonic-rich currents from electronic loads have unpredictable ratios.
* **Average-responding meters** (cheap DMMs) measure the average and multiply by 1.11, which is correct only for a sine. On distorted waveforms (VFD outputs, LED lighting circuits) they can read 10–40% wrong. Use a **True-RMS** meter.
* **"Average" of a full AC cycle is zero.** The 0.637 factor is the average of *one half-cycle*, which is what a rectifier delivers.
* **50 Hz systems** (Europe and much of Asia) have T = 20 ms. Equipment rated for 60 Hz may run hot or slow on 50 Hz.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* Mixing peak and RMS in the same calculation. Convert everything to RMS first.
* Thinking "120 V" is the maximum voltage. It is the RMS value; the maximum is 170 V.
* Using E~avg~ in power calculations. Power uses RMS.
* Inverting period and frequency: 60 Hz has T = 0.01667 s, not 60 s.
* Calculator in RAD mode when evaluating e = E~max~ sin θ (see the Primer).
* Reading an oscilloscope's peak-to-peak value and calling it the voltage. Divide by 2, then multiply by 0.707.
:::

# 9. Easily Overlooked Points

* In a resistive circuit, *all* the power is true power (watts). The moment an inductor or capacitor is added, VA no longer equals watts.
* Lamp filaments are "resistive" but not *constant* resistances (see the Primer). Cold inrush can be 10× the running current.
* Utility frequency is held extremely constant, which is why synchronous clocks and motors (Worksheet 15) keep time.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC 220.5(A):** nominal voltages to use in calculations.
* **NEC 110.4:** equipment voltage ratings must be suitable for the circuit's voltage.
* **NEC 110.16:** arc-flash hazard warning labels. **NFPA 70E Articles 120 and 130:** safe work condition, PPE.
* **ANSI C84.1:** service and utilization voltage ranges (Range A / Range B).
* **IEEE 519:** harmonic limits for non-sinusoidal currents and voltages.
* **Meters:** Fluke, Klein, and others label True-RMS models. Look for "TRMS" and a CAT III 600 V or CAT IV rating (IEC 61010-1).
:::

<div class="pagebreak"></div>

# Practice Problems

Assume 60 Hz and RMS values unless stated. Calculator in DEG mode.

<div class="prob"><span class="pn">1.</span> A 277 V lighting circuit is measured with a true-RMS meter. Find E~peak~ and E~p-p~.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">2.</span> An oscilloscope shows a sine wave of 680 V peak-to-peak. What would a true-RMS meter read?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">3.</span> Find the period of (a) 60 Hz, (b) 50 Hz, (c) 400 Hz (aircraft power).</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">4.</span> A wave has a period of 2.5 ms. What is its frequency?</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">5.</span> A 4-pole alternator turns at 1,800 RPM. What frequency does it produce? What speed would a 6-pole machine need for 60 Hz?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">6.</span> A sine wave has E~max~ = 170 V. Find the instantaneous voltage at 30°, 45°, 90°, 135°, 210°, and 300°.</div>

<div style="height:1.2in"></div>

<div class="prob"><span class="pn">7.</span> For the same 170 V-peak wave, at what angle (first quarter-cycle) does the instantaneous voltage first reach 100 V? How long after the zero crossing is that at 60 Hz?</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">8.</span> A 4,500 W, 240 V water-heater element is resistive. Find (a) its current, (b) its resistance, (c) its peak current, and (d) its power if the voltage sags to 208 V (assume R is constant).</div>

<div style="height:1.3in"></div>

<div class="prob"><span class="pn">9.</span> Two resistive loads (24 Ω and 36 Ω) are in parallel on 120 V AC. Find each current, the total current, total resistance, and total power. What is the phase angle between E and I~T~?</div>

<div style="height:1.2in"></div>

<div class="prob"><span class="pn">10.</span> How long does one electrical degree last at 60 Hz? How many degrees of separation correspond to 4.63 ms?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">11.</span> A rectifier produces a full-wave DC output from a 24 V RMS AC source. Ignoring diode drops, what average DC voltage results?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">12.</span> A cheap average-responding meter and a true-RMS meter both read 120 V on a utility outlet but read 112 V and 124 V, respectively, on the output of an electronic dimmer. Which reading is correct, and why do they differ?</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">13.</span> True or False: (a) The RMS value of a sine wave is larger than its average value. (b) A 480 V circuit's insulation only has to withstand 480 V. (c) In a resistive AC circuit, P = E × I.</div>

<div style="height:0.6in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** 391.74 V, 783.47 V · **2.** 240.42 V · **3.** 16.667 ms, 20 ms, 2.5 ms · **4.** 400 Hz · **5.** 60 Hz; 1,200 RPM · **6.** 85.0, 120.2, 170.0, 120.2, -85.0, -147.2 V · **7.** 36.03°, 1.668 ms · **8.** 18.75 A, 12.80 Ω, 26.52 A, 3,380 W · **9.** 5 A, 3.333 A; 8.333 A; 14.4 Ω; 1,000 W; 0° · **10.** 46.30 µs; ≈100° · **11.** 21.61 V · **12.** True-RMS (124 V) · **13.** T, F, T

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Peak | E~p~ = 1.414 × E | 1.414 × 277 V | **391.74 V** |
| 2 | Peak-to-peak | E~p-p~ = 2 × E~p~ | 2 × 391.74 V | **783.47 V** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Peak | E~p~ = E~p-p~ ÷ 2 | 680 ÷ 2 | **340 V** |
| 2 | RMS | E = 0.707 × E~p~ | 0.707 × 340 V | **240.42 V** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | Period | T = 1 ÷ f | 1 ÷ 60 Hz | **16.667 ms** |
| b | Period | T = 1 ÷ f | 1 ÷ 50 Hz | **20.000 ms** |
| c | Period | T = 1 ÷ f | 1 ÷ 400 Hz | **2.500 ms** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Frequency | f = 1 ÷ T | 1 ÷ 0.0025 s | **400 Hz** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Frequency | f = P × S ÷ 120 | 4 × 1800 ÷ 120 | **60 Hz** |
| 2 | Speed for 6 poles | S = 120 f ÷ P | 120 × 60 ÷ 6 | **1,200 RPM** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | e at 30° | e = E~max~ × sin θ | 170 × sin 30° | **85.00 V** |
| 2 | e at 45° | e = E~max~ × sin θ | 170 × sin 45° | **120.21 V** |
| 3 | e at 90° | e = E~max~ × sin θ | 170 × sin 90° | **170.00 V** |
| 4 | e at 135° | e = E~max~ × sin θ | 170 × sin 135° | **120.21 V** |
| 5 | e at 210° | e = E~max~ × sin θ | 170 × sin 210° | **-85.00 V** |
| 6 | e at 300° | e = E~max~ × sin θ | 170 × sin 300° | **-147.22 V** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Angle | θ = sin⁻¹(e ÷ E~max~) | sin⁻¹(100 ÷ 170) | **36.03°** |
| 2 | Time | t = (θ ÷ 360) × T | (36.03 ÷ 360) × 16.667 ms | **1.668 ms** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | Current | I = P ÷ E | 4500 W ÷ 240 V | **18.75 A** |
| b | Resistance | R = E² ÷ P | 240² ÷ 4500 | **12.80 Ω** |
| c | Peak current | I~p~ = 1.414 × I | 1.414 × 18.75 A | **26.52 A** |
| d | Power at 208 V | P = E² ÷ R | 208² ÷ 12.80 | **3,380 W** |

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Branch currents | I = E ÷ R | 120 ÷ 24, 120 ÷ 36 | **5.000 A, 3.333 A** |
| 2 | Total current | I~T~ = I~1~ + I~2~ | 5 + 3.333 A | **8.333 A** |
| 3 | Total resistance | R~T~ = E ÷ I~T~ | 120 ÷ 8.333 | **14.40 Ω** |
| 4 | Power | P = E × I~T~ | 120 × 8.333 | **1,000 W** |
| 5 | Phase angle | resistive only |  | **0°** |

</div>

<div class="ans"><span class="pn">10.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | One degree | t = T ÷ 360 | 16.667 ms ÷ 360 | **46.30 µs** |
| 2 | Degrees in 4.63 ms | θ = t ÷ T × 360 | 4.63 ÷ 16.667 × 360 | **100.0°** |

</div>

<div class="ans"><span class="pn">11.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Peak | E~p~ = 1.414 × 24 | 1.414 × 24 V | **33.94 V** |
| 2 | Average | E~avg~ = 0.637 × E~p~ | 0.637 × 33.94 | **21.61 V** |

</div>

<div class="ans"><span class="pn">12.</span>

The **true-RMS** reading (124 V) is correct. The dimmer chops the sine wave, so the waveform is no longer sinusoidal. The average-responding meter assumes the RMS/average ratio of a sine (1.11), which does not hold for a chopped wave. On a pure sine both meters agree.

</div>

<div class="ans"><span class="pn">13.</span>

\(a) **True** (0.707 vs. 0.637 of peak). (b) **False**: the peak is 679 V, plus transients. (c) **True**: PF = 1, so watts = volt-amperes.

</div>
