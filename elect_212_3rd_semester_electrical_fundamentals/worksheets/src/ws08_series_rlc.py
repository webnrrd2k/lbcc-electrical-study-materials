"""Worksheet 08 — Series RLC circuits and series resonance."""
import math

import matplotlib.pyplot as plt
import numpy as np

import figs
from figs import BLUE, RED, GREEN, ORANGE
from wslib import Worksheet, f, g, eng, series_solve, short_series, PI

ws = Worksheet(8, "series_rlc_resonance", "Series RLC Circuits and Resonance", [
    ("Course week", "Week 5 (9/28): Series RLC circuits; Week 6: Series RLC Lab Experiment No. 9"),
    ("Read", "Delmar Unit 23 (Resistive-Inductive-Capacitive Series Circuits)"),
    ("Homework / test", "212 Series RLC Practice Problems No. 8; Test No. 1 (RLC Series Circuits)"),
    ("You should be able to", "Solve a series R-L-C circuit; recognize when it is inductive or capacitive; find the resonant frequency; and explain why E~L~ and E~C~ can exceed the supply voltage."),
])

figs.series_circuit("08_circuit.png", [("R", "R"), ("L", "X$_L$"), ("C", "X$_C$")], src="E$_T$", w=6.0)
figs.phasors("08_phasor.png", [(complex(0.95, 0), "I", "k"), (complex(0.5, 0), "E$_R$", RED), (complex(0, 0.85), "E$_L$", BLUE),
                               (complex(0, -0.45), "E$_C$", ORANGE), (complex(0.5, 0.4), "E$_T$", GREEN)],
             title="E_L and E_C point in opposite directions".replace("E_L", "E$_L$").replace("E_C", "E$_C$"), size=3.4)
fig, ax = plt.subplots(figsize=(6.4, 2.7))
fr = np.linspace(20, 200, 600)
L, C = 0.1, 70.36e-6
for R, c in [(5, RED), (15, BLUE), (40, GREEN)]:
    Z = np.sqrt(R ** 2 + (2 * PI * fr * L - 1 / (2 * PI * fr * C)) ** 2)
    ax.plot(fr, 120 / Z, c=c, lw=2, label=f"R = {R} Ω")
ax.axvline(60, c="k", ls=":", lw=1)
ax.set_xlabel("frequency (Hz)"); ax.set_ylabel("current (A)"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
ax.set_title("Series resonance at 60 Hz (L = 0.1 H, C = 70.4 µF, 120 V): smaller R → sharper peak", fontsize=10)
figs.save(fig, "08_resonance.png")

ws.h(1, "1. The Main Idea")
ws.md("""
In a series RLC circuit, one current flows through all three parts. The inductor's voltage **leads** that current by 90° and the capacitor's voltage **lags** it by 90°, so **E~L~ and E~C~ point in exactly opposite directions and partly cancel.** Only their *difference* adds to the resistor voltage:
""")
ws.eq("X = X<sub>L</sub> − X<sub>C</sub> &nbsp;&nbsp;&nbsp; Z = √(R<sup>2</sup> + (X<sub>L</sub> − X<sub>C</sub>)<sup>2</sup>) &nbsp;&nbsp;&nbsp; E<sub>T</sub> = √(E<sub>R</sub><sup>2</sup> + (E<sub>L</sub> − E<sub>C</sub>)<sup>2</sup>)")
ws.figs([("08_circuit.png", "Series RLC circuit", 52), ("08_phasor.png", "Phasors (X~L~ > X~C~ shown)", 30)])
ws.md("""
* If **X~L~ > X~C~**, the circuit is **inductive** (net lagging).
* If **X~C~ > X~L~**, the circuit is **capacitive** (net leading).
* If **X~L~ = X~C~**, the reactances cancel completely. This is **resonance**: Z = R, current is at its maximum, and PF = 1.
""")

ws.h(1, "2. The Math")
ws.md("""
| Quantity | Formula(s) |
|---|---|
| Net reactance | X = X~L~ − X~C~ (positive: inductive; negative: capacitive) |
| Impedance | Z = √(R^2^ + X^2^); rectangular Z = R + j(X~L~ − X~C~) |
| Current | I = E~T~ ÷ Z (same in R, L, and C) |
| Voltages | E~R~ = IR; E~L~ = IX~L~; E~C~ = IX~C~; E~T~ = √(E~R~^2^ + (E~L~ − E~C~)^2^) |
| PF and angle | PF = R ÷ Z; θ = tan^−1^(X ÷ R) |
| Powers | W = I^2^R; VARs~L~ = I^2^X~L~; VARs~C~ = I^2^X~C~; net VARs = VARs~L~ − VARs~C~; VA = E~T~I |
| **Resonant frequency** | **f~r~ = 1 ÷ (2π√(LC))** |
| Quality factor (series) | Q = X~L~ ÷ R (at f~r~); voltage across L or C at resonance = Q × E~T~ |
| Bandwidth | BW = f~r~ ÷ Q (between the half-power points) |
""")
ws.h(1, "3. Going Deeper")
ws.md("""
**Voltage magnification.** At or near resonance, Z can be tiny (just R), so the current can be large. The capacitor and inductor each still have large reactances, so E~L~ = I × X~L~ and E~C~ = I × X~C~ can each be **many times the supply voltage**, even though they cancel each other in the total. With a Q of 10, a 120 V supply can put 1,200 V across the capacitor. This surprises people the first time they measure it, and it is a real hazard.
""")
ws.fig("08_resonance.png", "Current vs. frequency for a series RLC circuit. The peak is at f_r; R sets how sharp it is.".replace("f_r", "f~r~"), 72)
ws.md("""
**Why it matters in the field.** Power systems are usually *not* meant to be near resonance at 60 Hz. However:

* **Harmonics** (multiples of 60 Hz from VFDs and electronics) can hit the resonant frequency formed by PF-correction capacitors and transformer or line inductance. The result is large harmonic currents, blown capacitor fuses, and overheated transformers.
* **Ferroresonance:** a lightly loaded transformer fed through cable capacitance, with one phase open (a single blown fuse or single-pole switching), can produce erratic overvoltages of 2–5× normal.
* **Useful resonance:** tuned harmonic filters, radio tuning, and induction heaters are designed to operate at resonance.
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* The circuit's character can **change with frequency**. Below f~r~, X~C~ > X~L~ (capacitive). Above f~r~, X~L~ > X~C~ (inductive).
* Series RLC is **lowest impedance** at resonance. Parallel LC is **highest impedance** at resonance (Worksheet 10).
* Because the reactances subtract, the net reactance can be smaller than either X~L~ or X~C~ alone, so adding a capacitor in series with an inductive load can *increase* the current.
""")

ws.h(1, "5. Worked Examples")
rows, v = series_solve(120, 30, 80, 40)
ws.calc(rows, title="Example A — E~T~ = 120 V, R = 30 Ω, X~L~ = 80 Ω, X~C~ = 40 Ω",
        note=f"Check: √(72² + (192 − 96)²) = 120 V ✓. Notice E~L~ = 192 V is GREATER than the 120 V supply.")
L, C = 0.2, 35e-6
fr = 1 / (2 * PI * math.sqrt(L * C))
XLr = 2 * PI * fr * L
R = 10
Q = XLr / R
ws.calc([
    ("1", "Resonant frequency", "f~r~ = 1 ÷ (2π√(LC))", "1 ÷ (2π√(0.2 × 35 µF))", f"{f(fr)} Hz"),
    ("2", "X~L~ at f~r~", "X~L~ = 2πf~r~L", f"2π × {f(fr)} × 0.2", f"{f(XLr)} Ω"),
    ("3", "X~C~ at f~r~", "X~C~ = 1 ÷ (2πf~r~C)", "", f"{f(XLr)} Ω (equal)"),
    ("4", "Current at resonance", "I = E ÷ R", "120 V ÷ 10 Ω", "12.00 A"),
    ("5", "Q", "Q = X~L~ ÷ R", f"{f(XLr)} ÷ 10", f"{f(Q, 2)}"),
    ("6", "Voltage on C (and L)", "E~C~ = I × X~C~ = Q × E~T~", f"12 × {f(XLr)}", f"{f(12 * XLr, 0)} V"),
    ("7", "Bandwidth", "BW = f~r~ ÷ Q", f"{f(fr)} ÷ {f(Q, 2)}", f"{f(fr / Q)} Hz"),
], title="Example B — Resonance: L = 0.2 H, C = 35 µF, R = 10 Ω, 120 V supply",
   note="A 120 V supply puts about 907 V across the capacitor. The capacitor must be rated for that.")
rows, v = series_solve(240, 20, 25, 60)
ws.calc(rows, title="Example C — Capacitive case: 240 V, R = 20 Ω, X~L~ = 25 Ω, X~C~ = 60 Ω")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Voltage magnification near resonance", """
* E~L~ and E~C~ can greatly exceed the supply. Meters, capacitors, and insulation can be overstressed even on a "120 V" bench circuit. Set the meter to its highest range first and wear eye protection: an overvoltaged capacitor can rupture.
* **Harmonic resonance** between PF-correction capacitors and the system can overheat transformers and blow capacitor fuses. Before adding capacitors to a plant with VFDs, do a harmonic study or use **detuned (filtered) capacitor banks**.
* **Ferroresonance:** single-phasing a lightly loaded transformer fed by long cable can create damaging overvoltages. Utilities use gang-operated (three-pole) switching and load the transformer when energizing.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* If X~L~ = X~C~ exactly, Z = R, θ = 0°, and PF = 1, even though large reactive voltages are present inside the circuit.
* Real inductors have resistance. The coil's R adds to the circuit R and limits the resonant current and Q.
* Iron-core inductors change L with current, which shifts f~r~ (the root cause of ferroresonance's erratic behavior).
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* Adding X~L~ + X~C~. They **subtract**.
* Taking (X~C~ − X~L~)^2^ versus (X~L~ − X~C~)^2^: the square is the same either way, but you must still note which is larger to state leading or lagging.
* Thinking no component voltage can exceed the supply. In RLC circuits **E~L~ or E~C~ often does**.
* Using f~r~ = 1/(2πLC) and forgetting the square root.
* Treating VARs~L~ and VARs~C~ as additive. Net VARs = difference.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* KVL still works phasorially: E~T~ = E~R~ + jE~L~ − jE~C~.
* At resonance, VARs~L~ = VARs~C~: the inductor and capacitor trade energy with each other, and the source supplies only watts.
* Bandwidth and Q describe how *selective* the circuit is. A high-Q circuit responds sharply to frequencies near f~r~ only.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **IEEE 519:** harmonic limits at the point of common coupling. It is the reason harmonic resonance studies are done.
* **IEEE 18 and NEC Article 460:** capacitor ratings (capacitors are typically allowed 110% rms voltage and 135% kvar) and installation.
* **IEEE 1531:** application and specification of harmonic filters (tuned series LC branches).
* **Vendor practice:** capacitor bank makers (Eaton, ABB, Schneider) offer *detuned* banks with series reactors tuned near the 4.2th–4.7th harmonic (about 250–280 Hz), below the 5th, so the bank cannot resonate at a harmonic present in the system.
""")

cases = [(120, 40, 70, 40), (208, 15, 20, 45), (240, 50, 120, 120), (480, 25, 60, 20)]
for E, R, XL, XC in cases:
    rows, v = series_solve(E, R, XL, XC)
    ws.problem(f"E~T~ = {E} V, R = {R} Ω, X~L~ = {XL} Ω, X~C~ = {XC} Ω. Find Z, I, E~R~, E~L~, E~C~, PF, θ (lead or lag), VA, W, and net VARs.",
               rows, space=1.6, short=short_series(v, True, True) + (" (lag)" if XL > XC else " (lead)" if XC > XL else " (resonance)"))
fr5 = 1 / (2 * PI * math.sqrt(0.05 * 20e-6))
ws.problem("Find the resonant frequency of L = 50 mH and C = 20 µF. What is X~L~ (= X~C~) at that frequency?",
           [("1", "f~r~", "1 ÷ (2π√(LC))", "1 ÷ (2π√(0.05 × 20 × 10⁻⁶))", f"{f(fr5)} Hz"),
            ("2", "X~L~", "2πf~r~L", f"2π × {f(fr5)} × 0.05", f"{f(2 * PI * fr5 * 0.05)} Ω")],
           space=0.9, short=f"{f(fr5)} Hz; {f(2 * PI * fr5 * 0.05)} Ω")
Cr = 1 / ((2 * PI * 60) ** 2 * 0.25)
ws.problem("What capacitance will resonate with a 0.25 H inductor at 60 Hz?",
           [("1", "C", "C = 1 ÷ ((2πf)² × L)", "1 ÷ ((376.99)² × 0.25)", f"{f(Cr * 1e6)} µF")],
           space=0.7, short=f"{f(Cr * 1e6)} µF")
XL7 = 2 * PI * 60 * 0.4; XC7 = 1 / (2 * PI * 60 * 17.6e-6)
rows, v = series_solve(120, 5, XL7, XC7)
ws.problem("A 120 V, 60 Hz series circuit has R = 5 Ω, L = 0.4 H, and C = 17.6 µF. Find X~L~, X~C~, Z, I, and E~C~. Comment on the result.",
           [("0a", "X~L~", "2πfL", "2π × 60 × 0.4", f"{f(XL7)} Ω"), ("0b", "X~C~", "1 ÷ (2πfC)", "1 ÷ (2π × 60 × 17.6 µF)", f"{f(XC7)} Ω")]
           + rows[:5],
           space=1.3, short=f"Z = {f(v['Z'])} Ω, I = {f(v['I'], 2)} A, E~C~ = {f(v['EC'], 0)} V: near resonance, so E~C~ is about {f(v['EC'] / 120, 0)}× the supply")
ws.problem("A series RLC circuit is resonant at 400 Hz. Is it inductive or capacitive at (a) 60 Hz and (b) 1 kHz? Explain.",
           "(a) **Capacitive.** Below f~r~, X~C~ is larger (X~C~ rises as f falls) and X~L~ is smaller. (b) **Inductive.** Above f~r~, X~L~ dominates.",
           space=0.6, short="capacitive; inductive")
ws.problem("A series resonant circuit has f~r~ = 1,000 Hz, R = 8 Ω, and X~L~ = 200 Ω at f~r~. Find Q, the bandwidth, and the capacitor voltage if E~T~ = 5 V.",
           [("1", "Q", "X~L~ ÷ R", "200 ÷ 8", "25"),
            ("2", "BW", "f~r~ ÷ Q", "1000 ÷ 25", "40 Hz"),
            ("3", "E~C~", "Q × E~T~", "25 × 5 V", "125 V")],
           space=0.8, short="25; 40 Hz; 125 V")
ws.problem("A plant adds a large fixed capacitor bank for PF correction. Soon after, capacitor fuses blow repeatedly and a transformer runs hot, though the plant's kW is unchanged. The plant has many VFDs. What is the likely cause, and what is the fix?",
           "**Harmonic resonance.** The capacitor bank and the system (transformer) inductance form a resonant circuit near one of the harmonics the VFDs produce (often the 5th or 7th). That harmonic current is magnified, overloading the capacitors and the transformer. **Fix:** replace the bank with a **detuned** bank (series reactors), or install a tuned harmonic filter or active filter after a harmonic study per IEEE 519.",
           space=0.6, short="Harmonic resonance; detuned bank or filter")

ws.section_problems()
ws.section_answers()
ws.write()
