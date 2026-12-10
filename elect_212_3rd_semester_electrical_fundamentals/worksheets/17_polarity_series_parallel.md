---
title: "Worksheet 17 — Transformer Polarity and Connecting Windings in Series and Parallel"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 12 (11/16): Transformer polarity, connecting secondaries in series, connecting secondaries in parallel |
| **Read** | Delmar Unit 27 (polarity, series/parallel windings); class slides *Basic Transformers* |
| **Homework / labs / test** | Transformer Practice Problems #2; Lab 8A/8B (Transformer Polarity Testing); Lab 11 (Two Single-Phase Transformers in Parallel); Test No. 4 |
| **You should be able to** | Read H/X polarity marks; test for additive or subtractive polarity; connect windings in series (aiding or opposing) and in parallel; and state the conditions for paralleling transformers and how they share load. |

</div>

# 1. The Main Idea

A transformer's windings have **polarity**: at any instant, one end of each winding is positive relative to its other end. Polarity marks tell you which ends "match." By standard, terminals are labeled **H1, H2** (high-voltage winding) and **X1, X2** (low-voltage winding). Schematics may show a **dot** instead.

> **The rule:** at the same instant that current flows **into H1** (the marked primary terminal), current flows **out of X1** (the marked secondary terminal). H1 and X1 are positive at the same instant.

You only need polarity when you connect windings **to each other**: windings in series or parallel, transformers in parallel, three-phase banks, buck-boost connections, and CTs and PTs feeding meters and relays. Get it wrong and voltages subtract instead of add, or you create a dead short.

**Additive vs. subtractive** describes the physical **location** of the terminals on the case:

<div style="text-align:center"><figure style="display:inline-block;width:43.7%;vertical-align:top;margin:0 0.8%"><img src="figures/17_additive.png" style="width:100%"/><figcaption></figcaption></figure><figure style="display:inline-block;width:43.7%;vertical-align:top;margin:0 0.8%"><img src="figures/17_subtractive.png" style="width:100%"/><figcaption></figcaption></figure></div>

* **Subtractive:** X1 is on the **same side** (directly across) as H1. **Additive:** X1 is **diagonally opposite** H1.
* Standard (IEEE C57.12.00): single-phase distribution transformers **≤ 200 kVA with high-voltage windings ≤ 8,660 V** are **additive**. Larger or higher-voltage units are **subtractive**.

# 2. The Math

| Situation | Result |
|---|---|
| **Polarity test** (jumper H1 to the X terminal beside it; read H2 to the other X) | Reading = E~H~ + E~X~ → **additive**; reading = E~H~ − E~X~ → **subtractive** |
| **Series aiding** (X2 of one to X1 of the next) | E~T~ = E~1~ + E~2~; current rating = the *lower* winding rating |
| **Series opposing** (X2 to X2) | E~T~ = \|E~1~ − E~2~\| |
| **Parallel** (X1 to X1, X2 to X2, identical windings) | E~T~ = E (same); current capacity = I~1~ + I~2~ |
| **Load sharing, parallel transformers** | Each carries load ∝ kVA ÷ %Z: S~1~ = S~T~ × (kVA~1~/%Z~1~) ÷ Σ(kVA/%Z) |
| **Circulating current** (unequal ratios) | I~circ~ ≈ ΔE ÷ (Z~1~ + Z~2~), where Z (Ω) = %Z/100 × E^2^ ÷ VA |

# 3. Going Deeper

**Testing polarity (Lab 8).**

* **Method 1, AC voltmeter:** connect H1 to the X terminal **directly across from it** with a jumper. Apply a low AC voltage to the H winding. Measure from H2 to the remaining X terminal. If the meter reads **more** than the applied voltage (E~H~ + E~X~), the unit is **additive**. If it reads **less** (E~H~ − E~X~), it is **subtractive**. Then label X1 accordingly.
* **Method 2, DC "kick" (inductive kick):** connect a DC analog voltmeter (+ to X1 candidate) across the X winding and briefly touch a small battery (+ to H1) across the H winding. If the needle kicks **up** on make, the terminal on + is X1 (same polarity as H1). Use a low-voltage battery: the kick when the battery is removed reverses and can be large (Worksheet 02).
* A **TTR test set** checks ratio and polarity together (NETA acceptance testing).

**Series connections.** Connect one winding's X2 to the next winding's X1 and the voltages **add** (this is exactly how a 120/240 V secondary is made from two 120 V windings). Connect X2 to X2 and they **oppose**, giving the difference (zero for identical windings).

**Parallel connections.** Like-marked terminals together: X1 to X1 and X2 to X2. The voltage is unchanged and the current capacity doubles. **Before closing the last connection, measure across the open gap: it must read about 0 V.** A reading of twice the winding voltage means one winding is reversed, and closing the gap would be a **dead short** across both windings.

**Paralleling two transformers (Lab 11).** Two transformers can share a load only if:

1. **Voltage ratings and turns ratio are identical** (otherwise current circulates between them even with no load).
2. **Polarity is matched** (H1 to H1, X1 to X1).
3. **Percent impedances are about equal** (within about 7.5%; ±10% of each other is a common field limit), so they share load in proportion to their kVA.
4. **Same frequency.** For three-phase: also the same **phase-angle displacement** and **phase sequence**.

A transformer with *lower* %Z takes a *larger* share of the load. A 50 kVA unit with 2%Z paralleled with a 50 kVA unit at 4%Z carries two-thirds of the load and overloads first.

<figure><img src="figures/17_series_parallel.png" style="width:92%"/><figcaption>Two 120 V windings: series aiding (left) and parallel (right).</figcaption></figure>

# 4. Key Supporting Ideas

* **Dual-voltage primaries** (for example 240 × 480 V) use the same rules: two 240 V coils in **series** (H2 to H3) for 480 V, or in **parallel** (H1–H3, H2–H4) for 240 V.
* Polarity markings are **relative**: what matters is which terminals correspond, not which one you call "1".
* In a three-phase bank, wrong polarity on one can produces wildly wrong line voltages (for example 120 V instead of 208 V on a wye, or a large circulating current in a closed delta). Measure the delta "closing" gap before closing it (Worksheet 18).

# 5. Worked Examples

<div class="keep">

**Example A — Polarity test on a 480–120 V (4:1) transformer, testing with 120 V on the H winding**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Applied to H winding | E~H~ |  | **120 V** |
| 2 | Ratio 4:1 → X winding | E~X~ = E~H~ ÷ 4 | 120 ÷ 4 | **30 V** |
| 3 | If additive | E~H~ + E~X~ | 120 + 30 | **150 V** |
| 4 | If subtractive | E~H~ − E~X~ | 120 − 30 | **90 V** |
| 5 | Meter reads 90 V | compare | 90 < 120 | **SUBTRACTIVE** |

</div>

<div class="keep">

**Example B — A 4 kVA transformer with two 120 V, 2 kVA secondary windings**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Series aiding | E = 120 + 120 |  | **240 V** |
| 2 | Current rating (series) | same as one winding | 2,000 VA ÷ 120 V per winding | **16.67 A** |
| 3 | Total VA (series) | 240 × 16.67 |  | **4,000 VA** |
| 4 | Parallel | E = 120 V; I = 2 × 16.67 |  | **33.33 A at 120 V** |
| 5 | Total VA (parallel) | 120 × 33.33 |  | **4,000 VA** |

*The kVA is the same either way; series trades current for voltage, parallel trades voltage for current.*

</div>

<div class="keep">

**Example C — Two 50 kVA transformers in parallel (2.0%Z and 3.0%Z) share a 90 kVA load**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | kVA ÷ %Z, unit 1 | 50 ÷ 2.0 |  | **25.00** |
| 2 | kVA ÷ %Z, unit 2 | 50 ÷ 3.0 |  | **16.67** |
| 3 | Unit 1 share | S~T~ × r~1~ ÷ (r~1~ + r~2~) | 90 × 25.00 ÷ 41.67 | **54.00 kVA (108 %)** |
| 4 | Unit 2 share | S~T~ × r~2~ ÷ (r~1~ + r~2~) | 90 × 16.67 ÷ 41.67 | **36.00 kVA (72 %)** |

*Unit 1 is overloaded (108%) while the bank as a whole is only at 90%: mismatched %Z wastes capacity.*

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Polarity mistakes and parallel hazards**

* **Reversed winding in parallel = short circuit.** Twice the winding voltage drives current through only the winding impedances, so fault current flows instantly. **Always measure across the last open connection before closing it.**
* **Backfeed through a parallel unit:** with two transformers paralleled on the secondary, opening one primary (or blowing its fuse) does **not** de-energize it. The other transformer backfeeds it through the secondary tie. Isolate **both** primary and secondary of the unit you're working on (NEC 450.6, 450.7).
* **Series opposing** by mistake gives low or zero voltage; motors stall and lights dim. It isn't a short, but it is a fault to find.
* **DC kick test:** the inductive kick when the battery is disconnected can be hundreds of volts on the high-voltage winding. Don't hold the leads.
* **Circulating current** between paralleled units with different ratios heats both transformers even at no load.
:::

# 7. Exceptions to the Rule

* **Polarity convention ≠ physical winding direction.** It is purely about the terminal *labels* and their location on the case. A manufacturer can make either polarity by how the leads are brought out.
* **Different kVA sizes can be paralleled** if their %Z values (on their own bases) are about equal. Each then carries load in proportion to its kVA. A ratio of more than about 2:1 in kVA is avoided in practice.
* **Three-phase transformers** with different vector groups (for example Δ-Y vs. Y-Y) can never be paralleled: they have a 30° phase shift between them.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* "Current flows **into** the polarity mark on the primary and **into** the mark on the secondary." **False.** It flows **in at H1 and out at X1**.
* "With additive polarity, H1 and X1 are on opposite sides." True: X1 is **diagonally opposite** H1.
* "Secondaries in series give a lower voltage." **False** when aiding: series **adds** voltage. Parallel adds **current**.
* Parallel transformers need the same **voltage rating, ratio, polarity, and %Z** (and frequency). "Same kVA" is *not* required.
* Reading the polarity-test voltmeter backward: higher than applied = **additive**.
:::

# 9. Easily Overlooked Points

* A series connection's current rating is limited by the **weakest** winding.
* Parallel windings must have **identical voltages**. Even a few volts' difference circulates a large current, because the only thing limiting it is the small winding impedance.
* Record polarity during acceptance testing: replacement transformers in a bank must match the original units.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **IEEE C57.12.00:** terminal markings and the additive/subtractive polarity standard (≤ 200 kVA and ≤ 8,660 V: additive). **IEEE C57.12.90:** polarity and ratio test methods.
* **NEC 450.7:** transformers may be operated in parallel and switched as a unit, provided the overcurrent protection meets 450.3. **NEC 450.6:** secondary ties.
* **NEC 450.3:** overcurrent protection for each transformer.
* **NETA ATS 7.2 (transformers):** turns-ratio and polarity tests (ratio within 0.5% of nameplate).
* **Vendor practice:** dry-type nameplates (Eaton, Square D, Hammond) show the internal connection diagram with H and X numbering for every tap and series/parallel arrangement. Follow the nameplate, not memory.
:::

<div class="pagebreak"></div>

# Practice Problems

<div class="prob"><span class="pn">1.</span> A 240–120 V transformer is polarity-tested with 240 V on the H winding and H1 jumpered to the adjacent X terminal. The meter from H2 to the other X terminal reads 360 V. Additive or subtractive?</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">2.</span> A 10:1 control transformer is tested with 120 V on the H winding. The meter reads 108 V. Additive or subtractive? Which X terminal should be marked X1?</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">3.</span> Using Lab 8's AC method on a 4:1 transformer with 120 V applied to the H winding, what two readings are possible, and what does each mean?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">4.</span> Two 120 V, 1.5 kVA windings are connected in series aiding. Find the output voltage, the current rating, and the VA. Repeat for parallel.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">5.</span> Two 24 V secondaries are connected in series, but the output reads 0 V. What happened, and how do you fix it?</div>

<div style="height:0.5in"></div>

<div class="prob"><span class="pn">6.</span> You are paralleling two identical 120 V secondaries. With X1–X1 connected, the voltmeter across the open X2–X2 gap reads 240 V. What do you do?</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">7.</span> A dual-voltage transformer has two 240 V primary coils (H1–H2 and H3–H4). Show the connections for a 480 V supply and for a 240 V supply.</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">8.</span> List the conditions that must be met before two single-phase transformers can be paralleled.</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">9.</span> A 75 kVA (2.5%Z) and a 50 kVA (2.5%Z) transformer are paralleled and serve 120 kVA. How much does each carry? Is either overloaded?</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">10.</span> Two 25 kVA, 240 V transformers with 3%Z are paralleled, but one is on a tap that gives 244 V instead of 240 V. Estimate the circulating current with no load.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">11.</span> True or False: (a) If current flows into a primary polarity mark, current flows into the secondary polarity mark at the same instant. (b) Secondaries in series produce a lower voltage. (c) Secondaries in parallel produce a higher current capacity. (d) Additive units have H1 and X1 on opposite (diagonal) corners.</div>

<div style="height:0.5in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** additive · **2.** subtractive; X1 is the terminal jumpered to H1 (directly across from it) · **3.** 150 V (additive) or 90 V (subtractive) · **4.** 240 V/12.5 A/3 kVA; 120 V/25 A/3 kVA · **5.** Series opposing; reverse one winding · **6.** Don't close; one winding is reversed · **7.** 480: H2–H3; 240: H1–H3 & H2–H4 · **8.** Voltage/ratio, polarity, %Z (and frequency) · **9.** 72 kVA and 48 kVA (96% each; neither overloaded) · **10.** ≈29 A (28% of FLC) with no load · **11.** F, F, T, T

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | E~X~ | E~H~ ÷ ratio | 240 ÷ 2 | **120.00 V** |
| 2 | Additive would read | E~H~ + E~X~ |  | **360.00 V** |
| 3 | Subtractive would read | E~H~ − E~X~ |  | **120.00 V** |
| 4 | Meter reads 360 V |  |  | **ADDITIVE** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | E~X~ | E~H~ ÷ ratio | 120 ÷ 10 | **12.00 V** |
| 2 | Additive would read | E~H~ + E~X~ |  | **132.00 V** |
| 3 | Subtractive would read | E~H~ − E~X~ |  | **108.00 V** |
| 4 | Meter reads 108 V |  |  | **SUBTRACTIVE** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | E~X~ | 120 ÷ 4 |  | **30 V** |
| 2 | Additive | 120 + 30 |  | **150 V** |
| 3 | Subtractive | 120 − 30 |  | **90 V** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Series voltage | 120 + 120 |  | **240 V** |
| 2 | Series current | 1,500 ÷ 120 |  | **12.5 A** |
| 3 | Series VA | 240 × 12.5 |  | **3,000 VA** |
| 4 | Parallel | 120 V; 2 × 12.5 |  | **120 V, 25 A, 3,000 VA** |

</div>

<div class="ans"><span class="pn">5.</span>

They are connected **series opposing** (X2 to X2, or X1 to X1). The voltages cancel: 24 − 24 = 0 V. Reverse one winding (connect X2 of one to X1 of the other) to get **48 V**.

</div>

<div class="ans"><span class="pn">6.</span>

**Do not close the gap.** 240 V means one winding is reversed (the connection would be series aiding, and closing the gap would short both windings). De-energize, reverse the leads of one winding (so X1 meets X1 and X2 meets X2), re-energize and confirm the gap reads **≈ 0 V**, then de-energize and close it.

</div>

<div class="ans"><span class="pn">7.</span>

**480 V:** coils in **series**: jumper **H2 to H3**, line to **H1 and H4**. **240 V:** coils in **parallel**: jumper **H1 to H3** and **H2 to H4**, line to H1 and H4. (Check the nameplate; some makers interleave numbering.)

</div>

<div class="ans"><span class="pn">8.</span>

\(1) **Same voltage ratings and turns ratio**, (2) **same polarity** (connected like-to-like), (3) **same (or nearly the same) percent impedance**, plus the **same frequency**. Three-phase units also need the same phase-angle displacement and phase sequence.

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Ratios | kVA ÷ %Z | 75/2.5; 50/2.5 | **30.00; 20.00** |
| 2 | 75 kVA unit | 120 × 30 ÷ 50 |  | **72.00 kVA** |
| 3 | 50 kVA unit | 120 × 20 ÷ 50 |  | **48.00 kVA** |

</div>

<div class="ans"><span class="pn">10.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Ohmic Z (each) | Z = %Z/100 × E² ÷ VA | 0.03 × 240² ÷ 25,000 | **0.0691 Ω** |
| 2 | Circulating current | ΔE ÷ (Z~1~ + Z~2~) | 4 ÷ (2 × 0.0691) | **28.9 A** |
| 3 | As % of FLC | ÷ (25,000 ÷ 240) |  | **27.8 %** |

</div>

<div class="ans"><span class="pn">11.</span>

\(a) **False**: out of the secondary mark. (b) **False** (when connected aiding). (c) **True.** (d) **True.**

</div>
