"""Worksheet 07 — Series RC circuits."""
import math

import figs
from figs import BLUE, RED, GREEN
from wslib import Worksheet, f, g, n, eng, series_solve, short_series, PI

ws = Worksheet(7, "series_rc_circuits", "Series RC Circuits", [
    ("Course week", "Week 5 (9/28): Series RC circuits"),
    ("Read", "Delmar Unit 21 (Resistive-Capacitive Series Circuits)"),
    ("Homework", "212 Series RC Practice Problems No. 7"),
    ("You should be able to", "Solve a series R-C circuit completely; draw its triangles (pointing down); explain why current leads; and apply RC circuits (snubbers, filters, capacitive dividers)."),
])

def xc(fq, C):
    return 1 / (2 * PI * fq * C)

figs.series_circuit("07_circuit.png", [("R", "R"), ("C", "X$_C$")], src="E$_T$", w=4.4)
figs.right_triangle("07_imp.png", 30, -40, ("R = 30 Ω", "X$_C$ = 40 Ω", "Z = 50 Ω"), title="Impedance triangle", size=(3.4, 2.7))
figs.right_triangle("07_volt.png", 72, -96, ("E$_R$ = 72 V", "E$_C$ = 96 V", "E$_T$ = 120 V"), title="Voltage triangle", color=RED, size=(3.4, 2.7))
figs.right_triangle("07_pow.png", 172.8, -230.4, ("W = 172.8", "VARs = 230.4", "VA = 288"), title="Power triangle", color=GREEN, size=(3.4, 2.7))
figs.phasors("07_phasor.png", [(complex(0.95, 0), "I (ref.)", "k"), (complex(0.42, 0), "E$_R$", RED),
                               (complex(0, -0.56), "E$_C$", BLUE), (complex(0.42, -0.56), "E$_T$", GREEN)],
             title="E_C lags I by 90°".replace("E_C", "E$_C$"), size=3.3)

ws.h(1, "1. The Main Idea")
ws.md("""
A series RC circuit works exactly like the series RL circuit of Worksheet 06, with one change: **the capacitor's voltage lags the current by 90°** instead of leading it. Put another way, the **current leads** the supply voltage, which is why RC circuits have a *leading* power factor.

* E~R~ is in phase with I.
* E~C~ = I × X~C~ is 90° **behind** I, so it is drawn pointing **down** (−j).
* E~T~ is the phasor sum, so the triangles point downward and θ is negative.
""")
ws.figs([("07_circuit.png", "Series RC circuit", 44), ("07_phasor.png", "Phasor diagram", 30)])
ws.eq("Z = √(R<sup>2</sup> + X<sub>C</sub><sup>2</sup>) &nbsp;&nbsp;&nbsp; E<sub>T</sub> = √(E<sub>R</sub><sup>2</sup> + E<sub>C</sub><sup>2</sup>) &nbsp;&nbsp;&nbsp; Z = R − jX<sub>C</sub>")

ws.h(1, "2. The Math")
ws.figs([("07_imp.png", "", 31), ("07_volt.png", "", 31), ("07_pow.png", "", 31)])
ws.md("""
| Quantity | Formula(s) |
|---|---|
| Capacitive reactance | X~C~ = 1 ÷ (2πfC) |
| Impedance | Z = √(R^2^ + X~C~^2^); polar Z∠−θ with θ = tan^−1^(X~C~ ÷ R) |
| Current (same everywhere) | I = E~T~ ÷ Z |
| Voltage drops | E~R~ = I × R; E~C~ = I × X~C~; E~T~ = √(E~R~^2^ + E~C~^2^) |
| Power factor | PF = R ÷ Z = E~R~ ÷ E~T~ = W ÷ VA (**leading**) |
| Powers | VA = E~T~ × I; W = I^2^R; VARs~C~ = I^2^X~C~ = E~C~ × I |
| Capacitance | C = 1 ÷ (2πfX~C~) |
| Time constant (DC) | τ = R × C |
""")

ws.h(1, "3. Going Deeper")
ws.md("""
**Frequency works the opposite way.** Raising f *lowers* X~C~, so Z falls, I rises, θ gets smaller, and PF moves toward 1. At DC the capacitor blocks completely (I = 0 after charging). This frequency dependence is the basis of **filters**. Take the output across C and the circuit passes low frequencies (low-pass). Take it across R and it passes high frequencies (high-pass). The *corner frequency*, where X~C~ = R and θ = 45°, is f~c~ = 1 ÷ (2πRC).

**Where you meet series RC in the field:**

* **RC snubbers** across relay contacts, SCRs, and contactor coils absorb the inductive kick (Worksheet 02).
* **Capacitive voltage dividers** in high-voltage bushings and **CCVTs** (coupling-capacitor voltage transformers) step transmission voltages down for metering and relaying.
* **Capacitive "dropper" power supplies** in cheap LED bulbs and timers use a series capacitor instead of a transformer. They are *not isolated* from the line.
* The **start capacitor of a capacitor-start motor** is in series with the start winding, which makes an R-L-C series circuit (Worksheets 08 and 14).
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* The phase angle of an RC circuit is between 0° and −90°. Current **leads** E~T~ by θ.
* In a series RC circuit the larger of R and X~C~ takes the larger voltage.
* Capacitive VARs are "negative" VARs: on a power triangle they point down, and they cancel inductive VARs.
* The impedance, voltage, and power triangles have the **same angle**, so PF can be found from any of them.
""")

ws.h(1, "5. Worked Examples")
rows, v = series_solve(120, 30, 0, 40)
ws.calc(rows, title="Example A — E~T~ = 120 V, R = 30 Ω, X~C~ = 40 Ω", note="Check: √(72² + 96²) = 120 V ✓")
C = 15e-6; R = 100
X = xc(60, C)
rows, v = series_solve(120, R, 0, X)
ws.calc([("0", "Capacitive reactance", "X~C~ = 1 ÷ (2πfC)", "1 ÷ (2π × 60 × 15 µF)", f"{f(X)} Ω")] + rows,
        title="Example B — 100 Ω in series with 15 µF on 120 V, 60 Hz")
fc = 1 / (2 * PI * 4.7e3 * 0.1e-6)
ws.calc([
    ("1", "Corner frequency", "f~c~ = 1 ÷ (2πRC)", "1 ÷ (2π × 4.7 kΩ × 0.1 µF)", f"{f(fc, 1)} Hz"),
    ("2", "X~C~ at f~c~", "X~C~ = 1 ÷ (2πf~c~C)", "", "4,700 Ω (= R)"),
    ("3", "Output across C at f~c~", "E~C~ = E~in~ × X~C~ ÷ Z", "1 × 4700 ÷ (4700√2)", "0.707 × E~in~"),
], title="Example C — RC low-pass filter: R = 4.7 kΩ, C = 0.1 µF")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Stored charge and non-isolated circuits", """
* After power is removed, the capacitor in an RC circuit discharges only through R. If R is open or large, the capacitor can stay charged for a long time. Discharge it and verify zero before touching (NEC 460.6, NFPA 70E Article 360).
* **Capacitive-dropper supplies** (LED lamps, small timers) connect the low-voltage circuit directly to the line through a capacitor. Every part of the "low-voltage" side can be at line potential.
* An **RC snubber across an open contact** passes a small AC current. A load that "should be off" can show voltage or glow, and you can get a shock from a circuit you believe is open. Verify absence of voltage downstream of the device, not just its OFF position.
""")
ws.box("danger", "Capacitor voltage in series circuits", """
In a series RC circuit E~C~ < E~T~. But once inductance is added (Worksheet 08), E~C~ can far **exceed** the supply voltage. Motor start capacitors see more than line voltage for this reason, which is why a 120 V motor's start capacitor is rated 125–330 VAC or more.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **On DC** (after 5τ), I = 0 and E~C~ = E~T~: the whole supply voltage is across the capacitor and none is across R.
* **Electrolytic and film capacitors have ESR**, so their angle is slightly less than 90°. For most problems, treat them as ideal.
* When R ≫ X~C~ the circuit is almost purely resistive. When X~C~ ≫ R it is almost purely capacitive.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* Adding E~R~ + E~C~ arithmetically, or R + X~C~.
* Calling an RC circuit's PF "lagging." It is **leading**.
* Using the series *resistor* rule on capacitors: the series *capacitance* goes down, while series *X~C~* adds.
* Computing X~C~ with µF left as a whole number (forgetting × 10^−6^).
* Forgetting that X~C~ falls as frequency rises (the opposite of X~L~).
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* The capacitor consumes **no** true power. All watts are in R: W = I^2^R.
* Leakage through **EMI-filter capacitors** (line-to-ground RC networks in electronics) adds up. Many filters on one GFCI-protected circuit can cause nuisance trips, since GFCIs trip at 4–6 mA.
* Doubling C halves X~C~. Doubling f also halves X~C~.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC Article 460:** capacitor discharge (460.6) and conductor sizing (460.8).
* **NEC 210.8 and UL 943:** GFCI protection; Class A GFCIs trip at 4–6 mA of ground-fault (or leakage) current.
* **NFPA 70E Article 360:** capacitor safety.
* **IEEE C93.1:** power-line carrier coupling capacitors and **CCVTs**. **IEEE C57.13:** instrument transformers (including capacitive VTs).
* **Vendor practice:** relay and contactor makers sell RC snubber modules (often 0.1–0.47 µF with 47–220 Ω) to clip transients. The "Quencharc" style networks are common examples.
""")

cases = [(24, 2.2e3, 3.3e3), (120, 15, 20), (240, 8, 6), (50, 1.5e3, 2.7e3)]
for E, R, X in cases:
    rows, v = series_solve(E, R, 0, X)
    Rs = f"{n(R / 1000)} kΩ" if R >= 1000 else f"{n(R)} Ω"
    Xs = f"{n(X / 1000)} kΩ" if X >= 1000 else f"{n(X)} Ω"
    ws.problem(f"E~T~ = {n(E)} V, R = {Rs}, X~C~ = {Xs}. Find Z, PF, θ, I, E~R~, E~C~, VA, W, and VARs.",
               rows, space=1.5, short=short_series(v, has_L=False, has_C=True))
X5 = xc(60, 25e-6)
rows, v = series_solve(208, 75, 0, X5)
ws.problem("A 75 Ω resistor is in series with a 25 µF capacitor on 208 V, 60 Hz. Find X~C~, Z, I, E~R~, E~C~, PF, and W.",
           [("0", "Capacitive reactance", "X~C~ = 1 ÷ (2πfC)", "1 ÷ (2π × 60 × 25 µF)", f"{f(X5)} Ω")] + rows[:6] + [rows[7]],
           space=1.3, short=f"X~C~ = {f(X5)} Ω; " + short_series(v, has_L=False, has_C=True))
ER, ET = 45, 120
EC = math.sqrt(ET ** 2 - ER ** 2)
ws.problem("In a series RC circuit on 120 V, the resistor voltage is 45 V. Find E~C~, PF, and θ. Is the current leading or lagging?",
           [("1", "E~C~", "√(E~T~² − E~R~²)", "√(120² − 45²)", f"{f(EC)} V"),
            ("2", "PF", "E~R~ ÷ E~T~", "45 ÷ 120", "37.50 %"),
            ("3", "θ", "cos⁻¹ PF", "", f"{f(math.degrees(math.acos(0.375)))}° (leading)")],
           space=0.9, short=f"{f(EC)} V, 37.5%, {f(math.degrees(math.acos(0.375)))}° leading")
Z7 = 100; th7 = 60
R7 = Z7 * math.cos(math.radians(th7)); X7 = Z7 * math.sin(math.radians(th7))
ws.problem("A series RC circuit has Z = 100∠−60° Ω at 60 Hz. Find R, X~C~, and C.",
           [("1", "R", "Z cos θ", "100 × cos 60°", f"{f(R7)} Ω"),
            ("2", "X~C~", "Z sin θ", "100 × sin 60°", f"{f(X7)} Ω"),
            ("3", "C", "1 ÷ (2πfX~C~)", f"1 ÷ (2π × 60 × {f(X7)})", f"{f(1e6 / (2 * PI * 60 * X7))} µF")],
           space=0.9, short=f"50 Ω, {f(X7)} Ω, {f(1e6 / (2 * PI * 60 * X7))} µF")
v60 = series_solve(120, 50, 0, 100)[1]; v120 = series_solve(120, 50, 0, 50)[1]
ws.problem("R = 50 Ω and C is chosen so X~C~ = 100 Ω at 60 Hz. Find I and PF at 60 Hz and at 120 Hz (120 V supply both times). Which way did θ move?",
           [("1", "60 Hz: Z", "√(50² + 100²)", "", f"{f(v60['Z'])} Ω"),
            ("2", "60 Hz: I, PF", "E ÷ Z; R ÷ Z", "", f"{f(v60['I'], 3)} A, {f(v60['PF'] * 100, 2)} %"),
            ("3", "120 Hz: X~C~", "halves", "100 ÷ 2", "50 Ω"),
            ("4", "120 Hz: Z", "√(50² + 50²)", "", f"{f(v120['Z'])} Ω"),
            ("5", "120 Hz: I, PF", "E ÷ Z; R ÷ Z", "", f"{f(v120['I'], 3)} A, {f(v120['PF'] * 100, 2)} %")],
           space=1.1, short=f"{f(v60['I'], 3)} A/{f(v60['PF'] * 100, 1)}% → {f(v120['I'], 3)} A/{f(v120['PF'] * 100, 1)}%; θ moved toward 0° (from 63.4° to 45°)")
ws.problem("Find the corner frequency of an RC filter with R = 10 kΩ and C = 0.022 µF. At that frequency, what fraction of the input appears across C?",
           [("1", "f~c~", "1 ÷ (2πRC)", "1 ÷ (2π × 10 kΩ × 0.022 µF)", f"{f(1 / (2 * PI * 1e4 * 0.022e-6), 1)} Hz"),
            ("2", "Fraction", "X~C~ ÷ Z with X~C~ = R", "1 ÷ √2", "0.707 (70.7%)")],
           space=0.8, short=f"{f(1 / (2 * PI * 1e4 * 0.022e-6), 1)} Hz; 0.707")
ws.problem("An RC series circuit (R = 1 MΩ, C = 4.7 µF) is connected to 100 V DC. Find τ, the capacitor voltage after 1τ, and the time to charge fully. What is the current after full charge?",
           [("1", "τ", "RC", "1 MΩ × 4.7 µF", "4.7 s"),
            ("2", "E~C~ after 1τ", "0.632 × E", "0.632 × 100", "63.2 V"),
            ("3", "Full charge", "5τ", "5 × 4.7", "23.5 s"),
            ("4", "Final current", "capacitor blocks DC", "", "0 A")],
           space=0.9, short="4.7 s, 63.2 V, 23.5 s, 0 A")
ws.problem("A contactor has been turned OFF, but a voltmeter from the load terminal to neutral still reads about 70 V, and an LED pilot light on the load glows faintly. An RC snubber is across the contact. Explain.",
           "The snubber's capacitor passes a small AC current around the open contact (its X~C~ is large but not infinite). With a high-impedance load such as a voltmeter or LED, that small current produces a noticeable voltage. The circuit is **not de-energized**. Open the disconnect upstream and verify absence of voltage before working.",
           space=0.6, short="Leakage through the snubber; circuit is not dead")

ws.section_problems("Answer leading/lagging for every angle.")
ws.section_answers()
ws.write()
