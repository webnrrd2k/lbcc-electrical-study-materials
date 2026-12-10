---
title: "Worksheet 16 — Transformer Fundamentals: Ratios, Ratings, and Full-Load Current"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 11 (11/9): Step-down/step-up transformers, core and lamination, transformer ratios, backfeed, finding full-load current, isolation transformers |
| **Read** | Delmar Unit 27 (Single-Phase Transformers); class slides *Basic Transformers* |
| **Homework / labs / test** | Transformer Practice Problems #1; Lab 9 (Transformer Impedance Testing); Lab 10 (Single-Phase Transformers); Test No. 4 |
| **You should be able to** | Explain mutual induction and core construction; use the turns, voltage, and current ratios; calculate full-load current and percent loading; use %Z to find fault current; and explain why backfeed is deadly. |

</div>

# 1. The Main Idea

A **transformer** is two (or more) coils wound on a shared iron core. AC in the **primary** creates a constantly changing magnetic flux in the core. That flux passes through the **secondary** and induces a voltage in it (*mutual induction*). The windings are **magnetically coupled but electrically isolated**: there is no wire between them (except in autotransformers, Worksheet 18).

Every turn on the core sees the same changing flux, so every turn has the **same volts per turn**. The voltage on each winding is therefore proportional to its number of turns. That is the whole idea:

<figure><img src="figures/16_transformer.png" style="width:80%"/><figcaption>A basic two-winding transformer.</figcaption></figure>

<div class="eq">N<sub>P</sub> ÷ N<sub>S</sub> = E<sub>P</sub> ÷ E<sub>S</sub> = I<sub>S</sub> ÷ I<sub>P</sub> &nbsp;&nbsp;&nbsp;&nbsp; (voltage goes WITH the turns; current goes AGAINST them)</div>

A transformer **cannot create power**: VA~in~ ≈ VA~out~ (96–99% efficient). If it steps voltage **down**, it steps current **up** by the same ratio, and the reverse. It works only on **AC**, because DC produces a steady flux that induces nothing (and DC on a primary is a near short circuit through the winding resistance).

# 2. The Math

| Quantity | Formula | Notes |
|---|---|---|
| Turns ratio (TTR) | a = N~P~ ÷ N~S~ = E~P~ ÷ E~S~ | Written "a:1" (e.g., 4:1 for 480–120 V) |
| Secondary voltage | E~S~ = E~P~ ÷ a = E~P~ × N~S~ ÷ N~P~ | Output tracks input: low primary gives low secondary |
| Current ratio | I~P~ = I~S~ ÷ a; I~S~ = I~P~ × a | |
| Volts per turn | V/turn = E~P~ ÷ N~P~ = E~S~ ÷ N~S~ | Same on every winding of one core |
| Power balance | E~P~ × I~P~ = E~S~ × I~S~ (ideal) | |
| **Full-load current (1φ)** | **I~FL~ = VA ÷ E = kVA × 1000 ÷ E** | Each side uses its own voltage |
| Full-load current (3φ) | I~FL~ = kVA × 1000 ÷ (√3 × E~L~) | Worksheet 18 |
| Percent loaded | % = actual kVA ÷ rated kVA × 100 | Actual kVA = W ÷ PF |
| 120/240 V unbalanced load | kVA = (I~L1~ + I~L2~) × 120 ÷ 1000 | Ignore the neutral current |
| Efficiency | η = P~out~ ÷ P~in~ × 100 = P~out~ ÷ (P~out~ + losses) | Losses = core (no-load) + copper (I^2^R) |
| %Z (short-circuit test) | %Z = E~test~ ÷ E~rated~ × 100 | E~test~ = primary voltage that drives FLC with the secondary shorted |
| **Available fault current** | **I~SC~ = I~FL~ ÷ (%Z ÷ 100)** | Infinite-source assumption (worst case) |

# 3. Going Deeper

**The core.** The core is made of thin **laminations** of silicon steel, each insulated from the next. A solid core would act like a shorted secondary turn: the changing flux would drive large circulating **eddy currents** that heat it. Laminations break up those current paths. **Hysteresis loss** (the energy needed to re-magnetize the steel 120 times a second) is kept low by using silicon steel. Together these are **core losses**. They exist whenever the transformer is energized, even with no load. *Core-form* designs put the windings around the iron. *Shell-form* designs put the iron around the windings.

**Excitation current.** With no load, the primary still draws a small **excitation (magnetizing) current**, typically 1–5% of FLC, lagging nearly 90°. It magnetizes the core. When load is added, the secondary current's flux would cancel the core flux, so the primary draws *more* current to restore it. That is how the primary "knows" the load has changed.

**Ratings are about heat, so they are in VA.** A transformer heats from current, regardless of power factor. Nameplate data: kVA, primary and secondary voltages (and FLC), frequency, **%Z**, temperature rise, insulation class, **BIL**, connection diagram, and taps. Voltage notation matters: in **12,470–240** the dash separates the input (first) from the output. **120/240** means two 120 V windings that can be connected in series or parallel. **240/120** means one 240 V winding with a center tap.

**%Z and fault current.** %Z is measured with the **short-circuit test**: short the secondary through an ammeter and raise the primary voltage from zero until rated FLC flows. That test voltage, as a percent of rated voltage, is %Z (a 480 V primary reaching FLC at 24 V is 5%Z). In a real fault, full voltage is applied, so I~SC~ = I~FL~ × 100 ÷ %Z: **20× FLC for 5%Z**. Lower %Z means better regulation but *more* fault current. Equipment must be rated to interrupt it (NEC 110.9, 110.10).

**Backfeed.** A transformer works in both directions. Energize the 120 V secondary and the primary produces its full rated high voltage, multiplied by the ratio. A portable generator plugged into a house without a transfer switch can put **7,200 V or more** on the utility line through the pole transformer, where a line worker believes it is dead.

**Isolation transformers** have separate windings, often 1:1. They break the conductive path to the supply ground, block common-mode noise (especially with an electrostatic shield between windings), and create a new **separately derived system** that must be grounded and bonded (NEC 250.30). Not all isolation transformers are 1:1.

# 4. Key Supporting Ideas

* **Taps** (usually ±2½% steps on the primary) let you correct a supply that runs high or low. A **no-load tap changer** must be operated only when the transformer is **de-energized**.
* **Ambient + rise = total temperature:** ratings assume a 40 °C maximum ambient. A 150 °C-rise dry-type runs its windings at up to 40 + 150 = 190 °C average (on 220 °C-class insulation, which allows for the hot spot), so keep combustibles away.
* **Overload is not a fault.** Brief overloads are tolerated (thermal time constant), but sustained overload ages insulation quickly. Faults (shorts) must trip immediately.
* **Common single-phase sizes:** 10, 15, 25, 37.5, 50, 75, 100, 167 kVA. Choose the next standard size **above** the calculated kVA.
* **Amps-per-kVA shortcut (1φ):** 1000 ÷ E: 8.33 A/kVA at 120 V, 4.17 at 240 V, 2.08 at 480 V.

# 5. Worked Examples

<div class="keep">

**Example A — A 15 kVA, 480–120 V single-phase transformer**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Turns ratio | a = E~P~ ÷ E~S~ | 480 ÷ 120 | **4 : 1** |
| 2 | Secondary FLC | I~S~ = VA ÷ E~S~ | 15,000 ÷ 120 | **125.00 A** |
| 3 | Primary FLC | I~P~ = VA ÷ E~P~ | 15,000 ÷ 480 | **31.25 A** |
| 4 | Check ratio | I~S~ ÷ I~P~ | 125 ÷ 31.25 | **4 ✓** |
| 5 | Secondary at 456 V in | E~S~ = E~P~ ÷ a | 456 ÷ 4 | **114.00 V** |
| 6 | Backfeed: 120 V into secondary | E~P~ = E~S~ × a | 120 × 4 | **480 V on the primary!** |

</div>

<div class="keep">

**Example B — Is a 100 kVA, 240 V transformer overloaded by a 90 kW load at 0.80 PF?**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Load kVA | kVA = kW ÷ PF | 90 ÷ 0.80 | **112.50 kVA** |
| 2 | Secondary current | I = VA ÷ E | 112,500 ÷ 240 | **468.75 A** |
| 3 | Rated current | I~FL~ = 100,000 ÷ 240 |  | **416.67 A** |
| 4 | Overload | (load − rated) ÷ rated × 100 | (112.50 − 100) ÷ 100 × 100 | **12.5 % over** |

*90 kW looks like it fits a 100 kVA transformer, but at 0.80 PF the load is 112.5 kVA. This is why transformers are rated in kVA.*

</div>

<div class="keep">

**Example C — A 15 kVA, 120/240 V transformer has 70 A on one leg and 95 A on the other**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Load kVA | (I~L1~ + I~L2~) × 120 | (70 + 95) × 120 | **19.8 kVA** |
| 2 | Percent loaded | kVA ÷ rated × 100 | 19.8 ÷ 15 × 100 | **132 %** |
| 3 | Rated current per line | 15,000 ÷ 240 |  | **62.50 A** |
| 4 | Heaviest leg vs rating | 95 ÷ 62.50 |  | **152 %** |

*Overloaded overall (132%), and the 95 A leg is at 152% of its winding rating.*

</div>

<div class="keep">

**Example D — Available fault current: 75 kVA, 240 V secondary, 2.5%Z**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Secondary FLC | I~FL~ = VA ÷ E | 75,000 ÷ 240 | **312.50 A** |
| 2 | Fault current | I~SC~ = I~FL~ ÷ (%Z ÷ 100) | 312.50 ÷ 0.025 | **12,500 A** |
| 3 | Multiple of FLC | 100 ÷ %Z | 100 ÷ 2.5 | **40 × FLC** |

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Transformer hazards**

* **Backfeed:** any transformer energized from its secondary produces full primary voltage. Lock out and **isolate both sides**, and verify absence of voltage on both. Generators require a transfer switch or interlock (NEC 702.5, 445.18). Treat primaries as hot even with a blown fuse, especially when transformers are paralleled.
* **Fault current:** low-%Z transformers deliver enormous fault current, and arc-flash energy rises with it. Equipment interrupting ratings must exceed the available fault current (NEC 110.9) and the SCCR must be marked (110.10).
* **Stored charge:** windings and cables have capacitance. Ground the windings after de-energizing, before touching them.
* **Inrush:** energizing a transformer can draw 8–12× FLC for a few cycles. This is why primary protection is allowed to be larger than FLC (NEC 450.3).
* **Oil and PCBs:** mineral-oil units can burn (NEC 450.27 and vault requirements in Part III). Older askarel units contain PCBs; avoid contact and handle them as hazardous waste.
* **Hot surfaces:** dry-type enclosures run hot. Maintain the ventilation clearances on the nameplate (NEC 450.9).
:::

# 7. Exceptions to the Rule

* **Under load, the secondary voltage sags** below the ideal ratio because of winding impedance (*regulation*). Small transformers are often wound with a few extra secondary turns, so they read slightly *high* at no load.
* **Autotransformers** have a direct connection between windings: no isolation (Worksheet 18).
* **Instrument transformers** follow the same ratios but have special rules: never open a CT secondary; never short a PT secondary (Worksheet 19).
* **DC on a primary** doesn't transform; it overheats the winding (only its resistance limits the current).

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* **Inverting the current ratio.** The side with fewer turns (lower voltage) carries **more** current.
* Using one side's voltage to compute the other side's FLC. **Each side uses its own voltage.**
* Treating kW as kVA. Divide by PF first.
* Including the neutral current in a 120/240 V load check. Add the two **line** currents and multiply by 120 V.
* Answer format in online quizzes: typing "480:1" when the box wants "480", or "13" when it wants 13.33. Carry decimals and read the instructions.
* Thinking lower %Z is "safer." It gives better voltage regulation but **higher** fault current.
:::

# 9. Easily Overlooked Points

* The **secondary conductors** leaving a transformer often have no overcurrent protection at their supply end. NEC 240.21(C) limits their length (10 ft, 25 ft rules) and requires them to end in a single overcurrent device.
* A transformer's secondary is a **separately derived system** (isolation types): it needs its own system bonding jumper and grounding electrode conductor (NEC 250.30).
* The transformer **disconnect** must be within sight, or lockable (NEC 450.14), and the transformer must be readily accessible (450.13).
* Dry-type transformers hum (magnetostriction). Mount them on vibration isolators in quiet spaces.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC Article 450 (Transformers):** 450.3 overcurrent protection (Tables 450.3(A) over 1000 V and 450.3(B) 1000 V and less; e.g., primary-only protection at 125% of primary FLC for ≥ 9 A), 450.9 ventilation, 450.11 marking, 450.13 accessibility, 450.14 disconnecting means, Part II (specific types), Part III (vaults).
* **NEC 240.21(C):** transformer secondary conductors. **NEC 250.30:** grounding separately derived systems.
* **NEC 110.9 and 110.10:** interrupting rating and short-circuit current rating. **NEC 110.26:** working space.
* **NEC 702.5 / 445.18:** transfer equipment and generator disconnects (backfeed prevention).
* **IEEE C57.12.00** (general requirements), **C57.12.01** (dry-type), **C57.12.90** (test code: ratio, polarity, %Z, losses). **NEMA ST 20** (dry-type). **DOE 10 CFR 431** efficiency levels for distribution transformers.
* **NETA ATS/MTS 7.2.1 / 7.2.2:** acceptance and maintenance testing of dry and liquid-filled transformers. **NFPA 70B:** maintenance.
:::

<div class="pagebreak"></div>

# Practice Problems

Carry decimals; round only the final answer (at least one decimal place).

<div class="prob"><span class="pn">1.</span> A transformer has 2,400 primary turns and 120 secondary turns. With 4,800 V applied, find the TTR, secondary voltage, and volts per turn.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">2.</span> A transformer's primary is 480 V and it draws 7 A. The secondary is 120 V. Find the secondary current.</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">3.</span> A 1φ 1,500 kVA transformer is 13.8 kV to 2.4 kV. Find the primary and secondary full-load currents.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">4.</span> A 480 V–120 V transformer is fed 456 V. What is the secondary voltage? What would it be if the primary were tapped down 5% (to the 456 V tap) with the same 456 V supply?</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">5.</span> A 1φ, 60 kW load at 70% PF is supplied at 240 V. Find (a) the secondary current and (b) by what percentage a 75 kVA transformer is overloaded.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">6.</span> A 25 kVA, 120/240 V transformer serves 95 A on L1 and 120 A on L2 (neutral 25 A). Find the load kVA and the percent loading. Is any winding overloaded?</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">7.</span> A load of 42 kW at 0.85 PF must be supplied at 240 V, single-phase. What standard transformer size do you choose?</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">8.</span> A 37.5 kVA, 7,200–240 V transformer has 2.0%Z. Find the secondary FLC and the available short-circuit current at the secondary terminals.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">9.</span> In Lab 9's short-circuit test, a 1 kVA, 240–120 V transformer reaches its rated primary current with 9.6 V applied to the primary. Find the rated primary current and %Z.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">10.</span> A transformer delivers 9.6 kW to a load. Its core loss is 120 W and its copper loss at this load is 180 W. Find the input power and the efficiency.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">11.</span> A homeowner back-feeds a 240 V generator into the panel through a dryer receptacle with the main breaker ON. The pole transformer is 7,200–240 V. What voltage appears on the utility primary? What NEC requirement prevents this?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">12.</span> Define transformer backfeed and explain why both sides of a transformer must be locked out.</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">13.</span> True or False: (a) All isolation transformers have a 10:1 ratio. (b) Laminations reduce eddy-current losses. (c) Most transformers have no electrical connection between windings. (d) A transformer with 5%Z can deliver 20× FLC into a bolted fault.</div>

<div style="height:0.5in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** 20:1; 240 V; 2 V/turn · **2.** 28 A · **3.** 108.70 A; 625.00 A · **4.** 114 V; 120 V · **5.** 357.14 A; 14.29% · **6.** 25.8 kVA, 103.2%; the L2 half is at 115.2% · **7.** 49.41 kVA → 50 kVA · **8.** 156.25 A; 7,812 A · **9.** 4.17 A; 4.0% · **10.** 9,900 W; 96.97% · **11.** 7,200 V; transfer switch / interlock (NEC 702.5) · **12.** Energizing from the load side · **13.** F, T, T, T

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | TTR | N~P~ ÷ N~S~ | 2,400 ÷ 120 | **20 : 1** |
| 2 | E~S~ | E~P~ ÷ a | 4,800 ÷ 20 | **240 V** |
| 3 | V/turn | E~P~ ÷ N~P~ | 4,800 ÷ 2,400 | **2 V/turn** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Ratio | 480 ÷ 120 |  | **4** |
| 2 | I~S~ | I~P~ × a | 7 × 4 | **28 A** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Primary FLC | kVA × 1000 ÷ E~P~ | 1,500,000 ÷ 13,800 | **108.70 A** |
| 2 | Secondary FLC | kVA × 1000 ÷ E~S~ | 1,500,000 ÷ 2,400 | **625.00 A** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Ratio | 480 ÷ 120 |  | **4** |
| 2 | E~S~ | 456 ÷ 4 |  | **114 V** |
| 3 | Tapped ratio | 456 ÷ 120 |  | **3.8** |
| 4 | E~S~ on tap | 456 ÷ 3.8 |  | **120 V** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | Current | W ÷ (E × PF) | 60,000 ÷ (240 × 0.70) | **357.14 A** |
| b | Overload | (85.71 − 75) ÷ 75 |  | **14.29 %** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Load kVA | (95 + 120) × 120 |  | **25.8 kVA** |
| 2 | Percent | 25.8 ÷ 25 |  | **103.2 %** |
| 3 | Rated line current | 25,000 ÷ 240 |  | **104.17 A** |
| 4 | L2 winding | 120 ÷ 104.17 |  | **115.2 %** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | kVA | kW ÷ PF | 42 ÷ 0.85 | **49.41 kVA** |
| 2 | Next standard size | 10, 15, 25, 37.5, 50, 75… |  | **50 kVA** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | FLC | 37,500 ÷ 240 |  | **156.25 A** |
| 2 | I~SC~ | FLC ÷ 0.02 |  | **7,812 A** |

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Rated I~P~ | 1,000 ÷ 240 |  | **4.17 A** |
| 2 | %Z | E~test~ ÷ E~rated~ × 100 | 9.6 ÷ 240 × 100 | **4.00 %** |

</div>

<div class="ans"><span class="pn">10.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Input | P~out~ + losses | 9,600 + 120 + 180 | **9,900 W** |
| 2 | Efficiency | P~out~ ÷ P~in~ | 9,600 ÷ 9,900 | **96.97 %** |

</div>

<div class="ans"><span class="pn">11.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Ratio | 7,200 ÷ 240 |  | **30** |
| 2 | Backfed primary | 240 × 30 |  | **7,200 V** |

</div>

<div class="ans"><span class="pn">12.</span>

**Backfeed** is energizing a transformer from what is normally its *load* side, so that voltage appears on its normal *supply* side, stepped up or down by the turns ratio. Because a transformer works in either direction, opening only the primary doesn't make it safe: any source on the secondary (a generator, a parallel transformer, a UPS, PV) re-energizes the primary. **Isolate, lock out, and verify both sides.**

</div>

<div class="ans"><span class="pn">13.</span>

\(a) **False**: many are 1:1, and any ratio is possible. (b) **True.** (c) **True.** (d) **True** (100 ÷ 5 = 20).

</div>
