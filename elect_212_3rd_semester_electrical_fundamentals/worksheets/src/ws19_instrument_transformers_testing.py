"""Worksheet 19 — Instrument transformers (PT/CT) and transformer testing."""
import math

import matplotlib.pyplot as plt
import numpy as np

import figs
from figs import BLUE, RED, GREEN, ORANGE, GREY
from wslib import Worksheet, f, g, n

ws = Worksheet(19, "instrument_transformers_testing", "Instrument Transformers (PTs and CTs) and Transformer Testing", [
    ("Course week", "Week 14 (11/30): Instrument transformers (potential and current transformers); transformer testing"),
    ("Read", "Class slides *Basic Transformers* (instrument transformers, testing and maintenance); Delmar Unit 27"),
    ("Homework / labs / test", "Transformer Practice Problems #3; Labs 8–10 (polarity, impedance, and ratio testing); Test No. 4 (due 12/14)"),
    ("You should be able to", "Calculate CT and PT ratios, multi-tap and multiple-pass CT ratios, meter multipliers, and burden; state the never-open-a-CT and never-short-a-PT rules; and interpret insulation-resistance, polarization-index, and turns-ratio test results."),
])

# ---------------------------------------------------------------- figures
fig, ax = figs.new(6.6, 2.8, (-0.6, 10.2), (-1.0, 3.2))
figs.wire(ax, [(-0.3, 2.4), (9.8, 2.4)], c="k"); figs.label(ax, 9.8, 2.8, "primary conductor (load current) →", ha="right", size=8.5)
ax.add_patch(plt.Circle((3.0, 2.4), 0.55, fc="none", ec=BLUE, lw=3))
figs.label(ax, 3.0, 3.15, "window CT", c=BLUE, size=8.5)
ax.plot(2.35, 2.6, "s", c=BLUE, ms=6); figs.label(ax, 2.0, 2.95, "H1", c=BLUE, size=8.5)
figs.wire(ax, [(2.75, 1.9), (2.75, 0.8), (5.2, 0.8)], c=RED); figs.wire(ax, [(3.25, 1.9), (3.25, 1.3), (7.2, 1.3), (7.2, 0.8)], c=RED)
figs.label(ax, 2.35, 1.5, "X1", c=RED, size=8.5); figs.label(ax, 3.65, 1.65, "X2", c=RED, size=8.5)
ax.add_patch(plt.Rectangle((5.2, 0.4), 2.0, 0.8, fc="#fef5e7", ec=ORANGE, lw=1.5))
figs.label(ax, 6.2, 0.8, "shorting block", c=ORANGE, size=8)
figs.wire(ax, [(5.6, 0.4), (5.6, -0.3), (8.4, -0.3)], c=RED); figs.wire(ax, [(6.8, 0.4), (6.8, 0.0), (9.4, 0.0), (9.4, -0.3)], c=RED)
ax.add_patch(plt.Circle((8.9, -0.3), 0.38, fc="white", ec="k")); figs.label(ax, 8.9, -0.3, "A", size=10)
figs.ground(ax, 7.2, 0.4) if hasattr(figs, "ground") else None
figs.label(ax, 4.6, -0.75, "5 A secondary: meters/relays in SERIES; one point grounded; shorting screw installed before opening", size=8, c=GREY)
figs.save(fig, "19_ct_circuit.png")

fig, ax = plt.subplots(figsize=(4.6, 2.7))
Ie = np.logspace(-3, 0.7, 200)
Ve = 400 * np.tanh(Ie / 0.05) + 40 * Ie
ax.loglog(Ie, Ve, c=BLUE, lw=2.2)
ax.axhline(400 * np.tanh(1) , c=GREY, ls=":", lw=1)
ax.annotate("knee point", xy=(0.06, 330), xytext=(0.004, 600), arrowprops=dict(arrowstyle="->"), fontsize=9)
ax.set_xlabel("excitation current I$_e$ (A)"); ax.set_ylabel("secondary voltage (V)"); ax.grid(alpha=0.3, which="both")
ax.set_title("CT excitation (saturation) curve (illustrative)", fontsize=9.5)
figs.save(fig, "19_saturation.png")

# ---------------------------------------------------------------- content
ws.h(1, "1. The Main Idea")
ws.md("""
Meters and relays can't be connected directly to a 12,470 V bus or a 3,000 A feeder. **Instrument transformers** scale those values down to small, standard, safe ones, and they **isolate** the instruments (and the technician) from the primary:

|  | Potential (voltage) transformer, **PT / VT** | Current transformer, **CT** |
|---|---|---|
| Steps down | Voltage | Current |
| Connected | In **parallel** (across the circuit) | In **series** (the conductor passes through it) |
| Standard secondary | **120 V** (115 V on older systems) | **5 A** at rated primary current (1 A also common) |
| Ratio written as | 7,200:120 (60:1) | 600:5 (120:1) |
| **NEVER** | **Short** the secondary: huge current | **Open** the secondary with primary current flowing: **lethal voltage** |
| Protection | Primary (and often secondary) **fused** | **No fuses** in the secondary, ever; shorting blocks instead |

A CT is a **current source**: its secondary current is set by the primary current, whatever is connected. A PT is a **voltage source**, like any ordinary transformer. That single difference explains both "never" rules.
""")

ws.h(1, "2. The Math")
ws.md("""
| Quantity | Formula | Notes |
|---|---|---|
| CT ratio | I~P~ ÷ I~S~ = N~S~ ÷ N~P~; 600:5 = 120:1 | Shortcut for …:5 ratios: double the first number, drop a zero |
| Primary current from meter | I~P~ = I~meter~ × (CT ratio) | |
| Multiple passes through a window CT | effective ratio = nameplate ratio ÷ passes | Count passes **through the window** |
| Multi-tap CT | ratio = turns between the two taps used | Unused taps left open |
| PT ratio | E~P~ ÷ E~S~ | 14,400:120 = 120:1 |
| Meter multiplier (watts, VARs, kWh) | M = CT ratio × PT ratio | Primary kW = meter reading × M |
| Burden | VA = I~S~^2^ × Z~burden~ (25 × Z at 5 A) | Z includes meters, relays, **and lead resistance (round trip)** |
| Relay class (C-rating) | C100, C200, C400, C800: secondary volts at **20 × rated** (100 A) without exceeding 10% error | Max burden Z = C-rating ÷ 100 A |
| Insulation-resistance temperature correction | R~20 °C~ ≈ R~T~ × 2^(T − 20)/10^ | Resistance roughly halves per 10 °C rise |
| Polarization index | PI = R~10 min~ ÷ R~1 min~ | ≥ 2.0 generally acceptable; < 1.0 dangerous |
| Dielectric absorption ratio | DAR = R~60 s~ ÷ R~30 s~ | |
| Turns-ratio test deviation | % dev = (measured − calculated) ÷ calculated × 100 | NETA: within 0.5% of calculated |
""")

ws.h(1, "3. Going Deeper")
ws.md("""
**Why you must never open a CT secondary.** The CT's primary current is set by the load, not by the CT. Normally the secondary current produces flux that **cancels** almost all of the primary's flux, so the core runs at low flux density and the secondary voltage is tiny (a few volts). Open the secondary and nothing cancels the primary flux: the core is driven deep into **saturation** every half-cycle, and the rapid flux changes induce **thousands of volts** in the many-turn secondary. That voltage can kill, arc across terminals, and permanently damage the CT's insulation and accuracy. **Short the secondary** (shorting block or make-before-break test switch) **before** removing any meter or relay, and keep spare CTs shorted in storage.

**Why you must never short a PT secondary.** A PT is an ordinary step-down transformer with a very small VA rating. A short on its 120 V secondary draws enormous current, limited only by the winding impedance, which burns up the PT and can produce a high-voltage fault on the primary. PTs are **fused** on the primary, and PT test switches **open** (not short) the secondary.

**Burden and accuracy.** Everything on the CT secondary, including the **wire**, is burden. Long runs of small wire to a remote relay panel can exceed the CT's rating, causing errors and saturation during faults, exactly when relays need to work. Metering CTs are specified by accuracy class (for example **0.3 at B-0.5**: within 0.3% when the burden is 0.5 Ω). Relaying CTs are rated **C100–C800**. The excitation curve's **knee point** marks where the core begins to saturate.

**Polarity.** CTs are marked H1 (primary) and X1 (secondary), often with a dot. *In on polarity, out on polarity:* when primary current enters H1, secondary current leaves X1. Reversed CT polarity makes wattmeters run backward and makes differential relays trip on normal load.
""")
ws.figs([("19_ct_circuit.png", "CT secondary circuit with a shorting block.", 56), ("19_saturation.png", "", 40)])
ws.md("""
**Transformer testing (acceptance and maintenance).** NETA ATS (acceptance) and MTS (maintenance) list the tests:

* **Insulation resistance (megger):** DC test voltage applied winding-to-winding and winding-to-ground for 1 to 10 minutes. Correct readings to **20 °C**, compare with baseline and with NETA's minimums, and compute the **PI**. Discharge the winding afterward for at least as long as the test lasted (four times as long is often recommended).
* **Turns ratio (TTR):** a low-voltage ratio test on **every tap**, which also confirms polarity. Within **0.5%** of calculated.
* **Winding resistance:** low-resistance (DC) measurement on every tap. It finds loose connections and bad tap-changer contacts. Compare phases with each other (within about 2–5%).
* **Insulation power factor / dissipation factor** ("Doble" test) and **excitation current.** Liquid-filled units also get **dissolved-gas analysis (DGA)** and oil dielectric tests.
* **CT tests (NETA 7.10.1):** ratio, polarity, excitation (saturation) curve, insulation resistance, and burden. **PT tests (7.10.2):** ratio, polarity, insulation resistance.
* **Infrared thermography** under load finds hot connections (NFPA 70B).
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* **Ground the CT/PT secondary at one point only.** It protects against a primary-to-secondary insulation failure. Two grounds create a parallel current path and errors.
* **Make-before-break test switches:** on a CT test switch the shorting contact closes **before** the blade opens.
* **Window CTs** let you add primary turns (multiple passes) to improve the reading on a lightly loaded circuit.
* Instruments read **secondary** values. Revenue meters are programmed with the CT and PT ratios; panel meters are scaled.
* Never **megger a CT secondary** with the primary energized (even with no load) and never apply a megger to solid-state relays and meters: disconnect them first.
""")

ws.h(1, "5. Worked Examples")
ws.calc([
    ("1", "CT ratio as N:1", "600 ÷ 5", "", "120 : 1"),
    ("2", "Secondary current at 450 A", "I~S~ = I~P~ ÷ 120", "450 ÷ 120", "3.75 A"),
    ("3", "With 2 primary passes", "effective ratio = 600:5 ÷ 2", "", "300:5 (60:1)"),
    ("4", "Secondary current, 2 passes", "450 ÷ 60", "", "7.50 A, over the 5 A rating!"),
], title="Example A — A 600:5 window CT on a 450 A feeder",
   note="Adding passes raises the secondary current. Use them only on lightly loaded circuits.")
Rlead = 2 * 220 * 1.21 / 1000
Zt = 0.10 + 0.02 + Rlead
ws.calc([
    ("1", "Lead resistance (#10 Cu, round trip)", "2 × L × Ω/1000 ft", "2 × 220 × 1.21 ÷ 1000", f"{f(Rlead, 3)} Ω"),
    ("2", "Total burden", "Z~relay~ + Z~meter~ + Z~leads~", f"0.10 + 0.02 + {f(Rlead, 3)}", f"{f(Zt, 3)} Ω"),
    ("3", "Burden VA at 5 A", "I² × Z", f"25 × {f(Zt, 3)}", f"{f(25 * Zt, 1)} VA"),
    ("4", "C100 limit", "100 V ÷ 100 A", "", "1.0 Ω max"),
    ("5", "Voltage needed at 20× (fault)", "100 A × Z~total~", f"100 × {f(Zt, 3)}", f"{f(100 * Zt, 1)} V (OK, < 100 V)"),
], title="Example B — Burden check: a C100 relaying CT feeds a 0.10 Ω relay and a 0.02 Ω meter through 220 ft (one way) of #10 copper (1.21 Ω/1000 ft, NEC Ch. 9 Table 8)")
ws.calc([
    ("1", "CT ratio", "400 ÷ 5", "", "80"),
    ("2", "PT ratio", "7,200 ÷ 120", "", "60"),
    ("3", "Multiplier", "CT × PT", "80 × 60", "4,800"),
    ("4", "Primary power", "reading × M", "312 W × 4,800", f"{f(312 * 4800 / 1000, 1)} kW"),
], title="Example C — A wattmeter on 400:5 CTs and 7,200:120 PTs reads 312 W")
R40 = 350
ws.calc([
    ("1", "Correction factor (40 → 20 °C)", "2^(40 − 20)/10^", "2²", "4"),
    ("2", "Corrected 1-min reading", "R × 4", f"{R40} × 4", f"{R40 * 4} MΩ"),
    ("3", "PI", "R~10~ ÷ R~1~ (same temperature)", "820 ÷ 350", f"{f(820 / 350, 2)}"),
], title="Example D — Megger test at 40 °C: 350 MΩ at 1 minute, 820 MΩ at 10 minutes",
   note="PI ≥ 2: the insulation is dry and in good condition. Record the readings as the baseline for future tests.")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Instrument-transformer and testing hazards", """
* **Open CT secondary under load:** thousands of volts, arcing, fire, and permanent CT damage. Short it first at the shorting block. Never fuse a CT secondary.
* **Shorted PT secondary:** destroys the PT and can cause a primary fault. PT secondaries are fused; PT test switches open.
* **PT backfeed:** energizing a PT secondary (for example from a test set) puts full primary voltage on the primary bus. **Pull the PT primary fuses** or open the PT disconnect before injecting voltage.
* **Megger test voltage** (500–5,000 V DC) charges winding capacitance. **Discharge and ground** the winding after every test. Never touch leads during a test.
* **Instrument-transformer secondaries are in the arc-flash boundary of the primary equipment**: apply NFPA 70E (Article 130 work permits and PPE, Article 120 for establishing an electrically safe work condition).
* **Removing the secondary ground** from an energized CT or PT leaves the secondary floating at an unknown, possibly primary, voltage if insulation fails.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **1 A secondary CTs** are common in modern relaying and long-lead installations: burden VA falls by 25× for the same wire.
* **Clamp-on (split-core) CTs** used with handheld meters and power analyzers often have **built-in burden resistors** or a voltage output (for example 1 mV/A), so opening their leads is safe. Check the data sheet before assuming this.
* **Capacitive voltage transformers (CVTs)** replace PTs at transmission voltages (115 kV and up).
* Insulation resistance doesn't have one "pass" value. **Trend** (comparison with baseline) matters more than any single reading.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* Mixing up the two rules: **never OPEN a CT, never SHORT a PT.** (Memory aid: a CT is like a current source; a PT is like a voltage source.)
* Getting the multiple-pass ratio backward: **more passes = smaller effective ratio = more secondary current**.
* Counting loops around the CT body instead of **passes through the window**.
* Forgetting the round trip (×2) when calculating lead burden.
* Comparing megger readings taken at different temperatures without correcting them.
* "In on polarity, out on polarity": secondary current **leaves** X1 when primary current enters H1.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* **Accuracy depends on the tap:** a multi-ratio CT used on a low tap has a lower effective C-rating (rating × turns used ÷ full turns).
* PT and CT ratios must be **entered in the meter** or SCADA (Supervisory Control and Data Acquisition) transducer. A wrong multiplier is a billing error.
* Keep CT shorting screws in the shorting block's storage position (not lost) so the block can be re-shorted quickly.
* Record nameplate, test results, temperature, humidity, and test voltage every time. NETA requires results to be reported and compared.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **IEEE C57.13:** instrument-transformer requirements (accuracy classes, B-burdens, C-ratings, polarity markings). **IEEE C57.13.1:** field testing of relaying CTs.
* **NETA ATS / MTS:** Section 7.2 (transformers), **7.10 (instrument transformers: 7.10.1 CTs, 7.10.2 VTs)**, and the insulation-resistance and TTR test-value tables. TTR acceptance: within 0.5% of calculated.
* **IEEE 43:** insulation-resistance and PI testing of rotating machines (the PI ≥ 2.0 guideline also used for transformers). **IEEE C57.12.90 / C57.152:** transformer test code and field-testing guide.
* **NFPA 70B:** electrical equipment maintenance (now a required standard: periodic testing, thermography). **NFPA 70E:** Articles 110, 120, 130.
* **NEC 230.82(4) and 230.82(5):** instrument transformers and meters are allowed on the supply side of the service disconnect. **NEC 408.52:** instrument and control circuits in switchboards (protection).
* **Vendor practice:** Megger, Fluke, and Doble publish application guides for insulation, TTR, and CT testing. Metering CT data sheets (for example ITI/GE, ABB) list ratio, accuracy class, rating factor, and burden.
""")

ws.problem("A 600:5 CT carries 420 A in its primary. Find the CT ratio as N:1 and the secondary current.",
           [("1", "Ratio", "600 ÷ 5", "", "120 : 1"),
            ("2", "I~S~", "420 ÷ 120", "", "3.50 A")], space=0.6, short="120:1; 3.5 A")
ws.problem("An ammeter connected to a 400:5 CT reads 3.2 A. What is the primary current?",
           [("1", "Ratio", "400 ÷ 5", "", "80"),
            ("2", "I~P~", "3.2 × 80", "", "256 A")], space=0.6, short="256 A")
ws.problem("The primary conductor is passed three times through a 300:5 window CT. Find the effective ratio. The ammeter reads 4.0 A: what is the primary current?",
           [("1", "Effective ratio", "300:5 ÷ 3", "", "100:5 (20:1)"),
            ("2", "I~P~", "4.0 × 20", "", "80 A")], space=0.7, short="100:5; 80 A")
ws.problem("A multi-ratio CT has taps X1 (0 turns), X2 (40 turns), X3 (100 turns), and X4 (160 turns), measured from X1. Which taps give 300:5? Which give the full 800:5?",
           [("1", "Turns needed for 300:5", "300 ÷ 5", "", "60 turns"),
            ("2", "Tap pair", "100 − 40", "", "X2–X3"),
            ("3", "800:5", "800 ÷ 5 = 160 turns", "", "X1–X4")], space=0.8, short="X2–X3; X1–X4")
ws.problem("A 7,200:120 V PT feeds a voltmeter that reads 117.5 V. Find the PT ratio and the primary voltage.",
           [("1", "Ratio", "7,200 ÷ 120", "", "60 : 1"),
            ("2", "E~P~", "117.5 × 60", "", "7,050 V")], space=0.6, short="60:1; 7,050 V")
ws.problem("A kWh meter is connected through 200:5 CTs and 4,200:120 PTs. Find the meter multiplier. If the dial advances 650 kWh in a month, what energy was delivered on the primary?",
           [("1", "CT ratio", "200 ÷ 5", "", "40"),
            ("2", "PT ratio", "4,200 ÷ 120", "", "35"),
            ("3", "Multiplier", "40 × 35", "", "1,400"),
            ("4", "Primary energy", "650 × 1,400", "", "910,000 kWh (910 MWh)")], space=0.8, short="1,400; 910 MWh")
Rl7 = 2 * 300 * 1.93 / 1000; Z7 = 0.05 + 0.03 + Rl7
ws.problem("A CT feeds a relay (0.05 Ω) and an ammeter (0.03 Ω) through 300 ft (one way) of #12 copper (1.93 Ω/1000 ft). Find the total burden in ohms and in VA at 5 A. Will a C100 CT reach 20× rated current without saturating?",
           [("1", "Leads", "2 × 300 × 1.93 ÷ 1000", "", f"{f(Rl7, 3)} Ω"),
            ("2", "Total Z", f"0.05 + 0.03 + {f(Rl7, 3)}", "", f"{f(Z7, 3)} Ω"),
            ("3", "VA", "25 × Z", "", f"{f(25 * Z7, 1)} VA"),
            ("4", "Voltage at 100 A", "100 × Z", "", f"{f(100 * Z7, 0)} V > 100 V: NO")],
           space=1.0, short=f"{f(Z7, 3)} Ω, {f(25 * Z7, 1)} VA; no: it needs {f(100 * Z7, 0)} V (use #10 wire, a 1 A CT, or a C200 CT)")
ws.problem("A megger reading on a transformer winding is 250 MΩ at 30 °C (1 min). Correct it to 20 °C. The 10-minute reading is 300 MΩ: find the PI and interpret it.",
           [("1", "Correction", "2^(30 − 20)/10^", "", "2"),
            ("2", "R~20 °C~", "250 × 2", "", "500 MΩ"),
            ("3", "PI", "300 ÷ 250", "", "1.20")],
           space=0.8, short="500 MΩ; PI 1.2 (questionable: moisture/contamination likely; investigate)")
calc_r = 480 / 120
ws.problem("A TTR test on a 480–120 V transformer measures a ratio of 4.031 on the nominal tap. Find the % deviation. Does it pass NETA acceptance?",
           [("1", "Calculated ratio", "480 ÷ 120", "", "4.000"),
            ("2", "Deviation", "(4.031 − 4.000) ÷ 4.000 × 100", "", f"{f((4.031 - calc_r) / calc_r * 100, 2)} %"),
            ("3", "Limit", "±0.5%", "", "FAILS: possible shorted turns or wrong tap")], space=0.8, short="0.78%; fails (>0.5%)")
ws.problem("Explain why a CT secondary must never be opened while primary current flows, and give the correct procedure for removing a meter from a CT circuit.",
           "The CT is a current source. Its secondary ampere-turns normally cancel the primary's flux. Opened, nothing cancels it, the core saturates, and the rapid flux changes induce **thousands of volts** in the many-turn secondary: lethal shock, arcing, and CT damage. **Procedure:** install the shorting screw (or close the test switch's shorting contact, make-before-break) to short X1–X2 at the shorting block, verify the meter reads zero, then remove the meter. Reverse the order to restore it.",
           space=0.8, short="Core saturates → kV; short first, then remove")
ws.problem("Why must a PT secondary never be shorted, and how is a PT protected?",
           "A PT is a voltage source with a tiny VA rating. A short draws current limited only by its winding impedance: it overheats, burns out, and can cause a primary fault. PTs have **primary (and often secondary) fuses**, and PT test switches **open** the circuit rather than short it.",
           space=0.5, short="Huge fault current; fused primary")
ws.problem("List the acceptance tests you would perform on a new dry-type distribution transformer before energizing it, and one reason for each.",
           "**Visual and mechanical inspection** (damage, connections, clearances, grounding); **insulation resistance and PI** (moisture, insulation condition, baseline); **turns ratio on every tap** (correct ratio, no shorted turns, polarity); **winding resistance** (loose connections, tap contacts); **polarity / phase relationship** (correct connection to bank); optionally **insulation power factor** (baseline). (NETA ATS 7.2.1.)",
           space=0.7, short="Visual, IR/PI, TTR, winding resistance, polarity")
ws.problem("True or False: (a) CTs are connected in series with the load. (b) A CT secondary should be fused. (c) Burden includes the resistance of the secondary leads. (d) Megger readings should be corrected to a common temperature before comparison.",
           "(a) **True.** (b) **False**: never fuse a CT secondary. (c) **True.** (d) **True** (20 °C is the usual base).",
           space=0.5, short="T, F, T, T")

ws.section_problems()
ws.section_answers()
ws.write()
