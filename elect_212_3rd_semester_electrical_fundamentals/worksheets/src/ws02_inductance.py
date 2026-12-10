"""Worksheet 02 — Inductance and inductive reactance."""
import math

import matplotlib.pyplot as plt
import numpy as np

import figs
from figs import BLUE, RED, GREEN
from wslib import Worksheet, f, g, eng, par, PI

ws = Worksheet(2, "inductance_inductive_reactance", "Inductance and Inductive Reactance", [
    ("Course week", "Week 1 (8/31): Inductors, inductance, inductive reactance"),
    ("Read", "Delmar Unit 16 (Inductance in AC Circuits)"),
    ("Homework", "212 Inductance Reactive Practice No. 1"),
    ("You should be able to", "Explain self-induction and Lenz's law; calculate X~L~, current, and VARs; combine inductors in series and parallel; describe the 90° lag; and calculate L/R time constants."),
])

# ---------------------------------------------------------------- figures
figs.sine_plot("02_eli.png", [(1.0, 0, "voltage e", BLUE), (0.7, -90, "current i (lags 90°)", RED, "--")],
               cycles=2, title="Pure inductance: current LAGS voltage by 90° (ELI)", h=2.4)
fig, ax = plt.subplots(figsize=(6.2, 2.6))
fr = np.linspace(0, 400, 100)
for L, c in [(0.05, BLUE), (0.1, RED), (0.2, GREEN)]:
    ax.plot(fr, 2 * PI * fr * L, c=c, lw=2, label=f"L = {int(L * 1000)} mH")
ax.axvline(60, c="k", ls=":", lw=1); ax.text(63, 470, "60 Hz", fontsize=9)
ax.set_xlabel("frequency (Hz)"); ax.set_ylabel("X$_L$ (Ω)"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
ax.set_title("X$_L$ rises in a straight line with frequency (X$_L$ = 0 at DC)", fontsize=10.5)
figs.save(fig, "02_xl_vs_f.png")
fig, ax = plt.subplots(figsize=(6.2, 2.5))
tt = np.linspace(0, 6, 300)
ax.plot(tt, 100 * (1 - np.exp(-tt)), c=BLUE, lw=2.2, label="current rising (switch closed)")
ax.plot(tt, 100 * np.exp(-tt), c=RED, lw=2, ls="--", label="current falling (switch opened through R)")
for k, v in enumerate([63.2, 86.5, 95.0, 98.2, 99.3], 1):
    ax.plot(k, v, "o", c=BLUE, ms=4); ax.text(k, v - 9, f"{v}%", fontsize=8, ha="center")
ax.set_xlabel("time constants (τ = L ÷ R)"); ax.set_ylabel("% of final"); ax.grid(alpha=0.3); ax.legend(fontsize=8.5, loc="center right")
figs.save(fig, "02_tau.png")
figs.series_circuit("02_series_L.png", [("L", "L$_1$ = 30 mH"), ("L", "L$_2$ = 50 mH")], src="120 V, 60 Hz", w=4.6)

# ---------------------------------------------------------------- content
ws.h(1, "1. The Main Idea")
ws.md("""
Current through a wire creates a magnetic field around it. Wind the wire into a coil and the fields of the turns add together into a strong, concentrated field. When the current **changes**, that field expands or collapses, and the moving field cuts the coil's own turns and **induces a voltage in the coil itself**. This is *self-induction*.

**Lenz's law** gives the direction of that induced voltage: it always **opposes the change that caused it**. When current tries to rise, the coil pushes back. When current tries to fall, the coil pushes forward to keep it flowing. The induced voltage is called **counter-EMF (CEMF)** or back-EMF.

**Inductance (L)** is this property of opposing any *change* in current. It is measured in henries (H).

In an AC circuit the current is *always* changing, so the coil is *always* opposing it. That continuous opposition is **inductive reactance, X~L~**, measured in ohms.
""")
ws.eq("X<sub>L</sub> = 2πfL")
ws.md("""
X~L~ grows with **frequency** (faster change means more CEMF) and with **inductance**. At DC (f = 0), X~L~ = 0: after the current settles, a coil is just a piece of wire with some resistance.
""")
ws.figs([("02_xl_vs_f.png", "X~L~ is proportional to frequency.", 48), ("02_eli.png", "Voltage leads; current lags.", 48)])

ws.h(1, "2. The Math")
ws.md("""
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
""")
ws.md("""
**Phase.** In a pure inductor, current **lags** voltage by **90°**. Memory aid: **ELI** the ICE man. In an inductor (L), E comes before I.
""")

ws.h(1, "3. Going Deeper")
ws.md("""
**Why does current lag?** The CEMF is largest when the current is *changing fastest*, and a sine wave changes fastest as it crosses zero. So the voltage across the inductor peaks when the current crosses zero, and the current peaks a quarter-cycle (90°) later. The source voltage must equal the CEMF at every instant, so the source voltage *leads* the current by 90°.

**Where does the energy go?** For one quarter-cycle the inductor absorbs energy and builds its magnetic field (stored energy W = ½LI^2^). In the next quarter-cycle the field collapses and returns that energy to the source. Over a full cycle a perfect inductor consumes **zero** true power, yet current still flows in the wires. That back-and-forth power is **reactive power (VARs)**. It loads the wires and transformers without doing useful work, which is why utilities care about power factor (Worksheet 04).

**Real coils are not pure.** Every coil has wire resistance, so a real inductor behaves like an R in series with an ideal L, and its phase angle is a little less than 90°. The quality factor Q = X~L~ ÷ R tells you how close it is to ideal. When Q ≥ 10, ignoring R causes less than about 0.5% error in Z.
""")
ws.fig("02_tau.png", "RL time constant: current changes by 63.2% of the remaining difference every τ.", 65)

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* **Faraday's law:** the induced voltage depends on how fast the flux changes. **Lenz's law:** the induced voltage opposes that change.
* **Iron cores** raise inductance enormously, because iron's permeability is hundreds to thousands of times that of air. Iron-core inductance is **not constant**, though: it falls when the core *saturates* at high current.
* **Mutual inductance (M)** is when one coil's changing field induces voltage in a *neighboring* coil. It is the basis of the transformer (Worksheet 16).
* **Inductive loads** include motors, transformers, solenoids, relay and contactor coils, ballasts, and reactors.
""")

ws.h(1, "5. Worked Examples")
L = 0.1; fz = 60; E = 120
XL = 2 * PI * fz * L; I = E / XL
ws.calc([
    ("1", "Inductive reactance", "X~L~ = 2πfL", "2 × π × 60 Hz × 0.1 H", f"{f(XL)} Ω"),
    ("2", "Current", "I = E ÷ X~L~", f"120 V ÷ {f(XL)} Ω", f"{f(I, 3)} A"),
    ("3", "Reactive power", "VARs = E × I", f"120 V × {f(I, 4)} A", f"{f(E * I)} VAR"),
    ("4", "True power", "P (ideal inductor)", "θ = 90°, cos 90° = 0", "0 W"),
    ("5", "X~L~ at 50 Hz", "X~L~ = 2πfL", "2 × π × 50 × 0.1", f"{f(2 * PI * 50 * L)} Ω"),
], title="Example A — A 100 mH inductor on 120 V, 60 Hz",
   note="On 50 Hz the reactance falls by 5/6, so the current rises by 6/5. A 60 Hz coil runs hotter on 50 Hz.")

L1, L2 = 0.03, 0.05
LT = L1 + L2; XLT = 2 * PI * 60 * LT
ws.fig("02_series_L.png", "Example B: two inductors in series (no mutual coupling).", 55)
ws.calc([
    ("1", "Total inductance", "L~T~ = L~1~ + L~2~", "30 mH + 50 mH", "80 mH"),
    ("2", "Total reactance", "X~LT~ = 2πfL~T~", "2π × 60 × 0.08 H", f"{f(XLT)} Ω"),
    ("3", "Current", "I = E ÷ X~LT~", f"120 V ÷ {f(XLT)} Ω", f"{f(120 / XLT, 3)} A"),
    ("4", "Voltage across L~1~", "E~L1~ = I × X~L1~", f"{f(120 / XLT, 4)} A × {f(2 * PI * 60 * L1)} Ω", f"{f(120 / XLT * 2 * PI * 60 * L1)} V"),
    ("5", "Voltage across L~2~", "E~L2~ = I × X~L2~", f"{f(120 / XLT, 4)} A × {f(2 * PI * 60 * L2)} Ω", f"{f(120 / XLT * 2 * PI * 60 * L2)} V"),
], title="Example B — Series inductors", note="The drops (45 V + 75 V) add directly to 120 V because both are in phase with each other (both are pure inductance).")

Lp = par(0.6, 0.4, 1.2)
ws.calc([
    ("1", "Parallel inductance", "L~T~ = 1 ÷ (1/L~1~ + 1/L~2~ + 1/L~3~)", "1 ÷ (1/0.6 + 1/0.4 + 1/1.2)", f"{f(Lp * 1000, 1)} mH"),
    ("2", "Total reactance", "X~LT~ = 2πfL~T~", f"2π × 60 × {g(Lp, 4)} H", f"{f(2 * PI * 60 * Lp)} Ω"),
    ("3", "Total current", "I~T~ = E ÷ X~LT~", f"240 V ÷ {f(2 * PI * 60 * Lp)} Ω", f"{f(240 / (2 * PI * 60 * Lp), 3)} A"),
], title="Example C — 0.6 H, 0.4 H, and 1.2 H in parallel on 240 V, 60 Hz",
   note="200 mH is less than the smallest branch (400 mH), as it must be.")

Lc, Rc = 2.5, 50
tau = Lc / Rc
ws.calc([
    ("1", "Time constant", "τ = L ÷ R", "2.5 H ÷ 50 Ω", f"{eng(tau, 's')}"),
    ("2", "Final current", "I = E ÷ R", "24 V ÷ 50 Ω", "480 mA"),
    ("3", "Current after 1τ", "i = 0.632 × I", "0.632 × 480 mA", f"{f(0.632 * 480, 1)} mA"),
    ("4", "Time to full current", "≈ 5τ", "5 × 50 ms", "250 ms"),
], title="Example D — A 2.5 H, 50 Ω relay coil switched onto 24 V DC")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Inductive kick: opening an inductive circuit makes a voltage spike", f"""
e = L × Δi/Δt. Interrupting current in a coil makes Δt tiny, so the induced voltage can be **hundreds or thousands of volts**. For example, if a 2.5 H coil carrying 0.48 A is interrupted in 1 ms, e ≈ 2.5 × 0.48 ÷ 0.001 = {f(2.5 * 0.48 / 0.001, 0)} V. This voltage:

* arcs and pits switch and relay contacts,
* destroys transistors and PLC outputs that drive coils without suppression (use flyback diodes on DC coils and RC snubbers or MOVs on AC coils),
* can shock you if you are in series with the coil when the circuit opens (for example, holding the leads of a large coil during an ohmmeter test).
""")
ws.box("danger", "Other hazards", """
* **Inrush:** iron-core inductors and transformers can draw 10–40× normal current for a few cycles when energized, enough to trip breakers or weld contacts.
* **Induced voltage in parallel conductors:** a de-energized circuit run alongside an energized one can carry dangerous *induced* voltage. Ground it and test before touching.
* **Induction heating:** an AC conductor run alone through a steel box or raceway opening heats the steel (see NEC 300.20).
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **On DC, X~L~ = 0.** Only the winding resistance limits current. An AC contactor coil put on the same DC voltage draws many times its rated current and burns out.
* **Mutual inductance changes series totals.** If two coils share flux, L~T~ = L~1~ + L~2~ ± 2M (+ aiding, − opposing). The simple L~T~ = L~1~ + L~2~ assumes no coupling.
* **Saturation:** above a certain current the core can take no more flux, L drops sharply, and current surges. This is why transformers and motors must not be run on low frequency at full voltage.
* **Real phase angle < 90°** because of winding resistance.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* "Inductance opposes current." No: it opposes a **change** in current. On steady DC it does nothing.
* "Inductance puts current and voltage in phase." False. Current **lags** by 90°.
* Forgetting to convert mH to H before using 2πfL (100 mH = 0.1 H).
* Calling VARs "watts." A pure inductor's current is real, but its average power is zero.
* Parallel X~L~ (or L) is **smaller** than the smallest branch, not larger.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* Inductors in series or parallel combine exactly like resistors, and so do their reactances, *as long as they are all pure inductance*. When R and L mix, you need triangles (Worksheet 06).
* Doubling the frequency doubles X~L~ and halves the current. Halving the turns cuts L to one-quarter (L ∝ N^2^).
* Every conductor has some inductance. For long feeders and large conductors, NEC Chapter 9 Table 9 lists X~L~ per 1,000 ft. Steel conduit raises X~L~ compared with PVC or aluminum.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC 300.3(B) and 300.20(A):** all conductors of a circuit (phases, neutral, EGC) must be in the same raceway, cable, or trench so their magnetic fields cancel and do not heat surrounding steel. 300.20(B) covers single conductors passing through metal.
* **NEC Chapter 9, Table 9:** AC resistance and **reactance (X~L~)** of conductors, for voltage-drop and impedance calculations.
* **NEC 404.14(A)(3) and (B)(2):** AC general-use snap switches may carry **motor loads** of no more than **80%** of their ampere rating. AC-DC switches may carry **inductive loads** of no more than **50%** of their rating.
* **UL 508 / NEMA ICS 2:** contactor and relay ratings. AC-3/AC-4 (IEC 60947-4-1) utilization categories reflect inductive-load switching duty.
* **Vendor practice:** Allen-Bradley, Schneider, Siemens, and others sell plug-in RC, MOV, and diode **coil suppressors** for contactor coils driven by PLC outputs.
""")

# ---------------------------------------------------------------- problems
def xl(fq, L):
    return 2 * PI * fq * L

ws.problem("Find X~L~ for a 250 mH inductor at (a) 60 Hz, (b) 120 Hz, (c) 1 kHz.",
           [("a", "X~L~ at 60 Hz", "X~L~ = 2πfL", "2π × 60 × 0.25", f"{f(xl(60, .25))} Ω"),
            ("b", "X~L~ at 120 Hz", "X~L~ = 2πfL", "2π × 120 × 0.25", f"{f(xl(120, .25))} Ω"),
            ("c", "X~L~ at 1 kHz", "X~L~ = 2πfL", "2π × 1000 × 0.25", f"{f(xl(1000, .25))} Ω")],
           space=0.9, short=f"{f(xl(60, .25))}, {f(xl(120, .25))}, {f(xl(1000, .25))} Ω")
ws.problem("An inductor has 754 Ω of reactance at 60 Hz. What is its inductance?",
           [("1", "Inductance", "L = X~L~ ÷ (2πf)", "754 ÷ (2π × 60)", f"{f(754 / (2 * PI * 60), 3)} H")],
           space=0.7, short=f"{f(754 / (2 * PI * 60), 3)} H")
x3 = xl(60, 0.5)
ws.problem("A 0.5 H coil (negligible resistance) is connected to 208 V, 60 Hz. Find X~L~, I, VARs, and watts.",
           [("1", "Reactance", "X~L~ = 2πfL", "2π × 60 × 0.5", f"{f(x3)} Ω"),
            ("2", "Current", "I = E ÷ X~L~", f"208 ÷ {f(x3)}", f"{f(208 / x3, 3)} A"),
            ("3", "Reactive power", "VARs = E × I", f"208 × {f(208 / x3, 4)}", f"{f(208 ** 2 / x3)} VAR"),
            ("4", "True power", "P = E × I × cos 90°", "", "0 W")],
           space=1.0, short=f"{f(x3)} Ω, {f(208 / x3, 3)} A, {f(208 ** 2 / x3)} VAR, 0 W")
ws.problem("An inductor draws 2.4 A from a 120 V, 60 Hz supply. What current will it draw if the frequency is changed to 50 Hz (same voltage)? To 400 Hz?",
           [("1", "X~L~ at 60 Hz", "X~L~ = E ÷ I", "120 ÷ 2.4", "50 Ω"),
            ("2", "X~L~ at 50 Hz", "X~L~ ∝ f", "50 × 50/60", f"{f(50 * 50 / 60)} Ω"),
            ("3", "I at 50 Hz", "I = E ÷ X~L~", f"120 ÷ {f(50 * 50 / 60)}", "2.88 A"),
            ("4", "I at 400 Hz", "I = E ÷ (50 × 400/60)", f"120 ÷ {f(50 * 400 / 60)}", "0.36 A")],
           space=1.0, short="2.88 A; 0.36 A")
ws.problem("Three inductors of 20 mH, 35 mH, and 45 mH are connected in series (no mutual inductance) to 24 V at 400 Hz. Find L~T~, X~LT~, I, and the voltage across the 45 mH inductor.",
           [("1", "Total L", "L~T~ = ΣL", "20 + 35 + 45 mH", "100 mH"),
            ("2", "Reactance", "X~LT~ = 2πfL~T~", "2π × 400 × 0.1", f"{f(xl(400, .1))} Ω"),
            ("3", "Current", "I = E ÷ X~LT~", f"24 ÷ {f(xl(400, .1))}", eng(24 / xl(400, .1), "A")),
            ("4", "E on 45 mH", "E = E~T~ × L~3~ ÷ L~T~", "24 × 45/100", "10.8 V")],
           space=1.1, short=f"100 mH, {f(xl(400, .1))} Ω, {eng(24 / xl(400, .1), 'A')}, 10.8 V")
XLs = [40, 60, 120]
XLp = par(*XLs)
ws.problem("Three inductive reactances of 40 Ω, 60 Ω, and 120 Ω are in parallel across 120 V. Find each branch current, I~T~, and X~LT~. Is X~LT~ less than 40 Ω?",
           [("1", "Branch currents", "I = E ÷ X~L~", "120/40, 120/60, 120/120", "3, 2, 1 A"),
            ("2", "Total current", "I~T~ = ΣI (all in phase)", "3 + 2 + 1", "6 A"),
            ("3", "Total reactance", "X~LT~ = E ÷ I~T~", "120 ÷ 6", f"{g(XLp)} Ω")],
           space=1.0, short="3, 2, 1 A; 6 A; 20 Ω (yes)")
ws.problem("A coil has 2.2 H of inductance and 40 Ω of wire resistance. Find (a) Q at 60 Hz and (b) its DC time constant, and (c) how long its current takes to reach full value after being switched onto DC.",
           [("a", "Q", "Q = X~L~ ÷ R", f"(2π × 60 × 2.2) ÷ 40", f"{f(xl(60, 2.2) / 40, 1)}"),
            ("b", "τ", "τ = L ÷ R", "2.2 ÷ 40", "55 ms"),
            ("c", "Full current", "≈ 5τ", "5 × 55 ms", "275 ms")],
           space=1.0, short=f"Q = {f(xl(60, 2.2) / 40, 1)}; 55 ms; 275 ms")
ws.problem("A contactor coil rated 120 V AC draws 0.25 A at 60 Hz. Its DC resistance measures 48 Ω. If it is mistakenly connected to 120 V DC, what current flows? What happens?",
           [("1", "DC current", "I = E ÷ R (X~L~ = 0 on DC)", "120 ÷ 48", "2.5 A"),
            ("2", "Ratio", "I~DC~ ÷ I~AC~", "2.5 ÷ 0.25", "10×")],
           space=0.8, short="2.5 A (10× rated); coil overheats and burns out")
ws.problem("A 4 H coil carries 1.5 A when its circuit is opened in 2 ms. Estimate the induced voltage. What device would you add across a DC coil to limit it?",
           [("1", "Induced voltage", "e = L × Δi ÷ Δt", "4 × 1.5 ÷ 0.002", "3,000 V")],
           space=0.8, short="≈3,000 V; flyback (freewheeling) diode")
ws.problem("How does inductance change if (a) the number of turns is tripled, (b) the iron core is removed, (c) the coil is made longer with the same turns?",
           "(a) L ∝ N^2^, so tripling the turns makes L **9×** larger. (b) Removing the iron (lower permeability) makes L **much smaller**, typically hundreds of times. (c) A longer coil (same turns) **lowers** L, because L ∝ 1/ℓ.",
           space=0.8, short="9×; much smaller; smaller")
ws.problem("True or False: (a) Inductance causes current and voltage to be in phase. (b) Inductive reactance is continual in both AC and DC circuits. (c) X~L~ = 2πfL. (d) Combined parallel X~L~ is lower than the lowest branch X~L~.",
           "(a) **False**: current lags by 90°. (b) **False**: on steady DC, X~L~ = 0. (c) **True.** (d) **True.**",
           space=0.6, short="F, F, T, T")
ws.problem("Define impedance (Z) in one sentence, and explain how it differs from X~L~.",
           "**Impedance (Z)** is the *total* opposition to AC current, in ohms, combining resistance and reactance (Z = E~T~ ÷ I~T~). X~L~ is only the part of the opposition caused by inductance. A real coil's Z is the right-triangle combination of its R and X~L~ (Worksheet 06).",
           space=0.6, short="Total AC opposition (R and X combined)")

ws.section_problems("Assume 60 Hz and ideal inductors unless stated.")
ws.section_answers()
ws.write()
