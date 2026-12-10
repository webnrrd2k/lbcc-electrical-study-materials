---
title: "Worksheet 11 — 120/240 V Single-Phase Three-Wire Systems"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Lab 4 (early October); reviewed with transformers in Weeks 12–13 |
| **Read** | Delmar Unit 27 (Single-Phase Transformers: the center-tapped secondary); lab workbook Lab #4 |
| **Lab / test** | Lab 4: 120/240 V Single-Phase Three-Wire System; Test No. 4 (open neutral) |
| **You should be able to** | Find line and neutral currents for balanced and unbalanced loads; predict the voltages when the neutral opens; and apply the NEC rules for multiwire branch circuits. |

</div>

# 1. The Main Idea

Most North American homes and small businesses are served by a **single-phase, three-wire, 120/240 V** system (often called the *Edison* or *split-phase* system). The utility transformer's secondary winding is **center-tapped**. The center tap is grounded and becomes the **neutral**. Measured from the neutral, the two ends (Line 1 and Line 2) are each 120 V, and between them is 240 V.

<figure><img src="figures/11_system.png" style="width:88%"/><figcaption>120/240 V three-wire system: 120 V loads connect line to neutral; 240 V loads connect line to line.</figcaption></figure>

* **120 V loads** (lights, receptacles) connect from either line to neutral.
* **240 V loads** (ranges, dryers, water heaters, A/C) connect line to line and do **not** use the neutral (or use it only for a 120 V clock or control).
* The neutral carries only the **difference** between the Line 1 and Line 2 line-to-neutral currents. With perfectly balanced 120 V loads the neutral current is **zero**.

This works because, measured from the neutral, L1 and L2 are **180° apart**. When L1 is at its positive peak, L2 is at its negative peak. Current flowing out on L1 through load A returns on L2 through load B, and only the unbalance returns on the neutral.

# 2. The Math

| Quantity | Formula | Notes |
|---|---|---|
| Line-to-neutral voltage | E~L1-N~ = E~L2-N~ = 120 V | Nominal |
| Line-to-line voltage | E~L1-L2~ = 240 V | Twice line-to-neutral (not √3: that is three-phase) |
| Line 1 current | I~L1~ = I~A~ (120 V loads on L1) + I~C~ (240 V loads) | Add PF-matched loads directly |
| Line 2 current | I~L2~ = I~B~ (120 V loads on L2) + I~C~ (240 V loads) | |
| **Neutral current** | **I~N~ = \|I~A~ − I~B~\|** (resistive or same-PF loads) | 240 V loads add nothing to the neutral |
| Neutral current, mixed PF | I~N~ = \|**I**~A~ − **I**~B~\| as phasors | Different angles: subtract as phasors |
| Load resistance from nameplate | R = E^2^ ÷ P | For lamps and heaters at rated voltage |
| **Open neutral** | E~A~ = 240 × R~A~ ÷ (R~A~ + R~B~); E~B~ = 240 × R~B~ ÷ (R~A~ + R~B~) | Loads become a series voltage divider |

# 3. Going Deeper

**Why the neutral current is a difference.** Follow the current at the instant L1 is positive: it flows out L1, through load A, into the neutral node, through load B, and back to L2. If loads A and B draw the same current, all of load A's current continues through load B and none needs the neutral. If load A draws 15 A and load B draws 10 A, the extra 5 A has to return on the neutral. Kirchhoff's current law at the neutral node gives I~N~ = I~A~ − I~B~.

**The open neutral.** If the neutral breaks (a loose service-neutral lug, a corroded utility splice, or a backstabbed receptacle in a multiwire branch circuit), the 120 V loads lose their midpoint reference. Load A and load B are now **in series across 240 V**, and the voltage divides in proportion to their **resistances**:

<figure><img src="figures/11_open_neutral.png" style="width:78%"/><figcaption>Open neutral turns two 120 V circuits into one 240 V series circuit.</figcaption></figure>

A **small** load (high resistance, low wattage) ends up with **most** of the 240 V and is overvoltaged. A **large** load (low resistance) gets a low voltage. Symptoms: lights on one side get very bright while the other side dims, electronics burn out, motors stall. Turning a large load on or off makes the brightness swing.

# 4. Key Supporting Ideas

* **Balance the panel.** Put roughly equal 120 V load on each line to minimize neutral current and voltage drop.
* **Neutral vs. grounding conductor.** The neutral (grounded conductor, white or gray, NEC 200.6) carries normal return current. The equipment grounding conductor (green or bare) carries current **only** during a fault. They are bonded together only at the service (NEC 250.24(A)(5) and 250.142).
* **Multiwire branch circuit (MWBC):** two ungrounded conductors with a voltage between them, sharing one neutral (NEC Article 100). In a 120/240 V panel the two hots must land on **opposite lines** (adjacent full-size breaker spaces), or the neutral carries the **sum** instead of the difference.

# 5. Worked Examples

<div class="keep">

**Example A — Load A = 15 A (L1–N), load B = 10 A (L2–N), load C = 20 A (240 V); all resistive**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Line 1 current | I~L1~ = I~A~ + I~C~ | 15 + 20 A | **35 A** |
| 2 | Line 2 current | I~L2~ = I~B~ + I~C~ | 10 + 20 A | **30 A** |
| 3 | Neutral current | I~N~ = \|I~A~ − I~B~\| | \|15 − 10\| A | **5 A** |
| 4 | Total power | P = 120I~A~ + 120I~B~ + 240I~C~ | 1,800 + 1,200 + 4,800 W | **7,800 W** |

*The 240 V load adds to both line currents but not to the neutral.*

</div>

<div class="keep">

**Example B — Open neutral: a 100 W lamp on L1 and a 500 W heater on L2**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | R of 100 W lamp | R = E² ÷ P | 120² ÷ 100 | **144.00 Ω** |
| 2 | R of 500 W load | R = E² ÷ P | 120² ÷ 500 | **28.80 Ω** |
| 3 | Series current | I = 240 ÷ (R~A~ + R~B~) | 240 ÷ 172.80 | **1.389 A** |
| 4 | Voltage on 100 W lamp | E~A~ = 240 × R~A~ ÷ (R~A~ + R~B~) | 240 × 144.00 ÷ 172.80 | **200.00 V** |
| 5 | Voltage on 500 W load | E~B~ = 240 × R~B~ ÷ (R~A~ + R~B~) | 240 × 28.80 ÷ 172.80 | **40.00 V** |
| 6 | Power in 100 W lamp | P = E² ÷ R | 200.00² ÷ 144.00 | **278 W** |

*The 100 W lamp gets 200 V and dissipates 278 W: it will burn out quickly. (Real filaments change resistance with temperature, so actual values differ somewhat, but the trend is right.)*

</div>

<div class="keep">

**Example C — Equal 10 A loads with different PF: why the neutral isn't zero**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Load A current | resistive |  | **10∠0° A** |
| 2 | Load B current | 0.80 PF lagging | θ = −36.87° | **10∠−36.87° A** |
| 3 | Neutral current | **I**~N~ = **I**~A~ − **I**~B~ (phasors) | 10∠0° − 10∠−36.87° | **6.32 ∠ 71.57° A** |

*Both lines carry 10 A, yet the neutral carries 6.32 A, because the currents are not in phase with each other.*

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Open neutral**

* Overvoltage on lightly loaded circuits (up to nearly 240 V on 120 V equipment), fires in overheated devices, and destroyed electronics. A flickering or "bright-and-dim" complaint is a **neutral problem until proven otherwise**. Check the service neutral connection and the utility drop.
* An open **utility** neutral can also put current on water pipes and gas lines (through the grounding electrode system), and can make metal parts shock someone.
:::

::: {.box .danger}
**MWBC neutrals are current-carrying**

* Disconnecting the neutral of a **live** MWBC (for example, to replace a receptacle) puts the loads in series across 240 V, and the open neutral ends can carry **full line voltage**. Turn off **both** hot conductors first (NEC 210.4(B) requires a simultaneous disconnect, such as a 2-pole breaker or handle-tied breakers).
* NEC 300.13(B) requires **pigtailing** the MWBC neutral so that removing a device doesn't open it.
* Both hots on the **same** line makes the neutral carry the **sum** of their currents, which can overload it with no breaker to trip.
:::

# 7. Exceptions to the Rule

* **I~N~ = I~A~ − I~B~ only for in-phase (same-PF) loads.** With different power factors, subtract them as phasors (Example C).
* **MWBC from a 208Y/120 V three-phase panel:** two hots are **120° apart**, not 180°, so the neutral carries I~N~ = √(I~A~^2^ + I~B~^2^ − I~A~I~B~). With 10 A on each, the neutral carries **10 A**, not zero. Harmonic currents from electronic loads add on a three-phase neutral (Worksheet 12).
* **High-leg (red-leg) delta** services have a 120/240 V single-phase portion plus a 208 V "wild leg" to neutral (orange, NEC 110.15). Never connect a 120 V load to the high leg.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* Thinking the neutral carries the **sum** of the line currents. It carries the **difference** (when the hots are on opposite lines).
* Assuming each 120 V load stays at 120 V with the neutral open. They become a **series** circuit across 240 V.
* Forgetting that the **lower-wattage** load gets the **higher** voltage when the neutral opens (it has the higher resistance).
* Counting 240 V loads in the neutral current.
* Using √3 with 120/240 V single-phase. The line-to-line voltage is 2 × 120 V.
:::

# 9. Easily Overlooked Points

* **Neutral voltage drop** shows up only with unbalance. Unbalanced loads with a long, small neutral shift the voltages: one side reads high and the other low, even with the neutral intact.
* A **2-pole GFCI or AFCI breaker** is needed for an MWBC that requires that protection, since a single-pole GFCI would see the shared neutral's return current as an imbalance.
* The service neutral is the **only** return path for unbalanced load. Torque its lugs to the specified value (NEC 110.14(D)).

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC Article 100:** *Multiwire Branch Circuit*, *Neutral Conductor*, *Grounded Conductor*.
* **NEC 210.4:** MWBCs. (A) general; (B) disconnecting means: all ungrounded conductors open **simultaneously** at the point of origin; (C) line-to-neutral loads only (with exceptions); (D) grouping of the MWBC conductors.
* **NEC 240.15(B)(1):** handle ties for single-pole breakers.
* **NEC 300.13(B):** device removal must not interrupt the grounded conductor of an MWBC.
* **NEC 200.4 and 200.6:** neutrals not shared except as permitted; identification (white or gray).
* **NEC 220.61:** feeder and service neutral load (maximum unbalance). **NEC 310.15(E):** when the neutral counts as a current-carrying conductor.
* **NEC 250.20(B)(1) and 250.24:** 120/240 V systems must be grounded; bond the neutral at the service.
* **NEC 110.15:** high-leg marking (orange). **NEC 110.14(D):** terminal torque.
:::

<div class="pagebreak"></div>

# Practice Problems

Assume resistive loads and a solid neutral unless stated.

<div class="prob"><span class="pn">1.</span> A 120/240 V panel feeds 22 A of 120 V load on L1, 14 A of 120 V load on L2, and a 30 A, 240 V water heater. All loads are resistive. Find I~L1~, I~L2~, and I~N~.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">2.</span> In the Lab 4 setup, two equal 150 W, 120 V lamps are on L1–N and two on L2–N. What is the neutral current? Then two lamps on L2 are removed. What are I~L1~, I~L2~, and I~N~?</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">3.</span> The neutral opens on a circuit with a 60 W lamp on L1 and a 300 W lamp on L2 (both 120 V). Find the voltage across each.</div>

<div style="height:1.1in"></div>

<div class="prob"><span class="pn">4.</span> The neutral opens with equal 1,000 W heaters on each line. What voltage does each get? Why is this case "safe"?</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">5.</span> A 75 W TV power supply (treat as resistive) and a 1,500 W space heater are on opposite sides of an MWBC. The shared neutral opens. Find the voltage across the TV and its percent overvoltage.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">6.</span> Load A (L1–N) draws 12 A at unity PF. Load B (L2–N) draws 8 A at 0.50 PF lagging. Find the neutral current as a phasor.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">7.</span> An MWBC is fed from a 208Y/120 V panel (two phases, 120° apart). Find the neutral current for (a) 10 A on each hot and (b) 16 A and 9 A. Compare with a 120/240 V MWBC.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">8.</span> An apprentice lands both hots of a 3-wire MWBC on breakers in the same bus position (same line), each carrying 16 A. What does the neutral carry? Why won't a breaker trip?</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">9.</span> A customer complains that lights get very bright when the clothes dryer starts and dim when the microwave runs. Readings: L1–N = 138 V, L2–N = 102 V, L1–L2 = 240 V. What is the most likely problem and what should you check first?</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">10.</span> Why does a 240 V water heater not need a neutral, and why does an electric range usually need one?</div>

<div style="height:0.6in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** 52 A, 44 A, 8 A · **2.** 0 A; then 2.5 A, 0 A, 2.5 A · **3.** 200.00 V and 40.00 V · **4.** 120.00 V and 120.00 V; balanced loads split 240 V evenly · **5.** 228.57 V (90.5% over): the TV is destroyed · **6.** 10.58 ∠ 40.89° A (not 4 A) · **7.** 10.00 A and 13.89 A (vs 0 A and 7 A on 120/240) · **8.** 32 A; neutral is unprotected · **9.** Loose/open neutral · **10.** 240 V only vs. 120 V controls

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | I~L1~ | I~A~ + I~C~ | 22 + 30 | **52 A** |
| 2 | I~L2~ | I~B~ + I~C~ | 14 + 30 | **44 A** |
| 3 | I~N~ | \|I~A~ − I~B~\| | 22 − 14 | **8 A** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Lamp current | I = P ÷ E | 150 ÷ 120 | **1.25 A** |
| 2 | Balanced | I~N~ = 2.5 − 2.5 |  | **0 A** |
| 3 | After removal | I~L1~ = 2.5, I~L2~ = 0 |  | **I~L1~ = 2.5 A, I~L2~ = 0, I~N~ = 2.5 A** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Resistances | R = 120² ÷ P | 120²/60, 120²/300 | **240.00 Ω, 48.00 Ω** |
| 2 | Current | I = 240 ÷ (R~A~ + R~B~) | 240 ÷ 288.00 | **0.833 A** |
| 3 | Voltage on 60 W load | 240 × R~A~ ÷ R~T~ |  | **200.00 V** |
| 4 | Voltage on 300 W load | 240 × R~B~ ÷ R~T~ |  | **40.00 V** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Resistances | R = 120² ÷ P | 120²/1000, 120²/1000 | **14.40 Ω, 14.40 Ω** |
| 2 | Current | I = 240 ÷ (R~A~ + R~B~) | 240 ÷ 28.80 | **8.333 A** |
| 3 | Voltage on 1000 W load | 240 × R~A~ ÷ R~T~ |  | **120.00 V** |
| 4 | Voltage on 1000 W load | 240 × R~B~ ÷ R~T~ |  | **120.00 V** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | R~TV~ | 120² ÷ 75 |  | **192.00 Ω** |
| 2 | R~heater~ | 120² ÷ 1500 |  | **9.60 Ω** |
| 3 | E~TV~ | 240 × R~TV~ ÷ R~T~ |  | **228.57 V** |
| 4 | % over | (E − 120) ÷ 120 × 100 |  | **90.5 %** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | I~A~ |  |  | **12∠0° A** |
| 2 | I~B~ | cos⁻¹ 0.5 = 60° |  | **8∠−60° A** |
| 3 | I~N~ | I~A~ − I~B~ | 12∠0° − 8∠−60° | **10.58 ∠ 40.89° A** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | I~N~ | √(I~A~² + I~B~² − I~A~I~B~) | √(10² + 10² − 100) | **10.00 A** |
| b | I~N~ | √(16² + 9² − 16×9) |  | **13.89 A** |
| c | 120/240 V comparison | \|I~A~ − I~B~\| | 0 A and 7 A | **** |

</div>

<div class="ans"><span class="pn">8.</span>

Both hots are on the same line, so their currents are **in phase** and the neutral carries their **sum: 32 A**. The neutral has no overcurrent device; each breaker sees only its own 16 A. A 12 AWG neutral (20 A) would overheat. Move one circuit to the opposite line (adjacent space) and add a handle tie or 2-pole breaker (NEC 210.4(B)).

</div>

<div class="ans"><span class="pn">9.</span>

A **high-resistance or open service neutral**. L1–L2 is normal (240 V), but the 120 V sides are unbalanced and shift with the load: the classic open-neutral symptom. Check the neutral connections at the meter base, the service panel neutral bar (torque), and the utility drop or transformer. Call the utility if the problem is on their side. This is a fire and shock hazard; treat it as urgent.

</div>

<div class="ans"><span class="pn">10.</span>

The water heater's elements are connected **line to line**. Current goes out on L1 and returns on L2. A range has 120 V parts (clock, lights, controls, convenience outlet) connected **line to neutral**, so it needs a neutral (4-wire connection with a separate EGC per NEC 250.140).

</div>
