"""Worksheet 09 — Parallel RL and RC circuits."""
import math

import figs
from figs import BLUE, RED, GREEN, ORANGE
from wslib import Worksheet, f, g, n, eng, par, parallel_solve, short_parallel, pol, PI

ws = Worksheet(9, "parallel_rl_rc_circuits", "Parallel RL and Parallel RC Circuits", [
    ("Course week", "Week 6 (10/5): Parallel RL circuits, parallel RC circuits"),
    ("Read", "Delmar Unit 18 (Resistive-Inductive Parallel Circuits) and Unit 22 (Resistive-Capacitive Parallel Circuits)"),
    ("Homework", "212 Parallel RL Practice Problems No. 10; 212 Parallel RC Practice Problems No. 11"),
    ("You should be able to", "Solve parallel R-L and R-C circuits using the current triangle; find Z correctly (it is NOT √(R² + X²)); and use conductance, susceptance, and admittance."),
])

figs.parallel_circuit("09_rl.png", [("R", "R"), ("L", "X$_L$")], src="E")
figs.parallel_circuit("09_rc.png", [("R", "R"), ("C", "X$_C$")], src="E")
figs.right_triangle("09_itri_l.png", 4, -3, ("I$_R$ = 4 A", "I$_L$ = 3 A", "I$_T$ = 5 A"), title="RL current triangle (I lags)", size=(3.4, 2.6))
figs.right_triangle("09_itri_c.png", 4, 3, ("I$_R$ = 4 A", "I$_C$ = 3 A", "I$_T$ = 5 A"), title="RC current triangle (I leads)", color=GREEN, size=(3.4, 2.6))

ws.h(1, "1. The Main Idea")
ws.md("""
In a parallel circuit **every branch has the same voltage**, so voltage is the reference phasor. Each branch draws its own current:

* the **resistor** current I~R~ = E ÷ R is **in phase** with E;
* the **inductor** current I~L~ = E ÷ X~L~ **lags** E by 90°;
* the **capacitor** current I~C~ = E ÷ X~C~ **leads** E by 90°.

The branch currents are 90° apart, so the total current is their **phasor sum**: the hypotenuse of a **current triangle**.
""")
ws.figs([("09_rl.png", "Parallel RL", 45), ("09_rc.png", "Parallel RC", 45)])
ws.eq("I<sub>T</sub> = √(I<sub>R</sub><sup>2</sup> + I<sub>L</sub><sup>2</sup>) &nbsp; or &nbsp; I<sub>T</sub> = √(I<sub>R</sub><sup>2</sup> + I<sub>C</sub><sup>2</sup>) &nbsp;&nbsp;&nbsp;&nbsp; Z = E ÷ I<sub>T</sub>")
ws.figs([("09_itri_l.png", "", 40), ("09_itri_c.png", "", 40)])

ws.h(1, "2. The Math")
ws.md("""
| Quantity | Parallel RL | Parallel RC |
|---|---|---|
| Branch currents | I~R~ = E ÷ R; I~L~ = E ÷ X~L~ | I~R~ = E ÷ R; I~C~ = E ÷ X~C~ |
| Total current | I~T~ = √(I~R~^2^ + I~L~^2^) | I~T~ = √(I~R~^2^ + I~C~^2^) |
| Impedance | Z = E ÷ I~T~ = (R × X~L~) ÷ √(R^2^ + X~L~^2^) | Z = E ÷ I~T~ = (R × X~C~) ÷ √(R^2^ + X~C~^2^) |
| Power factor | PF = I~R~ ÷ I~T~ = Z ÷ R = W ÷ VA | same |
| Angle | θ = cos^−1^(PF) = tan^−1^(I~L~ ÷ I~R~), current **lags** | θ = tan^−1^(I~C~ ÷ I~R~), current **leads** |
| Powers | W = E × I~R~; VARs = E × I~L~; VA = E × I~T~ | W = E × I~R~; VARs = E × I~C~; VA = E × I~T~ |
""")
ws.md("""
**Admittance method (optional but powerful).** Conductance G = 1/R, susceptance B = 1/X, admittance Y = 1/Z, all in siemens (S). Parallel admittances **add like series impedances**: Y = √(G^2^ + B^2^), and Z = 1/Y. In complex form Y = G − jB~L~ (inductive) or Y = G + jB~C~ (capacitive).

**Phasor product-over-sum (two branches):** Z = (Z~1~ × Z~2~) ÷ (Z~1~ + Z~2~). Multiply and divide in polar form, add in rectangular. Example: R = 30 Ω ∥ jX~L~ = j40 Ω gives (30∠0° × 40∠90°) ÷ (30 + j40) = 1200∠90° ÷ 50∠53.13° = **24∠36.87° Ω**.
""")

ws.h(1, "3. Going Deeper")
ws.md("""
**The big trap: Z ≠ √(R^2^ + X^2^) in parallel.** That formula is for *series* circuits only. For R = 30 Ω in parallel with X~L~ = 40 Ω, the parallel impedance is 24 Ω, *smaller than either branch*, just as two parallel resistors give a total smaller than the smaller one. The safest method is always: **find each branch current, combine them with the triangle, then Z = E ÷ I~T~.**

**The triangles flip their role.** In series circuits the *voltage* triangle carries the angle. In parallel circuits it is the *current* triangle. The impedance "triangle" for a parallel circuit is really the admittance triangle (G, B, Y).

**PF behaves the opposite way.** In a series RL circuit, *more* R gives a better PF. In a parallel RL circuit, *more* R gives a *larger* resistive current and therefore a better PF too, but the PF formula becomes Z ÷ R (not R ÷ Z). Example: Z = 24 Ω and R = 30 Ω give PF = 0.80.

**This is how buildings are wired.** Every load on a branch circuit or feeder is in parallel. Lights (resistive), motors (RL), and capacitors (RC) all see the same voltage, and their currents add as phasors in the feeder. That is why a feeder's current can be *less* than the arithmetic sum of its load currents.
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* Branch currents are independent: changing one branch doesn't change another branch's current (with an ideal source).
* In parallel RL, the *smaller* of R or X~L~ carries the larger current and dominates the angle.
* A real coil (R and L in series) placed in parallel with other loads is a **series-parallel** circuit. Solve the coil branch first as a series RL (Worksheet 06), then combine the currents as phasors.
* Total true power = sum of the branch watts. Total VARs = sum of the branch VARs (L positive, C negative).
""")

ws.h(1, "5. Worked Examples")
rows, v = parallel_solve(120, R=30, XL=40)
ws.calc(rows, title="Example A — Parallel RL: E = 120 V, R = 30 Ω, X~L~ = 40 Ω",
        note="Z = 24 Ω is less than both 30 Ω and 40 Ω. The series formula √(30² + 40²) = 50 Ω would be WRONG.")
rows, v = parallel_solve(240, R=48, XC=36)
ws.calc(rows, title="Example B — Parallel RC: E = 240 V, R = 48 Ω, X~C~ = 36 Ω")
G, B = 1 / 30, 1 / 40
Y = math.hypot(G, B)
ws.calc([
    ("1", "Conductance", "G = 1 ÷ R", "1 ÷ 30 Ω", f"{f(G * 1000, 3)} mS"),
    ("2", "Inductive susceptance", "B~L~ = 1 ÷ X~L~", "1 ÷ 40 Ω", f"{f(B * 1000, 3)} mS"),
    ("3", "Admittance", "Y = √(G² + B²)", f"√({f(G * 1000, 3)}² + {f(B * 1000, 3)}²) mS", f"{f(Y * 1000, 3)} mS"),
    ("4", "Impedance", "Z = 1 ÷ Y", f"1 ÷ {f(Y, 6)} S", f"{f(1 / Y)} Ω"),
    ("5", "Angle", "θ = tan⁻¹(B ÷ G)", "tan⁻¹(25 ÷ 33.33)", f"{f(math.degrees(math.atan2(B, G)))}° lag"),
], title="Example C — Example A by admittance")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Parallel paths keep things alive", """
* Opening **one branch** does not de-energize the others. Lockout must be at the **source**, and you must test every conductor.
* **Multiple sources and backfeed:** generators, UPSs, PV inverters, and even a large motor coasting down can feed a parallel bus after the utility breaker opens. Test before touch on every source side.
* **Capacitor branches in parallel with motors:** if the capacitor is connected on the load side of the motor starter and sized above the motor's no-load magnetizing kVAR, the coasting motor can **self-excite**, producing dangerous overvoltage after the starter opens. That is why NEC 460.9 and motor makers limit capacitor size.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **Ideal-source assumption.** Branch currents are independent only if the source voltage is stiff. On a weak source, a large motor starting in one branch dips the voltage for every branch (lights flicker).
* **Real inductors** have series resistance, so a "parallel RL" circuit built from a real coil is actually series-parallel. If the coil's Q is high (≥ 10), treating it as pure L is usually close enough.
* If R is open (removed), the circuit is purely reactive: PF = 0 and Z = X.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* **Z = √(R^2^ + X^2^) for a parallel circuit.** Wrong. Use Z = E ÷ I~T~ or the product-over-sum.
* **PF = R ÷ Z in parallel.** Wrong. Use **PF = Z ÷ R** (or I~R~ ÷ I~T~).
* Adding branch currents arithmetically (4 A + 3 A = 7 A instead of 5 A).
* Forgetting that capacitor current **leads** and inductor current **lags**: their triangles point opposite ways.
* Expecting I~T~ to be larger than every branch. It is larger than each branch, but less than their arithmetic sum.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* Watts come only from resistive branches: W = E × I~R~ (or ΣE^2^/R).
* The combined Z of a parallel RL is **smaller than the smallest** branch opposition, and its angle lies between 0° and 90°.
* A clamp meter on the feeder reads I~T~ (the phasor sum). A clamp on each branch reads the branch currents. Their arithmetic sum will be larger than the feeder reading, and that is normal.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC 220 (load calculations):** loads in parallel on a feeder are summed in **VA**. The NEC uses arithmetic VA addition as a conservative simplification, which is safe because the true phasor sum is never larger.
* **NEC 460.9:** capacitors on the load side of a motor controller; overload relay adjustment; the self-excitation concern.
* **NEC 430.24:** conductors supplying several motors are sized at 125% of the largest motor's FLC plus the sum of the others (arithmetic, again conservative).
* **NFPA 70E Article 120:** verify absence of voltage on **all** sources, including backfeed.
""")

rl_cases = [(120, 20, 15), (240, 60, 80), (208, 26, 13), (24, 1.2e3, 1.8e3)]
rc_cases = [(120, 40, 30), (480, 96, 64), (50, 2.2e3, 1.5e3)]
for E, R, X in rl_cases:
    rows, v = parallel_solve(E, R=R, XL=X)
    Rs = f"{n(R / 1000)} kΩ" if R >= 1000 else f"{n(R)} Ω"
    Xs = f"{n(X / 1000)} kΩ" if X >= 1000 else f"{n(X)} Ω"
    ws.problem(f"**Parallel RL:** E = {n(E)} V, R = {Rs}, X~L~ = {Xs}. Find I~R~, I~L~, I~T~, Z, PF, θ, VA, W, and VARs.",
               rows, space=1.5, short=short_parallel(v) + " lag")
for E, R, X in rc_cases:
    rows, v = parallel_solve(E, R=R, XC=X)
    Rs = f"{n(R / 1000)} kΩ" if R >= 1000 else f"{n(R)} Ω"
    Xs = f"{n(X / 1000)} kΩ" if X >= 1000 else f"{n(X)} Ω"
    ws.problem(f"**Parallel RC:** E = {n(E)} V, R = {Rs}, X~C~ = {Xs}. Find I~R~, I~C~, I~T~, Z, PF, θ, VA, W, and VARs.",
               rows, space=1.5, short=short_parallel(v) + " lead")
XC8 = 1 / (2 * PI * 60 * 40e-6)
rows, v = parallel_solve(120, R=25, XC=XC8)
ws.problem("A 25 Ω resistor and a 40 µF capacitor are in parallel on 120 V, 60 Hz. Find X~C~, I~R~, I~C~, I~T~, Z, and PF.",
           [("0", "X~C~", "1 ÷ (2πfC)", "1 ÷ (2π × 60 × 40 µF)", f"{f(XC8)} Ω")] + rows[:5],
           space=1.2, short=f"X~C~ = {f(XC8)} Ω; " + short_parallel(v))
Z9 = par(complex(30, 0), complex(0, 40))
ws.problem("Use the phasor product-over-sum to find Z for R = 30 Ω in parallel with X~L~ = 40 Ω. Confirm it with Example A.",
           [("1", "Product", "Z~1~ × Z~2~", "30∠0° × 40∠90°", "1,200∠90°"),
            ("2", "Sum", "Z~1~ + Z~2~", "30 + j40", "50∠53.13°"),
            ("3", "Divide", "product ÷ sum", "1,200∠90° ÷ 50∠53.13°", pol(Z9) + " Ω")],
           space=1.0, short=pol(Z9) + " Ω (matches 24 Ω, 80% PF)")
ws.problem("A student solves a parallel circuit with R = 60 Ω and X~L~ = 80 Ω and reports Z = 100 Ω and PF = 60%. Find the errors and give the correct answers (E = 240 V).",
           f"The student used the **series** formulas. Correct method: I~R~ = 240/60 = 4 A, I~L~ = 240/80 = 3 A, I~T~ = √(4² + 3²) = 5 A, **Z = 240/5 = 48 Ω**, **PF = I~R~/I~T~ = 4/5 = 80%** (lagging). Check: PF = Z ÷ R = 48 ÷ 60 = 0.80 ✓.",
           space=0.7, short="Z = 48 Ω, PF = 80%")
ws.problem("A 120 V circuit supplies a 1,200 W heater and a motor that draws 8 A at 0.5 PF lagging. Find the total current. (Hint: split the motor current into its in-phase and 90° parts.)",
           [("1", "Heater current", "I = W ÷ E", "1200 ÷ 120", "10.00 A"),
            ("2", "Motor in-phase part", "I × PF", "8 × 0.5", "4.00 A"),
            ("3", "Motor reactive part", "I × sin θ", "8 × 0.866", f"{f(8 * math.sin(math.acos(0.5)))} A"),
            ("4", "Total current", "√((10 + 4)² + 6.928²)", "", f"{f(math.hypot(14, 8 * math.sin(math.acos(0.5))))} A"),
            ("5", "Total PF", "14 ÷ I~T~", "", f"{f(14 / math.hypot(14, 8 * math.sin(math.acos(0.5))) * 100, 1)} % lag")],
           space=1.1, short=f"{f(math.hypot(14, 8 * math.sin(math.acos(0.5))))} A (not 18 A)")

ws.section_problems("For RL answers the current lags; for RC answers it leads.")
ws.section_answers()
ws.write()
