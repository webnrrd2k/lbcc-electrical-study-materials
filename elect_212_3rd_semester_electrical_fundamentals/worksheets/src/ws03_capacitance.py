"""Worksheet 03 — Capacitance and capacitive reactance."""
import math

import matplotlib.pyplot as plt
import numpy as np

import figs
from figs import BLUE, RED, GREEN
from wslib import Worksheet, f, g, eng, par, PI

ws = Worksheet(3, "capacitance_capacitive_reactance", "Capacitance and Capacitive Reactance", [
    ("Course week", "Week 3 (9/14): Capacitors, capacitance, capacitive reactance"),
    ("Read", "Delmar Unit 19 (Capacitors) and Unit 20 (Capacitance in AC Circuits)"),
    ("Homework", "212 Capacitive Reactance Practice No. 2"),
    ("You should be able to", "Explain how a capacitor stores charge; calculate X~C~, current, and VARs; combine capacitors in series and parallel; describe the 90° lead; calculate RC time constants; and discharge a capacitor safely."),
])

def xc(fq, C):
    return 1 / (2 * PI * fq * C)

# ---------------------------------------------------------------- figures
figs.sine_plot("03_ice.png", [(1.0, 0, "voltage e", BLUE), (0.7, 90, "current i (leads 90°)", RED, "--")],
               cycles=2, title="Pure capacitance: current LEADS voltage by 90° (ICE)", h=2.4)
fig, ax = plt.subplots(figsize=(6.2, 2.6))
fr = np.linspace(5, 400, 200)
for C, c in [(10e-6, BLUE), (25e-6, RED), (50e-6, GREEN)]:
    ax.plot(fr, xc(fr, C), c=c, lw=2, label=f"C = {int(C * 1e6)} µF")
ax.axvline(60, c="k", ls=":", lw=1); ax.text(63, 520, "60 Hz", fontsize=9)
ax.set_ylim(0, 600); ax.set_xlabel("frequency (Hz)"); ax.set_ylabel("X$_C$ (Ω)"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
ax.set_title("X$_C$ FALLS as frequency rises (X$_C$ → ∞ at DC)", fontsize=10.5)
figs.save(fig, "03_xc_vs_f.png")
# capacitor construction
fig, ax = figs.new(5.2, 2.4, (-0.5, 6.5), (-0.6, 2.6))
ax.add_patch(plt.Rectangle((2.2, 0), 0.25, 2, fc="#b0b0b0", ec="k"))
ax.add_patch(plt.Rectangle((3.35, 0), 0.25, 2, fc="#b0b0b0", ec="k"))
ax.add_patch(plt.Rectangle((2.45, 0), 0.9, 2, fc="#fdebd0", ec="none"))
for y in np.linspace(0.2, 1.8, 6):
    ax.text(2.33, y, "+", ha="center", va="center", fontsize=9, color=RED)
    ax.text(3.47, y, "−", ha="center", va="center", fontsize=11, color=BLUE)
figs.wire(ax, [(0.2, 1), (2.2, 1)]); figs.wire(ax, [(3.6, 1), (5.6, 1)])
figs.label(ax, 2.9, 2.35, "dielectric (insulator)", size=9)
figs.label(ax, 2.9, -0.35, "plates: area A, spacing d", size=9)
figs.label(ax, 5.2, 1.6, "C = εA ÷ d", size=10, c=RED)
figs.save(fig, "03_construction.png")
figs.series_circuit("03_series_C.png", [("C", "C$_1$ = 20 µF"), ("C", "C$_2$ = 30 µF")], src="240 V, 60 Hz", w=4.6)

# ---------------------------------------------------------------- content
ws.h(1, "1. The Main Idea")
ws.md("""
A **capacitor** is two conducting plates separated by an insulator called the **dielectric**. Connect it to a voltage and electrons pile up on one plate and leave the other, so the capacitor **stores charge** in the electric field between the plates. Disconnect it and the charge stays: a capacitor can hold a dangerous voltage long after the power is off.
""")
ws.fig("03_construction.png", "A capacitor: two plates and a dielectric. More area, less spacing, or a better dielectric gives more capacitance.", 52)
ws.md("""
**Capacitance (C)** is the ability to store charge, measured in **farads (F)**. Practical capacitors are measured in µF, nF, and pF. A capacitor **opposes any change in voltage**: to change its voltage you must move charge on or off its plates, which takes current and time.

On **DC**, a capacitor charges up and then current stops. It **blocks DC**. On **AC**, the voltage keeps reversing, so the capacitor keeps charging, discharging, and recharging the other way. Current flows back and forth in the circuit continuously, even though no electrons cross the dielectric. The opposition to that AC current is **capacitive reactance, X~C~**:
""")
ws.eq("X<sub>C</sub> = 1 ÷ (2πfC)")
ws.md("""
Notice the **reciprocal**. Higher frequency or more capacitance means *less* opposition, which is the opposite of an inductor.
""")
ws.figs([("03_xc_vs_f.png", "X~C~ is inversely proportional to frequency.", 48), ("03_ice.png", "Current leads; voltage lags.", 48)])

ws.h(1, "2. The Math")
ws.md("""
| Quantity | Formula | Notes |
|---|---|---|
| Capacitive reactance | X~C~ = 1 ÷ (2πfC) | C in **farads** (µF × 10^−6^) |
| Capacitance from X~C~ | C = 1 ÷ (2πfX~C~) | |
| Current | I = E ÷ X~C~ | |
| Reactive power | VARs~C~ = E × I = I^2^X~C~ = E^2^ ÷ X~C~ | Zero true power for an ideal capacitor |
| Charge | Q = C × E | coulombs |
| Construction | C = ε × A ÷ d | Area up or spacing down gives more C |
| **Parallel capacitors** | C~T~ = C~1~ + C~2~ + … | **Add**, like series resistors |
| **Series capacitors** | 1/C~T~ = 1/C~1~ + 1/C~2~ + … | **Reciprocals**, like parallel resistors |
| Reactances | Series: X~CT~ = ΣX~C~; parallel: reciprocals | X~C~ combines like resistance |
| Series voltage split | E~x~ = E~T~ × C~T~ ÷ C~x~ | **Smallest C gets the largest voltage** |
| Time constant | τ = R × C | 63.2% charged in 1τ; essentially full in 5τ |
| Stored energy | W = ½CE^2^ | joules |
""")
ws.md("""
**Phase.** In a pure capacitor, current **leads** voltage by **90°**. Memory aid: ELI the **ICE** man. In a capacitor (C), I comes before E.
""")

ws.h(1, "3. Going Deeper")
ws.md("""
**Why does current lead?** Capacitor current is proportional to how fast the voltage changes: i = C × Δe/Δt. A sine wave changes fastest as it crosses zero, so the current is largest when the voltage is zero and is zero when the voltage peaks. The current therefore reaches its peak a quarter-cycle *before* the voltage does.

**Energy sloshes, just as in an inductor, but on the opposite quarter-cycles.** While the capacitor charges it stores energy in its electric field. While it discharges it returns that energy. The average true power is zero, and the back-and-forth flow is reactive power. Because capacitive VARs peak exactly when inductive VARs reverse, **a capacitor can supply the reactive power an inductive load needs.** That is power-factor correction (Worksheet 10).

**Combining capacitors is "backward."** Putting plates in parallel adds plate area, so the capacitances add. Putting capacitors in series is like increasing the plate spacing, so the total capacitance goes down. Reactance, though, combines like resistance: series reactances add.
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* **Dielectric constant (k)** describes how much a material increases C compared with air: air ≈ 1, paper ≈ 2–4, mica ≈ 5–7, ceramic from about 10 up to thousands.
* **Voltage rating** is the highest voltage the dielectric can withstand. In AC service it must exceed the **peak** voltage with margin.
* **Types:** film (polypropylene) for motor-run and PF correction; non-polarized electrolytic for motor-start (intermittent duty only); polarized electrolytic for DC (power supplies, VFD DC bus); ceramic for small values.
* **Real capacitors** have some leakage and an *equivalent series resistance (ESR)*, so their phase angle is slightly less than 90°. Film capacitors are very close to ideal.
""")

ws.h(1, "5. Worked Examples")
C = 26.5e-6
X = xc(60, C)
ws.calc([
    ("1", "Capacitive reactance", "X~C~ = 1 ÷ (2πfC)", "1 ÷ (2π × 60 × 26.5 × 10⁻⁶)", f"{f(X)} Ω"),
    ("2", "Current", "I = E ÷ X~C~", f"120 V ÷ {f(X)} Ω", f"{f(120 / X, 3)} A"),
    ("3", "Reactive power", "VARs~C~ = E × I", f"120 × {f(120 / X, 4)}", f"{f(120 ** 2 / X)} VAR"),
    ("4", "X~C~ at 120 Hz", "X~C~ ∝ 1/f", f"{f(X)} ÷ 2", f"{f(X / 2)} Ω"),
    ("5", "Peak voltage on C", "E~p~ = 1.414 × E", "1.414 × 120 V", f"{f(120 * math.sqrt(2))} V"),
], title="Example A — A 26.5 µF capacitor on 120 V, 60 Hz", note="A capacitor rated at least 200 VAC (motor-run capacitors are typically 370 or 440 VAC) is needed here.")

C1, C2 = 20e-6, 30e-6
CT = par(C1, C2); XT = xc(60, CT); I = 240 / XT
ws.fig("03_series_C.png", "Example B: series capacitors", 52)
ws.calc([
    ("1", "Total capacitance", "C~T~ = C~1~C~2~ ÷ (C~1~ + C~2~)", "(20 × 30) ÷ (20 + 30) µF", f"{f(CT * 1e6)} µF"),
    ("2", "Total reactance", "X~CT~ = 1 ÷ (2πfC~T~)", "1 ÷ (2π × 60 × 12 µF)", f"{f(XT)} Ω"),
    ("3", "Current", "I = E ÷ X~CT~", f"240 ÷ {f(XT)}", f"{f(I, 3)} A"),
    ("4", "Voltage on C~1~ (20 µF)", "E~1~ = E~T~ × C~T~ ÷ C~1~", "240 × 12 ÷ 20", f"{f(240 * CT / C1)} V"),
    ("5", "Voltage on C~2~ (30 µF)", "E~2~ = E~T~ × C~T~ ÷ C~2~", "240 × 12 ÷ 30", f"{f(240 * CT / C2)} V"),
], title="Example B — 20 µF and 30 µF in series on 240 V, 60 Hz",
   note="The SMALLER capacitor takes the LARGER voltage (144 V vs 96 V). Check: 144 + 96 = 240 V.")

R, Cc = 10e3, 470e-6
tau = R * Cc
ws.calc([
    ("1", "Time constant", "τ = RC", "10 kΩ × 470 µF", f"{f(tau, 1)} s"),
    ("2", "Time to discharge", "≈ 5τ", f"5 × {f(tau, 1)} s", f"{f(5 * tau, 1)} s"),
    ("3", "Voltage after 1τ", "e = E × 0.368", "400 V × 0.368", f"{f(400 * math.exp(-1), 1)} V"),
    ("4", "Voltage after 5τ", "e = E × e^−5^", "400 V × 0.00674", f"{f(400 * math.exp(-5), 2)} V"),
    ("5", "Stored energy at 400 V", "W = ½CE²", "0.5 × 470 µF × 400²", f"{f(0.5 * Cc * 400 ** 2, 1)} J"),
], title="Example C — Discharging a 470 µF capacitor charged to 400 V through a 10 kΩ bleeder")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Capacitors stay charged after the power is off", """
* Motor start and run capacitors, power-factor-correction banks, and VFD/UPS DC bus capacitors can hold **lethal voltage for minutes**, and longer if the bleeder resistor has failed.
* **Procedure:** de-energize, wait the time on the label, then discharge with a **resistor discharge tool** (not a screwdriver: the dead short can weld or explode things and throw molten metal), then **verify zero with a meter**. Leave a shorting jumper on large capacitors while you work.
* **Dielectric absorption:** a large capacitor that was discharged and then left open can "recover" a significant voltage. Re-check before touching.
""")
ws.box("danger", "Overvoltage, polarity, and failure", """
* A **polarized electrolytic** capacitor connected backward, or on AC, can vent or explode.
* Exceeding the voltage rating punctures the dielectric, which can mean a short circuit and fire. On AC remember the **peak**.
* A failed (shorted) motor capacitor puts full line current through the start winding and quickly burns it out.
* Power-factor capacitors left on a lightly loaded system can raise the voltage. They can also *resonate* with system inductance and magnify harmonics (Worksheets 08 and 10).
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **On DC, after charging, X~C~ is effectively infinite** and current stops (only leakage flows). During charging, though, current flows, and the initial inrush into a discharged capacitor is limited only by the circuit resistance.
* **Electrolytic capacitors are not exact.** Tolerances of −10%/+50% are common, so calculated values are approximate. Motor-run film capacitors are typically ±5–6%.
* **Series capacitors don't share voltage exactly** on DC. Leakage, not capacitance, sets the split, so designers add equalizing resistors across each one.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* Combining series and parallel capacitors with the resistor rules. **Capacitors are backward:** parallel adds, series uses reciprocals.
* Forgetting µF → F (× 10^−6^). 1/(2π × 60 × 26.5) gives 0.0001 Ω, which is obviously wrong.
* Thinking X~C~ rises with frequency. It **falls**.
* Mixing up the phase: capacitor current **leads**, inductor current **lags**.
* Thinking current flows *through* the dielectric. It does not. Charge moves onto one plate and off the other, so the *circuit* current is real while the dielectric only polarizes.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* In series capacitors, the **smallest capacitor has the largest X~C~ and therefore the largest voltage.** Check its voltage rating.
* Capacitive VARs and inductive VARs **cancel** each other (they are 180° apart). This one fact explains PF correction and resonance.
* Replacing a motor-run capacitor with "something close" changes the motor's current and torque. Match **µF** (±5%) and use an **equal or higher voltage rating**.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC Article 460 (Capacitors):** 460.6 requires a discharge means that reduces residual voltage to **50 V or less within 1 minute** (installations of 1000 V or less). 460.8(A) sizes capacitor conductors at **≥ 135%** of rated capacitor current. 460.9 covers motor PF capacitors and adjusting the motor overload setting.
* **NFPA 70E Article 360:** safety-related requirements for capacitors (stored-energy hazards, discharge, grounding).
* **IEEE 18:** shunt power capacitors (overvoltage and over-kvar tolerance). **UL 810:** capacitors.
* **Vendor practice:** motor-run capacitors are labeled with µF ±%, VAC (370 or 440), and a protection rating (for example "P2": internally protected against case rupture). Start capacitors are intermittent duty and often have a bleeder resistor across the terminals.
""")

# ---------------------------------------------------------------- problems
ws.problem("Find X~C~ for a 10 µF capacitor at (a) 60 Hz, (b) 120 Hz, (c) 1 kHz.",
           [("a", "X~C~ at 60 Hz", "1 ÷ (2πfC)", "1 ÷ (2π × 60 × 10 µF)", f"{f(xc(60, 1e-5))} Ω"),
            ("b", "X~C~ at 120 Hz", "1 ÷ (2πfC)", "1 ÷ (2π × 120 × 10 µF)", f"{f(xc(120, 1e-5))} Ω"),
            ("c", "X~C~ at 1 kHz", "1 ÷ (2πfC)", "1 ÷ (2π × 1000 × 10 µF)", f"{f(xc(1000, 1e-5))} Ω")],
           space=0.9, short=f"{f(xc(60, 1e-5))}, {f(xc(120, 1e-5))}, {f(xc(1000, 1e-5))} Ω")
ws.problem("What capacitance gives 50 Ω of reactance at 60 Hz?",
           [("1", "Capacitance", "C = 1 ÷ (2πfX~C~)", "1 ÷ (2π × 60 × 50)", f"{f(1e6 / (2 * PI * 60 * 50))} µF")],
           space=0.6, short=f"{f(1e6 / (2 * PI * 60 * 50))} µF")
X3 = xc(60, 35e-6)
ws.problem("A 35 µF motor-run capacitor is connected to 240 V, 60 Hz. Find X~C~, I, and VARs. What is the peak voltage it must withstand?",
           [("1", "Reactance", "X~C~ = 1 ÷ (2πfC)", "1 ÷ (2π × 60 × 35 µF)", f"{f(X3)} Ω"),
            ("2", "Current", "I = E ÷ X~C~", f"240 ÷ {f(X3)}", f"{f(240 / X3, 3)} A"),
            ("3", "VARs", "VARs = E × I", f"240 × {f(240 / X3, 4)}", f"{f(240 ** 2 / X3)} VAR"),
            ("4", "Peak voltage", "E~p~ = 1.414 × E", "1.414 × 240", f"{f(240 * math.sqrt(2))} V")],
           space=1.0, short=f"{f(X3)} Ω, {f(240 / X3, 3)} A, {f(240 ** 2 / X3)} VAR, {f(240 * math.sqrt(2))} V")
Cs = [10e-6, 15e-6, 30e-6]
ws.problem("Find the total capacitance of 10 µF, 15 µF, and 30 µF (a) in parallel and (b) in series.",
           [("a", "Parallel", "C~T~ = ΣC", "10 + 15 + 30 µF", "55 µF"),
            ("b", "Series", "C~T~ = 1 ÷ Σ(1/C)", "1 ÷ (1/10 + 1/15 + 1/30)", f"{f(par(*Cs) * 1e6)} µF")],
           space=0.9, short="55 µF; 5 µF")
CT5 = par(4e-6, 12e-6)
ws.problem("A 4 µF and a 12 µF capacitor are in series across 480 V, 60 Hz. Find C~T~, X~CT~, I, and the voltage across each capacitor. Would a 370 VAC rating be adequate for the 4 µF capacitor?",
           [("1", "Total C", "C~T~ = C~1~C~2~ ÷ (C~1~ + C~2~)", "(4 × 12) ÷ 16 µF", "3 µF"),
            ("2", "Reactance", "X~CT~ = 1 ÷ (2πfC~T~)", "1 ÷ (2π × 60 × 3 µF)", f"{f(xc(60, CT5))} Ω"),
            ("3", "Current", "I = E ÷ X~CT~", f"480 ÷ {f(xc(60, CT5))}", f"{f(480 / xc(60, CT5), 4)} A"),
            ("4", "E on 4 µF", "E = E~T~ × C~T~ ÷ C~1~", "480 × 3 ÷ 4", "360 V"),
            ("5", "E on 12 µF", "E = E~T~ × C~T~ ÷ C~2~", "480 × 3 ÷ 12", "120 V")],
           space=1.2, short="3 µF; 884.19 Ω; 0.5429 A; 360 V and 120 V; marginal (no margin for high line)")
ws.problem("Three capacitive reactances of 30 Ω, 60 Ω, and 90 Ω are connected in series to 120 V. Find X~CT~, I, and the voltage across the 90 Ω reactance.",
           [("1", "Total X~C~", "X~CT~ = ΣX~C~", "30 + 60 + 90", "180 Ω"),
            ("2", "Current", "I = E ÷ X~CT~", "120 ÷ 180", f"{f(120 / 180, 4)} A"),
            ("3", "E on 90 Ω", "E = I × X~C~", f"{f(120 / 180, 4)} × 90", "60 V")],
           space=0.9, short="180 Ω, 0.6667 A, 60 V")
ws.problem("A capacitor draws 1.5 A from 120 V, 60 Hz. What current will it draw at 50 Hz? Explain why the answer is the opposite of what an inductor would do.",
           [("1", "X~C~ at 60 Hz", "X~C~ = E ÷ I", "120 ÷ 1.5", "80 Ω"),
            ("2", "X~C~ at 50 Hz", "X~C~ ∝ 1/f", "80 × 60/50", "96 Ω"),
            ("3", "I at 50 Hz", "I = E ÷ X~C~", "120 ÷ 96", "1.25 A")],
           space=0.9, short="1.25 A (X_C rises as f falls)".replace("X_C", "X~C~"))
ws.problem("A 2,200 µF filter capacitor in a 24 V DC supply has a 1 kΩ bleeder resistor. Find τ and the time to fully discharge. How much energy is stored at 34 V?",
           [("1", "Time constant", "τ = RC", "1000 × 0.0022", "2.2 s"),
            ("2", "Discharge time", "≈ 5τ", "5 × 2.2 s", "11 s"),
            ("3", "Energy", "W = ½CE²", "0.5 × 0.0022 × 34²", f"{f(0.5 * 0.0022 * 34 ** 2, 3)} J")],
           space=0.9, short=f"2.2 s, 11 s, {f(0.5 * 0.0022 * 34 ** 2, 3)} J")
ws.problem("NEC 460.6 requires a capacitor's residual voltage to fall to 50 V or less within 1 minute. A 100 µF PF capacitor is charged to a peak of 679 V. What is the largest discharge resistance that meets this? (Hint: e = E × e^−t/τ^, so τ = t ÷ ln(E/50).)",
           [("1", "Required τ", "τ = t ÷ ln(E~0~ ÷ 50)", "60 s ÷ ln(679 ÷ 50)", f"{f(60 / math.log(679 / 50), 2)} s"),
            ("2", "Max resistance", "R = τ ÷ C", f"{f(60 / math.log(679 / 50), 3)} ÷ 100 µF", f"{f(60 / math.log(679 / 50) / 100e-6 / 1000, 1)} kΩ")],
           space=0.9, short=f"≈{f(60 / math.log(679 / 50) / 100e-6 / 1000, 0)} kΩ")
ws.problem("True or False: (a) Capacitors block DC once charged. (b) Capacitive reactance increases with frequency. (c) Capacitors in parallel add like resistors in series. (d) In a pure capacitor, current lags voltage.",
           "(a) **True.** (b) **False**: X~C~ decreases with frequency. (c) **True.** (d) **False**: current **leads** by 90°.",
           space=0.6, short="T, F, T, F")
ws.problem("You are replacing a 45/5 µF, 440 VAC dual run capacitor on an A/C condenser. The supply house has 45/5 µF in 370 VAC and 45/7.5 µF in 440 VAC. Which do you choose, and why?",
           "Neither is ideal. The voltage rating may go **up but not down**, and the µF must match within about ±5–6%. The 370 VAC part is lower than the original 440 VAC rating, and the 7.5 µF fan section is 50% too large (the fan motor would draw the wrong current and run hot). Get the correct 45/5 µF, 440 VAC part (or two separate 45 µF and 5 µF capacitors rated ≥ 440 VAC).",
           space=0.8, short="Neither; get 45/5 µF ≥ 440 VAC")

ws.section_problems("Assume 60 Hz and ideal capacitors unless stated. 1 µF = 1 × 10⁻⁶ F.")
ws.section_answers()
ws.write()
