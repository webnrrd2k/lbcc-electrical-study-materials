"""Worksheet 05 — Rectangular and polar (vector) math."""
import cmath
import math

import matplotlib.pyplot as plt

import figs
from figs import BLUE, RED, GREEN, ORANGE, PURPLE
from wslib import Worksheet, f, g, pol, rect, P, deg

ws = Worksheet(5, "rectangular_polar_vector_math", "Rectangular and Polar (Vector) Math", [
    ("Course week", "Week 4 (9/21): Rectangular/polar vector math"),
    ("Read", "Delmar Unit 14 (Basic Trigonometry and Vectors)"),
    ("Homework", "212 Polar & Rectangular Conversion No. 4; 212 Polar & Rectangular Add Subtract Mult Div No. 5"),
    ("You should be able to", "Convert between rectangular (a + jb) and polar (M∠θ) in any quadrant; add, subtract, multiply, and divide phasors; and use the calculator's complex mode."),
])

# ---------------------------------------------------------------- figures
fig, ax = plt.subplots(figsize=(5.4, 4.2))
ax.axhline(0, c="k", lw=1); ax.axvline(0, c="k", lw=1)
ax.set_xlim(-6, 6); ax.set_ylim(-4.6, 4.6); ax.set_aspect("equal")
for z, lab, c in [(4 + 3j, "4 + j3 = 5∠36.87°\n(R-L: inductive)", BLUE), (-3 + 2j, "−3 + j2\n= 3.61∠146.31°", PURPLE),
                  (-2 - 3j, "−2 − j3\n= 3.61∠−123.69°", ORANGE), (3 - 2j, "3 − j2 = 3.61∠−33.69°\n(R-C: capacitive)", GREEN)]:
    ax.annotate("", xy=(z.real, z.imag), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=c, lw=2.2, mutation_scale=15))
    ax.text(z.real + (0.15 if z.real > 0 else -0.15), z.imag + (0.3 if z.imag > 0 else -0.6), lab, color=c, fontsize=8.5,
            ha="left" if z.real > 0 else "right")
ax.plot([4, 4], [0, 3], c=BLUE, ls=":", lw=1); ax.text(4.1, 1.2, "b = 3", color=BLUE, fontsize=8)
ax.text(2, -0.35, "a = 4", color=BLUE, fontsize=8, ha="center")
ax.text(5.8, 0.15, "+ real (R)", ha="right", fontsize=9); ax.text(-5.8, 0.15, "− real", fontsize=9)
ax.text(0.1, 4.3, "+j  (X$_L$, inductive)", fontsize=9); ax.text(0.1, -4.45, "−j  (X$_C$, capacitive)", fontsize=9)
ax.text(4.5, 3.9, "Q I", fontsize=10, color="grey"); ax.text(-5.5, 3.9, "Q II", fontsize=10, color="grey")
ax.text(-5.5, -4.2, "Q III", fontsize=10, color="grey"); ax.text(4.3, -4.2, "Q IV", fontsize=10, color="grey")
ax.set_xticks([]); ax.set_yticks([])
for s in ax.spines.values():
    s.set_visible(False)
figs.save(fig, "05_complex_plane.png")

# ---------------------------------------------------------------- content
ws.h(1, "1. The Main Idea")
ws.md("""
In AC circuits, quantities have both a **size** and a **phase angle**. A voltage of 120 V at 0° and a current of 10 A lagging by 30° cannot be combined with ordinary arithmetic. We treat each one as a **phasor**, an arrow with a length and a direction, and do arithmetic on the arrows. There are two equivalent ways to write a phasor:

* **Rectangular form, a + jb:** walk *a* units along the horizontal ("real") axis, then *b* units along the vertical ("j", or imaginary) axis. In circuit terms, *a* is the **resistive** part and *b* is the **reactive** part (+j inductive, −j capacitive). Example: Z = 4 + j3 Ω means 4 Ω of resistance in series with 3 Ω of inductive reactance.
* **Polar form, M∠θ:** the arrow's length (magnitude M) and its angle θ, measured counter-clockwise from the positive real axis. Example: Z = 5∠36.87° Ω.

They are the **same arrow** described two ways, and converting between them is a right-triangle problem.
""")
ws.fig("05_complex_plane.png", "The complex plane. +j points up (inductive), −j points down (capacitive).", 62)

ws.h(1, "2. The Math")
ws.h(2, "2.1 Converting")
ws.md("""
| Direction | Formulas |
|---|---|
| **Polar → rectangular** | a = M × cos θ &nbsp;&nbsp; b = M × sin θ |
| **Rectangular → polar** | M = √(a^2^ + b^2^) &nbsp;&nbsp; θ = tan^−1^(b ÷ a), **then correct for the quadrant** |

**The quadrant rule.** tan^−1^ only returns angles between −90° and +90° (quadrants I and IV). When *a* is **negative** (quadrants II and III), the calculator's answer is 180° off:

* Quadrant II (a < 0, b > 0): θ = tan^−1^(b/a) **+ 180°**
* Quadrant III (a < 0, b < 0): θ = tan^−1^(b/a) **− 180°** (or + 180°; the two forms are equivalent)

Always sketch the point first so you know which quadrant the answer must land in. The calculator's **Pol(** function and complex mode handle the quadrant automatically.
""")
ws.h(2, "2.2 Arithmetic")
ws.md("""
| Operation | Easiest form | Rule |
|---|---|---|
| **Add / subtract** | Rectangular | Add (or subtract) the real parts, then the j parts: (a~1~ + jb~1~) + (a~2~ + jb~2~) = (a~1~ + a~2~) + j(b~1~ + b~2~) |
| **Multiply** | Polar | **Multiply** magnitudes, **add** angles: M~1~∠θ~1~ × M~2~∠θ~2~ = (M~1~M~2~)∠(θ~1~ + θ~2~) |
| **Divide** | Polar | **Divide** magnitudes, **subtract** angles: M~1~∠θ~1~ ÷ M~2~∠θ~2~ = (M~1~/M~2~)∠(θ~1~ − θ~2~) |
| Reciprocal | Polar | 1 ÷ (M∠θ) = (1/M)∠−θ |
""")
ws.md("""
**Why j?** In math, j = √−1 (engineers use *j* because *i* means current). Multiplying by j rotates an arrow 90° counter-clockwise, so j × j = j^2^ = −1 is a 180° rotation. That is why an inductor's voltage (I × jX~L~) leads its current by 90°.
""")

ws.h(2, "2.3 Using a calculator (Casio fx-115ES PLUS, the instructor's model)")
ws.md("""
* **Pol(a, b)** (SHIFT +) returns r and θ. **Rec(r, θ)** (SHIFT −) returns a and b. Results are stored in variables X and Y (RCL X, RCL Y).
* **Complex mode:** MODE 2 (CMPLX). Type j as the **i** key (ENG). Type the angle symbol with SHIFT (−) → **∠**. To convert the answer: SHIFT 2 → 3 (▶r∠θ) or 4 (▶a+bi).
* In complex mode you can type an entire expression such as (12∠30) × (5 − 2i) ÷ (8∠−45) and get the answer in one step.
* **Check the angle unit is D (degrees)** in the status bar.
""")

ws.h(1, "3. Going Deeper")
ws.md("""
**Why does this make AC easy?** With phasors, Ohm's law and Kirchhoff's laws work **exactly as in DC**: E = I × Z, Z~series~ = Z~1~ + Z~2~, 1/Z~parallel~ = 1/Z~1~ + 1/Z~2~. The only difference is that each quantity is a complex number. Series impedances add in rectangular form. Ohm's law divides in polar form. The angle of the result is the phase angle, and its cosine is the power factor.

**Reading a phasor answer.** If you divide E = 120∠0° V by Z = 30∠53.13° Ω, you get I = 4∠−53.13° A. The negative angle tells you the current *lags* the voltage by 53.13°, so the circuit is inductive with PF = cos 53.13° = 0.60.
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* Positive angle on Z → inductive. Negative angle on Z → capacitive. 0° → resistive.
* The angle of **I relative to E** is the negative of Z's angle (for a 0° source).
* **Power as a phasor:** S = E × I* (I* is the *conjugate*: same magnitude, opposite angle). Then S = W + jVAR. This is a handy check but is not required on tests.
* Three-phase systems use phasors 120° apart: 1∠0°, 1∠−120°, 1∠120° (Worksheet 12).
""")

ws.h(1, "5. Worked Examples")
z1 = P(86, -115)
ws.calc([
    ("1", "Real part", "a = M cos θ", "86 × cos(−115°)", f"{f(z1.real)}"),
    ("2", "j part", "b = M sin θ", "86 × sin(−115°)", f"{f(z1.imag)}"),
    ("3", "Result", "a + jb", "", rect(z1)),
], title="Example A — Polar to rectangular: 86∠−115°", note="Quadrant III: both parts negative. The cosine and sine signs handle this automatically.")

z2 = complex(-12, 16)
raw = math.degrees(math.atan(16 / -12))
ws.calc([
    ("1", "Magnitude", "M = √(a² + b²)", "√((−12)² + 16²)", f"{f(abs(z2))}"),
    ("2", "Raw angle", "tan⁻¹(b ÷ a)", "tan⁻¹(16 ÷ −12)", f"{f(raw)}°"),
    ("3", "Quadrant fix", "Q II: add 180°", f"{f(raw)}° + 180°", f"{f(raw + 180)}°"),
    ("4", "Result", "M∠θ", "", pol(z2)),
], title="Example B — Rectangular to polar: −12 + j16 (quadrant II)", note="Without step 3 you would answer 20∠−53.13°, which points the opposite way.")

a, b = P(17, 45), P(22, 70)
s = a + b
ws.calc([
    ("1", "Convert 17∠45°", "a + jb", "17cos45°, 17sin45°", rect(a)),
    ("2", "Convert 22∠70°", "a + jb", "22cos70°, 22sin70°", rect(b)),
    ("3", "Add", "(a~1~ + a~2~) + j(b~1~ + b~2~)", f"({f(a.real)} + {f(b.real)}) + j({f(a.imag)} + {f(b.imag)})", rect(s)),
    ("4", "Back to polar", "M∠θ", f"Pol({f(s.real)}, {f(s.imag)})", pol(s)),
], title="Example C — Addition: 17∠45° + 22∠70°", note="Notice the magnitude 38.09 is less than 17 + 22 = 39, because the arrows don't point the same way.")

m = P(17, 45) * P(22, 70); d = P(17, 45) / P(22, 70)
ws.calc([
    ("1", "Multiply", "(M~1~M~2~)∠(θ~1~ + θ~2~)", "(17 × 22)∠(45° + 70°)", pol(m)),
    ("2", "Divide", "(M~1~/M~2~)∠(θ~1~ − θ~2~)", "(17 ÷ 22)∠(45° − 70°)", pol(d, 4)),
], title="Example D — Multiply and divide: 17∠45° and 22∠70°")

E = P(120, 0); Z = complex(18, 24); I = E / Z
ws.calc([
    ("1", "Z in polar", "Pol(18, 24)", "√(18² + 24²) ∠ tan⁻¹(24/18)", pol(Z)),
    ("2", "Current", "I = E ÷ Z", f"120∠0° ÷ {pol(Z)}", pol(I)),
    ("3", "Power factor", "PF = cos θ", f"cos {f(deg(Z))}°", f"{f(math.cos(cmath.phase(Z)) * 100, 1)} % lag"),
], title="Example E — Ohm's law with phasors: 120∠0° V across Z = 18 + j24 Ω")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Math errors become field errors", """
Vector math has no physical hazard of its own. But a quadrant or sign error in a fault-current, voltage-drop, or relay-setting calculation can lead to undersized equipment or protection that never trips. Sketch every phasor, sanity-check the angle, and have calculations that matter checked by a second person.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **Angles can be written more than one way:** 210° = −150°, and 300° = −60°. Both are correct; most answer keys use the angle between −180° and +180°.
* A **negative magnitude** is legal but uncommon: −5∠30° = 5∠210°. Avoid it in answers.
* Purely real or purely imaginary numbers: 0 + j10 = 10∠90°; 0 − j10 = 10∠−90°; −8 + j0 = 8∠180°. tan^−1^ fails when a = 0 (division by zero), so recognize these by inspection.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* **Quadrant errors** with tan^−1^ when the real part is negative. Sketch first.
* **Adding polar magnitudes directly** (17∠45° + 22∠70° ≠ 39∠115°). Convert to rectangular to add.
* **Multiplying angles** instead of adding them, or dividing angles instead of subtracting them.
* Calculator left in **RAD** or **GRAD** mode.
* Writing capacitive reactance as +jX~C~. It is **−jX~C~**.
* Rounding the rectangular parts before converting back. Use the stored X/Y values.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* The power-factor angle is the angle **between** E and I. If E is not at 0°, subtract the angles: θ = θ~E~ − θ~I~.
* In series circuits use **Z** (add in rectangular). In parallel circuits it is often easier to use **admittance** Y = 1/Z, because parallel admittances add.
* Polar form is the natural way to *read* an answer (size and phase). Rectangular form is the natural way to *build* one (resistance plus reactance).
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC Chapter 9, Table 9, Note 2:** effective impedance for voltage drop is Z~e~ = R cos θ + X~L~ sin θ, a direct application of phasor projection. Table 9 lists R and X~L~ for conductors in PVC, aluminum, and steel conduit.
* **IEEE 1459:** phasor definitions of power. **IEEE 242 (Buff Book) and IEEE 551 (Violet Book):** fault and protection calculations, all done with phasors.
* **Calculator:** the Casio fx-115ES PLUS manual's "Complex Number Calculations (CMPLX)" section. TI-36X Pro: use the 2nd ▶ menu (▶Polar, ▶Rect).
""")

# ---------------------------------------------------------------- problems
polars = [(12.3, 30), (53, 160), (25, -45), (0.05, -20), (50, 216)]
ws.problem("Convert to rectangular form: (a) 12.3∠30° (b) 53∠160° (c) 25∠−45° (d) 0.05∠−20° (e) 50∠216°",
           [(chr(97 + k), f"{g(M)}∠{a}°", "a = M cos θ; b = M sin θ", f"{g(M)}cos({a}°), {g(M)}sin({a}°)",
             rect(P(M, a), 4 if M < 1 else 2)) for k, (M, a) in enumerate(polars)],
           space=1.3, short="; ".join(rect(P(M, a), 4 if M < 1 else 2) for M, a in polars))
rects = [complex(25, 25), complex(-25, -5), complex(-25, 5), complex(2, -4), complex(700, 200), complex(-69.4, -40)]
ws.problem("Convert to polar form: (a) 25 + j25 (b) −25 − j5 (c) −25 + j5 (d) 2 − j4 (e) 700 + j200 (f) −69.4 − j40",
           [(chr(97 + k), rect(z).replace(".00", ""), "M = √(a² + b²); θ with quadrant fix",
             ("Q I" if z.real > 0 and z.imag >= 0 else "Q IV" if z.real > 0 else "Q II (+180°)" if z.imag > 0 else "Q III (−180°)"),
             pol(z)) for k, z in enumerate(rects)],
           space=1.4, short="; ".join(pol(z) for z in rects))
pairs = [((152, 75), (75, -55), "+"), ((96, -30), (41, -57), "+"), ((84, -64), (19, 120), "−")]
rows = []
for k, (A, B, op) in enumerate(pairs):
    za, zb = P(*A), P(*B)
    r = za + zb if op == "+" else za - zb
    rows.append((chr(97 + k), f"{A[0]}∠{A[1]}° {op} {B[0]}∠{B[1]}°", "convert, combine, convert back",
                 f"({rect(za)}) {op} ({rect(zb)}) = {rect(r)}", pol(r)))
ws.problem("Add or subtract, answering in polar form: (a) 152∠75° + 75∠−55° (b) 96∠−30° + 41∠−57° (c) 84∠−64° − 19∠120°",
           rows, space=1.5, short="; ".join(r[-1] for r in rows))
z4 = P(10, 53.1) + complex(4, 2)
ws.problem("Find 10∠53.1° + (4 + j2) in polar form.",
           [("1", "Convert", "10cos53.1°, 10sin53.1°", "", rect(P(10, 53.1))),
            ("2", "Add", "real + real; j + j", f"{rect(P(10, 53.1))} + (4 + j2)", rect(z4)),
            ("3", "Polar", "Pol", "", pol(z4))],
           space=0.9, short=pol(z4))
mults = [((96, -30), (41, -57)), ((84, -64), (19, 120)), ((3, 20), (2, -45))]
rows = [(chr(97 + k), f"{A[0]}∠{A[1]}° × {B[0]}∠{B[1]}°", "(M~1~M~2~)∠(θ~1~ + θ~2~)",
         f"({A[0]} × {B[0]})∠({A[1]}° + {B[1]}°)", pol(P(*A) * P(*B))) for k, (A, B) in enumerate(mults)]
ws.problem("Multiply: (a) 96∠−30° × 41∠−57° (b) 84∠−64° × 19∠120° (c) 3∠20° × 2∠−45°", rows,
           space=0.9, short="; ".join(r[-1] for r in rows))
z6a, z6b = complex(3.8, -1.5), complex(6, -2.3)
ws.problem("Multiply (3.8 − j1.5)(6 − j2.3). Give the answer in both forms.",
           [("1", "First in polar", "Pol(3.8, −1.5)", "", pol(z6a)),
            ("2", "Second in polar", "Pol(6, −2.3)", "", pol(z6b)),
            ("3", "Product", "multiply M, add θ", f"{f(abs(z6a))} × {f(abs(z6b))} ∠ ({f(deg(z6a))}° + {f(deg(z6b))}°)", pol(z6a * z6b)),
            ("4", "Rectangular", "Rec", "", rect(z6a * z6b))],
           space=1.0, short=f"{pol(z6a * z6b)} = {rect(z6a * z6b)}")
divs = [((17, 45), (22, 70)), ((96, -30), (41, -57)), ((84, -64), (19, 120))]
rows = [(chr(97 + k), f"{A[0]}∠{A[1]}° ÷ {B[0]}∠{B[1]}°", "(M~1~/M~2~)∠(θ~1~ − θ~2~)",
         f"({A[0]} ÷ {B[0]})∠({A[1]}° − ({B[1]}°))", pol(P(*A) / P(*B), 4)) for k, (A, B) in enumerate(divs)]
ws.problem("Divide: (a) 17∠45° ÷ 22∠70° (b) 96∠−30° ÷ 41∠−57° (c) 84∠−64° ÷ 19∠120°", rows,
           space=0.9, short="; ".join(r[-1] for r in rows))
n8, d8 = complex(-10, 20), complex(2, -1)
ws.problem("Divide (−10 + j20) ÷ (2 − j1). Watch the quadrant of the numerator.",
           [("1", "Numerator polar", "Q II: tan⁻¹ + 180°", "Pol(−10, 20)", pol(n8)),
            ("2", "Denominator polar", "Q IV", "Pol(2, −1)", pol(d8)),
            ("3", "Divide", "M~1~/M~2~ ∠ θ~1~ − θ~2~", f"{f(abs(n8))}/{f(abs(d8))} ∠ ({f(deg(n8))}° − ({f(deg(d8))}°))", pol(n8 / d8)),
            ("4", "Rectangular", "Rec", "", rect(n8 / d8))],
           space=1.0, short=f"{pol(n8 / d8)} = {rect(n8 / d8)}")
Z9 = complex(30, 40); I9 = 240 / Z9
ws.problem("A load with Z = 30 + j40 Ω is connected to 240∠0° V. Find Z in polar form, the current (polar), the PF, and whether it leads or lags.",
           [("1", "Z polar", "Pol(30, 40)", "", pol(Z9)),
            ("2", "Current", "I = E ÷ Z", f"240∠0° ÷ {pol(Z9)}", pol(I9)),
            ("3", "PF", "cos θ", f"cos {f(deg(Z9))}°", f"{f(math.cos(cmath.phase(Z9)) * 100, 0)} % lag")],
           space=0.9, short=f"{pol(Z9)} Ω; {pol(I9)} A; 60% lagging")
Z10 = complex(12, 16) + complex(8, -31)
ws.problem("Two impedances in series: Z~1~ = 12 + j16 Ω and Z~2~ = 8 − j31 Ω. Find Z~T~ in both forms. Is the circuit inductive or capacitive?",
           [("1", "Add", "(R~1~ + R~2~) + j(X~1~ + X~2~)", "(12 + 8) + j(16 − 31)", rect(Z10)),
            ("2", "Polar", "Pol(20, −15)", "", pol(Z10))],
           space=0.8, short=f"{rect(Z10)} = {pol(Z10)} Ω; capacitive (negative angle)")
ws.problem("Without a calculator, write in polar form: (a) 0 + j15 (b) 0 − j8 (c) −20 + j0 (d) 7 + j0",
           "(a) **15∠90°** (b) **8∠−90°** (c) **20∠180°** (d) **7∠0°**. A number on an axis points straight along that axis.",
           space=0.6, short="15∠90°; 8∠−90°; 20∠180°; 7∠0°")
ws.problem("A student converts −25 − j5 and writes 25.50∠11.31°. What went wrong, and what is the correct answer?",
           f"The student used tan⁻¹(−5 ÷ −25) = tan⁻¹(0.2) = 11.31° and did not correct for the quadrant. The point (−25, −5) is in **quadrant III**, so θ = 11.31° − 180° = **−168.69°** (or 191.31°). Correct answer: **{pol(complex(-25, -5))}**.",
           space=0.6, short=pol(complex(-25, -5)))

ws.section_problems("Give angles between −180° and +180°. Calculator in DEG mode. Round magnitudes to 2 decimals (4 for small numbers).")
ws.section_answers()
ws.write()
