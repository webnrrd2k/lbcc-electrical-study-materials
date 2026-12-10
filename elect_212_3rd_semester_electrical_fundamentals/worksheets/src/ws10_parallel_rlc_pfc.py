"""Worksheet 10 — Parallel RLC circuits and power-factor correction."""
import math

import figs
from figs import BLUE, RED, GREEN, ORANGE
from wslib import Worksheet, f, g, n, eng, parallel_solve, short_parallel, PI

ws = Worksheet(10, "parallel_rlc_pf_correction", "Parallel RLC Circuits and Power-Factor Correction", [
    ("Course week", "Week 7 (10/12): Parallel RLC circuits; Week 8: Parallel RLC Lab Experiment No. 14"),
    ("Read", "Delmar Unit 24 (Resistive-Inductive-Capacitive Parallel Circuits)"),
    ("Homework / labs / test", "212 Parallel RLC Practice Problems No. 12; Lab 1 (RLC Parallel Circuits); Lab 2 (Power Factor Correction); Test No. 2"),
    ("You should be able to", "Solve parallel R-L-C circuits; explain parallel (tank) resonance; and size capacitors to correct power factor in kVAR and µF."),
])

figs.parallel_circuit("10_circuit.png", [("R", "R"), ("L", "X$_L$"), ("C", "X$_C$")], src="E")
figs.phasors("10_phasor.png", [(complex(0.95, 0), "E (ref.)", "k"), (complex(0.6, 0), "I$_R$", RED), (complex(0, -0.8), "I$_L$", BLUE),
                               (complex(0, 0.35), "I$_C$", ORANGE), (complex(0.6, -0.45), "I$_T$", GREEN)],
             title="I_L and I_C cancel partly".replace("I_L", "I$_L$").replace("I_C", "I$_C$"), size=3.3)
figs.right_triangle("10_pfc.png", 8, 6, ("kW (unchanged)", "kVAR before", "kVA before"), title="PF correction", size=(3.8, 2.8))

ws.h(1, "1. The Main Idea")
ws.md("""
In a parallel RLC circuit all three branches share the same voltage. The resistor current is in phase with E, the inductor current lags by 90°, and the capacitor current leads by 90°, so **I~L~ and I~C~ point in opposite directions and cancel each other partly.** The line supplies only the *difference* between them:
""")
ws.eq("I<sub>T</sub> = √(I<sub>R</sub><sup>2</sup> + (I<sub>L</sub> − I<sub>C</sub>)<sup>2</sup>) &nbsp;&nbsp;&nbsp;&nbsp; Z = E ÷ I<sub>T</sub>")
ws.figs([("10_circuit.png", "Parallel RLC", 50), ("10_phasor.png", "Phasors (I~L~ > I~C~ shown)", 30)])
ws.md("""
That cancellation is the whole idea behind **power-factor correction**. An induction motor is a parallel R-L load: its working current I~R~ does the work, and its magnetizing current I~L~ does not. Add a capacitor in parallel and its leading current supplies the motor's magnetizing current *locally*. The supply line then carries mostly working current: **less current, same watts, better PF.**
""")

ws.h(1, "2. The Math")
ws.md("""
| Quantity | Formula(s) |
|---|---|
| Branch currents | I~R~ = E/R; I~L~ = E/X~L~; I~C~ = E/X~C~ |
| Total current | I~T~ = √(I~R~^2^ + (I~L~ − I~C~)^2^) |
| Impedance | Z = E ÷ I~T~ |
| PF and angle | PF = I~R~ ÷ I~T~ = Z ÷ R; I~L~ > I~C~: lagging; I~C~ > I~L~: leading |
| Powers | W = E I~R~; VARs~L~ = E I~L~; VARs~C~ = E I~C~; net VARs = VARs~L~ − VARs~C~; VA = E I~T~ |
| Parallel resonance | X~L~ = X~C~ at f~r~ = 1 ÷ (2π√(LC)); I~L~ = I~C~ and I~T~ = I~R~ (minimum); Z = R (maximum) |
""")
ws.h(2, "Power-factor correction (PFC) formulas")
ws.fig("10_pfc.png", "Capacitor kVAR shrinks the triangle's vertical side; kW stays the same.", 42)
ws.md("""
| Step | Formula |
|---|---|
| 1. Existing kVAR | kVAR~1~ = kW × tan θ~1~ (θ~1~ = cos^−1^ PF~1~), or √(kVA^2^ − kW^2^) |
| 2. Target kVAR | kVAR~2~ = kW × tan θ~2~ (θ~2~ = cos^−1^ PF~2~) |
| 3. Capacitor kVAR | **kVAR~C~ = kW × (tan θ~1~ − tan θ~2~)** |
| 4. Capacitive reactance | X~C~ = E^2^ ÷ VAR~C~ |
| 5. Capacitance | **C = VAR~C~ ÷ (2πf × E^2^)** = 1 ÷ (2πf X~C~) |
| 6. New current | I~new~ = kW ÷ (E × PF~2~) (single-phase) |
""")

ws.h(1, "3. Going Deeper")
ws.md("""
**Parallel resonance ("tank circuit").** When X~L~ = X~C~, the inductor and capacitor currents are equal and opposite. The source supplies only I~R~, yet a large current circulates back and forth between L and C. With ideal parts the impedance would be infinite. This is the **opposite** of series resonance, where Z is at its minimum (Worksheet 08). Tank circuits are used in radio tuners and induction heating. In power systems, a capacitor bank in parallel with the system's inductance forms a tank that can resonate at a harmonic frequency (see Dangerous Conditions).

**Why not correct to 100%?** As PF approaches 1.0, each extra kVAR of capacitors buys less current reduction. A capacitor bank sized for unity at full load will also make the PF **leading** whenever the load drops. Most facilities target **0.95 lagging**.

**Where to put the capacitors.** Capacitors at the motor (load side of the starter) reduce current in every upstream conductor and switch on and off with the motor. A central bank at the service is cheaper per kVAR but relieves only the service and utility; it needs automatic switching to avoid overcorrection at light load.
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* Adding a capacitor does **not** change the motor's own current or watts. It changes only the current from the supply.
* The parallel circuit's PF can be lagging, unity, or leading depending on whether I~L~ is greater than, equal to, or less than I~C~.
* Capacitor kVAR depends on **voltage squared**: a 480 V capacitor run at 240 V delivers only one-quarter of its rated kVAR.
* In Lab 2 you measured motor current before and after adding capacitors. The line current dropped while the motor's watts stayed about the same.
""")

ws.h(1, "5. Worked Examples")
rows, v = parallel_solve(120, R=40, XL=30, XC=60)
ws.calc(rows, title="Example A — Parallel RLC: E = 120 V, R = 40 Ω, X~L~ = 30 Ω, X~C~ = 60 Ω",
        note="I_T = 3.606 A even though the inductor alone draws 4 A: the capacitor cancels half of it.".replace("I_T", "I~T~"))
kW, pf1, pf2, E = 15.0, 0.70, 0.95, 240
t1, t2 = math.tan(math.acos(pf1)), math.tan(math.acos(pf2))
kvar = kW * (t1 - t2)
C = kvar * 1000 / (2 * PI * 60 * E ** 2)
I1 = kW * 1000 / (E * pf1); I2 = kW * 1000 / (E * pf2)
ws.calc([
    ("1", "Existing kVAR", "kVAR~1~ = kW × tan(cos⁻¹ PF~1~)", "15 × tan(45.57°)", f"{f(kW * t1)} kVAR"),
    ("2", "Target kVAR", "kVAR~2~ = kW × tan(cos⁻¹ PF~2~)", "15 × tan(18.19°)", f"{f(kW * t2)} kVAR"),
    ("3", "Capacitor needed", "kVAR~C~ = kVAR~1~ − kVAR~2~", f"{f(kW * t1)} − {f(kW * t2)}", f"{f(kvar)} kVAR"),
    ("4", "Capacitance", "C = VAR ÷ (2πfE²)", f"{f(kvar * 1000, 0)} ÷ (2π × 60 × 240²)", f"{f(C * 1e6, 1)} µF"),
    ("5", "Current before", "I = W ÷ (E × PF~1~)", "15,000 ÷ (240 × 0.70)", f"{f(I1)} A"),
    ("6", "Current after", "I = W ÷ (E × PF~2~)", "15,000 ÷ (240 × 0.95)", f"{f(I2)} A"),
    ("7", "Reduction", "(I~1~ − I~2~) ÷ I~1~", "", f"{f((I1 - I2) / I1 * 100, 1)} %"),
], title="Example B — Correct a 15 kW, 240 V single-phase load from 0.70 to 0.95 PF lagging")
Lr, Cr = 0.1, 70.36e-6
fr = 1 / (2 * PI * math.sqrt(Lr * Cr))
X = 2 * PI * fr * Lr
ws.calc([
    ("1", "Resonant frequency", "f~r~ = 1 ÷ (2π√(LC))", "1 ÷ (2π√(0.1 × 70.36 µF))", f"{f(fr)} Hz"),
    ("2", "Branch current (L and C)", "I~L~ = I~C~ = E ÷ X", f"120 ÷ {f(X)}", f"{f(120 / X, 3)} A"),
    ("3", "Line current", "I~T~ = I~R~ = E ÷ R", "120 ÷ 100", "1.200 A"),
    ("4", "Impedance", "Z = E ÷ I~T~", "120 ÷ 1.2", "100 Ω = R (maximum)"),
], title="Example C — Parallel resonance: R = 100 Ω, L = 0.1 H, C = 70.36 µF on 120 V",
   note="3.18 A circulates between L and C while the line carries only 1.2 A.")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Capacitor banks", """
* **Stored energy:** discharge and verify (NEC 460.6, NFPA 70E Article 360). Automatic PFC banks can **switch steps in at any time**: lock out the bank itself, not just the load.
* **Motor self-excitation:** capacitors on the motor side of the starter, sized larger than the motor's no-load magnetizing kVAR, can keep a coasting motor generating voltage after the starter opens, causing overvoltage and dangerous restarts. Follow the motor maker's maximum-kVAR table (NEC 460.9).
* **Overcorrection** at light load raises voltage and gives a leading PF.
* **Harmonic resonance:** capacitor banks plus system inductance form a tank circuit. If it is tuned near the 5th or 7th harmonic, capacitor fuses blow and transformers overheat. Use detuned banks in plants with VFDs.
* **Switching transients:** energizing a capacitor bank causes high inrush and voltage spikes that can trip VFDs on overvoltage.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **Capacitors can't fix harmonic (distortion) power factor.** They correct only displacement PF. Plants with many electronic loads need filters.
* **Motor-side capacitors and overloads:** with capacitors on the load side of the overload relay, the relay sees *less* current than the motor draws, so the overload setting must be reduced (460.9).
* **Synchronous motors** run overexcited can supply leading VARs and correct PF without capacitors (Worksheet 15).
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* Subtracting **PF values** instead of kVARs. The capacitor size comes from tan θ, not from 0.95 − 0.70.
* Using E instead of E^2^ in C = VAR ÷ (2πfE^2^).
* Expecting the motor current to drop. Only the **supply** current drops.
* Mixing up the resonance types: series resonance gives **minimum Z and maximum current**; parallel resonance gives **maximum Z and minimum line current**.
* Forgetting that kVAR scales with E^2^ when a capacitor runs below its rated voltage.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* Capacitor conductors must be rated **≥ 135%** of the capacitor's rated current (460.8(A)), because of overvoltage, tolerance, and harmonics.
* A capacitor bank needs a disconnect (460.8(C)) unless it is connected on the load side of a motor controller's disconnect.
* PF penalties are often based on the **monthly peak demand** interval. Correct the PF at peak load, not average.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC Article 460:** 460.6 (discharge), 460.8 (conductors ≥ 135%, overcurrent protection, disconnecting means), 460.9 (rating or setting of motor overload device with capacitors).
* **NEC 430.32:** motor overload protection (see 460.9 adjustment).
* **IEEE 18:** shunt capacitors. **IEEE 1036:** application guide for shunt capacitors. **IEEE 519:** harmonics.
* **NFPA 70B (2023):** maintenance of capacitor banks (infrared scans, capacitance checks).
* **Vendor tables:** motor manufacturers and capacitor makers (Eaton "Unipump," Schneider "VarSet," ABB) publish maximum kVAR per motor HP and speed to avoid self-excitation. For example, a 50 HP, 1800 RPM motor is often limited to about 12–15 kVAR.
""")

cases = [(120, 30, 20, 40), (240, 48, 60, 40), (208, 52, 26, 104), (480, 160, 120, 120)]
for E, R, XL, XC in cases:
    rows, v = parallel_solve(E, R=R, XL=XL, XC=XC)
    tag = " lag" if XL < XC else " lead" if XC < XL else " (resonance)"
    ws.problem(f"E = {n(E)} V, R = {n(R)} Ω, X~L~ = {n(XL)} Ω, X~C~ = {n(XC)} Ω (all in parallel). Find I~R~, I~L~, I~C~, I~T~, Z, PF, θ, VA, W, and net VARs.",
               rows, space=1.6, short=short_parallel(v) + tag)
def pfc(kW, pf1, pf2, E, label):
    t1, t2 = math.tan(math.acos(pf1)), math.tan(math.acos(pf2))
    kv = kW * (t1 - t2); C = kv * 1000 / (2 * PI * 60 * E ** 2)
    I1 = kW * 1000 / (E * pf1); I2 = kW * 1000 / (E * pf2)
    rows = [("1", "kVAR before", "kW tan θ~1~", f"{n(kW)} × tan(cos⁻¹ {pf1})", f"{f(kW * t1)} kVAR"),
            ("2", "kVAR after", "kW tan θ~2~", f"{n(kW)} × tan(cos⁻¹ {pf2})", f"{f(kW * t2)} kVAR"),
            ("3", "Capacitor kVAR", "difference", "", f"{f(kv)} kVAR"),
            ("4", "Capacitance", "VAR ÷ (2πfE²)", f"{f(kv * 1000, 0)} ÷ (2π × 60 × {E}²)", f"{f(C * 1e6, 1)} µF"),
            ("5", "Current before/after", "W ÷ (E × PF)", "", f"{f(I1)} A → {f(I2)} A")]
    return rows, f"{f(kv)} kVAR, {f(C * 1e6, 1)} µF, {f(I1)} → {f(I2)} A"
r, s = pfc(10, 0.75, 0.95, 240, "")
ws.problem("A 240 V single-phase load uses 10 kW at 0.75 PF lagging. Find the capacitor kVAR and µF needed to raise the PF to 0.95, and the line current before and after.", r, space=1.3, short=s)
r, s = pfc(40, 0.80, 1.0, 480, "")
ws.problem("A 480 V single-phase load uses 40 kW at 0.80 PF lagging. What capacitor kVAR and µF would correct it to unity? Why is unity usually not the target?", r, space=1.3,
           short=s + "; leading PF at light load")
kVA9 = 50; pf9 = 0.6
W9 = kVA9 * pf9; Q9 = kVA9 * math.sin(math.acos(pf9)); Q9n = Q9 - 25
ws.problem("A load draws 50 kVA at 0.60 PF lagging. A 25 kVAR capacitor bank is added. Find the new kVA and PF.",
           [("1", "kW", "kVA × PF", "50 × 0.6", "30 kW"),
            ("2", "kVAR before", "√(kVA² − kW²)", "√(50² − 30²)", "40 kVAR"),
            ("3", "kVAR after", "40 − 25", "", "15 kVAR"),
            ("4", "New kVA", "√(30² + 15²)", "", f"{f(math.hypot(30, 15))} kVA"),
            ("5", "New PF", "30 ÷ kVA", "", f"{f(30 / math.hypot(30, 15) * 100, 1)} % lag")],
           space=1.1, short=f"{f(math.hypot(30, 15))} kVA, {f(30 / math.hypot(30, 15) * 100, 1)}%")
ws.problem("A 25 kVAR capacitor rated 480 V is connected to a 240 V system. How many kVAR does it actually supply?",
           [("1", "kVAR ∝ E²", "kVAR~actual~ = kVAR~rated~ × (E~actual~ ÷ E~rated~)²", "25 × (240 ÷ 480)²", "6.25 kVAR")],
           space=0.7, short="6.25 kVAR")
fr12 = 1 / (2 * PI * math.sqrt(0.5 * 14.07e-6))
ws.problem("A parallel tank circuit has L = 0.5 H and C = 14.07 µF, with R = 500 Ω also in parallel, on 120 V. Find f~r~ and, at resonance, the L-branch current, the line current, and Z.",
           [("1", "f~r~", "1 ÷ (2π√(LC))", "", f"{f(fr12)} Hz"),
            ("2", "X~L~ = X~C~", "2πf~r~L", "", f"{f(2 * PI * fr12 * 0.5)} Ω"),
            ("3", "I~L~ (= I~C~)", "E ÷ X~L~", "", f"{f(120 / (2 * PI * fr12 * 0.5), 3)} A"),
            ("4", "Line current", "I~T~ = I~R~", "120 ÷ 500", "0.240 A"),
            ("5", "Z", "E ÷ I~T~", "", "500 Ω")],
           space=1.1, short=f"{f(fr12)} Hz; {f(120 / (2 * PI * fr12 * 0.5), 3)} A; 0.24 A; 500 Ω")
ws.problem("(Lab 2 style.) A motor on 120 V draws 6.0 A and 450 W. A capacitor is added in parallel, and the line current drops to 4.1 A while the wattmeter still reads 450 W. Find the PF before and after, and the capacitor's VARs.",
           [("1", "PF before", "W ÷ (E × I)", "450 ÷ (120 × 6.0)", f"{f(450 / 720 * 100, 1)} %"),
            ("2", "VARs before", "√(VA² − W²)", "√(720² − 450²)", f"{f(math.sqrt(720 ** 2 - 450 ** 2), 1)} VAR"),
            ("3", "PF after", "W ÷ (E × I)", "450 ÷ (120 × 4.1)", f"{f(450 / 492 * 100, 1)} %"),
            ("4", "VARs after", "√(492² − 450²)", "", f"{f(math.sqrt(492 ** 2 - 450 ** 2), 1)} VAR"),
            ("5", "Capacitor VARs", "difference", "", f"{f(math.sqrt(720 ** 2 - 450 ** 2) - math.sqrt(492 ** 2 - 450 ** 2), 1)} VAR")],
           space=1.2, short=f"{f(450 / 720 * 100, 1)}% → {f(450 / 492 * 100, 1)}%; ≈{f(math.sqrt(720 ** 2 - 450 ** 2) - math.sqrt(492 ** 2 - 450 ** 2), 0)} VAR")
ws.problem("True or False: (a) At parallel resonance the line current is at its maximum. (b) PF-correction capacitors reduce the current inside the motor. (c) Capacitors on the load side of an overload relay require the relay setting to be reduced. (d) Capacitors correct harmonic distortion.",
           "(a) **False**: line current is at its *minimum* (Z maximum). (b) **False**: they reduce only the supply current. (c) **True** (NEC 460.9). (d) **False**: they correct displacement PF only and can make harmonics worse.",
           space=0.6, short="F, F, T, F")

ws.section_problems("Assume 60 Hz and single-phase unless stated.")
ws.section_answers()
ws.write()
