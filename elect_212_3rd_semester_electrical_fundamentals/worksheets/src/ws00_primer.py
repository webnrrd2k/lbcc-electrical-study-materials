"""Worksheet 00 — Primer: DC review, metric prefixes, algebra, right-triangle trig."""
import math

import figs
from figs import BLUE, RED, GREEN
from wslib import Worksheet, f, g, eng, par

ws = Worksheet(0, "primer_dc_algebra_trig", "Primer: DC Review, Prefixes, and Right-Triangle Trig", [
    ("When", "Before Week 1 (review of ELECT 209 / 225 material)"),
    ("Read", "Delmar Unit 14 (Basic Trigonometry and Vectors); Units 5–9 (Ohm's law, series, parallel, combination circuits) as needed"),
    ("Why it matters", "Every AC problem in this course is a DC problem plus a right triangle. If these skills are shaky, AC feels impossible; if they are solid, AC is mostly bookkeeping."),
])

# ---------------------------------------------------------------- figures
figs.series_circuit("00_series.png", [("R", "R$_1$ = 100 Ω"), ("R", "R$_2$ = 220 Ω"), ("R", "R$_3$ = 330 Ω")], src="E = 24 V")
figs.parallel_circuit("00_parallel.png", [("R", "R$_1$ = 60 Ω"), ("R", "R$_2$ = 40 Ω"), ("R", "R$_3$ = 120 Ω")], src="E = 120 V")
figs.right_triangle("00_triangle.png", 4, 3, ("adjacent (A)", "opposite (O)", "hypotenuse (H)"), size=(4.4, 2.8))

# ---------------------------------------------------------------- main idea
ws.h(1, "1. The Main Idea")
ws.md("""
AC circuit analysis rests on two older skills:

1. **DC circuit rules.** These are Ohm's law, the power formulas, and the series and parallel rules (Kirchhoff's laws). In AC you use exactly the same rules. The only change is that "resistance" gets a partner called *reactance*, and the two combine as the sides of a triangle instead of simply adding.
2. **Right-triangle trigonometry.** Resistance and reactance sit at 90° to each other, and so do true power and reactive power. Every AC impedance or power problem therefore comes down to "find the third side and the angle of a right triangle."

This primer reviews both. If you can do the practice problems at the end without notes, you are ready for Week 1.
""")

ws.h(1, "2. The Math")
ws.h(2, "2.1 Ohm's law and power (DC, or purely resistive AC)")
ws.eq("E = I × R &nbsp;&nbsp;&nbsp; I = E ÷ R &nbsp;&nbsp;&nbsp; R = E ÷ I")
ws.eq("P = E × I = I<sup>2</sup>R = E<sup>2</sup> ÷ R")
ws.md("""
E is voltage in volts (V), I is current in amperes (A), R is resistance in ohms (Ω), and P is power in watts (W). Electricians write **E** for voltage (electromotive force); physics books write V. They mean the same thing.
""")

ws.h(2, "2.2 Series and parallel rules")
ws.md(ws_t := """
| Quantity | Series circuit | Parallel circuit |
|---|---|---|
| Current | Same through every part: I~T~ = I~1~ = I~2~ = … | Divides: I~T~ = I~1~ + I~2~ + … (KCL) |
| Voltage | Divides: E~T~ = E~1~ + E~2~ + … (KVL) | Same across every branch: E~T~ = E~1~ = E~2~ |
| Resistance | R~T~ = R~1~ + R~2~ + … | 1/R~T~ = 1/R~1~ + 1/R~2~ + … |
| Power | P~T~ = P~1~ + P~2~ + … | P~T~ = P~1~ + P~2~ + … |
""")
ws.md("""
Shortcuts for parallel resistance:

* **Two resistors:** R~T~ = (R~1~ × R~2~) ÷ (R~1~ + R~2~), the "product over sum." It only works for **two** at a time.
* **n equal resistors:** R~T~ = R ÷ n.
* R~T~ of a parallel group is always **smaller than the smallest branch.** Use this to check your answer.

**Voltage divider (series):** E~x~ = E~T~ × (R~x~ ÷ R~T~). **Current divider (two parallel branches):** I~1~ = I~T~ × R~2~ ÷ (R~1~ + R~2~). Notice that this uses the *other* branch's resistance.
""")

ws.h(2, "2.3 Metric prefixes and scientific notation")
ws.md("""
| Prefix | Symbol | Multiplier | Example |
|---|:-:|:-:|---|
| mega | M | 10^6^ | 2.2 MΩ = 2,200,000 Ω |
| kilo | k | 10^3^ | 4.7 kΩ = 4,700 Ω; 25 kVA = 25,000 VA |
| (base) | — | 10^0^ | 1 Ω |
| milli | m | 10^−3^ | 150 mA = 0.150 A; 40 mH = 0.040 H |
| micro | µ | 10^−6^ | 10 µF = 0.000 010 F |
| nano | n | 10^−9^ | 470 nF = 0.47 µF |
| pico | p | 10^−12^ | 100 pF |

Use your calculator's **EXP** (or ×10^x^) key to enter these: 10 µF is typed `10 EXP −6`, not `10 × 10 ^ −6` (that also works but is easy to fumble). Most scientific calculators have an **ENG** key that shows answers in multiples of 10^3^, which match the prefixes.
""")

ws.h(2, "2.4 Right-triangle trigonometry")
ws.fig("00_triangle.png", "A right triangle: θ is the angle at the left corner; the hypotenuse is always the longest side.", 45)
ws.md("""
**Pythagorean theorem:** H^2^ = A^2^ + O^2^, so H = √(A^2^ + O^2^), A = √(H^2^ − O^2^), O = √(H^2^ − A^2^).

**SOH‑CAH‑TOA:**
""")
ws.eq("sin θ = O ÷ H &nbsp;&nbsp;&nbsp;&nbsp; cos θ = A ÷ H &nbsp;&nbsp;&nbsp;&nbsp; tan θ = O ÷ A")
ws.md("""
To **find an angle** from two sides, use the inverse function: θ = tan^−1^(O ÷ A), θ = cos^−1^(A ÷ H), θ = sin^−1^(O ÷ H). On most calculators these are **SHIFT + sin/cos/tan**.

The two non-right angles always add to 90°. If θ = 36.87°, the other angle is 53.13°.

**In AC this triangle shows up everywhere:**

| Triangle | Adjacent (A) | Opposite (O) | Hypotenuse (H) | cos θ means |
|---|---|---|---|---|
| Impedance (series) | R | X (reactance) | Z (impedance) | power factor |
| Power | W (true power) | VARs (reactive power) | VA (apparent power) | power factor |
| Voltage (series) | E~R~ | E~X~ | E~T~ | power factor |
| Current (parallel) | I~R~ | I~X~ | I~T~ | power factor |
""")

ws.h(1, "3. Going Deeper")
ws.md("""
**Why the triangle?** In a resistor, current and voltage rise and fall together. In an inductor or capacitor they are a quarter-cycle (90°) apart. When two quantities are 90° out of step, you cannot add them as plain numbers; you add them like two sides of a right triangle. For example, 3 V across a resistor in series with 4 V across an inductor gives 5 V total, not 7 V. That single idea is the heart of this course, and it is why the trig review matters.

**Significant figures and rounding.** Carry at least 4 significant figures through every intermediate step and round only the final answer. On a calculator, keep the full value in memory (Ans key, or STO A/B/C) rather than retyping a rounded number. A small rounding error in an early step can push the final answer outside an online quiz's tolerance. Answering 10.68 V when the exact answer is 10.67 V can be marked wrong.
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* **Kirchhoff's Voltage Law (KVL):** around any closed loop, the voltage rises equal the voltage drops.
* **Kirchhoff's Current Law (KCL):** current into a junction equals current out.
* **Conductance** G = 1/R, in siemens (S). Parallel conductances simply add: G~T~ = G~1~ + G~2~ + … In AC the matching ideas are *susceptance* (B) and *admittance* (Y).
* **Efficiency** = P~out~ ÷ P~in~ × 100%. Losses become heat.
* **Degrees vs. radians.** A full circle is 360° = 2π radians. AC formulas such as X~L~ = 2πfL already contain the 2π. Keep the calculator in **DEG** mode for every angle in this course.
""")

ws.h(1, "5. Worked Examples")
R = [100, 220, 330]
E = 24
RT = sum(R); I = E / RT; Es = [I * r for r in R]; PT = E * I
ws.fig("00_series.png", "Example A: series circuit", 62)
ws.calc([
    ("1", "Total resistance", "R~T~ = R~1~ + R~2~ + R~3~", "100 + 220 + 330 Ω", f"{RT} Ω"),
    ("2", "Current", "I = E ÷ R~T~", f"24 V ÷ {RT} Ω", f"{eng(I, 'A')}"),
    ("3", "Drop on R~2~", "E~2~ = I × R~2~", f"{g(I, 5)} A × 220 Ω", f"{f(Es[1])} V"),
    ("4", "Drop on R~3~", "E~3~ = E~T~ × R~3~ ÷ R~T~", f"24 V × 330 ÷ {RT}", f"{f(Es[2])} V"),
    ("5", "Total power", "P = E × I", f"24 V × {g(I, 5)} A", f"{eng(PT, 'W')}"),
], note=f"Check (KVL): {f(Es[0])} + {f(Es[1])} + {f(Es[2])} = {f(sum(Es))} V ✓", title="Example A — Series circuit")

Rp = [60, 40, 120]; Ep = 120
Ib = [Ep / r for r in Rp]; RTp = par(*Rp); IT = Ep / RTp
ws.fig("00_parallel.png", "Example B: parallel circuit", 62)
ws.calc([
    ("1", "Branch currents", "I~n~ = E ÷ R~n~", "120 ÷ 60, 120 ÷ 40, 120 ÷ 120", f"{f(Ib[0])}, {f(Ib[1])}, {f(Ib[2])} A"),
    ("2", "Total current", "I~T~ = I~1~ + I~2~ + I~3~", f"{f(Ib[0])} + {f(Ib[1])} + {f(Ib[2])} A", f"{f(IT)} A"),
    ("3", "Total resistance", "R~T~ = E ÷ I~T~", f"120 V ÷ {f(IT)} A", f"{f(RTp)} Ω"),
    ("4", "Check by reciprocals", "R~T~ = 1 ÷ (1/R~1~ + 1/R~2~ + 1/R~3~)", "1 ÷ (1/60 + 1/40 + 1/120)", f"{f(RTp)} Ω"),
    ("5", "Total power", "P = E × I~T~", f"120 V × {f(IT)} A", f"{f(Ep * IT, 0)} W"),
], note="R_T (20 Ω) is smaller than the smallest branch (40 Ω), as it must be.", title="Example B — Parallel circuit")

A_, O_ = 12, 9
H_ = math.hypot(A_, O_); th = math.degrees(math.atan2(O_, A_))
ws.calc([
    ("1", "Hypotenuse", "H = √(A² + O²)", "√(12² + 9²) = √225", f"{g(H_)}"),
    ("2", "Angle", "θ = tan⁻¹(O ÷ A)", "tan⁻¹(9 ÷ 12)", f"{f(th)}°"),
    ("3", "Check with cosine", "cos θ = A ÷ H", "12 ÷ 15", f"{f(12 / 15, 3)}"),
    ("4", "Other angle", "90° − θ", f"90° − {f(th)}°", f"{f(90 - th)}°"),
], note="In AC terms: R = 12 Ω and X = 9 Ω give Z = 15 Ω at 36.87°, with power factor 0.8 (80%).",
   title="Example C — Right triangle (A = 12, O = 9)")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Ohm's law is also the shock law", f"""
Current through the body is I = E ÷ R~body~. With wet skin, hand-to-hand resistance can drop to about 1,000 Ω. At 120 V that is {f(120 / 1000 * 1000, 0)} mA. Roughly 10–20 mA is enough to stop you letting go of a conductor, and about 50–100 mA across the chest can cause ventricular fibrillation. **Ordinary 120 V circuits can kill.** That is why NFPA 70E requires you to establish an *electrically safe work condition* (Article 120: lockout/tagout plus a test-before-touch with a verified meter) before working on equipment.
""")
ws.box("danger", "Your meter is safety equipment", """
Use a meter rated for the location (CAT III/CAT IV per IEC 61010) and the voltage. Test it on a known live source before and after checking for absence of voltage (the "live–dead–live" check). Never measure resistance on a circuit that is energized.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **Ohm's law assumes a linear resistance.** A tungsten lamp filament has a cold resistance roughly 10–15 times lower than when hot, so it draws a large inrush current at switch-on. Semiconductors (diodes, LED drivers, VFDs) are *nonlinear*; their current is not proportional to voltage.
* **Resistance changes with temperature.** Copper's resistance rises about 0.39% per °C. The NEC conductor tables (Chapter 9, Table 8) are listed at 75 °C for this reason.
* **"Product over sum" works only for two resistors.** For three or more, use reciprocals, or combine two at a time.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Mistakes that cost points", """
* **Calculator in RAD mode.** sin 30 should equal 0.5. If you get −0.988, you are in radians. Check before every test.
* **Forgetting the final reciprocal.** In 1/R~T~ = 1/60 + 1/40 + 1/120 = 0.05, the 0.05 is 1/R~T~, not R~T~. You still need R~T~ = 1 ÷ 0.05 = 20 Ω.
* **Mixing prefixes.** Working in kΩ and mA is fine because V = mA × kΩ, but mixing kΩ with A gives answers off by 1000.
* **Rounding too early.** Use the Ans/STO memory instead of retyping rounded values.
* **Adding things that are 90° apart.** In AC, 3 V + 4 V can equal 5 V. This idea is new in this course and unlearns a DC habit.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* In a series circuit the **largest resistance takes the largest voltage drop**. In a parallel circuit the **smallest resistance draws the largest current**.
* Power ratings are limits. A 1/4 W resistor carrying 0.5 W will overheat even though Ohm's law "works."
* Long conductors are resistors too. Voltage drop on the wire (E = I × R~wire~) reduces the voltage that reaches the load.
""")

ws.h(1, "10. Codes and Standards")
ws.box("code", "Where this shows up in the codes", """
* **NEC (NFPA 70) Article 100:** definitions of *voltage (of a circuit)*, *voltage, nominal*, *ampacity*, and so on.
* **NEC Chapter 9, Table 8:** DC resistance of conductors in ohms per 1,000 ft at 75 °C. This is the starting point for voltage-drop calculations.
* **NEC 210.19(A) and 215.2(A) Informational Notes:** recommend no more than 3% voltage drop on a branch circuit or feeder and 5% total. These are recommendations, not requirements, but specifications and inspectors often enforce them.
* **NFPA 70E (Standard for Electrical Safety in the Workplace):** Article 120 (electrically safe work condition), Article 130 (work involving electrical hazards: shock and arc-flash boundaries, PPE).
* **OSHA 29 CFR 1910.333 and 1910.147:** safe work practices and lockout/tagout.
* **IEC 61010-1 / UL 61010-1:** the meter measurement categories (CAT II, III, IV).

*Code numbering in this set follows the 2023 NEC; check the edition adopted in your jurisdiction (the 2026 NEC renumbers some sections).*
""")

# ---------------------------------------------------------------- problems
def series_prob(E, Rs):
    RT = sum(Rs); I = E / RT
    rows = [("1", "Total resistance", "R~T~ = ΣR", " + ".join(str(r) for r in Rs) + " Ω", f"{g(RT)} Ω"),
            ("2", "Current", "I = E ÷ R~T~", f"{E} V ÷ {g(RT)} Ω", eng(I, "A"))]
    for k, r in enumerate(Rs, 1):
        rows.append((f"{k + 2}", f"Drop on R~{k}~", f"E~{k}~ = I × R~{k}~", f"{g(I, 5)} A × {r} Ω", f"{f(I * r)} V"))
    rows.append((f"{len(Rs) + 3}", "Total power", "P = E × I", f"{E} V × {g(I, 5)} A", eng(E * I, "W")))
    return rows, I


ws.problem("A 12 V battery is connected to a 470 Ω resistor. Find the current in mA and the power in mW.",
           [("1", "Current", "I = E ÷ R", "12 V ÷ 470 Ω", eng(12 / 470, "A")),
            ("2", "Power", "P = E² ÷ R", "12² ÷ 470", eng(144 / 470, "W"))],
           space=0.9, short=f"{eng(12 / 470, 'A')}, {eng(144 / 470, 'W')}")

ws.problem("A 1,500 W heater operates at 120 V. Find (a) its current and (b) its resistance.",
           [("a", "Current", "I = P ÷ E", "1500 W ÷ 120 V", "12.5 A"),
            ("b", "Resistance", "R = E ÷ I", "120 V ÷ 12.5 A", "9.6 Ω")],
           space=0.9, short="12.5 A, 9.6 Ω")

rows, I3 = series_prob(120, [20, 30, 50])
ws.problem("Three resistors of 20 Ω, 30 Ω, and 50 Ω are in series across 120 V. Find R~T~, I, each voltage drop, and total power.",
           rows, space=1.4, short=f"100 Ω, 1.2 A, 24/36/60 V, 144 W")

Rp4 = [30, 60, 20]
IT4 = sum(240 / r for r in Rp4)
ws.problem("Three resistors of 30 Ω, 60 Ω, and 20 Ω are in parallel across 240 V. Find each branch current, I~T~, R~T~, and P~T~.",
           [("1", "Branch currents", "I~n~ = E ÷ R~n~", "240 ÷ 30, 240 ÷ 60, 240 ÷ 20", "8, 4, 12 A"),
            ("2", "Total current", "I~T~ = ΣI", "8 + 4 + 12 A", f"{g(IT4)} A"),
            ("3", "Total resistance", "R~T~ = E ÷ I~T~", f"240 V ÷ {g(IT4)} A", f"{g(240 / IT4)} Ω"),
            ("4", "Total power", "P = E × I~T~", f"240 V × {g(IT4)} A", f"{f(240 * IT4, 0)} W")],
           space=1.3, short="8, 4, 12 A; 24 A; 10 Ω; 5,760 W")

r5 = par(330, 470)
ws.problem("Find the equivalent resistance of 330 Ω in parallel with 470 Ω using product-over-sum. Then check it with reciprocals.",
           [("1", "Product over sum", "R~T~ = R~1~R~2~ ÷ (R~1~ + R~2~)", "(330 × 470) ÷ (330 + 470)", f"{f(r5)} Ω"),
            ("2", "Reciprocal check", "1 ÷ (1/R~1~ + 1/R~2~)", "1 ÷ (1/330 + 1/470)", f"{f(r5)} Ω")],
           space=0.9, short=f"{f(r5)} Ω")

# series-parallel
Rpar = par(60, 30)
RT6 = 10 + Rpar
I6 = 120 / RT6
E10 = I6 * 10
Ep6 = 120 - E10
ws.problem("A 10 Ω resistor is in series with a parallel pair (60 Ω ∥ 30 Ω), all across 120 V. Find R~T~, I~T~, the voltage across the parallel pair, and the current in the 30 Ω resistor.",
           [("1", "Parallel pair", "R~p~ = R~1~R~2~ ÷ (R~1~ + R~2~)", "(60 × 30) ÷ 90", f"{g(Rpar)} Ω"),
            ("2", "Total resistance", "R~T~ = 10 + R~p~", f"10 + {g(Rpar)} Ω", f"{g(RT6)} Ω"),
            ("3", "Total current", "I~T~ = E ÷ R~T~", f"120 V ÷ {g(RT6)} Ω", f"{g(I6)} A"),
            ("4", "Voltage on pair", "E~p~ = I~T~ × R~p~", f"{g(I6)} A × {g(Rpar)} Ω", f"{g(Ep6)} V"),
            ("5", "Current in 30 Ω", "I = E~p~ ÷ 30", f"{g(Ep6)} V ÷ 30 Ω", f"{g(Ep6 / 30)} A")],
           space=1.4, short="30 Ω, 4 A, 80 V, 2.667 A")

conv = [("0.047 A", "47 mA"), ("3,300 Ω", "3.3 kΩ"), ("0.000 022 F", "22 µF"), ("15 mH", "0.015 H"),
        ("4.7 × 10^−9^ F", "4.7 nF"), ("75 kVA", "75,000 VA")]
ws.problem("Convert: (a) 0.047 A to mA (b) 3,300 Ω to kΩ (c) 0.000 022 F to µF (d) 15 mH to H (e) 4.7 × 10^−9^ F to nF (f) 75 kVA to VA.",
           "(a) 47 mA (b) 3.3 kΩ (c) 22 µF (d) 0.015 H (e) 4.7 nF (f) 75,000 VA. *Moving one prefix step (k → base → m → µ) moves the decimal three places.*",
           space=0.8, short="47 mA; 3.3 kΩ; 22 µF; 0.015 H; 4.7 nF; 75,000 VA")

H8 = math.hypot(30, 40)
ws.problem("A right triangle has adjacent side 30 and opposite side 40. Find the hypotenuse and θ (the angle between the adjacent side and the hypotenuse).",
           [("1", "Hypotenuse", "H = √(A² + O²)", "√(30² + 40²)", f"{g(H8)}"),
            ("2", "Angle", "θ = tan⁻¹(O ÷ A)", "tan⁻¹(40 ÷ 30)", f"{f(math.degrees(math.atan2(40, 30)))}°")],
           space=0.9, short=f"50, {f(math.degrees(math.atan2(40, 30)))}°")

H9, th9 = 240, 25
ws.problem("A right triangle has hypotenuse 240 and θ = 25°. Find the adjacent and opposite sides.",
           [("1", "Adjacent", "A = H × cos θ", "240 × cos 25°", f"{f(H9 * math.cos(math.radians(th9)))}"),
            ("2", "Opposite", "O = H × sin θ", "240 × sin 25°", f"{f(H9 * math.sin(math.radians(th9)))}"),
            ("3", "Check", "H = √(A² + O²)", "", "240.00")],
           space=0.9, short=f"{f(H9 * math.cos(math.radians(th9)))}, {f(H9 * math.sin(math.radians(th9)))}")

A10 = math.sqrt(13 ** 2 - 5 ** 2)
ws.problem("Hypotenuse = 13, opposite = 5. Find the adjacent side, θ, and cos θ.",
           [("1", "Adjacent", "A = √(H² − O²)", "√(13² − 5²) = √144", f"{g(A10)}"),
            ("2", "Angle", "θ = sin⁻¹(O ÷ H)", "sin⁻¹(5 ÷ 13)", f"{f(math.degrees(math.asin(5 / 13)))}°"),
            ("3", "cos θ", "cos θ = A ÷ H", "12 ÷ 13", f"{f(12 / 13, 4)}")],
           space=0.9, short=f"12, {f(math.degrees(math.asin(5 / 13)))}°, 0.9231")

# voltage drop on conductors
Rk = 1.98; L = 150; Il = 16
Rw = 2 * L * Rk / 1000
Vd = Il * Rw
ws.problem(f"A 120 V, 16 A load is 150 ft from the panel on 12 AWG copper. Use {Rk} Ω per 1,000 ft (NEC Chapter 9, Table 8, stranded). Find the round-trip wire resistance, the voltage drop, the percent drop, and the voltage at the load. Does it meet the 3% recommendation?",
           [("1", "Wire length (round trip)", "L = 2 × one-way", "2 × 150 ft", "300 ft"),
            ("2", "Wire resistance", "R = L × Ω/kft ÷ 1000", f"300 × {Rk} ÷ 1000", f"{g(Rw)} Ω"),
            ("3", "Voltage drop", "VD = I × R", f"16 A × {g(Rw)} Ω", f"{f(Vd)} V"),
            ("4", "Percent drop", "%VD = VD ÷ E × 100", f"{f(Vd)} ÷ 120 × 100", f"{f(Vd / 120 * 100)} %"),
            ("5", "Load voltage", "E~load~ = E − VD", f"120 − {f(Vd)}", f"{f(120 - Vd)} V")],
           space=1.4, short=f"{g(Rw)} Ω, {f(Vd)} V, {f(Vd / 120 * 100)}% (exceeds 3%), {f(120 - Vd)} V")

eff_in = 5200; eff_out = 4680
ws.problem("A machine takes 5,200 W in and delivers 4,680 W out. Find its efficiency and the power lost as heat.",
           [("1", "Efficiency", "η = P~out~ ÷ P~in~ × 100", "4680 ÷ 5200 × 100", f"{f(eff_out / eff_in * 100, 1)} %"),
            ("2", "Losses", "P~loss~ = P~in~ − P~out~", "5200 − 4680", "520 W")],
           space=0.8, short="90.0 %, 520 W")

ws.problem("Your calculator shows sin(30) = −0.988. What is wrong, and what should it read?",
           "The calculator is in **radian** mode, so it computed the sine of 30 radians. Switch to **DEG** (degree) mode; sin 30° = **0.5**. Check the mode before every quiz.",
           space=0.6, short="RAD mode; should be 0.5")

ws.problem("Two resistors in series across 48 V: R~1~ = 2.2 kΩ and R~2~ = 6.8 kΩ. Use the voltage-divider rule to find E~2~ without calculating the current first.",
           [("1", "Total", "R~T~ = R~1~ + R~2~", "2.2 + 6.8 kΩ", "9.0 kΩ"),
            ("2", "Divider", "E~2~ = E~T~ × R~2~ ÷ R~T~", "48 V × 6.8 ÷ 9.0", f"{f(48 * 6.8 / 9)} V")],
           space=0.8, short=f"{f(48 * 6.8 / 9)} V")

ws.section_problems("Show your work. Carry 4 or more significant figures and round only the final answer. Calculator in **DEG** mode.")
ws.section_answers()
ws.write()
