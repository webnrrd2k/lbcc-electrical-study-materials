---
title: "Worksheet 13 — Split-Phase Motors: Resistance-Start and Capacitor-Start"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 8 (10/19): Resistance-start induction-run motors, dual-voltage split-phase motors; Lab 3 (Split-Phase Motors 3A and 3B) |
| **Read** | Delmar Unit 33 (Single-Phase Motors), sections 33-1 to 33-5; Unit 34 (Motor Installation) for NEC sizing |
| **Homework / test** | 212 Single-Phase Motor Problems No. 1; Test No. 3 (Single-Phase Motors) |
| **You should be able to** | Explain why a single-phase motor needs a second winding to start; compare resistance-start and capacitor-start motors; describe centrifugal switches and starting relays; connect and reverse dual-voltage motors; and size the conductors and overloads for a single-phase motor. |

</div>

# 1. The Main Idea

A three-phase motor starts by itself because three currents 120° apart create a **rotating magnetic field**. A single winding on single-phase power creates only a **pulsating** field. It grows, collapses, and reverses along one axis, but it doesn't rotate, so a stopped rotor gets equal pushes in both directions and **produces no starting torque**. (Once spinning, it will keep running in whichever direction it was pushed.)

**Split-phase motors** solve this by "splitting" the single phase into two currents that are out of phase, flowing in two windings that are 90° apart in the stator:

* The **run (main) winding**: large wire, deep in the slots, low resistance, **high inductive reactance**. Its current lags the voltage a lot.
* The **start (auxiliary) winding**: small wire, near the top of the slots, **high resistance**, less reactance. Its current lags less.

Two out-of-phase currents in two windings 90° apart make a (somewhat lumpy) **rotating field**, and the motor starts. At about **75% of full speed** a switch disconnects the start winding, and the motor runs on the run winding alone.

<div style="text-align:center"><figure style="display:inline-block;width:57.0%;vertical-align:top;margin:0 0.8%"><img src="figures/13_rsir.png" style="width:100%"/><figcaption>Resistance-start induction-run motor</figcaption></figure><figure style="display:inline-block;width:23.8%;vertical-align:top;margin:0 0.8%"><img src="figures/13_rsir_phasor.png" style="width:100%"/><figcaption></figcaption></figure></div>

# 2. The Math

| Quantity | Formula | Notes |
|---|---|---|
| Synchronous speed | N~s~ = 120 × f ÷ P | P = poles; 4-pole, 60 Hz: 1,800 RPM |
| Slip | %S = (N~s~ − N~r~) ÷ N~s~ × 100 | Typical 3–5% at full load |
| Starting torque | T~start~ ∝ I~s~ × I~r~ × sin α | α = phase angle between start and run currents |
| Horsepower and torque | HP = T(lb·ft) × RPM ÷ 5,252 | 1 HP = 746 W |
| Input current | I = HP × 746 ÷ (E × Eff × PF) | Use NEC tables for conductor sizing, not this |
| Capacitor for 90° shift | X~C~ = X~s~ + R~s~ ÷ tan θ~r~ | θ~r~ = run-winding impedance angle (derived in Example B) |

<figure><img src="figures/13_torque_angle.png" style="width:55%"/><figcaption>Torque depends on the sine of the angle between the two winding currents.</figcaption></figure>

# 3. Going Deeper

**Resistance-start induction-run (RSIR).** The phase difference comes only from the start winding being more resistive. That gives only about **40°** between the currents (Delmar), so starting torque is modest (roughly 100–150% of full-load torque), and starting current is high. Uses: small fans, blowers, washing machines, light-duty tools.

**Capacitor-start induction-run (CSIR).** An **AC electrolytic capacitor** in series with the start winding and the switch makes the start current **lead** the voltage. The angle between the start and run currents approaches **90°**, which gives the best starting torque (often 250–400% of full-load torque) with *less* starting current. The capacitor is **intermittent-duty**: it is rated for only a few seconds of use at a time. Running characteristics are the same as RSIR, because the start circuit is out once the motor is up to speed. Uses: compressors, pumps, conveyors, machine tools.

<div style="text-align:center"><figure style="display:inline-block;width:26.6%;vertical-align:top;margin:0 0.8%"><img src="figures/13_csir_phasor.png" style="width:100%"/><figcaption></figcaption></figure><figure style="display:inline-block;width:26.6%;vertical-align:top;margin:0 0.8%"><img src="figures/13_rsir_phasor.png" style="width:100%"/><figcaption></figcaption></figure></div>

**Disconnecting the start winding.** The start winding (and start capacitor) is not built for continuous current and would overheat in seconds if left in the circuit.

* **Centrifugal switch:** normally closed contacts on the end bell, opened by flyweights on the shaft at about 75% speed. You hear it "click" when the motor stops.
* **Hermetically sealed motors** (refrigeration compressors) can't use a centrifugal switch (arcing in refrigerant). Delmar lists three **external starting relays**:
    1. **Hot-wire relay:** a resistance wire heated by line current expands and opens the start contact. It doubles as an overload.
    2. **Current relay:** a coil of **a few turns of large wire** in series with the run winding. High starting current pulls in its normally open contact to connect the start winding; as the current falls, the contact drops out.
    3. **Solid-state starting relay:** electronic (often a PTC thermistor) replacement for the current relay or centrifugal switch.
* (A **potential relay**, which senses start-winding voltage, is used with capacitor-start capacitor-run motors: Worksheet 14.)

**Dual-voltage motors (115/230 V).** The run winding is made of two halves (leads **T1–T2** and **T3–T4**). They are connected in **parallel for 115 V** and in **series for 230 V**, so each half always sees about 115 V. The start winding (**T5–T8**, or T5–T6 and T7–T8 when it has two sections) is connected to see 115 V in either case. **To reverse rotation, swap the start-winding leads (T5 and T8) relative to the run winding.** Always follow the nameplate connection diagram: lead markings vary between manufacturers.

# 4. Key Supporting Ideas

* A split-phase motor runs at a speed slightly below synchronous speed (slip), like any induction motor. Running speed is not adjustable except by changing poles (Worksheet 14).
* **Reversing** requires reversing *either* the start winding *or* the run winding, not both. Swapping the two line leads alone does nothing (both windings reverse together).
* Most split-phase motors can only be reversed **at rest**. Reversing while running at speed does nothing until the motor stops, because the start winding is disconnected.
* Thermal protectors (inherent "TP" or "thermally protected" on the nameplate) open on overheating and may **reset automatically**.

# 5. Worked Examples

<div class="keep">

**Example A — RSIR at start: run winding Z = 2 + j3.5 Ω, start winding Z = 8 + j4 Ω, 120 V**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Run-winding current | I~r~ = E ÷ Z~r~ | 120∠0° ÷ 4.03 ∠ 60.26° | **29.77 ∠ -60.26° A** |
| 2 | Start-winding current | I~s~ = E ÷ Z~s~ | 120∠0° ÷ 8.94 ∠ 26.57° | **13.42 ∠ -26.57° A** |
| 3 | Angle between them | α = θ~s~ − θ~r~ | -26.57° − (-60.26°) | **33.69°** |
| 4 | Line current at start | I~L~ = I~r~ + I~s~ (phasor) |  | **41.60 ∠ -49.95° A** |
| 5 | Relative torque | I~s~ I~r~ sin α | 13.42 × 29.77 × sin 33.69° | **221.54 (units)** |

</div>

<div class="keep">

**Example B — Choosing a start capacitor for a 90° split (same motor)**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Run-winding angle | θ~r~ = tan⁻¹(X~r~ ÷ R~r~) | tan⁻¹(3.5 ÷ 2) | **60.26°** |
| 2 | Required X~C~ | X~C~ = X~s~ + R~s~ ÷ tan θ~r~ | 4 + 8 ÷ tan 60.26° | **8.57 Ω** |
| 3 | Capacitance | C = 1 ÷ (2πfX~C~) | 1 ÷ (2π × 60 × 8.57) | **309.5 µF** |
| 4 | New start current | I~s~ = E ÷ (R~s~ + j(X~s~ − X~C~)) | 120 ÷ 9.21 ∠ -29.74° | **13.02 ∠ 29.74° A** |
| 5 | New angle α | θ~s~ − θ~r~ | 29.74° − (-60.26°) | **90.00°** |
| 6 | Relative torque | I~s~ I~r~ sin α | 13.02 × 29.77 × sin 90.00° | **387.69 (units)** |

*Why: for a 90° split, the start-winding impedance angle must be θ~r~ − 90°, so tan(θ~r~ − 90°) = −1/tan θ~r~ = (X~s~ − X~C~)/R~s~. Torque rose by about 1.75× compared with Example A.*

</div>

<div class="keep">

**Example C — A 4-pole, 1/2 HP motor running at 1,725 RPM**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Synchronous speed | N~s~ = 120f ÷ P | 120 × 60 ÷ 4 | **1,800 RPM** |
| 2 | Slip | %S = (N~s~ − N~r~) ÷ N~s~ × 100 | (1800 − 1725) ÷ 1800 × 100 | **4.17 %** |
| 3 | Full-load torque | T = HP × 5252 ÷ RPM | 0.5 × 5252 ÷ 1725 | **1.52 lb·ft** |

</div>

<div class="keep">

**Example D — NEC sizing: 1/2 HP, 115 V, 1φ motor, nameplate 9.2 A, service factor 1.15**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Table FLC (NEC Table 430.248) | 1/2 HP, 115 V |  | **9.8 A** |
| 2 | Branch conductor ampacity | 430.22: 125% × FLC | 1.25 × 9.8 A | **12.25 A** |
| 3 | Overload (SF 1.15) | 430.32(A)(1): 125% × nameplate | 1.25 × 9.2 A (nameplate) | **11.50 A** |
| 4 | Inverse-time breaker max | Table 430.52: 250% × FLC | 2.5 × 9.8 A | **24.5 A → 25 A std (240.6)** |

*NEC 430.6(A): use the TABLE current for conductors and short-circuit protection, and the NAMEPLATE current for overloads.*

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Split-phase motor hazards**

* **Start winding stuck in the circuit** (welded centrifugal switch or stuck relay): the start winding overheats in seconds. Symptoms: burning smell, the overload trips, the motor reaches speed but heats rapidly.
* **Start circuit open** (broken switch, open capacitor, open start winding): the motor **hums but won't start**. It draws locked-rotor current (5–7× FLC) until the protector trips, and it can be "started" by spinning the shaft by hand. **Don't do that.** Lock it out and repair it.
* **Start capacitors** can hold a charge. Discharge through a resistor and verify before handling. A failed electrolytic can vent or burst.
* **Automatic-reset thermal protectors** can restart the motor without warning once it cools. Never assume a stopped motor is off. Lock out and verify (NFPA 70E Article 120; OSHA 1910.147). NEC 430.43 prohibits automatic-restart overloads where an unexpected restart could injure someone.
* **Rotating shafts, belts, and pulleys:** guard them and keep loose clothing and hair clear.
:::

# 7. Exceptions to the Rule

* **Dual-voltage motors without two start windings:** some have one 115 V start winding connected across only one half of the run winding when on 230 V.
* **PSC motors** (Worksheet 14) never disconnect the auxiliary winding and have no centrifugal switch.
* **Hermetic compressors** are sized by NEC Article 440 (rated-load current, RLA, and branch-circuit selection current), not by Article 430 horsepower tables.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* "Swap L1 and L2 to reverse." That reverses both windings at once, so the rotation doesn't change. **Swap the start-winding leads** (T5 and T8).
* Thinking the start winding has *more* inductance. It has *more resistance* and less reactance. The run winding is the inductive one.
* Calling the RSIR phase shift 90°. It is about **40°**. Only the capacitor-start gets close to 90°.
* Picking a "bigger" start capacitor for more torque. Too much capacitance pushes the angle past 90° and *reduces* torque, as does too little (Delmar).
* Sizing conductors from the nameplate amps. NEC 430.6(A) requires the **table** FLC.
:::

# 9. Easily Overlooked Points

* The centrifugal switch must **close** again when the motor slows down, or the motor won't restart. A dirty or worn switch shows up as "starts sometimes."
* The **current relay** must match the motor's current (it is calibrated). A wrong relay either never connects the start winding or never drops it out.
* The motor's **service factor** (SF) and **temperature rise** decide the overload percentage (115% vs. 125%).
* In Lab 3 you measured start and run winding resistances. **The start winding has the higher resistance**: that is how you identify it on an unmarked motor.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC 430.6(A):** table FLC for conductors and short-circuit/ground-fault protection; nameplate for overloads. **Table 430.248:** single-phase motor FLC.
* **NEC 430.22:** branch conductors ≥ 125% of FLC. **NEC 430.32:** overload protection (125% for SF ≥ 1.15 or temperature rise ≤ 40 °C; 115% otherwise). **NEC 430.52 and Table 430.52:** branch short-circuit/ground-fault protective device maximums (for example, inverse-time breaker 250%, dual-element fuse 175%).
* **NEC 430.43:** automatic restarting. **NEC 430.102 and 430.109:** disconnecting means (in sight from the motor and controller).
* **NEC 430.7:** nameplate marking (including code letter and thermal protection). **NEC Article 440:** hermetic refrigerant motor-compressors.
* **NEMA MG 1:** motor definitions, design letters, and lead markings (T1–T8). **OSHA 1910.147:** lockout/tagout.
:::

<div class="pagebreak"></div>

# Practice Problems

<div class="prob"><span class="pn">1.</span> Why won't a single-phase induction motor with only one winding start by itself, and what does a split-phase motor add?</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">2.</span> List the three types of split-phase motors (Delmar 33–2).</div>

<div style="height:0.5in"></div>

<div class="prob"><span class="pn">3.</span> The starting torque of a split-phase motor is determined by three factors. Name them.</div>

<div style="height:0.5in"></div>

<div class="prob"><span class="pn">4.</span> A motor's start and run currents are 6 A and 10 A. Compare the relative starting torque when they are 40° apart (RSIR) and 90° apart (CSIR).</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">5.</span> At start, a 120 V split-phase motor's run winding is 1.5 + j4.0 Ω and its start winding is 6.0 + j3.0 Ω. Find each winding current (polar), the angle between them, and the total line current.</div>

<div style="height:1.1in"></div>

<div class="prob"><span class="pn">6.</span> For the motor in problem 5, what capacitor (µF) in series with the start winding would make the start current lead the run current by exactly 90°?</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">7.</span> Find the synchronous speed of a 6-pole motor on 60 Hz, and the slip if it runs at 1,140 RPM.</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">8.</span> A 1 HP, 1,725 RPM motor delivers rated output. Find its full-load torque in lb·ft. If its efficiency is 72% and PF is 0.68 on 115 V, estimate its current.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">9.</span> What is the purpose of the centrifugal switch? At about what speed does it operate? What happens if it sticks open? Closed?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">10.</span> Name the three external starting relays used on sealed (hermetic) motors, and identify the one with a coil of a few turns of large wire that senses current.</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">11.</span> A dual-voltage split-phase motor has run windings T1–T2 and T3–T4 and a start winding T5–T8. (a) How are the run windings connected for 115 V? For 230 V? (b) How do you reverse it?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">12.</span> NEC sizing: a 1 HP, 230 V single-phase motor has a nameplate current of 7.6 A and a service factor of 1.0. Find (a) the table FLC, (b) the minimum conductor ampacity, (c) the maximum overload setting, and (d) the maximum inverse-time breaker per Table 430.52 (before rounding up).</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">13.</span> A motor hums but doesn't start. If you give the shaft a spin, it runs in that direction. What are the likely causes (name at least three), and what is the safe way to troubleshoot?</div>

<div style="height:0.7in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** Pulsating field; add an out-of-phase start winding · **2.** RSIR, CSIR, CSCR/PSC · **3.** Run field, start field, phase angle · **4.** 1.56× more torque at 90° · **5.** 28.09 ∠ -69.44° A; 17.89 ∠ -26.57° A; 42.88°; 42.96 A · **6.** 5.25 Ω → 505.3 µF · **7.** 1,200 RPM; 5% · **8.** 3.04 lb·ft; 13.25 A (NEC table: 16 A) · **9.** Drops start winding at ≈75% speed · **10.** Hot-wire, current, solid-state; current relay · **11.** Parallel 115 V, series 230 V; swap T5/T8 · **12.** 8.0 A; 10 A; 8.74 A; 20 A · **13.** Open start circuit (switch, capacitor, winding, relay)

---

<div class="ans"><span class="pn">1.</span>

A single winding on single-phase power produces a **pulsating** (non-rotating) field, so the stopped rotor gets equal and opposite torques and the **net starting torque is zero**. The split-phase motor adds a **start (auxiliary) winding** placed 90° from the run winding and carrying a current that is **out of phase** with the run current. The two together produce a rotating field.

</div>

<div class="ans"><span class="pn">2.</span>

\(1) **Resistance-start induction-run**, (2) **capacitor-start induction-run**, (3) **capacitor-start capacitor-run (permanent split capacitor)**.

</div>

<div class="ans"><span class="pn">3.</span>

\(1) The strength of the **run-winding** magnetic field, (2) the strength of the **start-winding** magnetic field, and (3) the **phase angle** between the start and run currents.

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | At 40° | I~s~I~r~ sin α | 6 × 10 × sin 40° | **38.57** |
| 2 | At 90° | I~s~I~r~ sin 90° | 6 × 10 × 1 | **60.00** |
| 3 | Ratio | 90° ÷ 40° |  | **1.56×** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | I~run~ | E ÷ Z~r~ | 120 ÷ 4.27 ∠ 69.44° | **28.09 ∠ -69.44° A** |
| 2 | I~start~ | E ÷ Z~s~ | 120 ÷ 6.71 ∠ 26.57° | **17.89 ∠ -26.57° A** |
| 3 | Angle α | θ~s~ − θ~r~ |  | **42.88°** |
| 4 | Line current | I~r~ + I~s~ |  | **42.96 ∠ -52.98° A** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | θ~r~ | tan⁻¹(4.0 ÷ 1.5) |  | **69.44°** |
| 2 | X~C~ | X~s~ + R~s~ ÷ tan θ~r~ | 3.0 + 6.0 ÷ tan 69.44° | **5.25 Ω** |
| 3 | C | 1 ÷ (2πfX~C~) | 1 ÷ (2π × 60 × 5.25) | **505.3 µF** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | N~s~ | 120f ÷ P | 120 × 60 ÷ 6 | **1,200 RPM** |
| 2 | Slip | (N~s~ − N~r~) ÷ N~s~ × 100 | (1200 − 1140) ÷ 1200 × 100 | **5.00 %** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Torque | HP × 5252 ÷ RPM | 1 × 5252 ÷ 1725 | **3.04 lb·ft** |
| 2 | Current | HP × 746 ÷ (E × Eff × PF) | 746 ÷ (115 × 0.72 × 0.68) | **13.25 A** |

</div>

<div class="ans"><span class="pn">9.</span>

It **disconnects the start winding** (and start capacitor) once the motor nears running speed, at about **75% of full speed**. **Stuck open:** the start winding is never connected, so the motor hums, won't start, draws locked-rotor current, and trips on thermal overload. **Stuck closed:** the start winding stays energized, overheats, and burns out (or the overload trips repeatedly).

</div>

<div class="ans"><span class="pn">10.</span>

**Hot-wire relay, current relay, solid-state starting relay.** The **current relay** has a coil of a few turns of large wire in series with the run winding.

</div>

<div class="ans"><span class="pn">11.</span>

\(a) **115 V:** the run halves in **parallel** (T1 with T3, T2 with T4). **230 V:** in **series** (T2 to T3, line to T1 and T4). Each half always sees about 115 V. The start winding is connected so it also sees 115 V. (b) **Reverse the start-winding leads (T5 and T8)** relative to the run winding. Follow the nameplate diagram, since connections vary.

</div>

<div class="ans"><span class="pn">12.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | Table 430.248 | 1 HP, 230 V |  | **8.0 A** |
| b | Conductor | 125% × FLC | 1.25 × 8.0 | **10.0 A** |
| c | Overload | 115% × nameplate (SF 1.0) | 1.15 × 7.6 | **8.74 A** |
| d | Breaker max | 250% × FLC | 2.5 × 8.0 | **20.0 A** |

</div>

<div class="ans"><span class="pn">13.</span>

The start circuit is open: (1) **centrifugal switch contacts open** or dirty, (2) **open start capacitor** (CSIR), (3) **open start winding**, (4) a **failed starting relay** on hermetic motors. Safe approach: **lock out**, discharge the capacitor, then test the switch, capacitor (with a capacitance meter), and start-winding continuity with an ohmmeter. Don't hand-start a motor.

</div>
