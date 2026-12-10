---
title: "Worksheet 18 — Special-Purpose and Three-Phase Transformers"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 13 (11/23): Control transformers, multi-tap transformers, autotransformers/Variac, unbalanced loading, constant-current transformers, K-rated transformers, three-phase transformers |
| **Read** | Delmar Unit 27 (autotransformers), Unit 28 (Three-Phase Transformers), Unit 35 (Harmonics) |
| **Homework / labs / test** | Transformer Practice Problems #2 and #3; Lab 12 (Autotransformer / Buck-Boost); Labs 4–7 (120/240 V, wye, delta, three-phase calculations); Test No. 4 |
| **You should be able to** | Size a control transformer; wire and size a buck-boost transformer; explain autotransformers, Variacs, constant-current and K-rated transformers; predict open-neutral voltages; and calculate three-phase transformer currents, including open-delta capacity. |

</div>

# 1. The Main Idea

Every transformer obeys the same ratio rules (Worksheet 16). This week covers transformers **built or connected for a particular job**:

| Type | What makes it special | Where you'll see it |
|---|---|---|
| **Control** | Steps line voltage (240/480 V) down to 120 V or 24 V for coils, pilot lights, and PLC I/O; sized for **coil inrush** | Every motor-control panel |
| **Multi-tap** | Several primary (or secondary) taps: one unit serves many voltages, or corrects a high/low supply | Control transformers, dry-types (±2½% taps), HVAC |
| **Autotransformer** | **One** winding, tapped: part of the winding is shared by primary and secondary. **No isolation** | Motor starters, Variacs, voltage correction |
| **Buck-boost** | An ordinary isolating transformer **wired as an autotransformer** to add or subtract a few volts (5–20%) | 208 → 230 V equipment, low-voltage correction |
| **Variac** | Autotransformer with a sliding brush: continuously variable output | Labs, test benches |
| **Constant-current (CCT)** | Output **current** held constant (6.6 A, 20 A) while the voltage varies with load | Series streetlight and airfield lighting circuits |
| **K-rated** | Built to survive the extra heating of **harmonic** currents | Data centers, offices with many electronic loads |
| **Three-phase** | Three sets of windings (one core or three single-phase units) connected wye or delta | Every commercial and industrial service |

# 2. The Math

| Quantity | Formula | Notes |
|---|---|---|
| Control transformer inrush VA | VA~inrush~ = √(VA~sealed\ total~^2^ + VA~inrush\ total~^2^) | Compare to the vendor chart at 40% PF (Square D/Hammond method) |
| Buck-boost output | E~out~ = E~in~ ± E~in~ × (N~X~ ÷ N~H~) | + boost, − buck |
| Buck-boost kVA rating needed (1φ) | kVA = E~X~ × I~load~ ÷ 1000 | E~X~ = the low-voltage (buck/boost) winding voltage. **Not** the load kVA |
| Load current | I~load~ = kVA~load~ × 1000 ÷ E~out~ | |
| Autotransformer: VA actually transformed | S~xfmr~ = S~load~ × (1 − E~low~ ÷ E~high~) | The rest is conducted straight through |
| K-factor | K = Σ (I~h~^2^ × h^2^) ÷ Σ I~h~^2^ (per-unit I~h~) | Linear load: K = 1. Standard ratings: K-4, 9, 13, 20, 30, 40, 50 |
| 3φ FLC | I~L~ = kVA × 1000 ÷ (√3 × E~L~) | E~L~ = line-to-line voltage |
| 3φ bank of 1φ units | kVA~bank~ = 3 × kVA~unit~ | |
| Open delta (V–V) capacity | kVA~open~ = √3 × kVA~unit~ = 57.7% of the full bank | Same as 86.6% of the two units' total |
| Wye neutral current (unbalanced, resistive) | I~N~ = √(I~A~^2^ + I~B~^2^ + I~C~^2^ − I~A~I~B~ − I~B~I~C~ − I~C~I~A~) | Equal currents → I~N~ = 0 |
| 120/240 V open neutral | E~1~ = 240 × R~1~ ÷ (R~1~ + R~2~) | The two 120 V loads end up in series across 240 V |

# 3. Going Deeper

**Control transformers.** A contactor coil draws 5–10× its sealed (holding) current at the instant it closes, because the magnet's air gap is open. If the control transformer is too small, that inrush pulls the voltage down and the coils **chatter or drop out**. Size it in three steps: add the sealed VA of everything energized at once, add the inrush VA of everything that can pick up together, then combine them with the root-sum-square formula and check the vendor table. Control transformers usually have a **multi-tap primary** (for example 240 × 480 V, or 208/230/460 V) and a 120 V secondary with one side **grounded** (X2) and the other **fused** (NEC 430.72(C)).

**Autotransformers.** A single winding with a tap. Because the primary and secondary share turns, only **part** of the power is transformed magnetically; the rest flows straight through the copper. An autotransformer is therefore much smaller, lighter, and cheaper than a two-winding transformer for small voltage changes. The price is **no isolation**: a fault or open in the common winding can put full line voltage on the "low" side. The NEC allows autotransformers to supply branch circuits only when the system has a grounded conductor common to both input and output (210.9, with exceptions).

**Buck-boost transformers** are small dry-type isolating transformers (for example 120 × 240 V primary, 12/24 or 16/32 V secondary) that are **field-connected as autotransformers** (Lab 12). Connecting the low-voltage winding **in series aiding** with the supply **boosts**; reversing it **bucks**. Because only the buck/boost winding's VA is "worked," a 1 kVA buck-boost unit can correct the voltage of a ~10–20 kVA load. Buck-boost transformers **can't** create a neutral, and they don't isolate.

**Constant-current transformers** have a **movable secondary coil** (Delmar) that floats on magnetic repulsion. When load current rises, the repulsion pushes the coils apart, coupling drops, and current falls back to its set value. They feed **series** streetlight loops: every lamp gets the same current, one small wire size is used for the whole loop, and line drop doesn't dim the far lamps. When a lamp burns out, a **film cutout** shorts across its socket so the loop stays closed.

**K-rated transformers.** Electronic loads (switch-mode power supplies, LED drivers, VFDs) draw current in pulses rich in **harmonics** (multiples of 60 Hz). Eddy-current loss grows with the **square of frequency**, so harmonic current heats windings far more than its RMS value suggests. Triplen harmonics (3rd, 9th…) also **add** in the neutral instead of canceling. A K-rated transformer has heavier, transposed conductors, a lower-flux core, and a **double-size (200%) neutral**. K-1 is for linear loads; higher K values handle more harmonic heating.

**Three-phase transformers** are either one three-phase unit or a **bank of three single-phase units**. A bank costs more and takes more space, but if one unit fails you can replace only that one, or run on **two units in open delta** at 57.7% of the bank's capacity. Common connections: Δ–Y (step down to 208Y/120 or 480Y/277, with a new grounded neutral), Y–Δ, Δ–Δ (120/240 V **high-leg** delta: the B phase is 208 V to neutral), and Y–Y. Δ–Y and Y–Δ shift the secondary 30° from the primary.

<div style="text-align:center"><figure style="display:inline-block;width:55.1%;vertical-align:top;margin:0 0.8%"><img src="figures/18_buck_boost.png" style="width:100%"/><figcaption>Buck-boost transformer connected as a 12 V boost.</figcaption></figure><figure style="display:inline-block;width:34.2%;vertical-align:top;margin:0 0.8%"><img src="figures/18_open_delta.png" style="width:100%"/><figcaption></figcaption></figure></div>

# 4. Key Supporting Ideas

* **Unbalanced 120/240 V loading:** the neutral carries the **difference** of the two line currents (I~N~ = \|I~L1~ − I~L2~\| for resistive loads). If the neutral **opens**, the two 120 V loads are in **series** across 240 V and split it by their resistance: the smaller load (higher R) gets the **higher** voltage and burns out.
* **Multi-tap** primaries: the tap voltage you connect to is the "E~P~" in the ratio. A 480 V tap fed 456 V gives 5% low output, so move to the 456 V tap.
* The **high leg** (wild leg) of a 120/240 V delta must be marked **orange** (NEC 110.15) and placed in the **B phase** of panelboards (408.3(E)(1)). It measures **208 V** to neutral, so never connect a 120 V load to it.
* Three-phase transformer kVA uses **√3**; single-phase does not.

# 5. Worked Examples

<div class="keep">

**Example A — Boosting 208 V for a 230 V, 40 A single-phase load with a 120 × 240 V / 16 × 32 V buck-boost unit (primary 240 V connection, secondary windings in series = 32 V)**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Boost winding voltage | E~X~ = E~in~ × 32 ÷ 240 | 208 × 32 ÷ 240 | **27.73 V** |
| 2 | Output voltage | E~out~ = E~in~ + E~X~ | 208 + 27.73 | **235.73 V** |
| 3 | Load kVA | E~out~ × I~load~ | 235.73 × 40 | **9.43 kVA** |
| 4 | Buck-boost rating needed | E~X(nameplate)~ × I~load~ | 32 V × 40 A | **1.28 kVA → use 1.5 kVA** |

*A 1.5 kVA buck-boost unit serves a 9.4 kVA load. Sizing it at the load kVA is the most common error.*

</div>

<div class="keep">

**Example B — Sizing a 120 V control transformer: three starters (25 VA sealed / 220 VA inrush), two relays (10 / 60 VA), four pilot lights (6 VA)**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Sealed VA total | Σ sealed | 3 × 25 + 2 × 10 + 4 × 6 | **119 VA** |
| 2 | Inrush VA total (coils that close together) | Σ inrush | 3 × 220 + 2 × 60 | **780 VA** |
| 3 | Combined inrush | √(sealed² + inrush²) | √(119² + 780²) | **789 VA** |

*Choose the smallest transformer whose continuous rating is at least 119 VA and whose inrush rating (vendor table, 40% PF column) is at least 789 VA. The inrush requirement, not the sealed VA, usually decides the size.*

</div>

<div class="keep">

**Example C — Open neutral on a 120/240 V circuit: a 100 W lamp on L1–N and a 300 W TV on L2–N**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Lamp resistance | R = E² ÷ P | 120² ÷ 100 | **144 Ω** |
| 2 | TV resistance (treated as resistive) | R = E² ÷ P | 120² ÷ 300 | **48 Ω** |
| 3 | Series current across 240 V | I = 240 ÷ (R~1~ + R~2~) | 240 ÷ 192 | **1.25 A** |
| 4 | Lamp voltage | I × R~lamp~ | 1.25 × 144 | **180 V** |
| 5 | TV voltage | I × R~TV~ | 1.25 × 48 | **60 V** |

*The lamp (smaller load) gets 180 V and burns out; the TV gets only 60 V. Real electronics are not resistors, but the direction is the same.*

</div>

<div class="keep">

**Example D — Three 50 kVA single-phase units in a 480 V delta bank; one fails**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Bank kVA | 3 × 50 |  | **150 kVA** |
| 2 | Bank FLC at 480 V | kVA × 1000 ÷ (√3 × E~L~) | 150,000 ÷ (1.732 × 480) | **180.42 A** |
| 3 | Open-delta capacity | √3 × kVA~unit~ | 1.732 × 50 | **86.60 kVA** |
| 4 | As % of bank | 86.6 ÷ 150 |  | **57.7 %** |
| 5 | Max line current, open delta | 86.6 kVA ÷ (√3 × 480) |  | **104.17 A** |

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Hazards of special transformers**

* **Autotransformers and buck-boosts do not isolate.** The "low-voltage" output is still referenced to the line. An open in the common winding can put full line voltage on the load. Never use an autotransformer as an isolation transformer.
* **Variac outputs** are not isolated, even at 0 V on the dial; one output terminal may be at line potential.
* **Open-circuiting a constant-current transformer's secondary** drives the voltage up to the full open-circuit value (thousands of volts on large loops) as it tries to keep current flowing. Short the loop or de-energize before opening it.
* **Open neutral** on 120/240 V or wye systems: the voltage on the lighter-loaded side soars, destroying electronics and creating fire hazards.
* **High leg:** 208 V to ground on the orange B phase. A 120 V device connected to it fails instantly.
* **Harmonics:** an overloaded shared neutral (triplen harmonics) overheats even when the phase ammeters read normal. Use a **true-RMS** meter.
* **Backfeed through a buck-boost or control transformer** puts full line voltage back on the supply side (Worksheet 16).
:::

# 7. Exceptions to the Rule

* **Buck-boost on three-phase:** an open-delta or wye buck-boost bank can be used; a **closed delta buck-boost** is generally avoided because it shifts phase and loads unevenly (check vendor data).
* **NEC 210.9 exceptions** allow autotransformers without a common grounded conductor in limited cases (for example, existing 208 → 240 V boost or 240 → 208 V buck, where no grounded conductor is needed).
* **Control transformer protection** can be omitted for small Class 1 units (less than 50 VA, inside the controller) under the conditions in 430.72(C).
* **Constant-current transformers** are the one place where **series** connection of loads is preferred.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* Sizing a buck-boost at the **load kVA**. It is sized at E~buck/boost~ × I~load~.
* "K-factor 50 transformers handle linear loads only." **False.** K-1 handles only linear loads; higher K means **more** harmonic tolerance.
* Thinking an autotransformer isolates or creates a new neutral. **It does neither.**
* Using single-phase formulas for three-phase transformers (forgetting √3), or using phase voltage where line voltage belongs.
* Assuming open delta gives 2/3 (66.7%) of the bank. It gives **57.7%**.
:::

# 9. Easily Overlooked Points

* A control transformer's **secondary** must be grounded on one side (unless it is an isolated, ground-detected system), and the **fuse goes in the ungrounded leg**.
* Buck-boost nameplates show **wiring diagrams by letter** (A through H, for example). Follow the diagram for the specific voltage pair.
* The K-rating does **not** reduce harmonics. It only tolerates them. Filters and phase-shifting transformers reduce them.
* Δ–Y transformers trap triplen harmonics circulating in the delta, which protects the upstream system but heats the transformer.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC 450.4:** autotransformers 1000 V and less (overcurrent protection). **450.5:** grounding autotransformers. **210.9:** branch circuits from autotransformers. **215.11:** feeders from autotransformers.
* **NEC 430.72(C):** motor-control-circuit transformers. **Article 725** (2020 NEC) / **Article 724** (2023 NEC, Class 1 circuits).
* **NEC 110.15 and 408.3(E)(1):** high-leg marking (orange) and B-phase location. **250.30:** separately derived systems (Δ–Y units).
* **NEC 450.3 and 450.7:** protection and parallel operation of three-phase banks.
* **UL 1561 / UL 1562:** dry-type transformers (including K-factor ratings). **IEEE C57.110:** transformer capability with non-sinusoidal load currents. **IEEE 519:** harmonic limits.
* **Vendor practice:** Square D, Hammond, Acme, and Eaton publish buck-boost selection tables (input voltage → output voltage → kVA by load current) and control-transformer inrush tables. Use them instead of guessing.
:::

<div class="pagebreak"></div>

# Practice Problems

<div class="prob"><span class="pn">1.</span> A 120 V supply feeds a buck-boost transformer with a 12 V secondary. Find the output voltage for (a) boost and (b) buck. (c) What load current can a 0.5 kVA, 12 V buck-boost unit supply?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">2.</span> Equipment rated 208 V is fed from a 240 V supply. A buck-boost unit with a 240 V primary and a 24 V secondary is connected to buck. Find the output voltage. Is it within ±5% of 208 V?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">3.</span> A 240–120 V autotransformer supplies a 6 kVA load at 120 V. Find the load current, the input current, and how much VA is actually transformed magnetically.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">4.</span> A control panel has two starters (sealed 30 VA, inrush 250 VA each) that can close together, plus 40 VA of sealed relays and lights. Find the sealed VA and the combined inrush VA.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">5.</span> On a 120/240 V circuit, a 60 W lamp is on L1–N and a 1,200 W heater is on L2–N. The neutral opens. Find the voltage across each load.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">6.</span> A 120/240 V service has 62 A on L1 and 45 A on L2 (resistive loads). Find the neutral current and the total load kVA.</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">7.</span> A 208Y/120 V panel has resistive phase currents of 80 A, 60 A, and 50 A. Find the neutral current.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">8.</span> Find the full-load currents of a 75 kVA, 480 V Δ – 208Y/120 V three-phase transformer on both sides.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">9.</span> Using the harmonic spectrum in the figure (per-unit currents 1.0, 0.70, 0.42, 0.18, 0.08, 0.05 for h = 1, 3, 5, 7, 9, 11), calculate the K-factor and choose a standard K rating.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">10.</span> Three 25 kVA single-phase transformers form a 240 V delta bank. One fails. What three-phase kVA can the remaining open-delta bank supply, and what is the maximum line current?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">11.</span> Give one advantage of using three single-phase transformers instead of one three-phase transformer, and one disadvantage.</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">12.</span> Why are streetlights often connected in series on a constant-current transformer? What protects the loop when a lamp fails?</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">13.</span> True or False: (a) An autotransformer provides isolation between input and output. (b) K-rated transformers withstand harmonic heating. (c) A K-50 transformer can supply only linear loads. (d) The high leg of a 120/240 V delta must be marked orange.</div>

<div style="height:0.5in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** 132 V; 108 V; 41.67 A · **2.** 216 V; +3.8%, within ±5% · **3.** 50 A; 25 A; 3 kVA · **4.** 100 VA sealed; 510 VA combined inrush · **5.** lamp 228.6 V (burns out); heater 11.4 V · **6.** 17 A; 12.84 kVA · **7.** 26.46 A · **8.** 90.21 A; 208.18 A · **9.** K ≈ 7.2 → K-9 · **10.** 43.30 kVA; 104.17 A · **11.** Spares / open-delta operation; cost and space · **12.** Same current everywhere, less copper; film cutout · **13.** F, T, F, T

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | Boost | 120 + 12 |  | **132 V** |
| b | Buck | 120 − 12 |  | **108 V** |
| c | Max load current | VA ÷ E~X~ | 500 ÷ 12 | **41.67 A** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Buck winding voltage | 240 × 24 ÷ 240 |  | **24 V** |
| 2 | Output | 240 − 24 |  | **216 V** |
| 3 | Deviation | (216 − 208) ÷ 208 × 100 |  | **3.8 %** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Load current | 6,000 ÷ 120 |  | **50 A** |
| 2 | Input current | 6,000 ÷ 240 |  | **25 A** |
| 3 | Transformed VA | S × (1 − E~low~ ÷ E~high~) | 6,000 × (1 − 120 ÷ 240) | **3,000 VA** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Sealed | 2 × 30 + 40 |  | **100 VA** |
| 2 | Inrush | 2 × 250 |  | **500 VA** |
| 3 | Combined | √(100² + 500²) |  | **510 VA** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | R~lamp~ | 120² ÷ 60 |  | **240 Ω** |
| 2 | R~heater~ | 120² ÷ 1,200 |  | **12 Ω** |
| 3 | I | 240 ÷ (240 + 12) |  | **0.952 A** |
| 4 | E~lamp~ | I × 240 Ω |  | **228.6 V** |
| 5 | E~heater~ | I × 12 Ω |  | **11.4 V** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Neutral | \|62 − 45\| |  | **17 A** |
| 2 | kVA | (62 + 45) × 120 |  | **12.84 kVA** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Formula | √(I~A~² + I~B~² + I~C~² − I~A~I~B~ − I~B~I~C~ − I~C~I~A~) | √(6,400 + 3,600 + 2,500 − 4,800 − 3,000 − 4,000) | **26.46 A** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Primary | 75,000 ÷ (√3 × 480) |  | **90.21 A** |
| 2 | Secondary | 75,000 ÷ (√3 × 208) |  | **208.18 A** |

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Σ I~h~² | 1.0² + 0.7² + 0.42² + 0.18² + 0.08² + 0.05² |  | **1.7077** |
| 2 | Σ I~h~² h² | 1.0²×1² + 0.7²×3² + 0.42²×5² + 0.18²×7² + 0.08²×9² + 0.05²×11² |  | **12.2285** |
| 3 | K | step 2 ÷ step 1 |  | **7.16** |
| 4 | Select | next standard K above |  | **K-9** |

</div>

<div class="ans"><span class="pn">10.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Open-delta kVA | √3 × 25 |  | **43.30 kVA** |
| 2 | Line current | 43.3 kVA ÷ (√3 × 240) |  | **104.17 A** |

</div>

<div class="ans"><span class="pn">11.</span>

**Advantage:** if one unit fails, only it needs replacing (one spare covers the bank), and the bank can run **open delta** at 57.7% in the meantime. Single units are also lighter to handle. **Disadvantage:** higher total cost, larger footprint and more connections than one three-phase unit of the same kVA.

</div>

<div class="ans"><span class="pn">12.</span>

Series loops carry **the same current through every lamp**: uniform brightness regardless of distance, **one small conductor size**, and less copper than a parallel system. A **film cutout** (or socket shunt) breaks down when a lamp opens and short-circuits that socket, keeping the loop closed; the CCT adjusts its voltage to hold current constant.

</div>

<div class="ans"><span class="pn">13.</span>

\(a) **False.** (b) **True.** (c) **False**: K-1 is for linear loads; K-50 handles the heaviest harmonic content. (d) **True** (NEC 110.15).

</div>
