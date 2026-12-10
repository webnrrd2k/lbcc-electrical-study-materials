"""Worksheet 14 — Capacitor-start capacitor-run (PSC) motors, shaded-pole motors, multispeed motors."""
import math

import matplotlib.pyplot as plt

import figs
from figs import BLUE, RED, GREEN, ORANGE, GREY
from wslib import Worksheet, f, g, n, P, pol, deg, PI

ws = Worksheet(14, "capacitor_shaded_pole_multispeed_motors", "Capacitor-Run, Shaded-Pole, and Multispeed Motors", [
    ("Course week", "Week 9 (10/26): Capacitor-start capacitor-run motors, shaded-pole induction motors, multispeed motors"),
    ("Read", "Delmar Unit 33, sections on capacitor-start capacitor-run, shaded-pole, and multispeed motors"),
    ("Homework / test", "212 Single-Phase Motor Problems No. 2 and No. 3; Test No. 3"),
    ("You should be able to", "Explain how PSC and two-capacitor motors work; describe the potential relay; explain the shading coil; tell consequent-pole and tapped-winding multispeed motors apart; and replace capacitors correctly."),
])

# ---------------------------------------------------------------- figures
fig, ax = figs.new(7.8, 3.2, (-1.6, 11.0), (-0.7, 3.6))
figs.ac_source(ax, 0, 1.5); figs.label(ax, -0.6, 1.5, "240 V", ha="right", size=9)
figs.wire(ax, [(0, 1.88), (0, 3.0), (9.6, 3.0)]); figs.wire(ax, [(0, 1.12), (0, 0), (9.6, 0)])
figs.inductor(ax, (2.2, 3.0), (2.2, 0), loops=6, c=BLUE); figs.label(ax, 2.6, 1.5, "RUN", ha="left", size=9, c=BLUE)
figs.capacitor(ax, (4.6, 3.0), (4.6, 1.9)); figs.label(ax, 4.95, 2.45, "run cap\n(oil/film,\ncontinuous)", ha="left", size=8)
figs.inductor(ax, (4.6, 1.9), (4.6, 0), loops=5, c=RED); figs.label(ax, 4.95, 0.9, "START\n(aux.)", ha="left", size=8.5, c=RED)
figs.wire(ax, [(4.6, 2.2), (7.4, 2.2)], c=GREY)
figs.capacitor(ax, (7.4, 3.0), (7.4, 2.4), plate=0.25); figs.label(ax, 7.75, 2.75, "start cap\n(electrolytic)", ha="left", size=8)
figs.wire(ax, [(7.4, 2.4), (7.4, 2.2)])
figs.label(ax, 8.3, 1.4, "potential relay\nNC contact opens\nat ≈75% speed\n(coil across start\nwinding)", ha="left", size=8, c=ORANGE)
figs.dot(ax, 2.2, 3.0); figs.dot(ax, 2.2, 0); figs.dot(ax, 4.6, 3.0); figs.dot(ax, 4.6, 0)
figs.save(fig, "14_cscr.png")

fig, ax = figs.new(5.6, 3.2, (-0.5, 6.5), (-0.5, 3.9))
ax.add_patch(plt.Rectangle((0.5, 2.2), 4.5, 1.0, fc="#d5d8dc", ec="k"))
ax.add_patch(plt.Rectangle((3.5, 2.15), 0.25, 1.1, fc="#d35400", ec="k"))
figs.label(ax, 3.62, 3.45, "shading coil\n(shorted copper loop)", size=8.5, c=ORANGE)
ax.add_patch(plt.Circle((2.75, 0.45), 0.8, fc="#fdfefe", ec="k"))
figs.label(ax, 2.75, 0.45, "squirrel-\ncage rotor", size=8)
figs.arrow(ax, (1.2, 1.95), (4.6, 1.95), c=RED)
figs.label(ax, 2.9, 1.75, "flux sweeps unshaded → shaded", size=8.5, c=RED, va="top")
figs.label(ax, 1.5, 2.7, "unshaded part", size=8.5); figs.label(ax, 4.45, 2.7, "shaded", size=8.5)
figs.save(fig, "14_shaded.png")

# ---------------------------------------------------------------- content
ws.h(1, "1. The Main Idea")
ws.md("""
This week covers three more single-phase motor designs. Each one solves the "single phase can't rotate" problem in its own way:

| Motor | How it makes a rotating field | Starting torque | Efficiency / PF | Typical use |
|---|---|---|---|---|
| **Capacitor-start capacitor-run (CSCR / PSC)** | A capacitor stays in series with the auxiliary winding **all the time** | PSC: low–moderate. With a start capacitor: high | **High efficiency, high PF, quiet** | HVAC compressors, condenser and blower fans |
| **Shaded-pole** | A **shading coil** (shorted copper loop) on part of each pole delays the flux there | Very low | Low (≈ 20–35%) | Small fans, bath fans, displays, small pumps |
| **Multispeed** | Consequent-pole (changes the number of poles) or tapped windings (change voltage and slip) | Depends on type | — | Two-speed compressors, multispeed furnace and ceiling fans |
""")

ws.h(1, "2. The Math")
ws.md("""
| Quantity | Formula | Notes |
|---|---|---|
| Synchronous speed | N~s~ = 120f ÷ P | Consequent-pole: doubling the poles halves N~s~ |
| Slip | %S = (N~s~ − N~r~) ÷ N~s~ × 100 | Tapped fan motors run at high slip on low speed |
| Run-capacitor current | I~C~ = E~C~ ÷ X~C~ = 2πfC × E~C~ | Can be used to check a run capacitor in service |
| Capacitance from measured current | C (µF) = I~C~ × 10^6^ ÷ (2πf × E~C~) ≈ 2,652 × I~C~ ÷ E~C~ at 60 Hz | Field check with a clamp-on meter and voltmeter |
| Capacitors in parallel / series | C~T~ = C~1~ + C~2~ / 1 ÷ (1/C~1~ + 1/C~2~) | Field substitution (keep the voltage rating ≥ original) |
| Power and current | I = HP × 746 ÷ (E × Eff × PF) | |
""")

ws.h(1, "3. Going Deeper")
ws.fig("14_cscr.png", "Capacitor-start capacitor-run motor with a potential relay (two-capacitor version).", 82)
ws.md("""
**Permanent split capacitor (PSC) / capacitor-start capacitor-run.** The auxiliary winding is **never disconnected**. A **run capacitor** (oil-filled or metallized-polypropylene film, continuous duty) in series with it keeps the two winding currents about 90° apart **while running**. The motor runs much like a true two-phase motor: smooth and quiet, with good efficiency and a high power factor. There is no centrifugal switch to wear out. Because the run capacitor is small (typically 3–80 µF), starting torque is only moderate. (Delmar: this motor has *good* starting and running torque and *high* efficiency.)

**Two-capacitor motors** add a large **start capacitor** (electrolytic, intermittent duty) in parallel with the run capacitor during starting, for high starting torque. Hermetic compressors can't use a centrifugal switch, so a **potential (voltage) relay** removes the start capacitor. Its coil is connected **across the start winding**. As the motor speeds up, the voltage induced in the start winding rises *above* line voltage. At about 75% speed it pulls the relay in, and the **normally closed** contact opens to drop the start capacitor. Many residential A/C units add a "hard-start kit" (start capacitor plus relay or PTC) to a PSC compressor this way.

**Shaded-pole motors.** Each stator pole has a slot near one edge with a **shading coil**, a single shorted turn of heavy copper. It acts like a **transformer with a shorted secondary**: as the main flux changes, the induced current in the shorted loop opposes the change, so the flux in the shaded part **lags** the flux in the unshaded part. The field therefore sweeps across the pole face **from the unshaded side toward the shaded side**, and the squirrel-cage rotor follows. There are no switches or capacitors and the motor is very reliable and cheap, but it has low torque and low efficiency.

**Reversing:** shaded-pole motors are considered **nonreversible** (Delmar). The only way to reverse a standard one is to take it apart and turn the stator around, which is uncommon. Some special motors have two sets of shading windings, one for each direction.
""")
ws.fig("14_shaded.png", "One pole of a shaded-pole motor: the shading coil makes the flux sweep across the pole face.", 46)
ws.md("""
**Multispeed motors.**

* **Consequent-pole:** the speed is changed by **reversing current in alternate poles**, which changes the number of poles (for example 4 poles at 1,800 RPM vs. 8 poles at 900 RPM). This gives a true change of synchronous speed and holds torque at both speeds. Used in two-speed A/C compressors.
* **Tapped-winding (multispeed fan) motors:** PSC or shaded-pole motors with extra winding sections (taps). Low speed puts more winding in series with the main winding, lowering the voltage and the field strength, so the rotor **slips more**. Synchronous speed doesn't change. This works only with **fan loads**, whose torque falls quickly as speed drops, and with **high-resistance (high-slip) rotors** that tolerate high slip without overheating.
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* **Run capacitors** are rated in µF (±5–6%) and **370 or 440 VAC**. **Start capacitors** are rated in a µF *range* (for example 189–227 µF) and **110–330 VAC**, and are intermittent duty. Never use a start capacitor as a run capacitor.
* **Dual run capacitors** (HVAC) have three terminals: **C** (common), **HERM** (compressor), and **FAN**. One can supply both the compressor and fan motor.
* The voltage across a running PSC motor's capacitor is often **higher than line voltage**. Some of that is induced in the auxiliary winding, and the series L–C combination also boosts it. That is why a run capacitor on a 240 V unit is rated 370 or 440 V.
* A PSC motor is reversed by moving the capacitor to the *other* winding (on motors with two identical windings, as in many ceiling fans and actuators) or by swapping the auxiliary-winding leads.
""")

ws.h(1, "5. Worked Examples")
Ic, Ec = 2.10, 372
C = Ic / (2 * PI * 60 * Ec) * 1e6
ws.calc([
    ("1", "Capacitive reactance", "X~C~ = E~C~ ÷ I~C~", "372 V ÷ 1.85 A", f"{f(Ec / Ic)} Ω"),
    ("2", "Capacitance", "C = 1 ÷ (2πf X~C~)", f"1 ÷ (2π × 60 × {f(Ec / Ic)})", f"{f(C, 2)} µF"),
    ("3", "Compare to label", "(measured − rated) ÷ rated", f"({f(C, 2)} − 15) ÷ 15 × 100", f"{f((C - 15) / 15 * 100, 1)} %"),
], title="Example A — Checking a 15 µF, 440 VAC fan run capacitor in service: I~C~ = 2.10 A, E~C~ = 372 V",
   note=("Within ±6%: the capacitor is good." if abs(C - 15) / 15 <= 0.06 else "Outside ±6%: replace it.") + " (Shortcut: C ≈ 2,652 × I ÷ E at 60 Hz.)")
ws.calc([
    ("1", "4-pole synchronous speed", "N~s~ = 120f ÷ P", "120 × 60 ÷ 4", "1,800 RPM"),
    ("2", "8-pole (consequent) speed", "N~s~ = 120f ÷ P", "120 × 60 ÷ 8", "900 RPM"),
    ("3", "Actual low speed at 4% slip", "N~r~ = N~s~(1 − S)", "900 × 0.96", "864 RPM"),
], title="Example B — A consequent-pole motor switched from 4 poles to 8 poles")
ws.calc([
    ("1", "Synchronous speed", "N~s~ = 120f ÷ P", "120 × 60 ÷ 6", "1,200 RPM"),
    ("2", "High-speed slip", "(1200 − 1075) ÷ 1200", "", f"{f((1200 - 1075) / 12, 1)} %"),
    ("3", "Low-speed slip", "(1200 − 820) ÷ 1200", "", f"{f((1200 - 820) / 12, 1)} %"),
], title="Example C — Tapped PSC blower motor (6-pole): 1,075 RPM on high, 820 RPM on low",
   note="Same synchronous speed; the low tap just makes the rotor slip far more.")
C1, C2 = 30, 15
ws.calc([
    ("1", "Parallel substitution", "C~T~ = C~1~ + C~2~", "30 + 15 µF", "45 µF"),
    ("2", "Voltage rating", "lowest of the two", "both 440 VAC", "440 VAC"),
], title="Example D — No 45 µF capacitor on the truck: two capacitors (30 µF and 15 µF, both 440 VAC) in parallel")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Capacitor-motor and fan hazards", """
* **Run and start capacitors store charge.** HVAC dual capacitors sit on 240 V circuits, and the capacitor voltage can exceed 370 V. Disconnect, then discharge through a resistor (about 20 kΩ, 5 W) and verify zero **before** removing the wires.
* **Bulging, leaking, or swollen capacitors** can rupture. Older oil-filled capacitors (before 1979) may contain **PCBs**: handle and dispose of them as hazardous waste.
* **Shaded-pole fans with seized bearings** sit at locked-rotor current. They are "impedance protected" (they won't overheat dangerously by design), but dust and lint on a hot motor have started fires. Replace, don't oil and hope.
* **Energizing two speed taps at once** on a multispeed motor shorts part of the winding and burns it out. Speed switches and relays must be **interlocked** so only one tap is live.
* **Hard-start kits on the wrong compressor** can hold the start capacitor in too long and overheat it, or fail to start the compressor at all. Follow the compressor maker's kit selection.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **Some shaded-pole motors are reversible:** they have two sets of shading windings, or the stator can be flipped during assembly.
* **ECMs (electronically commutated motors)** have replaced many PSC blower motors in HVAC. They are permanent-magnet motors with built-in drives. Don't apply PSC capacitor rules to them: they have no run capacitor.
* **Tapped-winding speed control fails on non-fan loads.** A constant-torque load (conveyor, compressor) can stall or overheat on the low tap.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these (several are homework True/False items)", """
* "CSCR motors have poor starting and running torque and low efficiency." **False**: they have good torque, run quietly, and are efficient.
* "The shading coil's ends can't be shorted, or it would blow up." **False**: the shading coil **is** a shorted loop. That is how it works.
* "Shaded-pole motors can never be reversed." The textbook calls them **nonreversible as a general rule**, but the direction *can* be changed by turning the stator around. Read the question carefully.
* Substituting a start capacitor for a run capacitor. The electrolytic start capacitor will overheat and fail.
* Replacing a run capacitor with a lower voltage rating, or with the wrong µF.
* Thinking a fan's "low speed" tap changes the number of poles. It only increases slip (unless it is a consequent-pole motor).
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* A **weak run capacitor** (well below its rated µF) makes a PSC motor run hot, draw more current, and start sluggishly, but it often still runs. Check the capacitor before condemning the motor.
* Run-capacitor terminal "**C**" goes to the line side common with the run winding and the contactor. Mixing up HERM and FAN on a dual capacitor gives the wrong capacitance to each motor.
* The potential relay's coil is **across the start winding**, not the line. That is how it senses speed.
* Shaded-pole and PSC fan motors are often **thermally protected** with automatic reset. A fan that stops and restarts by itself is overheating.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC 430.32(B)(4) and (D)(2):** *impedance-protected* motors (1 HP or less) whose winding impedance prevents overheating. Typical of shaded-pole and small PSC fans.
* **NEC 430.32(B)(2):** thermal protectors integral with the motor. **NEC 430.43:** automatic restarting.
* **NEC Article 440:** air-conditioning and refrigerating equipment (hermetic compressors; nameplate **MCA** and **MOCP** govern conductor and breaker sizing). **NEC Article 422:** appliances, including fans.
* **NEC 460.6 / NFPA 70E Article 360:** capacitor discharge and safety.
* **UL 810:** capacitors. **EIA-456:** metallized-film motor-run capacitors. **UL 1004:** electric motors. **UL 507:** electric fans.
* **Vendor practice:** dual run capacitors (Genteq, Titan Pro, AmRad) are marked C/HERM/FAN with a ± tolerance, VAC, and a P2 protection rating. Hard-start kits (Supco SPP, Copeland) specify compressor size ranges.
""")

ws.problem("Why does a capacitor-start capacitor-run (PSC) motor not need a centrifugal switch? Name two advantages of this design.",
           "Its auxiliary winding and run capacitor are designed for **continuous duty**, so they stay in the circuit all the time and nothing needs to be disconnected. Advantages: **quiet, smooth operation; high efficiency; high power factor**; no switch to wear out.",
           space=0.6, short="Aux winding is continuous duty")
ws.problem("True or False: (a) The capacitor-start capacitor-run motor has poor starting and running torque and very low efficiency. (b) The ends of a shading coil can't be shorted together. (c) A potential relay's coil is connected across the start winding. (d) Some capacitor-run motors use two capacitors.",
           "(a) **False.** (b) **False**: the shading coil is a shorted loop. (c) **True.** (d) **True**: run plus start capacitor.",
           space=0.6, short="F, F, T, T")
Ic3, Ec3 = 0.96, 395
C3 = Ic3 / (2 * PI * 60 * Ec3) * 1e6
ws.problem("A 7.5 µF ±6% blower run capacitor measures 0.96 A at 395 V while running. Is it within tolerance?",
           [("1", "Capacitance", "C = I ÷ (2πfE)", f"0.96 ÷ (2π × 60 × 395)", f"{f(C3, 2)} µF"),
            ("2", "Tolerance band", "7.5 ± 6%", "", "7.05–7.95 µF"),
            ("3", "Verdict", "", "", "within tolerance" if 7.05 <= C3 <= 7.95 else "out of tolerance: replace")],
           space=0.9, short=f"{f(C3, 2)} µF: " + ("OK" if 7.05 <= C3 <= 7.95 else "replace"))
Ic4, Ec4 = 3.2, 360
C4 = Ic4 / (2 * PI * 60 * Ec4) * 1e6
ws.problem("A compressor's 35 µF ±6% run capacitor measures 3.2 A at 360 V. Is it good? What symptoms would a weak capacitor cause?",
           [("1", "Capacitance", "C = I ÷ (2πfE)", "3.2 ÷ (2π × 60 × 360)", f"{f(C4, 2)} µF"),
            ("2", "Tolerance", "35 ± 6%", "", "32.9–37.1 µF"),
            ("3", "Verdict", "", "", "weak: replace" if C4 < 32.9 else "OK")],
           space=0.9, short=f"{f(C4, 2)} µF: weak; higher current, heat, hard starting")
ws.problem("A consequent-pole compressor motor runs at 1,750 RPM on high speed (4 poles). Find the synchronous speed on low speed (8 poles), and the approximate running speed if the slip in percent is the same.",
           [("1", "High N~s~", "120 × 60 ÷ 4", "", "1,800 RPM"),
            ("2", "Slip", "(1800 − 1750) ÷ 1800", "", f"{f(50 / 18, 2)} %"),
            ("3", "Low N~s~", "120 × 60 ÷ 8", "", "900 RPM"),
            ("4", "Low N~r~", "900 × (1 − slip)", f"900 × (1 − {f(50 / 1800, 4)})", "875 RPM")],
           space=1.0, short="900 RPM; ≈875 RPM")
ws.problem("A 4-pole tapped-winding fan motor runs at 1,620 RPM on medium and 1,380 RPM on low. Find the slip on each tap. Why can this motor run at such high slip without burning up?",
           [("1", "N~s~", "120 × 60 ÷ 4", "", "1,800 RPM"),
            ("2", "Medium slip", "(1800 − 1620) ÷ 1800", "", "10.0 %"),
            ("3", "Low slip", "(1800 − 1380) ÷ 1800", "", f"{f(420 / 18, 1)} %")],
           space=0.9, short="10%, 23.3%; fan torque falls with speed, and the rotor is high-resistance")
ws.problem("You need a 40 µF, 440 VAC run capacitor. You have a 25 µF/440 V, a 15 µF/370 V, and a 20 µF/440 V. Which combination works? Explain.",
           "**25 µF + 15 µF in parallel = 40 µF**, but the 15 µF is rated only **370 V**, lower than the required 440 V, so it can't be used. **20 µF + 20 µF** would work, but there is only one 20 µF. With these parts there is **no correct substitute**: get a 40 µF/440 VAC capacitor (or 25 + 15 µF, both rated ≥ 440 VAC).",
           space=0.7, short="None as given (voltage rating)")
ws.problem("Explain how a potential relay knows when to drop out the start capacitor.",
           "Its coil is wired **across the start winding**. As the motor accelerates, the voltage induced in the start winding (back-EMF) rises **above line voltage**. At about **75% of full speed** this voltage pulls the relay in, opening its **normally closed** contact in series with the start capacitor. The coil stays energized while the motor runs, holding the contact open.",
           space=0.7, short="Coil senses rising start-winding voltage at ≈75% speed")
ws.problem("Describe how the shading coil produces rotation, and in which direction the rotor turns.",
           "The shading coil is a **shorted turn** around part of the pole. When the main flux changes, a current is induced in the coil that **opposes** the change, so the flux in the shaded part **lags** the flux in the unshaded part. The field peak therefore moves from the **unshaded toward the shaded** part of the pole, and the rotor turns in that direction.",
           space=0.7, short="Rotor turns from unshaded toward shaded")
ws.problem("A homeowner's ceiling fan wall control energized two speed taps at the same time and the fan motor burned out. Why?",
           "Energizing two taps at once connects line voltage across the **section of winding between the taps** with almost no impedance in series. That section carries a very large current (it is effectively a short across part of the winding) and burns out. Multispeed controls must be **interlocked** so only one tap is energized at a time.",
           space=0.6, short="Shorted section between taps")
ws.problem("NEC: a 240 V condensing unit nameplate reads MCA 18.5 A, MOCP 30 A. What size conductor ampacity and breaker are required?",
           "Per **NEC Article 440** (440.4(B) nameplate marking, 440.35 conductor ampacity, 440.22(C) protective device): conductors must have an ampacity of **at least 18.5 A** (12 AWG copper at 20 A meets this when the terminal and ampacity rules are satisfied). The breaker must be **no larger than 30 A** (the MOCP marking). A 25 A or 30 A HACR-type breaker is typical.",
           space=0.6, short="≥ 18.5 A conductor; ≤ 30 A breaker")

ws.section_problems()
ws.section_answers()
ws.write()
