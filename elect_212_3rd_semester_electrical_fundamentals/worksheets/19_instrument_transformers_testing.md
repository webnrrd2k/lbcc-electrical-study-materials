---
title: "Worksheet 19 — Instrument Transformers (PTs and CTs) and Transformer Testing"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 14 (11/30): Instrument transformers (potential and current transformers); transformer testing |
| **Read** | Class slides *Basic Transformers* (instrument transformers, testing and maintenance); Delmar Unit 27 |
| **Homework / labs / test** | Transformer Practice Problems #3; Labs 8–10 (polarity, impedance, and ratio testing); Test No. 4 (due 12/14) |
| **You should be able to** | Calculate CT and PT ratios, multi-tap and multiple-pass CT ratios, meter multipliers, and burden; state the never-open-a-CT and never-short-a-PT rules; and interpret insulation-resistance, polarization-index, and turns-ratio test results. |

</div>

# 1. The Main Idea

Meters and relays can't be connected directly to a 12,470 V bus or a 3,000 A feeder. **Instrument transformers** scale those values down to small, standard, safe ones, and they **isolate** the instruments (and the technician) from the primary:

|  | Potential (voltage) transformer, **PT / VT** | Current transformer, **CT** |
|---|---|---|
| Steps down | Voltage | Current |
| Connected | In **parallel** (across the circuit) | In **series** (the conductor passes through it) |
| Standard secondary | **120 V** (115 V on older systems) | **5 A** at rated primary current (1 A also common) |
| Ratio written as | 7,200:120 (60:1) | 600:5 (120:1) |
| **NEVER** | **Short** the secondary: huge current | **Open** the secondary with primary current flowing: **lethal voltage** |
| Protection | Primary (and often secondary) **fused** | **No fuses** in the secondary, ever; shorting blocks instead |

A CT is a **current source**: its secondary current is set by the primary current, whatever is connected. A PT is a **voltage source**, like any ordinary transformer. That single difference explains both "never" rules.

# 2. The Math

| Quantity | Formula | Notes |
|---|---|---|
| CT ratio | I~P~ ÷ I~S~ = N~S~ ÷ N~P~; 600:5 = 120:1 | Shortcut for …:5 ratios: double the first number, drop a zero |
| Primary current from meter | I~P~ = I~meter~ × (CT ratio) | |
| Multiple passes through a window CT | effective ratio = nameplate ratio ÷ passes | Count passes **through the window** |
| Multi-tap CT | ratio = turns between the two taps used | Unused taps left open |
| PT ratio | E~P~ ÷ E~S~ | 14,400:120 = 120:1 |
| Meter multiplier (watts, VARs, kWh) | M = CT ratio × PT ratio | Primary kW = meter reading × M |
| Burden | VA = I~S~^2^ × Z~burden~ (25 × Z at 5 A) | Z includes meters, relays, **and lead resistance (round trip)** |
| Relay class (C-rating) | C100, C200, C400, C800: secondary volts at **20 × rated** (100 A) without exceeding 10% error | Max burden Z = C-rating ÷ 100 A |
| Insulation-resistance temperature correction | R~20\ °C~ ≈ R~T~ × 2^(T\ −\ 20)/10^ | Resistance roughly halves per 10 °C rise |
| Polarization index | PI = R~10\ min~ ÷ R~1\ min~ | ≥ 2.0 generally acceptable; < 1.0 dangerous |
| Dielectric absorption ratio | DAR = R~60\ s~ ÷ R~30\ s~ | |
| Turns-ratio test deviation | % dev = (measured − calculated) ÷ calculated × 100 | NETA: within 0.5% of calculated |

# 3. Going Deeper

**Why you must never open a CT secondary.** The CT's primary current is set by the load, not by the CT. Normally the secondary current produces flux that **cancels** almost all of the primary's flux, so the core runs at low flux density and the secondary voltage is tiny (a few volts). Open the secondary and nothing cancels the primary flux: the core is driven deep into **saturation** every half-cycle, and the rapid flux changes induce **thousands of volts** in the many-turn secondary. That voltage can kill, arc across terminals, and permanently damage the CT's insulation and accuracy. **Short the secondary** (shorting block or make-before-break test switch) **before** removing any meter or relay, and keep spare CTs shorted in storage.

**Why you must never short a PT secondary.** A PT is an ordinary step-down transformer with a very small VA rating. A short on its 120 V secondary draws enormous current, limited only by the winding impedance, which burns up the PT and can produce a high-voltage fault on the primary. PTs are **fused** on the primary, and PT test switches **open** (not short) the secondary.

**Burden and accuracy.** Everything on the CT secondary, including the **wire**, is burden. Long runs of small wire to a remote relay panel can exceed the CT's rating, causing errors and saturation during faults, exactly when relays need to work. Metering CTs are specified by accuracy class (for example **0.3 at B-0.5**: within 0.3% when the burden is 0.5 Ω). Relaying CTs are rated **C100–C800**. The excitation curve's **knee point** marks where the core begins to saturate.

**Polarity.** CTs are marked H1 (primary) and X1 (secondary), often with a dot. *In on polarity, out on polarity:* when primary current enters H1, secondary current leaves X1. Reversed CT polarity makes wattmeters run backward and makes differential relays trip on normal load.

<div style="text-align:center"><figure style="display:inline-block;width:53.2%;vertical-align:top;margin:0 0.8%"><img src="figures/19_ct_circuit.png" style="width:100%"/><figcaption>CT secondary circuit with a shorting block.</figcaption></figure><figure style="display:inline-block;width:38.0%;vertical-align:top;margin:0 0.8%"><img src="figures/19_saturation.png" style="width:100%"/><figcaption></figcaption></figure></div>

**Transformer testing (acceptance and maintenance).** NETA ATS (acceptance) and MTS (maintenance) list the tests:

* **Insulation resistance (megger):** DC test voltage applied winding-to-winding and winding-to-ground for 1 to 10 minutes. Correct readings to **20 °C**, compare with baseline and with NETA's minimums, and compute the **PI**. Discharge the winding afterward for at least as long as the test lasted (four times as long is often recommended).
* **Turns ratio (TTR):** a low-voltage ratio test on **every tap**, which also confirms polarity. Within **0.5%** of calculated.
* **Winding resistance:** low-resistance (DC) measurement on every tap. It finds loose connections and bad tap-changer contacts. Compare phases with each other (within about 2–5%).
* **Insulation power factor / dissipation factor** ("Doble" test) and **excitation current.** Liquid-filled units also get **dissolved-gas analysis (DGA)** and oil dielectric tests.
* **CT tests (NETA 7.10.1):** ratio, polarity, excitation (saturation) curve, insulation resistance, and burden. **PT tests (7.10.2):** ratio, polarity, insulation resistance.
* **Infrared thermography** under load finds hot connections (NFPA 70B).

# 4. Key Supporting Ideas

* **Ground the CT/PT secondary at one point only.** It protects against a primary-to-secondary insulation failure. Two grounds create a parallel current path and errors.
* **Make-before-break test switches:** on a CT test switch the shorting contact closes **before** the blade opens.
* **Window CTs** let you add primary turns (multiple passes) to improve the reading on a lightly loaded circuit.
* Instruments read **secondary** values. Revenue meters are programmed with the CT and PT ratios; panel meters are scaled.
* Never **megger a CT secondary** with the primary energized (even with no load) and never apply a megger to solid-state relays and meters: disconnect them first.

# 5. Worked Examples

<div class="keep">

**Example A — A 600:5 window CT on a 450 A feeder**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | CT ratio as N:1 | 600 ÷ 5 |  | **120 : 1** |
| 2 | Secondary current at 450 A | I~S~ = I~P~ ÷ 120 | 450 ÷ 120 | **3.75 A** |
| 3 | With 2 primary passes | effective ratio = 600:5 ÷ 2 |  | **300:5 (60:1)** |
| 4 | Secondary current, 2 passes | 450 ÷ 60 |  | **7.50 A, over the 5 A rating!** |

*Adding passes raises the secondary current. Use them only on lightly loaded circuits.*

</div>

<div class="keep">

**Example B — Burden check: a C100 relaying CT feeds a 0.10 Ω relay and a 0.02 Ω meter through 220 ft (one way) of #10 copper (1.21 Ω/1000 ft, NEC Ch. 9 Table 8)**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Lead resistance (#10 Cu, round trip) | 2 × L × Ω/1000 ft | 2 × 220 × 1.21 ÷ 1000 | **0.532 Ω** |
| 2 | Total burden | Z~relay~ + Z~meter~ + Z~leads~ | 0.10 + 0.02 + 0.532 | **0.652 Ω** |
| 3 | Burden VA at 5 A | I² × Z | 25 × 0.652 | **16.3 VA** |
| 4 | C100 limit | 100 V ÷ 100 A |  | **1.0 Ω max** |
| 5 | Voltage needed at 20× (fault) | 100 A × Z~total~ | 100 × 0.652 | **65.2 V (OK, < 100 V)** |

</div>

<div class="keep">

**Example C — A wattmeter on 400:5 CTs and 7,200:120 PTs reads 312 W**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | CT ratio | 400 ÷ 5 |  | **80** |
| 2 | PT ratio | 7,200 ÷ 120 |  | **60** |
| 3 | Multiplier | CT × PT | 80 × 60 | **4,800** |
| 4 | Primary power | reading × M | 312 W × 4,800 | **1,497.6 kW** |

</div>

<div class="keep">

**Example D — Megger test at 40 °C: 350 MΩ at 1 minute, 820 MΩ at 10 minutes**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Correction factor (40 → 20 °C) | 2^(40\ −\ 20)/10^ | 2² | **4** |
| 2 | Corrected 1-min reading | R × 4 | 350 × 4 | **1400 MΩ** |
| 3 | PI | R~10~ ÷ R~1~ (same temperature) | 820 ÷ 350 | **2.34** |

*PI ≥ 2: the insulation is dry and in good condition. Record the readings as the baseline for future tests.*

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Instrument-transformer and testing hazards**

* **Open CT secondary under load:** thousands of volts, arcing, fire, and permanent CT damage. Short it first at the shorting block. Never fuse a CT secondary.
* **Shorted PT secondary:** destroys the PT and can cause a primary fault. PT secondaries are fused; PT test switches open.
* **PT backfeed:** energizing a PT secondary (for example from a test set) puts full primary voltage on the primary bus. **Pull the PT primary fuses** or open the PT disconnect before injecting voltage.
* **Megger test voltage** (500–5,000 V DC) charges winding capacitance. **Discharge and ground** the winding after every test. Never touch leads during a test.
* **Instrument-transformer secondaries are in the arc-flash boundary of the primary equipment**: apply NFPA 70E (Article 130 work permits and PPE, Article 120 for establishing an electrically safe work condition).
* **Removing the secondary ground** from an energized CT or PT leaves the secondary floating at an unknown, possibly primary, voltage if insulation fails.
:::

# 7. Exceptions to the Rule

* **1 A secondary CTs** are common in modern relaying and long-lead installations: burden VA falls by 25× for the same wire.
* **Clamp-on (split-core) CTs** used with handheld meters and power analyzers often have **built-in burden resistors** or a voltage output (for example 1 mV/A), so opening their leads is safe. Check the data sheet before assuming this.
* **Capacitive voltage transformers (CVTs)** replace PTs at transmission voltages (115 kV and up).
* Insulation resistance doesn't have one "pass" value. **Trend** (comparison with baseline) matters more than any single reading.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* Mixing up the two rules: **never OPEN a CT, never SHORT a PT.** (Memory aid: a CT is like a current source; a PT is like a voltage source.)
* Getting the multiple-pass ratio backward: **more passes = smaller effective ratio = more secondary current**.
* Counting loops around the CT body instead of **passes through the window**.
* Forgetting the round trip (×2) when calculating lead burden.
* Comparing megger readings taken at different temperatures without correcting them.
* "In on polarity, out on polarity": secondary current **leaves** X1 when primary current enters H1.
:::

# 9. Easily Overlooked Points

* **Accuracy depends on the tap:** a multi-ratio CT used on a low tap has a lower effective C-rating (rating × turns used ÷ full turns).
* PT and CT ratios must be **entered in the meter** or SCADA (Supervisory Control and Data Acquisition) transducer. A wrong multiplier is a billing error.
* Keep CT shorting screws in the shorting block's storage position (not lost) so the block can be re-shorted quickly.
* Record nameplate, test results, temperature, humidity, and test voltage every time. NETA requires results to be reported and compared.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **IEEE C57.13:** instrument-transformer requirements (accuracy classes, B-burdens, C-ratings, polarity markings). **IEEE C57.13.1:** field testing of relaying CTs.
* **NETA ATS / MTS:** Section 7.2 (transformers), **7.10 (instrument transformers: 7.10.1 CTs, 7.10.2 VTs)**, and the insulation-resistance and TTR test-value tables. TTR acceptance: within 0.5% of calculated.
* **IEEE 43:** insulation-resistance and PI testing of rotating machines (the PI ≥ 2.0 guideline also used for transformers). **IEEE C57.12.90 / C57.152:** transformer test code and field-testing guide.
* **NFPA 70B:** electrical equipment maintenance (now a required standard: periodic testing, thermography). **NFPA 70E:** Articles 110, 120, 130.
* **NEC 230.82(4) and 230.82(5):** instrument transformers and meters are allowed on the supply side of the service disconnect. **NEC 408.52:** instrument and control circuits in switchboards (protection).
* **Vendor practice:** Megger, Fluke, and Doble publish application guides for insulation, TTR, and CT testing. Metering CT data sheets (for example ITI/GE, ABB) list ratio, accuracy class, rating factor, and burden.
:::

<div class="pagebreak"></div>

# Practice Problems

<div class="prob"><span class="pn">1.</span> A 600:5 CT carries 420 A in its primary. Find the CT ratio as N:1 and the secondary current.</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">2.</span> An ammeter connected to a 400:5 CT reads 3.2 A. What is the primary current?</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">3.</span> The primary conductor is passed three times through a 300:5 window CT. Find the effective ratio. The ammeter reads 4.0 A: what is the primary current?</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">4.</span> A multi-ratio CT has taps X1 (0 turns), X2 (40 turns), X3 (100 turns), and X4 (160 turns), measured from X1. Which taps give 300:5? Which give the full 800:5?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">5.</span> A 7,200:120 V PT feeds a voltmeter that reads 117.5 V. Find the PT ratio and the primary voltage.</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">6.</span> A kWh meter is connected through 200:5 CTs and 4,200:120 PTs. Find the meter multiplier. If the dial advances 650 kWh in a month, what energy was delivered on the primary?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">7.</span> A CT feeds a relay (0.05 Ω) and an ammeter (0.03 Ω) through 300 ft (one way) of #12 copper (1.93 Ω/1000 ft). Find the total burden in ohms and in VA at 5 A. Will a C100 CT reach 20× rated current without saturating?</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">8.</span> A megger reading on a transformer winding is 250 MΩ at 30 °C (1 min). Correct it to 20 °C. The 10-minute reading is 300 MΩ: find the PI and interpret it.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">9.</span> A TTR test on a 480–120 V transformer measures a ratio of 4.031 on the nominal tap. Find the % deviation. Does it pass NETA acceptance?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">10.</span> Explain why a CT secondary must never be opened while primary current flows, and give the correct procedure for removing a meter from a CT circuit.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">11.</span> Why must a PT secondary never be shorted, and how is a PT protected?</div>

<div style="height:0.5in"></div>

<div class="prob"><span class="pn">12.</span> List the acceptance tests you would perform on a new dry-type distribution transformer before energizing it, and one reason for each.</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">13.</span> True or False: (a) CTs are connected in series with the load. (b) A CT secondary should be fused. (c) Burden includes the resistance of the secondary leads. (d) Megger readings should be corrected to a common temperature before comparison.</div>

<div style="height:0.5in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** 120:1; 3.5 A · **2.** 256 A · **3.** 100:5; 80 A · **4.** X2–X3; X1–X4 · **5.** 60:1; 7,050 V · **6.** 1,400; 910 MWh · **7.** 1.238 Ω, 30.9 VA; no: it needs 124 V (use #10 wire, a 1 A CT, or a C200 CT) · **8.** 500 MΩ; PI 1.2 (questionable: moisture/contamination likely; investigate) · **9.** 0.78%; fails (>0.5%) · **10.** Core saturates → kV; short first, then remove · **11.** Huge fault current; fused primary · **12.** Visual, IR/PI, TTR, winding resistance, polarity · **13.** T, F, T, T

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Ratio | 600 ÷ 5 |  | **120 : 1** |
| 2 | I~S~ | 420 ÷ 120 |  | **3.50 A** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Ratio | 400 ÷ 5 |  | **80** |
| 2 | I~P~ | 3.2 × 80 |  | **256 A** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Effective ratio | 300:5 ÷ 3 |  | **100:5 (20:1)** |
| 2 | I~P~ | 4.0 × 20 |  | **80 A** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Turns needed for 300:5 | 300 ÷ 5 |  | **60 turns** |
| 2 | Tap pair | 100 − 40 |  | **X2–X3** |
| 3 | 800:5 | 800 ÷ 5 = 160 turns |  | **X1–X4** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Ratio | 7,200 ÷ 120 |  | **60 : 1** |
| 2 | E~P~ | 117.5 × 60 |  | **7,050 V** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | CT ratio | 200 ÷ 5 |  | **40** |
| 2 | PT ratio | 4,200 ÷ 120 |  | **35** |
| 3 | Multiplier | 40 × 35 |  | **1,400** |
| 4 | Primary energy | 650 × 1,400 |  | **910,000 kWh (910 MWh)** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Leads | 2 × 300 × 1.93 ÷ 1000 |  | **1.158 Ω** |
| 2 | Total Z | 0.05 + 0.03 + 1.158 |  | **1.238 Ω** |
| 3 | VA | 25 × Z |  | **30.9 VA** |
| 4 | Voltage at 100 A | 100 × Z |  | **124 V > 100 V: NO** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Correction | 2^(30\ −\ 20)/10^ |  | **2** |
| 2 | R~20\ °C~ | 250 × 2 |  | **500 MΩ** |
| 3 | PI | 300 ÷ 250 |  | **1.20** |

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Calculated ratio | 480 ÷ 120 |  | **4.000** |
| 2 | Deviation | (4.031 − 4.000) ÷ 4.000 × 100 |  | **0.77 %** |
| 3 | Limit | ±0.5% |  | **FAILS: possible shorted turns or wrong tap** |

</div>

<div class="ans"><span class="pn">10.</span>

The CT is a current source. Its secondary ampere-turns normally cancel the primary's flux. Opened, nothing cancels it, the core saturates, and the rapid flux changes induce **thousands of volts** in the many-turn secondary: lethal shock, arcing, and CT damage. **Procedure:** install the shorting screw (or close the test switch's shorting contact, make-before-break) to short X1–X2 at the shorting block, verify the meter reads zero, then remove the meter. Reverse the order to restore it.

</div>

<div class="ans"><span class="pn">11.</span>

A PT is a voltage source with a tiny VA rating. A short draws current limited only by its winding impedance: it overheats, burns out, and can cause a primary fault. PTs have **primary (and often secondary) fuses**, and PT test switches **open** the circuit rather than short it.

</div>

<div class="ans"><span class="pn">12.</span>

**Visual and mechanical inspection** (damage, connections, clearances, grounding); **insulation resistance and PI** (moisture, insulation condition, baseline); **turns ratio on every tap** (correct ratio, no shorted turns, polarity); **winding resistance** (loose connections, tap contacts); **polarity / phase relationship** (correct connection to bank); optionally **insulation power factor** (baseline). (NETA ATS 7.2.1.)

</div>

<div class="ans"><span class="pn">13.</span>

\(a) **True.** (b) **False**: never fuse a CT secondary. (c) **True.** (d) **True** (20 °C is the usual base).

</div>
