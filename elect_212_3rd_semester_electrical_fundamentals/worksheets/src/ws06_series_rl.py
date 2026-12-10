"""Worksheet 06 — Series RL circuits."""
import math

import figs
from figs import BLUE, RED, GREEN
from wslib import Worksheet, f, g, n, eng, series_solve, short_series, PI

ws = Worksheet(6, "series_rl_circuits", "Series RL Circuits", [
    ("Course week", "Week 4 (9/21): Series RL circuits"),
    ("Read", "Delmar Unit 17 (Resistive-Inductive Series Circuits)"),
    ("Homework", "212 Series RL Practice Problems No. 6"),
    ("You should be able to", "Solve a series R-L circuit completely (Z, I, E~R~, E~L~, PF, θ, VA, W, VARs); draw its impedance, voltage, and power triangles; and find a coil's R and L from measurements."),
])

# ---------------------------------------------------------------- figures
figs.series_circuit("06_circuit.png", [("R", "R"), ("L", "X$_L$")], src="E$_T$", w=4.4)
figs.right_triangle("06_imp.png", 12, 9, ("R = 12 Ω", "X$_L$ = 9 Ω", "Z = 15 Ω"), title="Impedance triangle", size=(3.6, 2.5))
figs.right_triangle("06_volt.png", 96, 72, ("E$_R$ = 96 V", "E$_L$ = 72 V", "E$_T$ = 120 V"), title="Voltage triangle", color=RED, size=(3.6, 2.5))
figs.right_triangle("06_pow.png", 768, 576, ("W = 768", "VARs = 576", "VA = 960"), title="Power triangle", color=GREEN, size=(3.6, 2.5))
figs.phasors("06_phasor.png", [(complex(0.95, 0), "I (ref.)", "k"),
                               (complex(0.64, 0), "E$_R$", RED), (complex(0, 0.48), "E$_L$", BLUE),
                               (complex(0.64, 0.48), "E$_T$", GREEN)], title="Phasors: current is the reference", size=3.3)

# ---------------------------------------------------------------- content
ws.h(1, "1. The Main Idea")
ws.md("""
Put a resistor and an inductor in series and **the same current flows through both**. That current is the reference: it is the one thing the two parts share. Each part then develops its own voltage:

* the voltage across **R** (E~R~ = I × R) is **in phase** with the current;
* the voltage across **L** (E~L~ = I × X~L~) **leads** the current by **90°**.

Because these two voltages are 90° apart, **they add like the two legs of a right triangle**, not like ordinary numbers. The same is true of the oppositions: R and X~L~ combine into the **impedance, Z**, the hypotenuse of the **impedance triangle**.
""")
ws.figs([("06_circuit.png", "Series RL circuit", 44), ("06_phasor.png", "Phasor diagram", 30)])
ws.eq("Z = √(R<sup>2</sup> + X<sub>L</sub><sup>2</sup>) &nbsp;&nbsp;&nbsp; E<sub>T</sub> = √(E<sub>R</sub><sup>2</sup> + E<sub>L</sub><sup>2</sup>) &nbsp;&nbsp;&nbsp; Z = R + jX<sub>L</sub>")

ws.h(1, "2. The Math")
ws.figs([("06_imp.png", "", 31), ("06_volt.png", "", 31), ("06_pow.png", "", 31)])
ws.md("""
All three triangles are the **same shape** (same angle θ). Multiply every side of the impedance triangle by I and you get the voltage triangle. Multiply again by I and you get the power triangle.

| Quantity | Formula(s) |
|---|---|
| Inductive reactance | X~L~ = 2πfL |
| Impedance | Z = √(R^2^ + X~L~^2^) = E~T~ ÷ I; polar: Z∠θ with θ = tan^−1^(X~L~ ÷ R) |
| Current (same everywhere) | I = E~T~ ÷ Z |
| Voltage drops | E~R~ = I × R; E~L~ = I × X~L~; E~T~ = √(E~R~^2^ + E~L~^2^) |
| Power factor | PF = R ÷ Z = E~R~ ÷ E~T~ = W ÷ VA = cos θ |
| Phase angle | θ = cos^−1^(PF) = tan^−1^(X~L~ ÷ R): current **lags** E~T~ by θ (0° < θ < 90°) |
| Powers | VA = E~T~ × I; W = I^2^R = E~R~ × I; VARs = I^2^X~L~ = E~L~ × I |
| Inductance | L = X~L~ ÷ (2πf) |
""")

ws.h(1, "3. Going Deeper")
ws.md("""
**Voltmeter readings "don't add up," and that is correct.** In a lab you might measure E~R~ = 96 V and E~L~ = 72 V on a 120 V supply. That is 168 V of drops on a 120 V source. Nothing is wrong: the two drops peak at different instants, so at no moment do they add to 168 V. Their *phasor* sum is √(96^2^ + 72^2^) = 120 V. KVL still holds, but phasorially.

**Every real coil is a series RL circuit.** A motor winding, a contactor coil, a transformer primary, and a long feeder (NEC Chapter 9 Table 9 lists both R and X~L~ for conductors) all have resistance in series with inductance. To find a coil's two parts: measure its DC resistance with an ohmmeter (that is R). Measure its AC voltage and current (E ÷ I = Z). Then X~L~ = √(Z^2^ − R^2^) and L = X~L~ ÷ 2πf. This is the method used in the lab.

**Frequency moves the angle.** Raising f raises X~L~, which makes Z larger, I smaller, θ larger (more lagging), and PF lower. At DC, θ = 0° and the circuit is just R. At very high frequency θ approaches 90°.
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* The **current** is the reference phasor in a series circuit (it is common to all parts). In a parallel circuit the **voltage** is the reference (Worksheet 09).
* In a series RL circuit the **larger** of R or X~L~ takes the **larger** voltage and "wins" the angle. If X~L~ > R, then θ > 45°.
* PF can be found from **any** of the three triangles: R/Z, E~R~/E~T~, or W/VA. Use whichever values you have.
* **Q of a coil** = X~L~ ÷ R. A high-Q coil (Q ≥ 10) is nearly pure inductance (θ ≈ 84° or more).
""")

ws.h(1, "5. Worked Examples")
rows, v = series_solve(120, 12, 9)
ws.calc(rows, title="Example A — E_T = 120 V, R = 12 Ω, X_L = 9 Ω (homework format)".replace("E_T", "E~T~").replace("X_L", "X~L~"),
        note="Check: √(96² + 72²) = 120 V ✓  and  √(768² + 576²) = 960 VA ✓")
Et, I, Rdc = 120, 2.5, 18.0
Z = Et / I; XL = math.sqrt(Z ** 2 - Rdc ** 2); L = XL / (2 * PI * 60)
ws.calc([
    ("1", "Impedance", "Z = E ÷ I", "120 V ÷ 2.5 A", f"{f(Z)} Ω"),
    ("2", "Resistance", "measured with ohmmeter", "", f"{f(Rdc)} Ω"),
    ("3", "Inductive reactance", "X~L~ = √(Z² − R²)", f"√({g(Z)}² − {g(Rdc)}²)", f"{f(XL)} Ω"),
    ("4", "Inductance", "L = X~L~ ÷ (2πf)", f"{f(XL)} ÷ (2π × 60)", f"{f(L * 1000, 1)} mH"),
    ("5", "Power factor", "PF = R ÷ Z", f"{g(Rdc)} ÷ {g(Z)}", f"{f(Rdc / Z * 100, 1)} %"),
    ("6", "True power", "W = I²R", f"2.5² × {g(Rdc)}", f"{f(I ** 2 * Rdc, 1)} W"),
], title="Example B — Finding a coil's R and L: 120 V, 60 Hz gives 2.5 A; the ohmmeter reads 18 Ω")
ER, ET = 80, 120
EL = math.sqrt(ET ** 2 - ER ** 2)
ws.calc([
    ("1", "Voltage across L", "E~L~ = √(E~T~² − E~R~²)", "√(120² − 80²)", f"{f(EL)} V"),
    ("2", "Power factor", "PF = E~R~ ÷ E~T~", "80 ÷ 120", f"{f(ER / ET * 100, 2)} %"),
    ("3", "Phase angle", "θ = cos⁻¹(PF)", f"cos⁻¹(0.6667)", f"{f(math.degrees(math.acos(ER / ET)))}°"),
], title="Example C — Only the supply (120 V) and resistor (80 V) voltages are known")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Hazards specific to RL circuits", """
* **Opening the circuit** produces inductive kick (Worksheet 02). Never open-circuit a coil you are holding the leads of, and use contacts rated for inductive loads.
* **Energized measurements:** the voltage-and-current method of finding Z requires live readings. Use CAT-rated leads, keep one hand away, and follow NFPA 70E Article 130.
* **Locked-rotor current:** a motor winding is an RL circuit whose effective impedance is very low at standstill. Starting current is typically 6–8× full-load current (the NEC code letter, 430.7(B)), which heats conductors and causes voltage dips.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **Iron-core coils are not constant-L.** The measured Z depends on the voltage applied (saturation), so test at rated voltage.
* **AC resistance > DC resistance.** Skin effect and core losses make the "R" in the AC triangle larger than the ohmmeter reading. That is why the measured power is often higher than I^2^R~dc~ predicts.
* With **zero resistance** the circuit is purely inductive (θ = 90°). With **zero inductance** it is purely resistive (θ = 0°). Every real RL circuit lies between the two.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* **Z = R + X~L~** (arithmetic). Wrong. Z = √(R^2^ + X~L~^2^).
* **E~T~ = E~R~ + E~L~** (arithmetic). Wrong. Use the Pythagorean theorem.
* **PF = X~L~ ÷ Z**. That is sin θ. PF = **R ÷ Z** (cos θ).
* Using kΩ with A, or Ω with mA. Homework No. 6 uses kΩ and gives mA answers. Keep the units consistent.
* Calling the angle "leading." In an RL circuit the current **lags**.
* Rounding Z before dividing. Keep the full value in memory.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* **True power is consumed only in R.** W = I^2^R or E~R~ × I. Never W = E~T~ × I (that is VA).
* The current through the resistor, the inductor, and the source is **one** current. Homework tables ask for I~R~, I~L~, and I~total~: they are all the same number.
* In a series circuit the **voltage-divider rule** works with impedances in phasor form: E~L~ = E~T~ × X~L~ ÷ Z (magnitudes).
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC Chapter 9, Table 9:** R and X~L~ per 1,000 ft for conductors in PVC, aluminum, and steel raceway. A feeder *is* a series RL circuit. **Note 2** gives the effective Z for voltage drop: Z~e~ = R × PF + X~L~ × sin(cos^−1^ PF).
* **NEC 430.7(B) and Table 430.7(B):** locked-rotor kVA code letters for motors (the RL starting impedance).
* **NEC 210.19(A) and 215.2(A) Informational Notes:** 3% / 5% voltage-drop recommendations.
* **Vendor data:** contactor coil data sheets list sealed and inrush VA. Inrush VA can be 6–10× sealed VA because the coil's X~L~ is low until the armature closes (the air gap lowers L). Size control transformers on **inrush** VA (Worksheet 18).
""")

# ---------------------------------------------------------------- problems
cases = [(20, 10e3, 6.5e3), (45, 2.7e3, 1.4e3), (25, 3.3e3, 2.5e3), (240, 12, 8), (208, 16, 30)]
for E, R, X in cases:
    rows, v = series_solve(E, R, X)
    Rs = f"{n(R / 1000)} kΩ" if R >= 1000 else f"{n(R)} Ω"
    Xs = f"{n(X / 1000)} kΩ" if X >= 1000 else f"{n(X)} Ω"
    ws.problem(f"E~T~ = {n(E)} V, R = {Rs}, X~L~ = {Xs}. Find Z, PF, θ, I~R~, I~L~, I~T~, E~R~, E~L~, VA, W, and VARs.",
               rows, space=1.6, short=short_series(v))
XL6 = 2 * PI * 60 * 0.15
rows, v = series_solve(120, 40, XL6)
ws.problem("A 40 Ω resistor is in series with a 150 mH inductor on 120 V, 60 Hz. Find X~L~, Z, I, E~R~, E~L~, PF, and W.",
           [("0", "Inductive reactance", "X~L~ = 2πfL", "2π × 60 × 0.15", f"{f(XL6)} Ω")] + rows[:6] + [rows[7]],
           space=1.4, short=f"X~L~ = {f(XL6)} Ω; " + short_series(v))
Z7 = 240 / 6; R7 = 22
XL7 = math.sqrt(Z7 ** 2 - R7 ** 2)
ws.problem("A coil draws 6 A from 240 V, 60 Hz. Its DC resistance is 22 Ω. Find Z, X~L~, L, PF, and true power.",
           [("1", "Impedance", "Z = E ÷ I", "240 ÷ 6", f"{f(Z7)} Ω"),
            ("2", "Reactance", "X~L~ = √(Z² − R²)", f"√(40² − 22²)", f"{f(XL7)} Ω"),
            ("3", "Inductance", "L = X~L~ ÷ 2πf", f"{f(XL7)} ÷ 376.99", f"{f(XL7 / (2 * PI * 60) * 1000, 1)} mH"),
            ("4", "PF", "R ÷ Z", "22 ÷ 40", "55.00 %"),
            ("5", "True power", "W = I²R", "6² × 22", "792 W")],
           space=1.1, short=f"40 Ω, {f(XL7)} Ω, {f(XL7 / (2 * PI * 60) * 1000, 1)} mH, 55%, 792 W")
ws.problem("In a series RL circuit, E~T~ = 208 V and the voltage across the resistor is 150 V. Find E~L~, PF, and θ.",
           [("1", "E~L~", "√(E~T~² − E~R~²)", "√(208² − 150²)", f"{f(math.sqrt(208 ** 2 - 150 ** 2))} V"),
            ("2", "PF", "E~R~ ÷ E~T~", "150 ÷ 208", f"{f(150 / 208 * 100, 2)} %"),
            ("3", "θ", "cos⁻¹ PF", "", f"{f(math.degrees(math.acos(150 / 208)))}°")],
           space=0.9, short=f"{f(math.sqrt(208 ** 2 - 150 ** 2))} V, {f(150 / 208 * 100, 2)}%, {f(math.degrees(math.acos(150 / 208)))}°")
th9 = 30
Z9 = 50
ws.problem("A series RL circuit has Z = 50 Ω at an angle of 30°. Find R and X~L~. Write Z in rectangular form.",
           [("1", "R", "R = Z cos θ", "50 × cos 30°", f"{f(Z9 * math.cos(math.radians(30)))} Ω"),
            ("2", "X~L~", "X~L~ = Z sin θ", "50 × sin 30°", "25.00 Ω"),
            ("3", "Rectangular", "R + jX~L~", "", f"{f(Z9 * math.cos(math.radians(30)))} + j25.00 Ω")],
           space=0.9, short=f"R = {f(Z9 * math.cos(math.radians(30)))} Ω, X~L~ = 25 Ω")
r60, v60 = series_solve(120, 30, 40)
v120 = series_solve(120, 30, 80)[1]
ws.problem("A circuit with R = 30 Ω and L chosen so that X~L~ = 40 Ω at 60 Hz is moved to a 120 Hz supply (same 120 V). Compare Z, I, and PF at the two frequencies.",
           [("1", "Z at 60 Hz", "√(30² + 40²)", "", f"{f(v60['Z'])} Ω"),
            ("2", "I and PF at 60 Hz", "E ÷ Z; R ÷ Z", "120 ÷ 50; 30 ÷ 50", f"{f(v60['I'], 3)} A; 60.00 %"),
            ("3", "X~L~ at 120 Hz", "doubles", "2 × 40", "80 Ω"),
            ("4", "Z at 120 Hz", "√(30² + 80²)", "", f"{f(v120['Z'])} Ω"),
            ("5", "I and PF at 120 Hz", "E ÷ Z; R ÷ Z", f"120 ÷ {f(v120['Z'])}; 30 ÷ {f(v120['Z'])}", f"{f(v120['I'], 3)} A; {f(v120['PF'] * 100, 2)} %")],
           space=1.1, short=f"50 Ω/2.4 A/60% → {f(v120['Z'])} Ω/{f(v120['I'], 3)} A/{f(v120['PF'] * 100, 1)}%")
R11, X11 = 0.12, 0.055
pf = 0.85
Ze = R11 * pf + X11 * math.sin(math.acos(pf))
Lft, I11 = 200, 150
VD = 2 * I11 * Ze * Lft / 1000
ws.problem("A 240 V single-phase feeder of 1/0 copper in steel conduit runs 200 ft one way and carries 150 A at 0.85 PF. Table 9 gives R = 0.12 Ω and X~L~ = 0.055 Ω per 1,000 ft. Using Note 2 (Z~e~ = R cos θ + X~L~ sin θ), find Z~e~, the voltage drop, and the percent drop.",
           [("1", "sin θ", "sin(cos⁻¹ 0.85)", "", f"{f(math.sin(math.acos(pf)), 4)}"),
            ("2", "Effective Z", "Z~e~ = R cos θ + X~L~ sin θ", f"0.12 × 0.85 + 0.055 × {f(math.sin(math.acos(pf)), 4)}", f"{f(Ze, 4)} Ω/kft"),
            ("3", "Voltage drop", "VD = 2 × I × Z~e~ × L ÷ 1000", f"2 × 150 × {f(Ze, 4)} × 200 ÷ 1000", f"{f(VD)} V"),
            ("4", "Percent", "VD ÷ E × 100", f"{f(VD)} ÷ 240 × 100", f"{f(VD / 240 * 100)} %")],
           space=1.1, short=f"{f(Ze, 4)} Ω/kft; {f(VD)} V; {f(VD / 240 * 100)}%")
ws.problem("A student measures E~R~ = 60 V and E~L~ = 80 V in a series RL circuit and concludes the supply must be 140 V. The supply meter reads 100 V. Who is right? Explain.",
           "The **supply meter (100 V)** is right. E~R~ and E~L~ are 90° apart, so E~T~ = √(60^2^ + 80^2^) = **100 V**. Adding them arithmetically (140 V) ignores the phase difference.",
           space=0.6, short="100 V (phasor sum)")

ws.section_problems("For each circuit find every value the homework asks for. Show the impedance triangle.")
ws.section_answers()
ws.write()
