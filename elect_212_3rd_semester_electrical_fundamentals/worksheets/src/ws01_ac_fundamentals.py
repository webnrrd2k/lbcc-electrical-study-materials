"""Worksheet 01 — AC fundamentals and resistive loads."""
import math

import matplotlib.pyplot as plt
import numpy as np

import figs
from figs import BLUE, RED, GREEN, ORANGE
from wslib import Worksheet, f, g, eng

S2 = math.sqrt(2)
ws = Worksheet(1, "ac_fundamentals_resistive_loads", "AC Fundamentals and Resistive Loads", [
    ("Course week", "Week 1 (8/31): Resistive loads in AC circuits"),
    ("Read", "Delmar Unit 15 (Alternating Current)"),
    ("Homework / labs", "Foundation for Inductance Reactive Practice No. 1 and every later assignment"),
    ("You should be able to", "Convert between peak, peak-to-peak, RMS, and average; relate frequency, period, and degrees; find instantaneous values; and solve resistive AC circuits."),
])

# ---------------------------------------------------------------- figures
fig, ax = plt.subplots(figsize=(7.4, 3.0))
t = np.linspace(0, 720, 1000)
Vp = 170
ax.plot(t, Vp * np.sin(np.radians(t)), c=BLUE, lw=2.2)
ax.axhline(0, c="k", lw=0.8)
ax.axhline(Vp / S2, c=GREEN, ls="--", lw=1.4)
ax.text(725, Vp / S2 + 22, " RMS = 0.707 × peak\n (120 V)", color=GREEN, va="center", fontsize=9)
ax.axhline(Vp * 2 / math.pi, c=ORANGE, ls=":", lw=1.4)
ax.text(725, Vp * 2 / math.pi - 30, " average = 0.637 × peak\n (108 V, one half-cycle)", color=ORANGE, va="center", fontsize=9)
ax.annotate("", xy=(90, Vp), xytext=(90, 0), arrowprops=dict(arrowstyle="<->", color=RED))
ax.text(96, 85, "peak\n170 V", color=RED, fontsize=9)
ax.annotate("", xy=(450, Vp), xytext=(450, -Vp), arrowprops=dict(arrowstyle="<->", color="purple"))
ax.text(456, -60, "peak-to-peak\n340 V", color="purple", fontsize=9)
ax.annotate("", xy=(0, -200), xytext=(360, -200), arrowprops=dict(arrowstyle="<->", color="k"))
ax.text(180, -192, "one cycle = 360° = period T (1/60 s = 16.67 ms)", ha="center", va="bottom", fontsize=9)
ax.set_xticks(range(0, 721, 90)); ax.set_xlim(0, 720); ax.set_ylim(-215, 200)
ax.set_xlabel("electrical degrees"); ax.set_ylabel("volts"); ax.grid(alpha=0.3)
figs.save(fig, "01_sine_values.png")

figs.sine_plot("01_in_phase.png", [(1.0, 0, "voltage e", BLUE), (0.6, 0, "current i", RED, "--")],
               cycles=2, title="Resistive load: current is IN PHASE with voltage (θ = 0°)", h=2.4)

fig, ax = plt.subplots(figsize=(7, 2.6))
e = np.sin(np.radians(t)); i = 0.8 * np.sin(np.radians(t))
ax.plot(t, e, c=BLUE, lw=1.6, label="e"); ax.plot(t, i, c=RED, lw=1.6, ls="--", label="i")
ax.fill_between(t, e * i, color=GREEN, alpha=0.35, label="p = e × i (always ≥ 0)")
ax.axhline(0.4, c=GREEN, ls=":", lw=1.5); ax.text(5, 0.45, "average power = E~rms~ × I~rms~".replace("~", ""), color=GREEN, fontsize=9)
ax.axhline(0, c="k", lw=0.8); ax.set_xticks(range(0, 721, 90)); ax.set_xlim(0, 720)
ax.legend(fontsize=8.5, loc="lower left"); ax.grid(alpha=0.3); ax.set_xlabel("electrical degrees")
ax.set_title("Power in a resistor pulses at twice line frequency but never goes negative", fontsize=10.5)
figs.save(fig, "01_power_resistive.png")

# rotating loop
fig, ax = figs.new(6.5, 3.0, (-1.6, 9.2), (-1.9, 1.6))
ax.add_patch(plt.Circle((0, 0), 1, fill=False, ec="k", lw=1.2))
for d in range(0, 360, 45):
    x, y = math.cos(math.radians(d)), math.sin(math.radians(d))
    figs.dot(ax, x, y, c=BLUE, r=0.05)
    ax.text(1.35 * x, 1.35 * y, f"{d}°", fontsize=8, ha="center", va="center")
ax.text(0, -1.75, "conductor position in the field", fontsize=8.5, ha="center")
tt = np.linspace(0, 360, 200)
ax.plot(2 + tt / 360 * 6.8, np.sin(np.radians(tt)), c=BLUE, lw=2)
ax.plot([2, 8.8], [0, 0], c="k", lw=0.8)
for d in range(0, 361, 90):
    ax.text(2 + d / 360 * 6.8, -0.25 if d % 180 == 0 else (1.15 if d == 90 else -1.2), f"{d}°", fontsize=8, ha="center")
ax.text(5.4, 1.45, "e = E$_{max}$ × sin θ", fontsize=10, ha="center", color=RED)
figs.save(fig, "01_generator.png")

# ---------------------------------------------------------------- content
ws.h(1, "1. The Main Idea")
ws.md("""
**Direct current (DC)** flows one way at a steady value. **Alternating current (AC)** keeps reversing direction. In North America it completes 60 full back-and-forth cycles every second, which is **60 hertz (Hz)**. Utility AC has the shape of a **sine wave**. That shape is not an accident: it is what a coil produces when it rotates at constant speed through a magnetic field, because the voltage induced at each instant is proportional to the sine of the coil's angle.
""")
ws.fig("01_generator.png", "A conductor rotating in a magnetic field produces a voltage proportional to sin θ.", 78)
ws.md("""
AC won the "war of the currents" for one main reason: **a transformer can raise or lower AC voltage efficiently, and it cannot do that with DC.** High voltage means low current for the same power, so transmission lines can be thinner and lose less energy (I^2^R losses).

A sine wave has no single "voltage," so we use several measures of it:
""")
ws.fig("01_sine_values.png", "The values used to describe one sine wave (a 120 V RMS residential circuit).", 92)

ws.h(1, "2. The Math")
ws.md("""
| Value | Symbol | Relation to peak | Used for |
|---|---|---|---|
| Peak (maximum) | E~max~, E~p~ | 1 × peak | insulation stress, capacitor ratings, scope readings |
| Peak-to-peak | E~p-p~ | 2 × peak | oscilloscope screens |
| **RMS (effective)** | E, E~rms~ | **0.707 × peak** (= peak ÷ √2) | **everything else: nameplates, meters, power, Ohm's law** |
| Average (half-cycle) | E~avg~ | 0.637 × peak (= 2/π × peak) | rectifier (DC) output |
""")
ws.eq("E<sub>rms</sub> = 0.707 × E<sub>peak</sub> &nbsp;&nbsp;&nbsp; E<sub>peak</sub> = 1.414 × E<sub>rms</sub> &nbsp;&nbsp;&nbsp; E<sub>avg</sub> = 0.637 × E<sub>peak</sub> = 0.9 × E<sub>rms</sub>")
ws.md("""
**Frequency and period** are reciprocals: **f = 1 ÷ T** and **T = 1 ÷ f**. At 60 Hz, T = 16.67 ms. One cycle = 360 electrical degrees, so at 60 Hz each degree lasts 16.67 ms ÷ 360 = 46.3 µs.

**Instantaneous value.** At any angle θ in the cycle:
""")
ws.eq("e = E<sub>max</sub> × sin θ &nbsp;&nbsp;&nbsp;&nbsp; i = I<sub>max</sub> × sin θ")
ws.md("""
**Generator frequency:** f = (P × S) ÷ 120, where P is the number of poles and S is the speed in RPM. A 2-pole generator at 3,600 RPM gives 60 Hz.

**Angular velocity:** ω = 2πf (radians per second). At 60 Hz, ω = 377 rad/s. You will see 2πf again in every reactance formula.

**Resistive AC circuits** follow Ohm's law and the series and parallel rules exactly as DC does, **as long as you use RMS values.** Current is in phase with voltage, so power factor = 1 and P = E × I = I^2^R = E^2^ ÷ R.
""")
ws.fig("01_in_phase.png", "Pure resistance: e and i cross zero and peak at the same instants.", 80)

ws.h(1, "3. Going Deeper")
ws.md("""
**Why RMS?** "Root-mean-square" is the value of DC that would make the same heat in the same resistor. Power in a resistor is p = i^2^R. Square the sine wave, take its mean (average) over a cycle, then take the square root: for a sine this gives peak ÷ √2 = 0.707 × peak. So 120 V RMS AC heats a toaster exactly as much as 120 V DC would. That is why nameplates and ordinary meters show RMS. Unless a problem says otherwise, **any AC voltage or current you are given is RMS.**

**Power in a resistor pulses.** Because p = e × i and both reverse sign together, the product is always positive. It pulses at 120 Hz (twice line frequency) between zero and E~max~ × I~max~, and its average is half that peak, which equals E~rms~ × I~rms~. The figure below shows this. In Week 3 you will see that inductors and capacitors make p go *negative* for part of each cycle: energy flows back to the source. That returning energy is reactive power.
""")
ws.fig("01_power_resistive.png", "Instantaneous power in a resistive load.", 78)

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* **Phase angle** is how far apart (in electrical degrees) two waves of the same frequency are. Resistive: 0°. Pure inductor: current lags voltage by 90°. Pure capacitor: current leads by 90°.
* **Resistive loads** in practice include incandescent lamps, electric heat, water-heater elements, and toasters.
* **Nominal system voltages** (NEC 220.5(A)) are the values used in calculations: 120, 120/240, 208Y/120, 240, 347, 480Y/277, 480, 600Y/347, and 600 V. Actual voltages vary (ANSI C84.1 Range A allows about ±5% at the service).
* **Sinusoidal vs. non-sinusoidal.** Electronic loads (LED drivers, computer power supplies, VFDs) draw non-sinusoidal currents full of *harmonics* (multiples of 60 Hz). The 0.707 and 0.637 factors are true **only for pure sine waves.**
""")

ws.h(1, "5. Worked Examples")
Er = 120; Ep_ = Er * S2
ws.calc([
    ("1", "Peak", "E~p~ = 1.414 × E~rms~", "1.414 × 120 V", f"{f(Ep_)} V"),
    ("2", "Peak-to-peak", "E~p-p~ = 2 × E~p~", f"2 × {f(Ep_)} V", f"{f(2 * Ep_)} V"),
    ("3", "Average (half cycle)", "E~avg~ = 0.637 × E~p~", f"0.637 × {f(Ep_)} V", f"{f(Ep_ * 2 / math.pi)} V"),
], title="Example A — A 120 V outlet", note="An oscilloscope on a 120 V outlet shows about 340 V peak-to-peak. Nothing is wrong with the outlet.")

Em = 339.4; th = 30
ws.calc([
    ("1", "Instantaneous voltage", "e = E~max~ × sin θ", f"{Em} V × sin {th}°", f"{f(Em * math.sin(math.radians(th)))} V"),
    ("2", "RMS value", "E = 0.707 × E~max~", f"0.707 × {Em} V", f"{f(Em / S2, 1)} V"),
    ("3", "Time to reach 30° at 60 Hz", "t = (θ ÷ 360) × T", "(30 ÷ 360) × 16.67 ms", f"{f(30 / 360 / 60 * 1000, 3)} ms"),
], title="Example B — Instantaneous value of a 240 V sine (E_max = 339.4 V) at θ = 30°".replace("_max", "~max~"))

R1, R2 = 9.6, 14.4
E = 240
RT = R1 + R2; I = E / RT
ws.calc([
    ("1", "Total resistance", "R~T~ = R~1~ + R~2~", "9.6 + 14.4 Ω", f"{g(RT)} Ω"),
    ("2", "Current (RMS)", "I = E ÷ R~T~", "240 V ÷ 24 Ω", f"{g(I)} A"),
    ("3", "Peak current", "I~p~ = 1.414 × I", "1.414 × 10 A", f"{f(I * S2)} A"),
    ("4", "Voltage on 9.6 Ω", "E~1~ = I × R~1~", "10 A × 9.6 Ω", f"{g(I * R1)} V"),
    ("5", "True power", "P = E × I", "240 V × 10 A", f"{f(E * I, 0)} W"),
    ("6", "Power factor", "PF = cos 0°", "pure resistance", "1.00 (100%)"),
], title="Example C — Two heating elements in series on 240 V")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "The peak is what breaks insulation and stops hearts", f"""
* A "120 V" circuit actually swings to ±170 V. A "480 V" circuit peaks at {f(480 * S2, 0)} V, and "600 V" at {f(600 * S2, 0)} V. Insulation, capacitors, and surge devices must withstand the **peak**, plus transients on top of it.
* A capacitor charged from an AC line can hold the **peak** voltage after the power is removed. Discharge and verify before touching (NEC 460.6 requires discharge circuits on power capacitors).
* AC at 50–60 Hz is especially dangerous to the heart, and it causes muscle tetany (you cannot let go). Treat every circuit as live until you have tested it. NFPA 70E Article 120 describes how to establish an electrically safe work condition.
""")
ws.box("danger", "Arc flash", """
Fault currents on AC systems can reach tens of thousands of amperes. An arc fault releases enormous energy in milliseconds. Before you open energized equipment, check the arc-flash label required by NEC 110.16 and the PPE required by NFPA 70E Article 130.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **The 0.707 factor is for sine waves only.** A square wave has RMS = peak. A triangle wave has RMS = 0.577 × peak. Harmonic-rich currents from electronic loads have unpredictable ratios.
* **Average-responding meters** (cheap DMMs) measure the average and multiply by 1.11, which is correct only for a sine. On distorted waveforms (VFD outputs, LED lighting circuits) they can read 10–40% wrong. Use a **True-RMS** meter.
* **"Average" of a full AC cycle is zero.** The 0.637 factor is the average of *one half-cycle*, which is what a rectifier delivers.
* **50 Hz systems** (Europe and much of Asia) have T = 20 ms. Equipment rated for 60 Hz may run hot or slow on 50 Hz.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* Mixing peak and RMS in the same calculation. Convert everything to RMS first.
* Thinking "120 V" is the maximum voltage. It is the RMS value; the maximum is 170 V.
* Using E~avg~ in power calculations. Power uses RMS.
* Inverting period and frequency: 60 Hz has T = 0.01667 s, not 60 s.
* Calculator in RAD mode when evaluating e = E~max~ sin θ (see the Primer).
* Reading an oscilloscope's peak-to-peak value and calling it the voltage. Divide by 2, then multiply by 0.707.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* In a resistive circuit, *all* the power is true power (watts). The moment an inductor or capacitor is added, VA no longer equals watts.
* Lamp filaments are "resistive" but not *constant* resistances (see the Primer). Cold inrush can be 10× the running current.
* Utility frequency is held extremely constant, which is why synchronous clocks and motors (Worksheet 15) keep time.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC 220.5(A):** nominal voltages to use in calculations.
* **NEC 110.4:** equipment voltage ratings must be suitable for the circuit's voltage.
* **NEC 110.16:** arc-flash hazard warning labels. **NFPA 70E Articles 120 and 130:** safe work condition, PPE.
* **ANSI C84.1:** service and utilization voltage ranges (Range A / Range B).
* **IEEE 519:** harmonic limits for non-sinusoidal currents and voltages.
* **Meters:** Fluke, Klein, and others label True-RMS models. Look for "TRMS" and a CAT III 600 V or CAT IV rating (IEC 61010-1).
""")

# ---------------------------------------------------------------- problems
def conv(vrms):
    return vrms * S2

ws.problem("A 277 V lighting circuit is measured with a true-RMS meter. Find E~peak~ and E~p-p~.",
           [("1", "Peak", "E~p~ = 1.414 × E", "1.414 × 277 V", f"{f(conv(277))} V"),
            ("2", "Peak-to-peak", "E~p-p~ = 2 × E~p~", f"2 × {f(conv(277))} V", f"{f(2 * conv(277))} V")],
           space=0.8, short=f"{f(conv(277))} V, {f(2 * conv(277))} V")
ws.problem("An oscilloscope shows a sine wave of 680 V peak-to-peak. What would a true-RMS meter read?",
           [("1", "Peak", "E~p~ = E~p-p~ ÷ 2", "680 ÷ 2", "340 V"),
            ("2", "RMS", "E = 0.707 × E~p~", "0.707 × 340 V", f"{f(340 / S2)} V")],
           space=0.8, short=f"{f(340 / S2)} V")
ws.problem("Find the period of (a) 60 Hz, (b) 50 Hz, (c) 400 Hz (aircraft power).",
           [("a", "Period", "T = 1 ÷ f", "1 ÷ 60 Hz", f"{f(1000 / 60, 3)} ms"),
            ("b", "Period", "T = 1 ÷ f", "1 ÷ 50 Hz", "20.000 ms"),
            ("c", "Period", "T = 1 ÷ f", "1 ÷ 400 Hz", "2.500 ms")],
           space=0.8, short="16.667 ms, 20 ms, 2.5 ms")
ws.problem("A wave has a period of 2.5 ms. What is its frequency?",
           [("1", "Frequency", "f = 1 ÷ T", "1 ÷ 0.0025 s", "400 Hz")], space=0.6, short="400 Hz")
ws.problem("A 4-pole alternator turns at 1,800 RPM. What frequency does it produce? What speed would a 6-pole machine need for 60 Hz?",
           [("1", "Frequency", "f = P × S ÷ 120", "4 × 1800 ÷ 120", "60 Hz"),
            ("2", "Speed for 6 poles", "S = 120 f ÷ P", "120 × 60 ÷ 6", "1,200 RPM")],
           space=0.8, short="60 Hz; 1,200 RPM")
ang_list = [30, 45, 90, 135, 210, 300]
Em = 170
ws.problem("A sine wave has E~max~ = 170 V. Find the instantaneous voltage at 30°, 45°, 90°, 135°, 210°, and 300°.",
           [(str(k + 1), f"e at {a}°", "e = E~max~ × sin θ", f"170 × sin {a}°", f"{f(Em * math.sin(math.radians(a)))} V")
            for k, a in enumerate(ang_list)],
           space=1.2, short=", ".join(f"{f(Em * math.sin(math.radians(a)), 1)}" for a in ang_list) + " V")
th7 = math.degrees(math.asin(100 / 170))
ws.problem("For the same 170 V-peak wave, at what angle (first quarter-cycle) does the instantaneous voltage first reach 100 V? How long after the zero crossing is that at 60 Hz?",
           [("1", "Angle", "θ = sin⁻¹(e ÷ E~max~)", "sin⁻¹(100 ÷ 170)", f"{f(th7)}°"),
            ("2", "Time", "t = (θ ÷ 360) × T", f"({f(th7)} ÷ 360) × 16.667 ms", f"{f(th7 / 360 / 60 * 1000, 3)} ms")],
           space=0.9, short=f"{f(th7)}°, {f(th7 / 360 / 60 * 1000, 3)} ms")
R8 = 240 ** 2 / 4500
ws.problem("A 4,500 W, 240 V water-heater element is resistive. Find (a) its current, (b) its resistance, (c) its peak current, and (d) its power if the voltage sags to 208 V (assume R is constant).",
           [("a", "Current", "I = P ÷ E", "4500 W ÷ 240 V", "18.75 A"),
            ("b", "Resistance", "R = E² ÷ P", "240² ÷ 4500", f"{f(R8)} Ω"),
            ("c", "Peak current", "I~p~ = 1.414 × I", "1.414 × 18.75 A", f"{f(18.75 * S2)} A"),
            ("d", "Power at 208 V", "P = E² ÷ R", f"208² ÷ {f(R8)}", f"{f(208 ** 2 / R8, 0)} W")],
           space=1.3, short=f"18.75 A, {f(R8)} Ω, {f(18.75 * S2)} A, {f(208 ** 2 / R8, 0)} W")
Rs = [24, 36]
IT = 120 / 24 + 120 / 36
ws.problem("Two resistive loads (24 Ω and 36 Ω) are in parallel on 120 V AC. Find each current, the total current, total resistance, and total power. What is the phase angle between E and I~T~?",
           [("1", "Branch currents", "I = E ÷ R", "120 ÷ 24, 120 ÷ 36", f"5.000 A, {f(120 / 36, 3)} A"),
            ("2", "Total current", "I~T~ = I~1~ + I~2~", f"5 + {f(120 / 36, 3)} A", f"{f(IT, 3)} A"),
            ("3", "Total resistance", "R~T~ = E ÷ I~T~", f"120 ÷ {f(IT, 3)}", f"{f(120 / IT)} Ω"),
            ("4", "Power", "P = E × I~T~", f"120 × {f(IT, 3)}", f"{f(120 * IT, 0)} W"),
            ("5", "Phase angle", "resistive only", "", "0°")],
           space=1.2, short=f"5 A, 3.333 A; 8.333 A; 14.4 Ω; 1,000 W; 0°")
ws.problem("How long does one electrical degree last at 60 Hz? How many degrees of separation correspond to 4.63 ms?",
           [("1", "One degree", "t = T ÷ 360", "16.667 ms ÷ 360", f"{f(1e6 / 60 / 360, 2)} µs"),
            ("2", "Degrees in 4.63 ms", "θ = t ÷ T × 360", "4.63 ÷ 16.667 × 360", f"{f(4.63 / (1000 / 60) * 360, 1)}°")],
           space=0.8, short=f"{f(1e6 / 60 / 360, 2)} µs; ≈100°")
ws.problem("A rectifier produces a full-wave DC output from a 24 V RMS AC source. Ignoring diode drops, what average DC voltage results?",
           [("1", "Peak", "E~p~ = 1.414 × 24", "1.414 × 24 V", f"{f(24 * S2)} V"),
            ("2", "Average", "E~avg~ = 0.637 × E~p~", f"0.637 × {f(24 * S2)}", f"{f(24 * S2 * 2 / math.pi)} V")],
           space=0.8, short=f"{f(24 * S2 * 2 / math.pi)} V")
ws.problem("A cheap average-responding meter and a true-RMS meter both read 120 V on a utility outlet but read 112 V and 124 V, respectively, on the output of an electronic dimmer. Which reading is correct, and why do they differ?",
           "The **true-RMS** reading (124 V) is correct. The dimmer chops the sine wave, so the waveform is no longer sinusoidal. The average-responding meter assumes the RMS/average ratio of a sine (1.11), which does not hold for a chopped wave. On a pure sine both meters agree.",
           space=0.7, short="True-RMS (124 V)")
ws.problem("True or False: (a) The RMS value of a sine wave is larger than its average value. (b) A 480 V circuit's insulation only has to withstand 480 V. (c) In a resistive AC circuit, P = E × I.",
           "(a) **True** (0.707 vs. 0.637 of peak). (b) **False**: the peak is 679 V, plus transients. (c) **True**: PF = 1, so watts = volt-amperes.",
           space=0.6, short="T, F, T")

ws.section_problems("Assume 60 Hz and RMS values unless stated. Calculator in DEG mode.")
ws.section_answers()
ws.write()
