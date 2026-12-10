"""Worksheet 04 — AC power: true, reactive, apparent; power factor."""
import math

import matplotlib.pyplot as plt
import numpy as np

import figs
from figs import BLUE, RED, GREEN, ORANGE
from wslib import Worksheet, f, g, eng

ws = Worksheet(4, "ac_power_power_factor", "AC Power: Watts, VARs, VA, and Power Factor", [
    ("Course week", "Week 3 (9/14): AC power"),
    ("Read", "Delmar Units 16 and 20 (power sections) and Unit 17 (power triangle)"),
    ("Homework", "212 AC Power Calculations No. 3"),
    ("You should be able to", "Tell true, reactive, and apparent power apart; solve the power triangle from any two values; find power factor and phase angle; handle leading versus lagging loads; and add loads correctly."),
])

cosd = lambda d: math.cos(math.radians(d))
sind = lambda d: math.sin(math.radians(d))
acosd = lambda x: math.degrees(math.acos(x))

# ---------------------------------------------------------------- figures
figs.right_triangle("04_tri_lag.png", 8, 6, ("True power P (W)", "Reactive Q (VAR)\ninductive", "Apparent S (VA)"),
                    title="Lagging (inductive) load", color=BLUE, size=(4.2, 2.8))
figs.right_triangle("04_tri_lead.png", 8, -6, ("True power P (W)", "Reactive Q (VAR)\ncapacitive", "Apparent S (VA)"),
                    title="Leading (capacitive) load", color=GREEN, size=(4.2, 2.8))
fig, ax = plt.subplots(figsize=(7, 2.6))
t = np.linspace(0, 720, 1000)
e = np.sin(np.radians(t)); i = 0.8 * np.sin(np.radians(t - 50))
p = e * i
ax.plot(t, e, c=BLUE, lw=1.5, label="e"); ax.plot(t, i, c=RED, lw=1.5, ls="--", label="i (lags 50°)")
ax.fill_between(t, p, where=p >= 0, color=GREEN, alpha=0.35, label="power to load")
ax.fill_between(t, p, where=p < 0, color=ORANGE, alpha=0.55, label="power returned to source")
ax.axhline(0, c="k", lw=0.8); ax.set_xticks(range(0, 721, 90)); ax.set_xlim(0, 720); ax.grid(alpha=0.3)
ax.legend(fontsize=8, loc="lower left", ncol=2); ax.set_xlabel("electrical degrees")
ax.set_title("R-L load: power flows back to the source during part of each cycle", fontsize=10.5)
figs.save(fig, "04_power_rl.png")

# ---------------------------------------------------------------- content
ws.h(1, "1. The Main Idea")
ws.md("""
In a DC circuit, power is simply P = E × I. In an AC circuit with inductance or capacitance, current and voltage are out of step, so **E × I is no longer the power actually used.** AC has three kinds of power:

| Name | Symbol | Unit | What it is | Meter |
|---|:-:|:-:|---|---|
| **True power** (real, active) | P | watts (W) | Energy actually converted to heat, light, or motion. The only power that does work. | Wattmeter |
| **Reactive power** | Q | volt-amperes reactive (VAR) | Energy that sloshes back and forth between source and the L or C fields every cycle. Does no work but loads the wires. | VAR meter |
| **Apparent power** | S | volt-amperes (VA) | Simply E × I: what the source, wires, and transformers must carry. | Voltmeter × ammeter |

They are related by a right triangle, the **power triangle**. True power is the adjacent side, reactive power is the opposite side, and apparent power is the hypotenuse.
""")
ws.figs([("04_tri_lag.png", "Inductive VARs are drawn upward.", 46), ("04_tri_lead.png", "Capacitive VARs are drawn downward.", 46)])
ws.md("""
**Power factor (PF)** is the fraction of the apparent power that is true power:
""")
ws.eq("PF = W ÷ VA = cos θ &nbsp;&nbsp;&nbsp;&nbsp; (expressed as a decimal or a percent)")
ws.md("""
PF = 1 (100%) means pure resistance: every volt-ampere does work. PF = 0 means pure L or C: current flows but no work is done. Power factor is called **lagging** when the load is inductive (current lags) and **leading** when it is capacitive (current leads).
""")

ws.h(1, "2. The Math")
ws.md("""
| To find | Formula | Alternate forms |
|---|---|---|
| Apparent power | VA = E × I | VA = √(W^2^ + VAR^2^) = W ÷ PF |
| True power | W = E × I × cos θ = VA × PF | W = I^2^R = E~R~^2^ ÷ R = √(VA^2^ − VAR^2^) |
| Reactive power | VAR = E × I × sin θ | VAR = I^2^X = √(VA^2^ − W^2^) = W × tan θ |
| Power factor | PF = W ÷ VA = cos θ | % PF = PF × 100 |
| Phase angle | θ = cos^−1^(PF) | θ = tan^−1^(VAR ÷ W) = sin^−1^(VAR ÷ VA) |
| Current | I = VA ÷ E | I = W ÷ (E × PF) |
| Net reactive power | VAR~net~ = VAR~L~ − VAR~C~ | Positive = lagging; negative = leading |
""")
ws.md("""
**Adding loads (Boucherot's rule):** add all the **watts** together, add all the **VARs** together (inductive +, capacitive −), and **then** find VA = √(W~T~^2^ + VAR~T~^2^). **Never add VA values directly** unless every load has the same power factor.
""")

ws.h(1, "3. Going Deeper")
ws.fig("04_power_rl.png", "Instantaneous power p = e × i for a lagging load.", 80)
ws.md("""
**Where does reactive power go?** During part of each cycle the inductor's magnetic field (or the capacitor's electric field) is storing energy. During the next part it returns that energy to the source. In the graph, green is energy delivered and orange is energy sent back. The *net* (green minus orange) is the true power. The orange part is real current flowing in real wires: it heats conductors, uses up transformer capacity, and causes voltage drop, yet it does no useful work.

**Why the utility cares.** Generators, transformers, and conductors are sized by **current**, so by **VA**, not watts. That is why transformers are rated in **kVA**. A plant with 0.70 PF draws 1/0.70 = 1.43 times the current it would need at unity PF for the same work. Utilities bill large customers for kVA demand, or add a penalty when PF falls below about 0.90–0.95, which pays for capacitors fast (Worksheet 10).

**Inductive and capacitive VARs cancel** because they are 180° apart. An inductor absorbs energy during exactly the quarter-cycles when a capacitor is releasing it. Adding capacitors to an inductive load lets the reactive energy trade back and forth locally between them, instead of between the load and the distant generator.
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* Typical power factors: incandescent and heaters 1.0; fully loaded induction motors 0.80–0.90 lagging; lightly loaded motors 0.2–0.5 lagging; welders and older magnetic ballasts 0.5–0.6 lagging; overcorrected systems leading.
* The **same angle θ** appears in the impedance triangle (Z, R, X), the voltage triangle (series), the current triangle (parallel), and the power triangle. Find θ in any of them and you have PF everywhere.
* A **wattmeter** multiplies instantaneous e × i and averages it, so it reads true power directly. A clamp-on "power meter" or power quality analyzer shows W, VAR, VA, and PF together.
* "**kVA**," "**kW**," and "**kVAR**" are thousands. Watch what an online answer box wants.
""")

ws.h(1, "5. Worked Examples")
E, I, W = 120, 50, 5700
VA = E * I; PF = W / VA; VAR = math.sqrt(VA ** 2 - W ** 2)
ws.calc([
    ("1", "Apparent power", "VA = E × I", "120 V × 50 A", f"{f(VA, 0)} VA"),
    ("2", "Power factor", "PF = W ÷ VA", f"5,700 ÷ {f(VA, 0)}", f"{f(PF * 100, 1)} %"),
    ("3", "Reactive power", "VAR = √(VA² − W²)", f"√({f(VA, 0)}² − 5,700²)", f"{f(VAR, 1)} VAR"),
    ("4", "Phase angle", "θ = cos⁻¹(PF)", f"cos⁻¹({f(PF, 3)})", f"{f(acosd(PF))}°"),
], title="Example A — 120 V, 50 A, 5,700 W (homework style)")

E2, I2, th = 4160, 80, 36.9
VA2 = E2 * I2; W2 = VA2 * cosd(th); Q2 = VA2 * sind(th)
Qn = Q2 - 5000
VAn = math.hypot(W2, Qn)
ws.calc([
    ("1", "Apparent power", "VA = E × I", "4,160 × 80", f"{f(VA2 / 1000, 1)} kVA"),
    ("2", "True power", "W = VA × cos θ", f"{f(VA2, 0)} × cos 36.9°", f"{f(W2 / 1000, 2)} kW"),
    ("3", "Reactive (leading)", "VAR~C~ = VA × sin θ", f"{f(VA2, 0)} × sin 36.9°", f"{f(Q2 / 1000, 2)} kVAR"),
    ("4", "Add 5 kVAR capacitors", "VAR~C,new~ = VAR~C~ + 5,000", f"{f(Q2, 0)} + 5,000", f"{f((Q2 + 5000) / 1000, 2)} kVAR"),
    ("5", "New apparent power", "VA = √(W² + VAR²)", f"√({f(W2, 0)}² + {f(Q2 + 5000, 0)}²)", f"{f(math.hypot(W2, Q2 + 5000) / 1000, 2)} kVA"),
    ("6", "True power after", "unchanged", "capacitors use no watts", f"{f(W2 / 1000, 2)} kW"),
], title="Example B — 4,160 V, 80 A, current LEADING by 36.9°; then a 5,000 VAR capacitor bank is added",
   note="The load is already capacitive (leading), so adding capacitors makes the VARs and the VA worse, not better. Capacitors only help a lagging load.")

loads = [("Heater", 3000, 0), ("Motor", 4000, 3000), ("Capacitor", 0, -2000)]
WT = sum(l[1] for l in loads); QT = sum(l[2] for l in loads); ST = math.hypot(WT, QT)
ws.calc([
    ("1", "Total watts", "W~T~ = ΣW", "3,000 + 4,000 + 0", f"{f(WT, 0)} W"),
    ("2", "Net VARs", "VAR~T~ = VAR~L~ − VAR~C~", "3,000 − 2,000", f"{f(QT, 0)} VAR (lag)"),
    ("3", "Total VA", "VA = √(W² + VAR²)", f"√({f(WT, 0)}² + {f(QT, 0)}²)", f"{f(ST, 1)} VA"),
    ("4", "Power factor", "PF = W ÷ VA", f"{f(WT, 0)} ÷ {f(ST, 1)}", f"{f(WT / ST * 100, 1)} % lag"),
    ("5", "Line current at 240 V", "I = VA ÷ E", f"{f(ST, 1)} ÷ 240", f"{f(ST / 240)} A"),
], title="Example C — Adding loads: a 3 kW heater, a motor (4 kW + 3 kVAR inductive), and a 2 kVAR capacitor on 240 V",
   note="Wrong way: adding the VA values 3,000 + 5,000 + 2,000 = 10,000 VA overstates the load by about 40%.")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Poor power factor overheats equipment that \"looks\" lightly loaded", """
A wattmeter may show a feeder at half its kW capacity while the **current** (VA) is at the conductor's limit. Always size and check equipment by **amperes or VA**, not watts.
""")
ws.box("danger", "Correction capacitors can create overvoltage and resonance", """
Too many fixed capacitors on a lightly loaded system give a **leading** PF and can raise the voltage. In plants with VFDs and other nonlinear loads, capacitors can resonate with the transformer inductance and amplify harmonic currents until fuses blow or capacitors fail. See Worksheet 10 and IEEE 519.
""")
ws.box("danger", "Taking measurements", """
Power measurements on live equipment usually mean clamping CTs on energized conductors and connecting voltage leads to live bus. That is energized work under NFPA 70E (Article 130): justify it, wear the PPE on the arc-flash label, and use CAT-rated leads.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **With harmonics, PF ≠ cos θ.** Electronic loads draw distorted current. *True PF* = W ÷ VA still holds, but it is lower than the *displacement PF* (cos θ of the 60 Hz parts alone). Capacitors fix displacement PF only.
* **Three-phase** power uses √3: VA = √3 × E~L~ × I~L~ (Worksheet 12).
* **DC circuits** have no reactive power: VA = W, PF = 1.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* Adding VAs from loads with different PFs. Add W and VAR separately.
* Forgetting the **sign** of capacitive VARs. Leading VARs subtract from lagging VARs.
* Using sin where cos belongs: **W uses cos θ; VAR uses sin θ.**
* Mixing decimal and percent PF (0.85 vs 85). Use the decimal in formulas.
* Thinking capacitors always "improve" PF. They improve only a **lagging** PF. On a leading load they make it worse (Example B).
* Online answer boxes: "Do not include units," and kVA versus VA. Read the question twice.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* Power-factor correction does **not** change the load's watts, and it does not change the current *inside* the motor. It reduces the current in the **supply conductors upstream** of the capacitor.
* A 25% improvement in PF does not cut current by 25%. Current ∝ 1/PF, so going from 0.70 to 0.95 reduces it by 1 − 0.70/0.95 = 26.3%.
* VA is always the **largest** side of the triangle. If you calculate W > VA, something is wrong.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC Article 220:** load calculations are done in **volt-amperes (VA)**, not watts, because conductors and transformers carry current regardless of PF.
* **NEC Article 430 / 430.6(A):** size motor conductors from the NEC FLC tables (430.248, 430.250), which already include typical motor PF and efficiency. Do not size them from watts.
* **NEC Article 460:** capacitors for PF correction; **460.9** covers capacitors on motor circuits and adjusting the overload setting.
* **IEEE 1459:** definitions of active, reactive, and apparent power under sinusoidal and non-sinusoidal conditions.
* **Utility tariffs:** many utilities apply a PF adjustment below 0.90 or 0.95 lagging. Check the local rate schedule.
""")

# ---------------------------------------------------------------- problems
def tri_from_E_I_W(E, I, W):
    VA = E * I; PF = W / VA; Q = math.sqrt(VA ** 2 - W ** 2)
    return VA, PF, Q

VA, PF, Q = tri_from_E_I_W(240, 143, 24000)
ws.problem("A 240 V circuit has a load current of 143 A and draws 24,000 W. Find VA, VARs, PF (%), and θ.",
           [("1", "Apparent power", "VA = E × I", "240 × 143", f"{f(VA, 0)} VA"),
            ("2", "Reactive power", "VAR = √(VA² − W²)", f"√({f(VA, 0)}² − 24,000²)", f"{f(Q, 1)} VAR"),
            ("3", "Power factor", "PF = W ÷ VA", f"24,000 ÷ {f(VA, 0)}", f"{f(PF * 100, 2)} %"),
            ("4", "Angle", "θ = cos⁻¹ PF", f"cos⁻¹ {f(PF, 4)}", f"{f(acosd(PF))}°")],
           space=1.0, short=f"{f(VA, 0)} VA, {f(Q, 1)} VAR, {f(PF * 100, 2)}%, {f(acosd(PF))}°")
ws.problem("A 240 V circuit has a load current of 20 A at 90% PF lagging. Find VA, W, VAR, and θ.",
           [("1", "Apparent power", "VA = E × I", "240 × 20", "4,800 VA"),
            ("2", "True power", "W = VA × PF", "4,800 × 0.90", "4,320 W"),
            ("3", "Angle", "θ = cos⁻¹ 0.90", "", f"{f(acosd(0.9))}°"),
            ("4", "Reactive power", "VAR = VA × sin θ", f"4,800 × sin {f(acosd(0.9))}°", f"{f(4800 * math.sin(math.acos(0.9)), 1)} VAR")],
           space=1.0, short=f"4,800 VA, 4,320 W, {f(4800 * math.sin(math.acos(0.9)), 1)} VAR, {f(acosd(0.9))}°")
VA3 = 480 * 65
ws.problem("A 480 V single-phase load draws 65 A. A phase-angle meter shows the current lagging by 28°. Find kVA, kW, kVAR, and PF.",
           [("1", "Apparent power", "VA = E × I", "480 × 65", f"{f(VA3 / 1000, 2)} kVA"),
            ("2", "True power", "W = VA cos θ", f"{f(VA3, 0)} × cos 28°", f"{f(VA3 * cosd(28) / 1000, 2)} kW"),
            ("3", "Reactive", "VAR = VA sin θ", f"{f(VA3, 0)} × sin 28°", f"{f(VA3 * sind(28) / 1000, 2)} kVAR"),
            ("4", "PF", "PF = cos θ", "cos 28°", f"{f(cosd(28) * 100, 1)} % lag")],
           space=1.0, short=f"{f(VA3 / 1000, 2)} kVA, {f(VA3 * cosd(28) / 1000, 2)} kW, {f(VA3 * sind(28) / 1000, 2)} kVAR, {f(cosd(28) * 100, 1)}%")
ws.problem("A load uses 7.5 kW at 0.75 PF lagging from a 240 V supply. Find the current, kVA, and kVAR.",
           [("1", "Apparent power", "VA = W ÷ PF", "7,500 ÷ 0.75", "10,000 VA"),
            ("2", "Current", "I = VA ÷ E", "10,000 ÷ 240", f"{f(10000 / 240)} A"),
            ("3", "Reactive", "VAR = √(VA² − W²)", "√(10,000² − 7,500²)", f"{f(math.sqrt(1e8 - 7500 ** 2), 1)} VAR")],
           space=0.9, short=f"{f(10000 / 240)} A, 10 kVA, {f(math.sqrt(1e8 - 7500 ** 2) / 1000, 3)} kVAR")
W5, Q5 = 9000, 12000
ws.problem("A load has 9 kW of true power and 12 kVAR of inductive reactive power. Find kVA, PF, and θ.",
           [("1", "Apparent", "VA = √(W² + VAR²)", "√(9² + 12²) k", "15 kVA"),
            ("2", "PF", "PF = W ÷ VA", "9 ÷ 15", "60.0 % lag"),
            ("3", "Angle", "θ = tan⁻¹(VAR ÷ W)", "tan⁻¹(12 ÷ 9)", f"{f(math.degrees(math.atan2(12, 9)))}°")],
           space=0.9, short=f"15 kVA, 60%, {f(math.degrees(math.atan2(12, 9)))}°")
VAs = 4160 * 80; Ws = VAs * cosd(36.9); Qs = VAs * sind(36.9)
ws.problem("(Homework style.) A 4,160 V circuit has an 80 A load, and the current **leads** the voltage by 36.9°. (a) Find the kVA. (b) A 5,000 VAR capacitor bank is added (watts unchanged). Find the new kVA and the kW.",
           [("a", "Apparent power", "VA = E × I", "4,160 × 80", f"{f(VAs / 1000, 1)} kVA"),
            ("b1", "Watts", "W = VA cos θ", f"{f(VAs, 0)} × cos 36.9°", f"{f(Ws / 1000, 2)} kW"),
            ("b2", "Leading VARs", "VAR = VA sin θ", f"{f(VAs, 0)} × sin 36.9°", f"{f(Qs / 1000, 2)} kVAR"),
            ("b3", "New leading VARs", "VAR~C~ + 5,000", f"{f(Qs, 0)} + 5,000", f"{f((Qs + 5000) / 1000, 2)} kVAR"),
            ("b4", "New VA", "√(W² + VAR²)", f"√({f(Ws, 0)}² + {f(Qs + 5000, 0)}²)", f"{f(math.hypot(Ws, Qs + 5000) / 1000, 2)} kVA")],
           space=1.2, short=f"{f(VAs / 1000, 1)} kVA; {f(math.hypot(Ws, Qs + 5000) / 1000, 2)} kVA and {f(Ws / 1000, 2)} kW")
# mixed loads
L7 = [(5000, 0), (8000 * 0.8, 8000 * 0.6), (2400 * 0.5, 2400 * math.sin(math.acos(0.5)))]
W7 = sum(a for a, b in L7); Q7 = sum(b for a, b in L7); S7 = math.hypot(W7, Q7)
ws.problem("Three loads share a 240 V circuit: a 5 kW heater (PF 1), a motor drawing 8 kVA at 0.80 PF lagging, and a welder drawing 2.4 kVA at 0.50 PF lagging. Find total W, VAR, VA, PF, and line current. Then show why adding the VAs gives the wrong answer.",
           [("1", "Motor W, VAR", "W = VA × PF; VAR = VA × sin θ", "8,000 × 0.8; 8,000 × 0.6", "6,400 W; 4,800 VAR"),
            ("2", "Welder W, VAR", "same", "2,400 × 0.5; 2,400 × 0.866", f"1,200 W; {f(L7[2][1], 1)} VAR"),
            ("3", "Totals", "ΣW; ΣVAR", "5,000 + 6,400 + 1,200; 0 + 4,800 + 2,078.5", f"{f(W7, 0)} W; {f(Q7, 1)} VAR"),
            ("4", "Total VA", "√(W² + VAR²)", f"√({f(W7, 0)}² + {f(Q7, 1)}²)", f"{f(S7, 1)} VA"),
            ("5", "PF", "W ÷ VA", f"{f(W7, 0)} ÷ {f(S7, 1)}", f"{f(W7 / S7 * 100, 1)} % lag"),
            ("6", "Current", "I = VA ÷ E", f"{f(S7, 1)} ÷ 240", f"{f(S7 / 240)} A"),
            ("7", "Wrong method", "ΣVA", "5,000 + 8,000 + 2,400", "15,400 VA (too high)")],
           space=1.5, short=f"{f(W7, 0)} W, {f(Q7, 1)} VAR, {f(S7, 1)} VA, {f(W7 / S7 * 100, 1)}%, {f(S7 / 240)} A")
ws.problem("A motor draws 30 A at 0.70 PF lagging from a 240 V supply. Capacitors raise the PF to 0.95 lagging (watts unchanged). Find the new supply current and the percentage reduction.",
           [("1", "Watts", "W = E I PF", "240 × 30 × 0.70", "5,040 W"),
            ("2", "New VA", "VA = W ÷ PF", "5,040 ÷ 0.95", f"{f(5040 / 0.95, 1)} VA"),
            ("3", "New current", "I = VA ÷ E", f"{f(5040 / 0.95, 1)} ÷ 240", f"{f(5040 / 0.95 / 240)} A"),
            ("4", "Reduction", "(I~old~ − I~new~) ÷ I~old~", f"(30 − {f(5040 / 0.95 / 240)}) ÷ 30", f"{f((30 - 5040 / 0.95 / 240) / 30 * 100, 1)} %")],
           space=1.0, short=f"{f(5040 / 0.95 / 240)} A; {f((30 - 5040 / 0.95 / 240) / 30 * 100, 1)}% less")
ws.problem("How is true power calculated in a DC circuit? Why is that formula not complete for an AC motor circuit?",
           "**P = E × I.** In AC, E × I gives **apparent power (VA)**. When there is inductance or capacitance, current and voltage are out of phase, so true power is **P = E × I × cos θ** (VA × PF).",
           space=0.6, short="P = E × I; AC needs × cos θ")
ws.problem("A transformer is rated 25 kVA at 240 V. (a) What is its rated current? (b) How many kW can it supply to a 0.80 PF load? (c) To a unity-PF load? (d) Why is it rated in kVA, not kW?",
           [("a", "Rated current", "I = VA ÷ E", "25,000 ÷ 240", f"{f(25000 / 240)} A"),
            ("b", "kW at 0.80 PF", "W = VA × PF", "25 × 0.80", "20 kW"),
            ("c", "kW at 1.0 PF", "W = VA × PF", "25 × 1.0", "25 kW")],
           space=1.0, short=f"{f(25000 / 240)} A; 20 kW; 25 kW; heating depends on current (VA), not on the load's PF")
ws.problem("True or False: (a) VARs can be measured with a wattmeter. (b) A load with leading PF is capacitive. (c) Watts can never exceed VA. (d) Adding capacitors to a leading load improves PF.",
           "(a) **False**: a wattmeter reads true power only. (b) **True.** (c) **True**: W = VA × PF and PF ≤ 1. (d) **False**: it makes the PF more leading (worse).",
           space=0.6, short="F, T, T, F")

ws.section_problems("Assume single-phase unless stated. Give PF as a percentage where asked.")
ws.section_answers()
ws.write()
