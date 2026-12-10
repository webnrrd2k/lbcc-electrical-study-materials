"""Worksheet 12 — Three-phase wye and delta systems."""
import math

import matplotlib.pyplot as plt
import numpy as np

import figs
from figs import BLUE, RED, GREEN, ORANGE, GREY
from wslib import Worksheet, f, g, n, P, pol, SQ3

ws = Worksheet(12, "three_phase_wye_delta", "Three-Phase Wye and Delta Systems", [
    ("Course week", "Labs 5–7 (October); supports transformer weeks 13–14"),
    ("Read", "Delmar Unit 26 (Three-Phase Circuits); Unit 28 (Three-Phase Transformers) for connections"),
    ("Labs", "Lab 5: Three-Phase Wye System; Lab 6: Three-Phase Delta System; Lab 7: Three-Phase Circuit Calculations"),
    ("You should be able to", "Use the √3 relationships for wye and delta; calculate three-phase power; find wye neutral current for unbalanced loads; and recognize high-leg, harmonic-neutral, and phase-loss hazards."),
])

# ---------------------------------------------------------------- figures
fig, ax = plt.subplots(figsize=(7, 2.4))
t = np.linspace(0, 720, 1000)
for ph, c, lab in [(0, "k", "A (0°)"), (-120, RED, "B (−120°)"), (120, BLUE, "C (+120°)")]:
    ax.plot(t, np.sin(np.radians(t + ph)), c=c, lw=2, label=lab)
ax.axhline(0, c="k", lw=0.6); ax.set_xticks(range(0, 721, 120)); ax.set_xlim(0, 720); ax.grid(alpha=0.3)
ax.legend(fontsize=8.5, ncol=3, loc="lower left"); ax.set_xlabel("electrical degrees")
ax.set_title("Three phases, 120° apart (sequence A-B-C)", fontsize=10.5)
figs.save(fig, "12_waves.png")

def wye_delta():
    fig, axs = plt.subplots(1, 2, figsize=(8, 3.4))
    for ax in axs:
        ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-2.4, 2.4); ax.set_ylim(-1.9, 2.2)
    ax = axs[0]
    pts = [(0, 1.4), (-1.21, -0.7), (1.21, -0.7)]
    for (x, y), lab in zip(pts, "ABC"):
        figs.inductor(ax, (0, 0), (x, y), loops=4, c=BLUE)
        ax.plot([x, x * 1.45], [y, y * 1.45], c="k", lw=1.8)
        ax.text(x * 1.6, y * 1.6, lab, ha="center", va="center", fontsize=11)
    ax.plot([0, 0.9], [0, -0.0], c=GREY, lw=1.8, ls="-")
    ax.plot([0.9, 2.0], [0, 0], c=GREY, lw=1.8); ax.text(2.05, 0.12, "N", fontsize=11)
    ax.text(-2.3, 1.9, "WYE (star)", fontsize=11, color=BLUE, weight="bold")
    ax.text(-2.3, -1.75, "E$_L$ = √3 × E$_{ph}$    I$_L$ = I$_{ph}$", fontsize=10)
    ax = axs[1]
    pts = [(0, 1.5), (-1.3, -0.75), (1.3, -0.75)]
    for i in range(3):
        figs.inductor(ax, pts[i], pts[(i + 1) % 3], loops=4, c=GREEN, side=-1)
    for (x, y), lab in zip(pts, "ABC"):
        ax.plot([x, x * 1.35], [y, y * 1.35], c="k", lw=1.8)
        ax.text(x * 1.5, y * 1.5, lab, ha="center", va="center", fontsize=11)
    ax.text(-2.3, 1.9, "DELTA", fontsize=11, color=GREEN, weight="bold")
    ax.text(-2.3, -1.75, "E$_L$ = E$_{ph}$    I$_L$ = √3 × I$_{ph}$", fontsize=10)
    figs.save(fig, "12_wye_delta.png")
wye_delta()
figs.phasors("12_phasors.png", [(P(1, 90), "E$_{AN}$", "k"), (P(1, -30), "E$_{BN}$", RED), (P(1, 210), "E$_{CN}$", BLUE),
                                (P(1, 90) - P(1, -30), "E$_{AB}$ = √3∠120°", GREEN)], title="Line voltage = difference of two phase voltages", size=3.6, lim=2.0)

# ---------------------------------------------------------------- content
ws.h(1, "1. The Main Idea")
ws.md("""
A three-phase generator has three windings spaced 120° apart around its stator, so it produces **three sine waves 120° apart**. Compared with single-phase, three-phase delivers **constant (non-pulsing) total power**, produces a **rotating magnetic field** that starts motors without any help, and moves the same power with about **75% of the copper**. Nearly all generation, transmission, and industrial distribution is three-phase.
""")
ws.fig("12_waves.png", "", 80)
ws.md("""
The three windings (or loads) can be connected two ways:
""")
ws.fig("12_wye_delta.png", "Wye: windings meet at a common neutral point. Delta: windings form a closed triangle.", 85)
ws.md("""
* **Wye (Y, star):** one end of each winding goes to a common point, the **neutral**. The **line** voltage (between two lines) is √3 times the **phase** voltage (line to neutral). Example: 208Y/120 V and 480Y/277 V.
* **Delta (Δ):** windings connected end to end in a loop. The line voltage equals the phase voltage, but each **line** current is √3 times the **phase** (winding) current. Example: 240 V or 480 V delta.
""")

ws.h(1, "2. The Math")
ws.md("""
| Quantity | Wye | Delta |
|---|---|---|
| Line voltage | **E~L~ = √3 × E~ph~** (1.732) | E~L~ = E~ph~ |
| Line current | I~L~ = I~ph~ | **I~L~ = √3 × I~ph~** |
| Phase voltage | E~ph~ = E~L~ ÷ √3 | E~ph~ = E~L~ |
| Phase current | I~ph~ = I~L~ | I~ph~ = I~L~ ÷ √3 |
| Neutral current (balanced) | 0 | (no neutral) |
""")
ws.md("""
**Three-phase power (balanced, either connection):**
""")
ws.eq("VA = √3 × E<sub>L</sub> × I<sub>L</sub> &nbsp;&nbsp;&nbsp; W = √3 × E<sub>L</sub> × I<sub>L</sub> × PF &nbsp;&nbsp;&nbsp; VAR = √3 × E<sub>L</sub> × I<sub>L</sub> × sin θ")
ws.md("""
Equivalent per-phase form: VA = 3 × E~ph~ × I~ph~. **Line current from power:** I~L~ = VA ÷ (√3 × E~L~) = W ÷ (√3 × E~L~ × PF).

**Unbalanced wye neutral current:** I~N~ = **I**~A~ + **I**~B~ + **I**~C~ (phasor sum). For resistive loads on a 120°-apart system:
""")
ws.eq("I<sub>N</sub> = √(I<sub>A</sub><sup>2</sup> + I<sub>B</sub><sup>2</sup> + I<sub>C</sub><sup>2</sup> − I<sub>A</sub>I<sub>B</sub> − I<sub>B</sub>I<sub>C</sub> − I<sub>C</sub>I<sub>A</sub>)")
ws.md("""
**Balanced delta-to-wye load conversion:** Z~Y~ = Z~Δ~ ÷ 3, and Z~Δ~ = 3 × Z~Y~.
""")

ws.h(1, "3. Going Deeper")
ws.fig("12_phasors.png", "Why √3: the line voltage is the phasor difference of two phase voltages 120° apart.", 42)
ws.md("""
**Where √3 comes from.** In a wye, the voltage between lines A and B is **E**~AN~ − **E**~BN~. Two phasors of length 1 that are 120° apart have a difference of length 2 × cos 30° = √3 = 1.732. The same geometry makes delta line currents √3 times the phase currents, because each line current is the difference of two winding currents. So 120 V × 1.732 = 208 V, and 277 V × 1.732 = 480 V.

**Why balanced neutral current is zero.** Three equal currents 120° apart sum to zero at every instant (draw them tip to tail and they close into a triangle). Unbalance leaves a residue that returns on the neutral.

**Triplen harmonics break the rule.** Electronic loads draw current pulses rich in the **3rd harmonic** (180 Hz) and other triplens (9th, 15th, …). For the 3rd harmonic, the three phase shifts of 120° become 360°: all three are **in phase**, so they **add** in the neutral instead of cancelling. A 208Y/120 V panel full of computers can have neutral current up to about 1.7 × phase current, with *balanced* loads. This is why NEC 310.15(E)(3) counts the neutral as current-carrying, and why "oversized neutral" panels and K-rated transformers exist (Worksheet 18).
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* **Phase sequence (rotation):** A-B-C vs. A-C-B. Swapping any two lines reverses a three-phase motor. Check with a phase-rotation meter before connecting a motor.
* **Common systems:** 208Y/120 V (commercial); 480Y/277 V (industrial and commercial lighting); 240 V Δ with a 120/240 V high leg; 480 V Δ (ungrounded or corner-grounded); 4,160 V and up for medium voltage.
* **Color conventions** (not NEC-mandated except the high leg and neutral; NEC 210.5(C) requires a posted identification scheme): 208/120: black, red, blue. 480/277: brown, orange, yellow. Neutral: white (120) or gray (277). High leg: **orange** (NEC 110.15).
* **Power is the same per phase in balanced systems,** so solve one phase and multiply by 3.
""")

ws.h(1, "5. Worked Examples")
El, Ip = 208, 0
ws.calc([
    ("1", "Phase voltage", "E~ph~ = E~L~ ÷ √3", "208 ÷ 1.732", f"{f(208 / SQ3)} V"),
    ("2", "Phase current (each 12 Ω)", "I~ph~ = E~ph~ ÷ R", f"{f(208 / SQ3)} ÷ 12", f"{f(208 / SQ3 / 12)} A"),
    ("3", "Line current", "I~L~ = I~ph~ (wye)", "", f"{f(208 / SQ3 / 12)} A"),
    ("4", "Total power", "W = √3 E~L~ I~L~ PF", f"1.732 × 208 × {f(208 / SQ3 / 12)} × 1", f"{f(SQ3 * 208 * 208 / SQ3 / 12, 0)} W"),
    ("5", "Check: per phase × 3", "3 × I²R", f"3 × {f(208 / SQ3 / 12)}² × 12", f"{f(3 * (208 / SQ3 / 12) ** 2 * 12, 0)} W"),
], title="Example A — Balanced wye load: three 12 Ω heaters in wye on 208 V, 3Φ")
ws.calc([
    ("1", "Phase voltage", "E~ph~ = E~L~ (delta)", "", "208 V"),
    ("2", "Phase current", "I~ph~ = E~ph~ ÷ R", "208 ÷ 12", f"{f(208 / 12)} A"),
    ("3", "Line current", "I~L~ = √3 × I~ph~", f"1.732 × {f(208 / 12)}", f"{f(SQ3 * 208 / 12)} A"),
    ("4", "Total power", "W = √3 E~L~ I~L~", f"1.732 × 208 × {f(SQ3 * 208 / 12)}", f"{f(3 * 208 ** 2 / 12, 0)} W"),
], title="Example B — Same three 12 Ω heaters reconnected in delta on 208 V",
   note="Delta gives 3× the power of wye with the same resistors (each gets √3 times the voltage, and P ∝ E²).")
IA, IB, IC = 20, 12, 8
IN = abs(P(IA, 0) + P(IB, -120) + P(IC, 120))
ws.calc([
    ("1", "Phasor sum", "I~N~ = I~A~∠0° + I~B~∠−120° + I~C~∠120°", "20∠0° + 12∠−120° + 8∠120°", pol(P(IA, 0) + P(IB, -120) + P(IC, 120))),
    ("2", "Shortcut formula", "√(ΣI² − I~A~I~B~ − I~B~I~C~ − I~C~I~A~)", "√(400 + 144 + 64 − 240 − 96 − 160)", f"{f(IN)} A"),
], title="Example C — Unbalanced 208Y/120 V lighting: 20 A, 12 A, and 8 A (resistive)")
kW, pf, El = 50, 0.85, 480
IL = kW * 1000 / (SQ3 * El * pf)
ws.calc([
    ("1", "Line current", "I~L~ = W ÷ (√3 E~L~ PF)", "50,000 ÷ (1.732 × 480 × 0.85)", f"{f(IL)} A"),
    ("2", "kVA", "kVA = √3 E~L~ I~L~ ÷ 1000", f"1.732 × 480 × {f(IL)} ÷ 1000", f"{f(kW / pf)} kVA"),
    ("3", "kVAR", "√(kVA² − kW²)", f"√({f(kW / pf)}² − 50²)", f"{f(math.sqrt((kW / pf) ** 2 - kW ** 2))} kVAR"),
], title="Example D — A 50 kW, 0.85 PF load on 480 V, 3Φ")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Three-phase hazards", """
* **High-leg (wild-leg) delta:** on a 120/240 V four-wire delta, the "B" phase measures **208 V to neutral**. It must be marked **orange** (NEC 110.15) and placed in the **B (center) position** of panelboards (NEC 408.3(E)). A 120 V load on it is destroyed.
* **Phase loss (single-phasing):** a blown fuse or open conductor leaves a three-phase motor running on two lines. Its current rises sharply and it overheats or won't restart. Overload relays in all three phases (NEC 430.37) and phase-loss monitors protect against this.
* **Neutral overheating from triplen harmonics** in 208Y/120 and 480Y/277 systems, even with balanced phase currents.
* **Ungrounded delta systems:** the first ground fault doesn't trip anything; a second fault on another phase is a line-to-line short. Ground detectors are required (NEC 250.21(B)).
* **Wrong rotation:** pumps, fans, and conveyors run backward, which can cause mechanical damage and injury. Verify rotation before coupling loads.
* **Arc flash** energy on 480 V three-phase gear is high. Read the label (NEC 110.16) and wear PPE per NFPA 70E.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **√3 rules assume a balanced, symmetrical system.** With unbalanced loads, solve each phase separately and add the currents as phasors.
* **I~N~ = 0 only for balanced *linear* loads.** Triplen harmonics add in the neutral.
* **Open delta (V-V)** uses two transformers to supply three-phase at 57.7% of the three-transformer bank's capacity (Worksheet 18).
* **Corner-grounded delta:** one phase is intentionally grounded (identified like a neutral, white or gray). It is not a neutral, and its overcurrent rules differ (NEC 240.22, 430.36).
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* Using √3 on single-phase 120/240 V. The single-phase line-to-line voltage is 2 × 120 = 240 V.
* Putting √3 on the wrong side: in **wye** it's the **voltage**; in **delta** it's the **current**.
* Writing 3 × E~L~ × I~L~ for three-phase power. It is √3 × E~L~ × I~L~, or 3 × E~ph~ × I~ph~.
* Adding unbalanced wye currents arithmetically to get the neutral current.
* Using "220/440." Nominal voltages are 120/240, 208, 480 (NEC 220.5(A)).
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* **Slash-rated breakers** (e.g., 480Y/277 V) may be used **only on solidly grounded wye** systems, not on corner-grounded or ungrounded delta (NEC 240.85).
* Two hots plus a neutral from a 208Y/120 V system (a common "single-phase 208 V" apartment service) have a neutral current that is not zero even when balanced (Worksheet 11, exception).
* Delta windings can circulate triplen-harmonic currents internally. This traps them, but it heats the transformer.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC 110.15:** high-leg marking (orange). **NEC 408.3(E)(1):** phase arrangement A, B, C (front to back, top to bottom, left to right); high leg in the B position.
* **NEC 210.5(C) and 215.12(C):** identification of ungrounded conductors (posted color scheme).
* **NEC 250.20(B), 250.21(B):** which systems must be grounded; ground detectors on ungrounded systems.
* **NEC 310.15(E)(3):** neutral counted as current-carrying in 4-wire wye circuits with major nonlinear loads.
* **NEC 240.85:** slash ratings. **NEC 430.37:** overload units in all three phases.
* **NEC 220.5(A):** nominal voltages. **NFPA 70E:** arc flash.
* **Vendor tools:** phase-rotation testers (Fluke 9040, Klein, Amprobe) and three-phase power-quality analyzers.
""")

ws.problem("A 480Y/277 V system: find the phase voltage. A 208Y/120 V system: verify the line voltage from the phase voltage.",
           [("1", "480Y/277 phase voltage", "E~ph~ = E~L~ ÷ √3", "480 ÷ 1.732", f"{f(480 / SQ3)} V"),
            ("2", "208Y/120 line voltage", "E~L~ = √3 × E~ph~", "1.732 × 120", f"{f(SQ3 * 120)} V")], space=0.8, short="277.13 V; 207.85 V")
ws.problem("Three 20 Ω resistors are connected in **wye** to 480 V, 3Φ. Find E~ph~, I~ph~, I~L~, and total power.",
           [("1", "E~ph~", "E~L~ ÷ √3", "480 ÷ 1.732", f"{f(480 / SQ3)} V"),
            ("2", "I~ph~ = I~L~", "E~ph~ ÷ R", f"{f(480 / SQ3)} ÷ 20", f"{f(480 / SQ3 / 20)} A"),
            ("3", "Power", "√3 E~L~ I~L~", f"1.732 × 480 × {f(480 / SQ3 / 20)}", f"{f(480 ** 2 / 20, 0)} W")],
           space=1.0, short=f"{f(480 / SQ3)} V, {f(480 / SQ3 / 20)} A, {f(480 / SQ3 / 20)} A, {f(480 ** 2 / 20 / 1000, 2)} kW")
ws.problem("The same three 20 Ω resistors are connected in **delta** to 480 V, 3Φ. Find I~ph~, I~L~, and total power. Compare with problem 2.",
           [("1", "I~ph~", "E~L~ ÷ R", "480 ÷ 20", "24.00 A"),
            ("2", "I~L~", "√3 × I~ph~", "1.732 × 24", f"{f(SQ3 * 24)} A"),
            ("3", "Power", "3 × E~ph~ × I~ph~", "3 × 480 × 24", "34,560 W")],
           space=0.9, short=f"24 A, {f(SQ3 * 24)} A, 34.56 kW (3× wye)")
ws.problem("A 3Φ, 208 V motor draws 42 A at 0.82 PF. Find kVA, kW, and kVAR.",
           [("1", "kVA", "√3 E~L~ I~L~ ÷ 1000", "1.732 × 208 × 42 ÷ 1000", f"{f(SQ3 * 208 * 42 / 1000)} kVA"),
            ("2", "kW", "kVA × PF", f"{f(SQ3 * 208 * 42 / 1000)} × 0.82", f"{f(SQ3 * 208 * 42 * 0.82 / 1000)} kW"),
            ("3", "kVAR", "kVA × sin θ", f"× sin(cos⁻¹ 0.82)", f"{f(SQ3 * 208 * 42 * math.sin(math.acos(0.82)) / 1000)} kVAR")],
           space=0.9, short=f"{f(SQ3 * 208 * 42 / 1000)} kVA, {f(SQ3 * 208 * 42 * 0.82 / 1000)} kW, {f(SQ3 * 208 * 42 * math.sin(math.acos(0.82)) / 1000)} kVAR")
ws.problem("A 75 kVA three-phase transformer supplies 480 V. What is its full-load line current? At 208 V?",
           [("1", "480 V", "I = VA ÷ (√3 E~L~)", "75,000 ÷ (1.732 × 480)", f"{f(75000 / (SQ3 * 480))} A"),
            ("2", "208 V", "I = VA ÷ (√3 E~L~)", "75,000 ÷ (1.732 × 208)", f"{f(75000 / (SQ3 * 208))} A")],
           space=0.8, short=f"{f(75000 / (SQ3 * 480))} A; {f(75000 / (SQ3 * 208))} A")
cur = [(15, 15, 15), (30, 20, 10), (25, 0, 25)]
rows = []
for k, (a, b, c) in enumerate(cur):
    In_ = abs(P(a, 0) + P(b, -120) + P(c, 120))
    rows.append((chr(97 + k), f"{a}, {b}, {c} A", "√(ΣI² − I~A~I~B~ − I~B~I~C~ − I~C~I~A~)", "", f"{f(In_)} A"))
ws.problem("Find the neutral current on a 208Y/120 V system with resistive line-to-neutral loads of (a) 15, 15, 15 A (b) 30, 20, 10 A (c) 25, 0, 25 A.",
           rows, space=1.0, short="; ".join(r[-1] for r in rows))
ws.problem("A delta-connected motor winding carries 17.3 A per phase. What will a clamp-on ammeter read on each line?",
           [("1", "Line current", "I~L~ = √3 × I~ph~", "1.732 × 17.3", f"{f(SQ3 * 17.3)} A")], space=0.6, short=f"{f(SQ3 * 17.3, 1)} A")
ws.problem("On a 120/240 V four-wire delta service, what is the voltage from the high leg to neutral? What color must it be, and where must it land in the panel?",
           [("1", "High-leg voltage", "E = 240 × sin 60° = 120 × √3", "120 × 1.732", f"{f(120 * SQ3)} V")],
           space=0.7, short="≈208 V; orange (110.15); B-phase position (408.3(E))")
Zd = complex(30, 18)
Zy = Zd / 3
ws.problem("A balanced delta load has Z = 30 + j18 Ω per phase. Find the equivalent wye impedance per phase. If the line voltage is 480 V, find the line current.",
           [("1", "Z~Y~", "Z~Δ~ ÷ 3", "(30 + j18) ÷ 3", "10 + j6 Ω"),
            ("2", "Z~Y~ magnitude", "√(10² + 6²)", "", f"{f(abs(Zy))} Ω"),
            ("3", "Line current", "I~L~ = (E~L~ ÷ √3) ÷ Z~Y~", f"277.13 ÷ {f(abs(Zy))}", f"{f(480 / SQ3 / abs(Zy))} A")],
           space=1.0, short=f"10 + j6 Ω; {f(480 / SQ3 / abs(Zy))} A")
ws.problem("A 208Y/120 V panel serves only computers, with balanced 40 A phase currents. The neutral measures 62 A. Explain how that is possible and what the NEC requires because of it.",
           "Computer power supplies draw **triplen (3rd) harmonic** current. The 3rd-harmonic currents of the three phases are **in phase** with each other, so they add in the neutral instead of cancelling. NEC 310.15(E)(3) requires counting that neutral as a **current-carrying conductor** for ampacity adjustment. Designers often use a **double-size neutral** and a **K-rated** transformer.",
           space=0.6, short="Triplen harmonics add in the neutral")
ws.problem("A three-phase pump motor is wired, and the pump runs backward. What is the fix? What should have been done first?",
           "Swap **any two** of the three line conductors at the motor or the controller (load side), with power locked out. Before connecting, check phase rotation with a phase-rotation meter and bump-test the motor uncoupled where possible.",
           space=0.5, short="Swap any two lines")

ws.section_problems("Balanced loads unless stated. Use 1.732 for √3 (or the √ key).")
ws.section_answers()
ws.write()
