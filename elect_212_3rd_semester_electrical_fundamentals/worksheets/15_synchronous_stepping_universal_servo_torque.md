---
title: "Worksheet 15 — Synchronous, Stepping, Universal, Servo, and Torque Motors"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 10 (11/2): Single-phase synchronous motors, stepping motors, universal motors, servo motors, torque motors |
| **Read** | Delmar Unit 33 (Warren and Holtz motors, stepping motors, universal motors); Unit 30 (DC servomotors) |
| **Homework / test** | 212 Single-Phase Motor Problems No. 3; Test No. 3 |
| **You should be able to** | Calculate synchronous and stepping-motor speeds; explain how universal motors run on AC or DC and why they run away at no load; and describe servo and torque motors and where each is used. |

</div>

# 1. The Main Idea

Most AC motors are induction motors: their speed slips a little below synchronous speed and changes with load. This week covers motors built for **special jobs** where a plain induction motor won't do:

| Motor | Special ability | How | Typical use |
|---|---|---|---|
| **Single-phase synchronous** (Warren, Holtz) | Exact, constant speed locked to line frequency | Rotor locks in step with the rotating field (reluctance or salient poles) | Clocks, timers, chart recorders |
| **Stepping (stepper)** | Moves in exact angular steps; holds position | DC pulses switch stator windings; permanent-magnet toothed rotor | Printers, CNC, positioning, valves |
| **Universal** (AC series) | Runs on AC **or** DC; very high speed and torque for its size | Series field plus armature with commutator and brushes | Drills, saws, vacuums, blenders |
| **Servo** | Fast, precise speed and position control | Low-inertia motor plus feedback (encoder) and a drive | Robotics, CNC axes, automation |
| **Torque** | Can sit **stalled** (zero speed) at full voltage without overheating | Designed with high-impedance windings and good heat dissipation | Tensioning, reel drives, valve actuators |

# 2. The Math

| Quantity | Formula | Notes |
|---|---|---|
| Synchronous speed | N~s~ = 120f ÷ P | Synchronous motors run at **exactly** N~s~ (zero slip) |
| Holtz motor speed | N = N~s~ ÷ 3 | 2-pole Holtz: 3,600 ÷ 3 = **1,200 RPM** (Delmar) |
| Stepper step angle | θ~step~ = 360° ÷ steps per revolution | 200 steps/rev → 1.8° (full-step); 400 → 0.9° (half-step) |
| Steps per revolution (2-phase hybrid) | steps/rev = 4 × rotor teeth (full step) | 50 teeth × 4 = 200 |
| Stepper speed from pulse rate | RPM = (pulses per second × 60) ÷ steps per rev | |
| Stepper on 2-phase AC | RPM = (f × 60) ÷ (rotor teeth) | 60 Hz, 50 teeth → **72 RPM** (Delmar) |
| Power and torque | HP = T(lb·ft) × RPM ÷ 5,252; P(W) = T(N·m) × ω | ω = 2π × RPM ÷ 60 |
| Encoder resolution | angle per count = 360° ÷ (PPR × 4) with quadrature | PPR = pulses per revolution |

# 3. Going Deeper

**Warren and Holtz motors.** Both are small **shaded-pole** synchronous motors (Delmar). The **Warren** rotor is a stack of hardened-steel disks with two crossbars. It starts like an induction motor; near synchronous speed the flux snaps into the low-reluctance path through the crossbars, and the rotor **locks in at 3,600 RPM** (2-pole, 60 Hz). A gear train brings that down to clock speed. The **Holtz** rotor has six salient (slotted) poles plus a squirrel-cage bar in each slot, and it locks in at **one-third synchronous speed: 1,200 RPM**. Because the utility holds 60 Hz extremely closely, these motors keep accurate time.

**Stepping motors.** A stepper's shaft rotates a fixed angle each time its drive sends a pulse, so position is known by **counting pulses** with no feedback needed (open loop). Teeth machined on the stator poles and the rotor set the step size. With 50 rotor teeth, full-stepping needs 200 steps per revolution (1.8° each). Half-stepping doubles the resolution to 0.9°. Energizing the windings with DC and not stepping gives **holding torque**: the shaft resists being turned. On two-phase AC (one winding shifted 90° with an R-C network), an 8-pole, 50-tooth stepper runs as a **72 RPM synchronous motor** that can start, stop, and reverse almost instantly.

**Universal (AC series) motors.** The field winding is in **series** with the armature, so the same current flows through both. When the current reverses (AC), the field and armature polarities reverse together, so the torque stays in the same direction. That is why the motor runs on AC or DC. On AC, the inductive reactance of the windings cuts current and torque, so a **compensating winding** (in series, on the pole faces) cancels the armature's reactance and improves commutation. Speed is set by load and applied voltage, not by line frequency: 10,000–30,000 RPM is common. Speed control is simple (a triac dimmer or variable-speed trigger). **Reverse a universal motor by reversing the armature leads** (or the field leads) relative to each other, not by swapping the line leads.

<div style="text-align:center"><figure style="display:inline-block;width:49.4%;vertical-align:top;margin:0 0.8%"><img src="figures/15_universal.png" style="width:100%"/><figcaption>Universal motor: series field, armature, compensating winding</figcaption></figure><figure style="display:inline-block;width:41.8%;vertical-align:top;margin:0 0.8%"><img src="figures/15_speed_torque.png" style="width:100%"/><figcaption></figcaption></figure></div>

**Servo motors** are designed for **closed-loop** control. An **encoder** (or resolver) on the shaft reports position and speed to the **servo drive**, which adjusts current many thousands of times a second. Modern industrial "AC servos" are brushless permanent-magnet motors. DC servos (Delmar Unit 30) use very light, low-inertia armatures so they can accelerate and reverse quickly. **Torque motors** are made to produce torque at **stall**, holding tension on a reel or pressing a valve closed, without overheating. They have high-resistance windings and are rated by **stall torque**.

# 4. Key Supporting Ideas

* **Synchronous = zero slip.** Induction motors *need* slip to produce torque. Synchronous motors lock to the field and either keep pace or "pull out" (lose sync) if overloaded.
* **Three-phase synchronous motors** (large industrial) can be run **overexcited** to supply leading VARs, correcting plant power factor. The NEC FLC table (430.250) lists them at unity PF, with multipliers of 1.1 (for 90% PF) and 1.25 (for 80% PF).
* **Open loop vs. closed loop:** a stepper assumes it moved. A servo *knows* it moved. Overloading a stepper causes **missed steps** that the controller can't detect.
* **Brushes and commutators** (universal, DC) wear, spark, and create radio interference. That is why universal motors are found in short-duty tools, not continuous industrial drives.

# 5. Worked Examples

<div class="keep">

**Example A — Synchronous clock motors on 60 Hz**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Warren (2-pole) speed | N~s~ = 120f ÷ P | 120 × 60 ÷ 2 | **3,600 RPM** |
| 2 | Holtz speed | N~s~ ÷ 3 | 3,600 ÷ 3 | **1,200 RPM** |
| 3 | Gear ratio for a 1 RPM second hand (Warren) | 3,600 ÷ 1 |  | **3,600 : 1** |
| 4 | Warren on 50 Hz | 120 × 50 ÷ 2 |  | **3,000 RPM (clock runs 16.7% slow)** |

</div>

<div class="keep">

**Example B — A 1.8° stepper driven at 1,500 pulses per second on a 5 mm-pitch lead screw**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Step angle | 360° ÷ steps/rev | 360° ÷ 200 | **1.8°** |
| 2 | Speed | RPM = pps × 60 ÷ steps/rev | 1,500 × 60 ÷ 200 | **450 RPM** |
| 3 | Pulses to move 2.5 turns | turns × steps/rev | 2.5 × 200 | **500 pulses** |
| 4 | Half-step: pulses for the same move | × 2 | 500 × 2 | **1,000 pulses** |
| 5 | Lead-screw travel (5 mm/rev) | turns × pitch | 2.5 × 5 mm | **12.5 mm** |

</div>

<div class="keep">

**Example C — A universal-motor grinder: 0.45 N·m at 18,000 RPM on 120 V**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Angular speed | ω = 2π × RPM ÷ 60 | 2π × 18,000 ÷ 60 | **1,885.0 rad/s** |
| 2 | Output power | P = T × ω | 0.45 N·m × 1,885.0 | **848 W** |
| 3 | Horsepower | HP = W ÷ 746 | 848 ÷ 746 | **1.14 HP** |
| 4 | Input current at 70% eff., PF 0.9 | I = P ÷ (E × Eff × PF) | 848 ÷ (120 × 0.70 × 0.90) | **11.22 A** |

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Special-motor hazards**

* **Universal and series motors run away at no load.** With no load, the series field weakens as current drops, and speed climbs until centrifugal force can **destroy the armature**. They are always connected to a load (a fan, gears, or a blade). Never bench-test a large series motor unloaded at full voltage.
* **Steppers and servos can move without warning.** A drive that is enabled but idle can command motion at any moment. Servos produce high torque instantly. Lock out the drive (not just a stop button) before reaching into the machine (NFPA 79, OSHA 1910.147). Holding torque disappears when power is removed, so vertical axes can **drop**: block or brake them.
* **Torque motors at stall** are hot by design. Their surfaces can burn you.
* **Brush sparking** in universal motors ignites flammable vapors and dust. Only listed equipment may be used in classified (hazardous) locations (NEC Article 500).
* **Synchronous motors** that pull out of step draw heavy current and can damage the shaft. They need protection designed for it.
:::

# 7. Exceptions to the Rule

* **Universal motors on DC run slightly faster** than on AC at the same voltage, because there is no reactance limiting the current.
* **Stepper "72 RPM"** applies only to an 8-pole, 50-tooth stepper on two-phase 60 Hz AC. Steppers on drives run at any speed the pulse rate sets, up to the point where torque falls off.
* **Not all synchronous motors self-start.** Large three-phase synchronous motors start on a squirrel-cage (amortisseur) winding and then apply DC to the rotor field.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* "Swap L1 and L2 to reverse a universal motor." Both field and armature reverse, so the direction doesn't change. **Reverse the armature (or the field) leads only.**
* Confusing steps and pulses with RPM: divide pulses per second by steps per revolution, then multiply by 60.
* Assuming synchronous motors slip like induction motors. They run at **exactly** N~s~ or not at all.
* Thinking a stepper always knows its position. It doesn't: it is open loop. A servo is closed loop.
:::

# 9. Easily Overlooked Points

* **Neutral plane:** on universal motors the brushes must sit at the magnetic neutral plane to minimize sparking. Delmar shows how to set it using the series field or the compensating winding.
* **Bifilar-wound** steppers (two windings per pole) simplify the drive and change the L/R time constant (see Worksheet 02 on τ = L/R).
* Small synchronous timer motors draw very little power. If one stalls, its gear train is usually jammed, not the motor burned out.

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC Article 430:** applies to all these motors. **Table 430.250** lists synchronous-motor FLC at unity PF; multiply by 1.1 for 90% PF and by 1.25 for 80% PF.
* **NEC 430.6(B):** torque motors are sized from their **nameplate locked-rotor (stall) current**, not the FLC tables. **430.6(A)(1) exceptions:** multispeed and low-speed, high-torque motors also use nameplate current.
* **NEC Article 500 (500.8):** equipment for hazardous (classified) locations. Brush-type motors must be listed for the location.
* **NFPA 79:** electrical standard for industrial machinery (servo and stepper machine control, safe stops).
* **OSHA 1910.147:** lockout/tagout, including stored energy (gravity on vertical axes, springs).
* **Vendor practice:** stepper data sheets list holding torque, step angle (1.8° or 0.9°), rated current per phase, and inductance. Servo data sheets list continuous and peak torque, rotor inertia, and encoder resolution.
:::

<div class="pagebreak"></div>

# Practice Problems

<div class="prob"><span class="pn">1.</span> Find the speed of (a) a 2-pole Warren motor and (b) a Holtz motor on 60 Hz. (c) How fast would the Warren motor run on 50 Hz?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">2.</span> A stepper has 400 steps per revolution. Find its step angle, and the pulse rate needed for 300 RPM.</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">3.</span> A stepper's rotor has 50 teeth. How many full steps per revolution does it make, and what is its synchronous speed on two-phase 60 Hz AC?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">4.</span> A 1.8° stepper drives a lead screw with a 0.2 in pitch (one revolution moves 0.2 in). How many full-step pulses move the carriage 3.5 in? What is the linear resolution per step?</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">5.</span> A universal motor delivers 0.8 N·m at 12,000 RPM. Find the output power in watts and horsepower.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">6.</span> Why does a universal motor run on both AC and DC, and what is the job of its compensating winding?</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">7.</span> How do you reverse (a) a universal motor, (b) a split-phase motor, (c) a three-phase motor, and (d) a standard shaded-pole motor?</div>

<div style="height:0.7in"></div>

<div class="prob"><span class="pn">8.</span> A technician removes the belt from a large series (universal) motor and runs it to "check the bearings." What will happen and why?</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">9.</span> NEC Table 430.250 lists 40 A for a 200 HP, 2,300 V synchronous motor at unity PF (the motor in Delmar's Unit 34 example). What current must you use if it is to operate at 80% PF leading?</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">10.</span> Compare a stepper and a servo for an axis that must never lose position under varying loads. Which would you choose and why?</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">11.</span> What makes a torque motor different from an ordinary induction motor, and how does the NEC size its circuit?</div>

<div style="height:0.6in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** 3,600; 1,200; 3,000 RPM · **2.** 0.9°; 2,000 pulses/s · **3.** 200 steps; 72 RPM · **4.** 3,500 pulses; 0.001 in · **5.** 1,005 W; 1.35 HP · **6.** Series connection; cancels armature reactance · **7.** Armature leads; start leads; any two lines; nonreversible · **8.** Runaway: no-load overspeed · **9.** 50 A · **10.** Servo (closed loop) · **11.** Continuous stall; sized from nameplate current

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | Warren | 120f ÷ P | 120 × 60 ÷ 2 | **3,600 RPM** |
| b | Holtz | N~s~ ÷ 3 | 3,600 ÷ 3 | **1,200 RPM** |
| c | Warren on 50 Hz | 120 × 50 ÷ 2 |  | **3,000 RPM** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Step angle | 360 ÷ 400 |  | **0.9°** |
| 2 | Pulse rate | RPM × steps ÷ 60 | 300 × 400 ÷ 60 | **2,000 pps** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Steps/rev | 4 × teeth | 4 × 50 | **200** |
| 2 | AC speed | f × 60 ÷ teeth | 60 × 60 ÷ 50 | **72 RPM** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Revolutions | distance ÷ pitch | 3.5 ÷ 0.2 | **17.5 rev** |
| 2 | Pulses | rev × 200 | 17.5 × 200 | **3,500 pulses** |
| 3 | Resolution | pitch ÷ 200 | 0.2 ÷ 200 | **0.001 in/step** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | ω | 2π × RPM ÷ 60 | 2π × 12,000 ÷ 60 | **1,256.6 rad/s** |
| 2 | Power | T × ω | 0.8 × 1,256.6 | **1,005 W** |
| 3 | HP | W ÷ 746 |  | **1.35 HP** |

</div>

<div class="ans"><span class="pn">6.</span>

The field and armature are in **series**, so when the AC current reverses, **both** reverse together and the torque direction stays the same. On AC, the windings' **inductive reactance** (and armature reaction) reduce current and cause sparking. The **compensating winding**, in series and on the pole faces, cancels the armature's magnetic field (reactance), improving power and commutation.

</div>

<div class="ans"><span class="pn">7.</span>

\(a) Reverse the **armature leads** (or the field leads) relative to each other. (b) Reverse the **start-winding** leads. (c) Swap **any two line leads**. (d) It is **nonreversible** in practice; only by disassembling it and turning the stator around.

</div>

<div class="ans"><span class="pn">8.</span>

The motor will **overspeed (run away)**. With no load the current falls, so the **series field weakens** and the counter-EMF needed to limit speed is only reached at very high RPM. Centrifugal force can throw the armature windings apart. Test series motors **under load** or at reduced voltage.

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Multiplier | NEC Table 430.250 note | 80% PF → × 1.25 | **1.25** |
| 2 | Current | 40 × 1.25 |  | **50 A** |

</div>

<div class="ans"><span class="pn">10.</span>

A **servo**. It is **closed-loop**: the encoder reports actual position, and the drive corrects any error. A stepper is **open-loop**: if the load exceeds its torque it **misses steps** without the controller knowing. (Steppers can be fitted with encoders, which makes them closed-loop.)

</div>

<div class="ans"><span class="pn">11.</span>

A torque motor is built to run **stalled (locked rotor) continuously** at rated voltage without overheating: high-resistance windings and a large heat-dissipating frame. The NEC sizes its branch circuit from its **nameplate (locked-rotor) current**, not the FLC tables (430.6(B)).

</div>
