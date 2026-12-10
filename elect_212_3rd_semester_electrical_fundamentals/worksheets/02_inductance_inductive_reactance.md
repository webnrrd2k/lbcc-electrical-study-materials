---
title: "Worksheet 02 — Inductance and Inductive Reactance"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 1 (8/31): Inductors, inductance, inductive reactance |
| **Read** | Delmar Unit 16 (Inductance in AC Circuits) |
| **Homework** | 212 Inductance Reactive Practice No. 1 |
| **You should be able to** | Explain self-induction and Lenz's law; calculate X~L~, current, and VARs; combine inductors in series and parallel; describe the 90° lag; and calculate L/R time constants. |

</div>

# 1. The Main Idea

Current through a wire creates a magnetic field around it. Wind the wire into a coil and the fields of the turns add together into a strong, concentrated field. When the current **changes**, that field expands or collapses, and the moving field cuts the coil's own turns and **induces a voltage in the coil itself**. This is *self-induction*.

**Lenz's law** gives the direction of that induced voltage: it always **opposes the change that caused it**. When current tries to rise, the coil pushes back. When current tries to fall, the coil pushes forward to keep it flowing. The induced voltage is called **counter-EMF (CEMF)** or back-EMF.

**Inductance (L)** is this property of opposing any *change* in current. It is measured in henries (H).

In an AC circuit the current is *always* changing, so the coil is *always* opposing it. That continuous opposition is **inductive reactance, X~L~**, measured in ohms.

<div class="eq">X<sub>L</sub> = 2πfL</div>

X~L~ grows with **frequency** (faster change means more CEMF) and with **inductance**. At DC (f = 0), X~L~ = 0: after the current settles, a coil is just a piece of wire with some resistance.

<div style="text-align:center"><figure style="display:inline-block;width:45.6%;vertical-align:top;margin:0 0.8%"><img src="figures/02_xl_vs_f.png" style="width:100%"/><figcaption>X~L~ is proportional to frequency.</figcaption></figure><figure style="display:inline-block;width:45.6%;vertical-align:top;margin:0 0.8%"><img src="figures/02_eli.png" style="width:100%"/><figcaption>Voltage leads; current lags.</figcaption></figure></div>

# 2. The Math

| Quantity | Formula | Notes |
|---|---|---|
| Inductive reactance | X~L~ = 2πfL | f in Hz, L in henries; result in ohms |
| Inductance from X~L~ | L = X~L~ ÷ (2πf) | |
| Current (Ohm's law) | I = E ÷ X~L~ | Uses X~L~ in place of R |
| Reactive power | VARs~L~ = E × I = I^2^X~L~ = E^2^ ÷ X~L~ | Not watts! A pure inductor uses no true power |
| Series inductors | L~T~ = L~1~ + L~2~ + … | Same for X~L~: X~LT~ = X~L1~ + X~L2~ + … |
| Parallel inductors | 1/L~T~ = 1/L~1~ + 1/L~2~ + … | Same for X~L~. Total is **less than the smallest** |
| Quality factor | Q = X~L~ ÷ R | R = coil's wire resistance; higher Q is a "purer" inductor |
| Time constant (DC) | τ = L ÷ R | Current reaches 63.2% in 1τ and is fully changed in about 5τ |
| Induced voltage | e = L × (Δi ÷ Δt) | Fast change produces a large voltage (inductive kick) |
| What sets L | L ∝ N^2^ × µ × A ÷ ℓ | Turns squared, core permeability, coil area, coil length |

**Phase.** In a pure inductor, current **lags** voltage by **90°**. Memory aid: **ELI** the ICE man. In an inductor (L), E comes before I.

# 3. Going Deeper

**Why does current lag?** The CEMF is largest when the current is *changing fastest*, and a sine wave changes fastest as it crosses zero. So the voltage across the inductor peaks when the current crosses zero, and the current peaks a quarter-cycle (90°) later. The source voltage must equal the CEMF at every instant, so the source voltage *leads* the current by 90°.

**Where does the energy go?** For one quarter-cycle the inductor absorbs energy and builds its magnetic field (stored energy W = ½LI^2^). In the next quarter-cycle the field collapses and returns that energy to the source. Over a full cycle a perfect inductor consumes **zero** true power, yet current still flows in the wires. That back-and-forth power is **reactive power (VARs)**. It loads the wires and transformers without doing useful work, which is why utilities care about power factor (Worksheet 04).

**Real coils are not pure.** Every coil has wire resistance, so a real inductor behaves like an R in series with an ideal L, and its phase angle is a little less than 90°. The quality factor Q = X~L~ ÷ R tells you how close it is to ideal. When Q ≥ 10, ignoring R causes less than about 0.5% error in Z.

<figure><img src="figures/02_tau.png" style="width:65%"/><figcaption>RL time constant: current changes by 63.2% of the remaining difference every τ.</figcaption></figure>

# 4. Key Supporting Ideas

* **Faraday's law:** the induced voltage depends on how fast the flux changes. **Lenz's law:** the induced voltage opposes that change.
* **Iron cores** raise inductance enormously, because iron's permeability is hundreds to thousands of times that of air. Iron-core inductance is **not constant**, though: it falls when the core *saturates* at high current.
* **Mutual inductance (M)** is when one coil's changing field induces voltage in a *neighboring* coil. It is the basis of the transformer (Worksheet 16).
* **Inductive loads** include motors, transformers, solenoids, relay and contactor coils, ballasts, and reactors.

# 5. Worked Examples

<div class="keep">

**Example A — A 100 mH inductor on 120 V, 60 Hz**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Inductive reactance | X~L~ = 2πfL | 2 × π × 60 Hz × 0.1 H | **37.70 Ω** |
| 2 | Current | I = E ÷ X~L~ | 120 V ÷ 37.70 Ω | **3.183 A** |
| 3 | Reactive power | VARs = E × I | 120 V × 3.1831 A | **381.97 VAR** |
| 4 | True power | P (ideal inductor) | θ = 90°, cos 90° = 0 | **0 W** |
| 5 | X~L~ at 50 Hz | X~L~ = 2πfL | 2 × π × 50 × 0.1 | **31.42 Ω** |

*On 50 Hz the reactance falls by 5/6, so the current rises by 6/5. A 60 Hz coil runs hotter on 50 Hz.*

</div>

<figure><img src="figures/02_series_L.png" style="width:55%"/><figcaption>Example B: two inductors in series (no mutual coupling).</figcaption></figure>

<div class="keep">

**Example B — Series inductors**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Total inductance | L~T~ = L~1~ + L~2~ | 30 mH + 50 mH | **80 mH** |
| 2 | Total reactance | X~LT~ = 2πfL~T~ | 2π × 60 × 0.08 H | **30.16 Ω** |
| 3 | Current | I = E ÷ X~LT~ | 120 V ÷ 30.16 Ω | **3.979 A** |
| 4 | Voltage across L~1~ | E~L1~ = I × X~L1~ | 3.9789 A × 11.31 Ω | **45.00 V** |
| 5 | Voltage across L~2~ | E~L2~ = I × X~L2~ | 3.9789 A × 18.85 Ω | **75.00 V** |

*The drops (45 V + 75 V) add directly to 120 V because both are in phase with each other (both are pure inductance).*

</div>

<div class="keep">

**Example C — 0.6 H, 0.4 H, and 1.2 H in parallel on 240 V, 60 Hz**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Parallel inductance | L~T~ = 1 ÷ (1/L~1~ + 1/L~2~ + 1/L~3~) | 1 ÷ (1/0.6 + 1/0.4 + 1/1.2) | **200.0 mH** |
| 2 | Total reactance | X~LT~ = 2πfL~T~ | 2π × 60 × 0.2000 H | **75.40 Ω** |
| 3 | Total current | I~T~ = E ÷ X~LT~ | 240 V ÷ 75.40 Ω | **3.183 A** |

*200 mH is less than the smallest branch (400 mH), as it must be.*

</div>

<div class="keep">

**Example D — A 2.5 H, 50 Ω relay coil switched onto 24 V DC**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Time constant | τ = L ÷ R | 2.5 H ÷ 50 Ω | **50.00 ms** |
| 2 | Final current | I = E ÷ R | 24 V ÷ 50 Ω | **480 mA** |
| 3 | Current after 1τ | i = 0.632 × I | 0.632 × 480 mA | **303.4 mA** |
| 4 | Time to full current | ≈ 5τ | 5 × 50 ms | **250 ms** |

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Inductive kick: opening an inductive circuit makes a voltage spike**

e = L × Δi/Δt. Interrupting current in a coil makes Δt tiny, so the induced voltage can be **hundreds or thousands of volts**. For example, if a 2.5 H coil carrying 0.48 A is interrupted in 1 ms, e ≈ 2.5 × 0.48 ÷ 0.001 = 1,200 V. This voltage:

* arcs and pits switch and relay contacts,
* destroys transistors and PLC outputs that drive coils without suppression (use flyback diodes on DC coils and RC snubbers or MOVs on AC coils),
* can shock you if you are in series with the coil when the circuit opens (for example, holding the leads of a large coil during an ohmmeter test).
:::

::: {.box .danger}
**Other hazards**

* **Inrush:** iron-core inductors and transformers can draw 10–40× normal current for a few cycles when energized, enough to trip breakers or weld contacts.
* **Induced voltage in parallel conductors:** a de-energized circuit run alongside an energized one can carry dangerous *induced* voltage. Ground it and test before touching.
* **Induction heating:** an AC conductor run alone through a steel box or raceway opening heats the steel (see NEC 300.20).
:::

# 7. Exceptions to the Rule

* **On DC, X~L~ = 0.** Only the winding resistance limits current. An AC contactor coil put on the same DC voltage draws many times its rated current and burns out.
* **Mutual inductance changes series totals.** If two coils share flux, L~T~ = L~1~ + L~2~ ± 2M (+ aiding, − opposing). The simple L~T~ = L~1~ + L~2~ assumes no coupling.
* **Saturation:** above a certain current the core can take no more flux, L drops sharply, and current surges. This is why transformers and motors must not be run on low frequency at full voltage.
* **Real phase angle < 90°** because of winding resistance.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* "Inductance opposes current." No: it opposes a **change** in current. On steady DC it does nothing.
* "Inductance puts current and voltage in phase." False. Current **lags** by 90°.
* Forgetting to convert mH to H before using 2πfL (100 mH = 0.1 H).
* Calling VARs "watts." A pure inductor's current is real, but its average power is zero.
* Parallel X~L~ (or L) is **smaller** than the smallest branch, not larger.
:::

# 9. Easily Overlooked Points

* Inductors in series or parallel combine exactly like resistors, and so do their reactances, *as long as they are all pure inductance*. When R and L mix, you need triangles (Worksheet 06).
* Doubling the frequency doubles X~L~ and halves the current. Halving the turns cuts L to one-quarter (L ∝ N^2^).
* Every conductor has some inductance. For long feeders and large conductors, NEC Chapter 9 Table 9 lists X~L~ per 1,000 ft. Steel conduit raises X~L~ compared with PVC or aluminum.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC 300.3(B) and 300.20(A):** all conductors of a circuit (phases, neutral, EGC) must be in the same raceway, cable, or trench so their magnetic fields cancel and do not heat surrounding steel. 300.20(B) covers single conductors passing through metal.
* **NEC Chapter 9, Table 9:** AC resistance and **reactance (X~L~)** of conductors, for voltage-drop and impedance calculations.
* **NEC 404.14(A)(3) and (B)(2):** AC general-use snap switches may carry **motor loads** of no more than **80%** of their ampere rating. AC-DC switches may carry **inductive loads** of no more than **50%** of their rating.
* **UL 508 / NEMA ICS 2:** contactor and relay ratings. AC-3/AC-4 (IEC 60947-4-1) utilization categories reflect inductive-load switching duty.
* **Vendor practice:** Allen-Bradley, Schneider, Siemens, and others sell plug-in RC, MOV, and diode **coil suppressors** for contactor coils driven by PLC outputs.
:::

<div class="pagebreak"></div>

# Practice Problems

Assume 60 Hz and ideal inductors unless stated.

<div class="prob"><span class="pn">1.</span> Find X~L~ for a 250 mH inductor at (a) 60 Hz, (b) 120 Hz, (c) 1 kHz.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">2.</span> An inductor has 754 Ω of reactance at 60 Hz. What is its inductance?</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">3.</span> A 0.5 H coil (negligible resistance) is connected to 208 V, 60 Hz. Find X~L~, I, VARs, and watts.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">4.</span> An inductor draws 2.4 A from a 120 V, 60 Hz supply. What current will it draw if the frequency is changed to 50 Hz (same voltage)? To 400 Hz?</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">5.</span> Three inductors of 20 mH, 35 mH, and 45 mH are connected in series (no mutual inductance) to 24 V at 400 Hz. Find L~T~, X~LT~, I, and the voltage across the 45 mH inductor.</div>

<div style="height:1.1in"></div>

<div class="prob"><span class="pn">6.</span> Three inductive reactances of 40 Ω, 60 Ω, and 120 Ω are in parallel across 120 V. Find each branch current, I~T~, and X~LT~. Is X~LT~ less than 40 Ω?</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">7.</span> A coil has 2.2 H of inductance and 40 Ω of wire resistance. Find (a) Q at 60 Hz and (b) its DC time constant, and (c) how long its current takes to reach full value after being switched onto DC.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">8.</span> A contactor coil rated 120 V AC draws 0.25 A at 60 Hz. Its DC resistance measures 48 Ω. If it is mistakenly connected to 120 V DC, what current flows? What happens?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">9.</span> A 4 H coil carries 1.5 A when its circuit is opened in 2 ms. Estimate the induced voltage. What device would you add across a DC coil to limit it?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">10.</span> How does inductance change if (a) the number of turns is tripled, (b) the iron core is removed, (c) the coil is made longer with the same turns?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">11.</span> True or False: (a) Inductance causes current and voltage to be in phase. (b) Inductive reactance is continual in both AC and DC circuits. (c) X~L~ = 2πfL. (d) Combined parallel X~L~ is lower than the lowest branch X~L~.</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">12.</span> Define impedance (Z) in one sentence, and explain how it differs from X~L~.</div>

<div style="height:0.6in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** 94.25, 188.50, 1,570.80 Ω · **2.** 2.000 H · **3.** 188.50 Ω, 1.103 A, 229.52 VAR, 0 W · **4.** 2.88 A; 0.36 A · **5.** 100 mH, 251.33 Ω, 95.49 mA, 10.8 V · **6.** 3, 2, 1 A; 6 A; 20 Ω (yes) · **7.** Q = 20.7; 55 ms; 275 ms · **8.** 2.5 A (10× rated); coil overheats and burns out · **9.** ≈3,000 V; flyback (freewheeling) diode · **10.** 9×; much smaller; smaller · **11.** F, F, T, T · **12.** Total AC opposition (R and X combined)

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | X~L~ at 60 Hz | X~L~ = 2πfL | 2π × 60 × 0.25 | **94.25 Ω** |
| b | X~L~ at 120 Hz | X~L~ = 2πfL | 2π × 120 × 0.25 | **188.50 Ω** |
| c | X~L~ at 1 kHz | X~L~ = 2πfL | 2π × 1000 × 0.25 | **1,570.80 Ω** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Inductance | L = X~L~ ÷ (2πf) | 754 ÷ (2π × 60) | **2.000 H** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Reactance | X~L~ = 2πfL | 2π × 60 × 0.5 | **188.50 Ω** |
| 2 | Current | I = E ÷ X~L~ | 208 ÷ 188.50 | **1.103 A** |
| 3 | Reactive power | VARs = E × I | 208 × 1.1035 | **229.52 VAR** |
| 4 | True power | P = E × I × cos 90° |  | **0 W** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | X~L~ at 60 Hz | X~L~ = E ÷ I | 120 ÷ 2.4 | **50 Ω** |
| 2 | X~L~ at 50 Hz | X~L~ ∝ f | 50 × 50/60 | **41.67 Ω** |
| 3 | I at 50 Hz | I = E ÷ X~L~ | 120 ÷ 41.67 | **2.88 A** |
| 4 | I at 400 Hz | I = E ÷ (50 × 400/60) | 120 ÷ 333.33 | **0.36 A** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Total L | L~T~ = ΣL | 20 + 35 + 45 mH | **100 mH** |
| 2 | Reactance | X~LT~ = 2πfL~T~ | 2π × 400 × 0.1 | **251.33 Ω** |
| 3 | Current | I = E ÷ X~LT~ | 24 ÷ 251.33 | **95.49 mA** |
| 4 | E on 45 mH | E = E~T~ × L~3~ ÷ L~T~ | 24 × 45/100 | **10.8 V** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Branch currents | I = E ÷ X~L~ | 120/40, 120/60, 120/120 | **3, 2, 1 A** |
| 2 | Total current | I~T~ = ΣI (all in phase) | 3 + 2 + 1 | **6 A** |
| 3 | Total reactance | X~LT~ = E ÷ I~T~ | 120 ÷ 6 | **20.00 Ω** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | Q | Q = X~L~ ÷ R | (2π × 60 × 2.2) ÷ 40 | **20.7** |
| b | τ | τ = L ÷ R | 2.2 ÷ 40 | **55 ms** |
| c | Full current | ≈ 5τ | 5 × 55 ms | **275 ms** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | DC current | I = E ÷ R (X~L~ = 0 on DC) | 120 ÷ 48 | **2.5 A** |
| 2 | Ratio | I~DC~ ÷ I~AC~ | 2.5 ÷ 0.25 | **10×** |

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Induced voltage | e = L × Δi ÷ Δt | 4 × 1.5 ÷ 0.002 | **3,000 V** |

</div>

<div class="ans"><span class="pn">10.</span>

\(a) L ∝ N^2^, so tripling the turns makes L **9×** larger. (b) Removing the iron (lower permeability) makes L **much smaller**, typically hundreds of times. (c) A longer coil (same turns) **lowers** L, because L ∝ 1/ℓ.

</div>

<div class="ans"><span class="pn">11.</span>

\(a) **False**: current lags by 90°. (b) **False**: on steady DC, X~L~ = 0. (c) **True.** (d) **True.**

</div>

<div class="ans"><span class="pn">12.</span>

**Impedance (Z)** is the *total* opposition to AC current, in ohms, combining resistance and reactance (Z = E~T~ ÷ I~T~). X~L~ is only the part of the opposition caused by inductance. A real coil's Z is the right-triangle combination of its R and X~L~ (Worksheet 06).

</div>
