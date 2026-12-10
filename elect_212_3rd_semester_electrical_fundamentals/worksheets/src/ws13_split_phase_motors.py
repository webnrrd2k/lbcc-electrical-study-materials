"""Worksheet 13 — Split-phase motors: resistance-start, capacitor-start, dual-voltage; NEC 430 basics."""
import cmath
import math

import matplotlib.pyplot as plt
import numpy as np

import figs
from figs import BLUE, RED, GREEN, ORANGE, GREY
from wslib import Worksheet, f, g, n, P, pol, deg, PI

ws = Worksheet(13, "split_phase_motors", "Split-Phase Motors: Resistance-Start and Capacitor-Start", [
    ("Course week", "Week 8 (10/19): Resistance-start induction-run motors, dual-voltage split-phase motors; Lab 3 (Split-Phase Motors 3A and 3B)"),
    ("Read", "Delmar Unit 33 (Single-Phase Motors), sections 33-1 to 33-5; Unit 34 (Motor Installation) for NEC sizing"),
    ("Homework / test", "212 Single-Phase Motor Problems No. 1; Test No. 3 (Single-Phase Motors)"),
    ("You should be able to", "Explain why a single-phase motor needs a second winding to start; compare resistance-start and capacitor-start motors; describe centrifugal switches and starting relays; connect and reverse dual-voltage motors; and size the conductors and overloads for a single-phase motor."),
])

# ---------------------------------------------------------------- figures
fig, ax = figs.new(7.6, 3.2, (-1.6, 10.5), (-0.7, 3.6))
figs.ac_source(ax, 0, 1.5); figs.label(ax, -0.6, 1.5, "120 V", ha="right", size=9)
figs.wire(ax, [(0, 1.88), (0, 3.0), (8.2, 3.0)]); figs.wire(ax, [(0, 1.12), (0, 0), (8.2, 0)])
figs.inductor(ax, (2.6, 3.0), (2.6, 0), loops=6, c=BLUE); figs.label(ax, 3.0, 1.5, "RUN\nwinding\n(large wire,\nlow R, high X$_L$)", ha="left", size=8.5, c=BLUE)
figs.wire(ax, [(6.2, 3.0), (6.2, 2.6)])
ax.plot([6.2, 6.6], [2.6, 2.15], c="k", lw=2); figs.dot(ax, 6.2, 2.6, r=0.05); figs.dot(ax, 6.2, 2.1, r=0.05)
figs.label(ax, 6.75, 2.45, "centrifugal\nswitch (NC)", ha="left", size=8.5)
figs.wire(ax, [(6.2, 2.1), (6.2, 1.9)])
figs.inductor(ax, (6.2, 1.9), (6.2, 0), loops=5, c=RED, bulge=0.15)
figs.label(ax, 6.6, 0.9, "START winding\n(small wire, high R)", ha="left", size=8.5, c=RED)
figs.dot(ax, 2.6, 3.0); figs.dot(ax, 2.6, 0); figs.dot(ax, 6.2, 3.0); figs.dot(ax, 6.2, 0)
figs.save(fig, "13_rsir.png")
figs.phasors("13_rsir_phasor.png", [(complex(1, 0), "E", "k"), (P(0.95, -65), "I$_{run}$", BLUE), (P(0.6, -25), "I$_{start}$", RED)],
             title="Resistance-start: ≈40° apart", size=3.0)
figs.phasors("13_csir_phasor.png", [(complex(1, 0), "E", "k"), (P(0.95, -60), "I$_{run}$", BLUE), (P(0.6, 30), "I$_{start}$", GREEN)],
             title="Capacitor-start: ≈90° apart", size=3.0)
fig, ax = plt.subplots(figsize=(5.6, 2.4))
a = np.linspace(0, 120, 200)
ax.plot(a, np.sin(np.radians(a)) * 100, c=BLUE, lw=2.2)
for x, lab in [(40, "RSIR ≈ 40°"), (90, "CSIR ≈ 90°")]:
    ax.plot(x, math.sin(math.radians(x)) * 100, "o", c=RED); ax.text(x + 2, math.sin(math.radians(x)) * 100 - 12, lab, fontsize=9, color=RED)
ax.set_xlabel("phase angle between start and run currents (degrees)"); ax.set_ylabel("relative torque (%)")
ax.grid(alpha=0.3); ax.set_title("Starting torque ∝ I$_s$ × I$_r$ × sin α (max at 90°)", fontsize=10)
figs.save(fig, "13_torque_angle.png")

# ---------------------------------------------------------------- content
ws.h(1, "1. The Main Idea")
ws.md("""
A three-phase motor starts by itself because three currents 120° apart create a **rotating magnetic field**. A single winding on single-phase power creates only a **pulsating** field. It grows, collapses, and reverses along one axis, but it doesn't rotate, so a stopped rotor gets equal pushes in both directions and **produces no starting torque**. (Once spinning, it will keep running in whichever direction it was pushed.)

**Split-phase motors** solve this by "splitting" the single phase into two currents that are out of phase, flowing in two windings that are 90° apart in the stator:

* The **run (main) winding**: large wire, deep in the slots, low resistance, **high inductive reactance**. Its current lags the voltage a lot.
* The **start (auxiliary) winding**: small wire, near the top of the slots, **high resistance**, less reactance. Its current lags less.

Two out-of-phase currents in two windings 90° apart make a (somewhat lumpy) **rotating field**, and the motor starts. At about **75% of full speed** a switch disconnects the start winding, and the motor runs on the run winding alone.
""")
ws.figs([("13_rsir.png", "Resistance-start induction-run motor", 60), ("13_rsir_phasor.png", "", 25)])

ws.h(1, "2. The Math")
ws.md("""
| Quantity | Formula | Notes |
|---|---|---|
| Synchronous speed | N~s~ = 120 × f ÷ P | P = poles; 4-pole, 60 Hz: 1,800 RPM |
| Slip | %S = (N~s~ − N~r~) ÷ N~s~ × 100 | Typical 3–5% at full load |
| Starting torque | T~start~ ∝ I~s~ × I~r~ × sin α | α = phase angle between start and run currents |
| Horsepower and torque | HP = T(lb·ft) × RPM ÷ 5,252 | 1 HP = 746 W |
| Input current | I = HP × 746 ÷ (E × Eff × PF) | Use NEC tables for conductor sizing, not this |
| Capacitor for 90° shift | X~C~ = X~s~ + R~s~ ÷ tan θ~r~ | θ~r~ = run-winding impedance angle (derived in Example B) |
""")
ws.fig("13_torque_angle.png", "Torque depends on the sine of the angle between the two winding currents.", 55)

ws.h(1, "3. Going Deeper")
ws.md("""
**Resistance-start induction-run (RSIR).** The phase difference comes only from the start winding being more resistive. That gives only about **40°** between the currents (Delmar), so starting torque is modest (roughly 100–150% of full-load torque), and starting current is high. Uses: small fans, blowers, washing machines, light-duty tools.

**Capacitor-start induction-run (CSIR).** An **AC electrolytic capacitor** in series with the start winding and the switch makes the start current **lead** the voltage. The angle between the start and run currents approaches **90°**, which gives the best starting torque (often 250–400% of full-load torque) with *less* starting current. The capacitor is **intermittent-duty**: it is rated for only a few seconds of use at a time. Running characteristics are the same as RSIR, because the start circuit is out once the motor is up to speed. Uses: compressors, pumps, conveyors, machine tools.
""")
ws.figs([("13_csir_phasor.png", "", 28), ("13_rsir_phasor.png", "", 28)])
ws.md("""
**Disconnecting the start winding.** The start winding (and start capacitor) is not built for continuous current and would overheat in seconds if left in the circuit.

* **Centrifugal switch:** normally closed contacts on the end bell, opened by flyweights on the shaft at about 75% speed. You hear it "click" when the motor stops.
* **Hermetically sealed motors** (refrigeration compressors) can't use a centrifugal switch (arcing in refrigerant). Delmar lists three **external starting relays**:
    1. **Hot-wire relay:** a resistance wire heated by line current expands and opens the start contact. It doubles as an overload.
    2. **Current relay:** a coil of **a few turns of large wire** in series with the run winding. High starting current pulls in its normally open contact to connect the start winding; as the current falls, the contact drops out.
    3. **Solid-state starting relay:** electronic (often a PTC thermistor) replacement for the current relay or centrifugal switch.
* (A **potential relay**, which senses start-winding voltage, is used with capacitor-start capacitor-run motors: Worksheet 14.)

**Dual-voltage motors (115/230 V).** The run winding is made of two halves (leads **T1–T2** and **T3–T4**). They are connected in **parallel for 115 V** and in **series for 230 V**, so each half always sees about 115 V. The start winding (**T5–T8**, or T5–T6 and T7–T8 when it has two sections) is connected to see 115 V in either case. **To reverse rotation, swap the start-winding leads (T5 and T8) relative to the run winding.** Always follow the nameplate connection diagram: lead markings vary between manufacturers.
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* A split-phase motor runs at a speed slightly below synchronous speed (slip), like any induction motor. Running speed is not adjustable except by changing poles (Worksheet 14).
* **Reversing** requires reversing *either* the start winding *or* the run winding, not both. Swapping the two line leads alone does nothing (both windings reverse together).
* Most split-phase motors can only be reversed **at rest**. Reversing while running at speed does nothing until the motor stops, because the start winding is disconnected.
* Thermal protectors (inherent "TP" or "thermally protected" on the nameplate) open on overheating and may **reset automatically**.
""")

ws.h(1, "5. Worked Examples")
Zr = complex(2.0, 3.5); Zs = complex(8.0, 4.0)
E = P(120, 0)
Ir, Is = E / Zr, E / Zs
alpha = deg(Ir) - deg(Is)
ws.calc([
    ("1", "Run-winding current", "I~r~ = E ÷ Z~r~", f"120∠0° ÷ {pol(Zr)}", pol(Ir) + " A"),
    ("2", "Start-winding current", "I~s~ = E ÷ Z~s~", f"120∠0° ÷ {pol(Zs)}", pol(Is) + " A"),
    ("3", "Angle between them", "α = θ~s~ − θ~r~", f"{f(deg(Is))}° − ({f(deg(Ir))}°)", f"{f(abs(alpha))}°"),
    ("4", "Line current at start", "I~L~ = I~r~ + I~s~ (phasor)", "", pol(Ir + Is) + " A"),
    ("5", "Relative torque", "I~s~ I~r~ sin α", f"{f(abs(Is))} × {f(abs(Ir))} × sin {f(abs(alpha))}°", f"{f(abs(Is) * abs(Ir) * math.sin(math.radians(abs(alpha))))} (units)"),
], title="Example A — RSIR at start: run winding Z = 2 + j3.5 Ω, start winding Z = 8 + j4 Ω, 120 V")
th_r = math.atan2(Zr.imag, Zr.real)
XC = Zs.imag + Zs.real / math.tan(th_r)
C = 1 / (2 * PI * 60 * XC)
Zs2 = complex(Zs.real, Zs.imag - XC); Is2 = E / Zs2
a2 = deg(Is2) - deg(Ir)
ws.calc([
    ("1", "Run-winding angle", "θ~r~ = tan⁻¹(X~r~ ÷ R~r~)", "tan⁻¹(3.5 ÷ 2)", f"{f(math.degrees(th_r))}°"),
    ("2", "Required X~C~", "X~C~ = X~s~ + R~s~ ÷ tan θ~r~", f"4 + 8 ÷ tan {f(math.degrees(th_r))}°", f"{f(XC)} Ω"),
    ("3", "Capacitance", "C = 1 ÷ (2πfX~C~)", f"1 ÷ (2π × 60 × {f(XC)})", f"{f(C * 1e6, 1)} µF"),
    ("4", "New start current", "I~s~ = E ÷ (R~s~ + j(X~s~ − X~C~))", f"120 ÷ {pol(Zs2)}", pol(Is2) + " A"),
    ("5", "New angle α", "θ~s~ − θ~r~", f"{f(deg(Is2))}° − ({f(deg(Ir))}°)", f"{f(a2)}°"),
    ("6", "Relative torque", "I~s~ I~r~ sin α", f"{f(abs(Is2))} × {f(abs(Ir))} × sin {f(a2)}°", f"{f(abs(Is2) * abs(Ir))} (units)"),
], title="Example B — Choosing a start capacitor for a 90° split (same motor)",
   note=("Why: for a 90° split, the start-winding impedance angle must be θ~r~ − 90°, so tan(θ~r~ − 90°) = −1/tan θ~r~ = (X~s~ − X~C~)/R~s~. "
         + f"Torque rose by about {f((abs(Is2) * abs(Ir)) / (abs(Is) * abs(Ir) * math.sin(math.radians(abs(alpha)))))}× compared with Example A."))
Ns = 120 * 60 / 4
ws.calc([
    ("1", "Synchronous speed", "N~s~ = 120f ÷ P", "120 × 60 ÷ 4", f"{f(Ns, 0)} RPM"),
    ("2", "Slip", "%S = (N~s~ − N~r~) ÷ N~s~ × 100", "(1800 − 1725) ÷ 1800 × 100", f"{f((1800 - 1725) / 1800 * 100)} %"),
    ("3", "Full-load torque", "T = HP × 5252 ÷ RPM", "0.5 × 5252 ÷ 1725", f"{f(0.5 * 5252 / 1725)} lb·ft"),
], title="Example C — A 4-pole, 1/2 HP motor running at 1,725 RPM")
FLC = 9.8
ws.calc([
    ("1", "Table FLC (NEC Table 430.248)", "1/2 HP, 115 V", "", "9.8 A"),
    ("2", "Branch conductor ampacity", "430.22: 125% × FLC", "1.25 × 9.8 A", f"{f(1.25 * FLC, 2)} A"),
    ("3", "Overload (SF 1.15)", "430.32(A)(1): 125% × nameplate", "1.25 × 9.2 A (nameplate)", f"{f(1.25 * 9.2, 2)} A"),
    ("4", "Inverse-time breaker max", "Table 430.52: 250% × FLC", "2.5 × 9.8 A", f"{f(2.5 * FLC, 1)} A → 25 A std (240.6)"),
], title="Example D — NEC sizing: 1/2 HP, 115 V, 1φ motor, nameplate 9.2 A, service factor 1.15",
   note="NEC 430.6(A): use the TABLE current for conductors and short-circuit protection, and the NAMEPLATE current for overloads.")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Split-phase motor hazards", """
* **Start winding stuck in the circuit** (welded centrifugal switch or stuck relay): the start winding overheats in seconds. Symptoms: burning smell, the overload trips, the motor reaches speed but heats rapidly.
* **Start circuit open** (broken switch, open capacitor, open start winding): the motor **hums but won't start**. It draws locked-rotor current (5–7× FLC) until the protector trips, and it can be "started" by spinning the shaft by hand. **Don't do that.** Lock it out and repair it.
* **Start capacitors** can hold a charge. Discharge through a resistor and verify before handling. A failed electrolytic can vent or burst.
* **Automatic-reset thermal protectors** can restart the motor without warning once it cools. Never assume a stopped motor is off. Lock out and verify (NFPA 70E Article 120; OSHA 1910.147). NEC 430.43 prohibits automatic-restart overloads where an unexpected restart could injure someone.
* **Rotating shafts, belts, and pulleys:** guard them and keep loose clothing and hair clear.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **Dual-voltage motors without two start windings:** some have one 115 V start winding connected across only one half of the run winding when on 230 V.
* **PSC motors** (Worksheet 14) never disconnect the auxiliary winding and have no centrifugal switch.
* **Hermetic compressors** are sized by NEC Article 440 (rated-load current, RLA, and branch-circuit selection current), not by Article 430 horsepower tables.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* "Swap L1 and L2 to reverse." That reverses both windings at once, so the rotation doesn't change. **Swap the start-winding leads** (T5 and T8).
* Thinking the start winding has *more* inductance. It has *more resistance* and less reactance. The run winding is the inductive one.
* Calling the RSIR phase shift 90°. It is about **40°**. Only the capacitor-start gets close to 90°.
* Picking a "bigger" start capacitor for more torque. Too much capacitance pushes the angle past 90° and *reduces* torque, as does too little (Delmar).
* Sizing conductors from the nameplate amps. NEC 430.6(A) requires the **table** FLC.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* The centrifugal switch must **close** again when the motor slows down, or the motor won't restart. A dirty or worn switch shows up as "starts sometimes."
* The **current relay** must match the motor's current (it is calibrated). A wrong relay either never connects the start winding or never drops it out.
* The motor's **service factor** (SF) and **temperature rise** decide the overload percentage (115% vs. 125%).
* In Lab 3 you measured start and run winding resistances. **The start winding has the higher resistance**: that is how you identify it on an unmarked motor.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC 430.6(A):** table FLC for conductors and short-circuit/ground-fault protection; nameplate for overloads. **Table 430.248:** single-phase motor FLC.
* **NEC 430.22:** branch conductors ≥ 125% of FLC. **NEC 430.32:** overload protection (125% for SF ≥ 1.15 or temperature rise ≤ 40 °C; 115% otherwise). **NEC 430.52 and Table 430.52:** branch short-circuit/ground-fault protective device maximums (for example, inverse-time breaker 250%, dual-element fuse 175%).
* **NEC 430.43:** automatic restarting. **NEC 430.102 and 430.109:** disconnecting means (in sight from the motor and controller).
* **NEC 430.7:** nameplate marking (including code letter and thermal protection). **NEC Article 440:** hermetic refrigerant motor-compressors.
* **NEMA MG 1:** motor definitions, design letters, and lead markings (T1–T8). **OSHA 1910.147:** lockout/tagout.
""")

ws.problem("Why won't a single-phase induction motor with only one winding start by itself, and what does a split-phase motor add?",
           "A single winding on single-phase power produces a **pulsating** (non-rotating) field, so the stopped rotor gets equal and opposite torques and the **net starting torque is zero**. The split-phase motor adds a **start (auxiliary) winding** placed 90° from the run winding and carrying a current that is **out of phase** with the run current. The two together produce a rotating field.",
           space=0.7, short="Pulsating field; add an out-of-phase start winding")
ws.problem("List the three types of split-phase motors (Delmar 33–2).",
           "(1) **Resistance-start induction-run**, (2) **capacitor-start induction-run**, (3) **capacitor-start capacitor-run (permanent split capacitor)**.",
           space=0.5, short="RSIR, CSIR, CSCR/PSC")
ws.problem("The starting torque of a split-phase motor is determined by three factors. Name them.",
           "(1) The strength of the **run-winding** magnetic field, (2) the strength of the **start-winding** magnetic field, and (3) the **phase angle** between the start and run currents.",
           space=0.5, short="Run field, start field, phase angle")
Ir3, Is3 = 10, 6
rt40 = Ir3 * Is3 * math.sin(math.radians(40)); rt90 = Ir3 * Is3
ws.problem("A motor's start and run currents are 6 A and 10 A. Compare the relative starting torque when they are 40° apart (RSIR) and 90° apart (CSIR).",
           [("1", "At 40°", "I~s~I~r~ sin α", "6 × 10 × sin 40°", f"{f(rt40)}"),
            ("2", "At 90°", "I~s~I~r~ sin 90°", "6 × 10 × 1", f"{f(rt90)}"),
            ("3", "Ratio", "90° ÷ 40°", "", f"{f(rt90 / rt40)}×")],
           space=0.8, short=f"{f(rt90 / rt40)}× more torque at 90°")
Zr5, Zs5 = complex(1.5, 4.0), complex(6.0, 3.0)
Ir5, Is5 = 120 / Zr5, 120 / Zs5
ws.problem("At start, a 120 V split-phase motor's run winding is 1.5 + j4.0 Ω and its start winding is 6.0 + j3.0 Ω. Find each winding current (polar), the angle between them, and the total line current.",
           [("1", "I~run~", "E ÷ Z~r~", f"120 ÷ {pol(Zr5)}", pol(Ir5) + " A"),
            ("2", "I~start~", "E ÷ Z~s~", f"120 ÷ {pol(Zs5)}", pol(Is5) + " A"),
            ("3", "Angle α", "θ~s~ − θ~r~", "", f"{f(deg(Is5) - deg(Ir5))}°"),
            ("4", "Line current", "I~r~ + I~s~", "", pol(Ir5 + Is5) + " A")],
           space=1.1, short=f"{pol(Ir5)} A; {pol(Is5)} A; {f(deg(Is5) - deg(Ir5))}°; {f(abs(Ir5 + Is5))} A")
th5 = math.atan2(4.0, 1.5)
XC6 = 3.0 + 6.0 / math.tan(th5)
ws.problem("For the motor in problem 5, what capacitor (µF) in series with the start winding would make the start current lead the run current by exactly 90°?",
           [("1", "θ~r~", "tan⁻¹(4.0 ÷ 1.5)", "", f"{f(math.degrees(th5))}°"),
            ("2", "X~C~", "X~s~ + R~s~ ÷ tan θ~r~", f"3.0 + 6.0 ÷ tan {f(math.degrees(th5))}°", f"{f(XC6)} Ω"),
            ("3", "C", "1 ÷ (2πfX~C~)", f"1 ÷ (2π × 60 × {f(XC6)})", f"{f(1e6 / (2 * PI * 60 * XC6), 1)} µF")],
           space=1.0, short=f"{f(XC6)} Ω → {f(1e6 / (2 * PI * 60 * XC6), 1)} µF")
ws.problem("Find the synchronous speed of a 6-pole motor on 60 Hz, and the slip if it runs at 1,140 RPM.",
           [("1", "N~s~", "120f ÷ P", "120 × 60 ÷ 6", "1,200 RPM"),
            ("2", "Slip", "(N~s~ − N~r~) ÷ N~s~ × 100", "(1200 − 1140) ÷ 1200 × 100", "5.00 %")],
           space=0.7, short="1,200 RPM; 5%")
ws.problem("A 1 HP, 1,725 RPM motor delivers rated output. Find its full-load torque in lb·ft. If its efficiency is 72% and PF is 0.68 on 115 V, estimate its current.",
           [("1", "Torque", "HP × 5252 ÷ RPM", "1 × 5252 ÷ 1725", f"{f(5252 / 1725)} lb·ft"),
            ("2", "Current", "HP × 746 ÷ (E × Eff × PF)", "746 ÷ (115 × 0.72 × 0.68)", f"{f(746 / (115 * 0.72 * 0.68))} A")],
           space=0.8, short=f"{f(5252 / 1725)} lb·ft; {f(746 / (115 * 0.72 * 0.68))} A (NEC table: 16 A)")
ws.problem("What is the purpose of the centrifugal switch? At about what speed does it operate? What happens if it sticks open? Closed?",
           "It **disconnects the start winding** (and start capacitor) once the motor nears running speed, at about **75% of full speed**. **Stuck open:** the start winding is never connected, so the motor hums, won't start, draws locked-rotor current, and trips on thermal overload. **Stuck closed:** the start winding stays energized, overheats, and burns out (or the overload trips repeatedly).",
           space=0.8, short="Drops start winding at ≈75% speed")
ws.problem("Name the three external starting relays used on sealed (hermetic) motors, and identify the one with a coil of a few turns of large wire that senses current.",
           "**Hot-wire relay, current relay, solid-state starting relay.** The **current relay** has a coil of a few turns of large wire in series with the run winding.",
           space=0.6, short="Hot-wire, current, solid-state; current relay")
ws.problem("A dual-voltage split-phase motor has run windings T1–T2 and T3–T4 and a start winding T5–T8. (a) How are the run windings connected for 115 V? For 230 V? (b) How do you reverse it?",
           "(a) **115 V:** the run halves in **parallel** (T1 with T3, T2 with T4). **230 V:** in **series** (T2 to T3, line to T1 and T4). Each half always sees about 115 V. The start winding is connected so it also sees 115 V. (b) **Reverse the start-winding leads (T5 and T8)** relative to the run winding. Follow the nameplate diagram, since connections vary.",
           space=0.8, short="Parallel 115 V, series 230 V; swap T5/T8")
ws.problem("NEC sizing: a 1 HP, 230 V single-phase motor has a nameplate current of 7.6 A and a service factor of 1.0. Find (a) the table FLC, (b) the minimum conductor ampacity, (c) the maximum overload setting, and (d) the maximum inverse-time breaker per Table 430.52 (before rounding up).",
           [("a", "Table 430.248", "1 HP, 230 V", "", "8.0 A"),
            ("b", "Conductor", "125% × FLC", "1.25 × 8.0", "10.0 A"),
            ("c", "Overload", "115% × nameplate (SF 1.0)", "1.15 × 7.6", f"{f(1.15 * 7.6, 2)} A"),
            ("d", "Breaker max", "250% × FLC", "2.5 × 8.0", "20.0 A")],
           space=1.0, short="8.0 A; 10 A; 8.74 A; 20 A")
ws.problem("A motor hums but doesn't start. If you give the shaft a spin, it runs in that direction. What are the likely causes (name at least three), and what is the safe way to troubleshoot?",
           "The start circuit is open: (1) **centrifugal switch contacts open** or dirty, (2) **open start capacitor** (CSIR), (3) **open start winding**, (4) a **failed starting relay** on hermetic motors. Safe approach: **lock out**, discharge the capacitor, then test the switch, capacitor (with a capacitance meter), and start-winding continuity with an ohmmeter. Don't hand-start a motor.",
           space=0.7, short="Open start circuit (switch, capacitor, winding, relay)")

ws.section_problems()
ws.section_answers()
ws.write()
