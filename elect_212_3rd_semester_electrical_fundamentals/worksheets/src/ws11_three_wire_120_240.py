"""Worksheet 11 — 120/240 V single-phase three-wire (Edison) systems."""
import math

import matplotlib.pyplot as plt

import figs
from figs import BLUE, RED, GREEN, GREY
from wslib import Worksheet, f, g, n, P, pol, deg

ws = Worksheet(11, "120_240_single_phase_three_wire", "120/240 V Single-Phase Three-Wire Systems", [
    ("Course week", "Lab 4 (early October); reviewed with transformers in Weeks 12–13"),
    ("Read", "Delmar Unit 27 (Single-Phase Transformers: the center-tapped secondary); lab workbook Lab #4"),
    ("Lab / test", "Lab 4: 120/240 V Single-Phase Three-Wire System; Test No. 4 (open neutral)"),
    ("You should be able to", "Find line and neutral currents for balanced and unbalanced loads; predict the voltages when the neutral opens; and apply the NEC rules for multiwire branch circuits."),
])

# ---------------------------------------------------------------- figure
fig, ax = figs.new(8.0, 3.6, (-1.2, 11), (-0.6, 4.6))
figs.inductor(ax, (0.6, 4.0), (0.6, 0.0), loops=8, body=0.9, side=-1, c=BLUE)
figs.label(ax, -0.15, 2.0, "transformer\nsecondary\n(center-tapped)", size=8.5, c=BLUE, ha="right")
for y, nm, c in [(4.0, "Line 1 (L1)", "k"), (2.0, "Neutral (N)", GREY), (0.0, "Line 2 (L2)", "k")]:
    figs.wire(ax, [(0.6, y), (10.5, y)], c=c)
    figs.label(ax, 10.6, y, nm, ha="left", size=9)
figs.ground(ax, 1.4, 2.0)
figs.dot(ax, 1.4, 2.0)
for x, y0, y1, lab in [(3.5, 4.0, 2.0, "Load A\n120 V"), (5.5, 2.0, 0.0, "Load B\n120 V"), (8.0, 4.0, 0.0, "Load C\n240 V")]:
    figs.resistor(ax, (x, y0), (x, y1))
    figs.dot(ax, x, y0); figs.dot(ax, x, y1)
    figs.label(ax, x + 0.35, (y0 + y1) / 2, lab, ha="left", size=9)
figs.arrow(ax, (2.0, 4.25), (3.0, 4.25)); figs.label(ax, 2.5, 4.5, "I$_{L1}$", c=RED, size=9)
figs.arrow(ax, (3.0, -0.25), (2.0, -0.25)); figs.label(ax, 2.5, -0.5, "I$_{L2}$", c=RED, size=9)
figs.label(ax, 4.5, 2.3, "I$_N$ = I$_A$ − I$_B$", c=RED, size=9)
figs.save(fig, "11_system.png")

fig, ax = figs.new(7.6, 2.6, (-0.5, 11), (-0.5, 3.2))
figs.wire(ax, [(0, 3), (10, 3)]); figs.wire(ax, [(0, 0), (10, 0)])
figs.label(ax, -0.2, 3, "L1", ha="right"); figs.label(ax, -0.2, 0, "L2", ha="right")
figs.resistor(ax, (3, 3), (3, 1.5)); figs.resistor(ax, (3, 1.5), (3, 0))
figs.dot(ax, 3, 1.5, c=RED)
figs.wire(ax, [(3, 1.5), (5.2, 1.5)], c=GREY, ls="--")
figs.label(ax, 5.8, 1.5, "✕  neutral OPEN", c=RED, size=10, ha="left")
figs.label(ax, 2.6, 2.25, "R$_A$", ha="right"); figs.label(ax, 2.6, 0.75, "R$_B$", ha="right")
figs.label(ax, 7.5, 0.7, "R$_A$ and R$_B$ are now in SERIES across 240 V.\nThe higher-resistance (lower-wattage) load\ngets the higher voltage.", size=9, ha="center")
figs.save(fig, "11_open_neutral.png")

# ---------------------------------------------------------------- content
ws.h(1, "1. The Main Idea")
ws.md("""
Most North American homes and small businesses are served by a **single-phase, three-wire, 120/240 V** system (often called the *Edison* or *split-phase* system). The utility transformer's secondary winding is **center-tapped**. The center tap is grounded and becomes the **neutral**. Measured from the neutral, the two ends (Line 1 and Line 2) are each 120 V, and between them is 240 V.
""")
ws.fig("11_system.png", "120/240 V three-wire system: 120 V loads connect line to neutral; 240 V loads connect line to line.", 88)
ws.md("""
* **120 V loads** (lights, receptacles) connect from either line to neutral.
* **240 V loads** (ranges, dryers, water heaters, A/C) connect line to line and do **not** use the neutral (or use it only for a 120 V clock or control).
* The neutral carries only the **difference** between the Line 1 and Line 2 line-to-neutral currents. With perfectly balanced 120 V loads the neutral current is **zero**.

This works because, measured from the neutral, L1 and L2 are **180° apart**. When L1 is at its positive peak, L2 is at its negative peak. Current flowing out on L1 through load A returns on L2 through load B, and only the unbalance returns on the neutral.
""")

ws.h(1, "2. The Math")
ws.md("""
| Quantity | Formula | Notes |
|---|---|---|
| Line-to-neutral voltage | E~L1-N~ = E~L2-N~ = 120 V | Nominal |
| Line-to-line voltage | E~L1-L2~ = 240 V | Twice line-to-neutral (not √3: that is three-phase) |
| Line 1 current | I~L1~ = I~A~ (120 V loads on L1) + I~C~ (240 V loads) | Add PF-matched loads directly |
| Line 2 current | I~L2~ = I~B~ (120 V loads on L2) + I~C~ (240 V loads) | |
| **Neutral current** | **I~N~ = \|I~A~ − I~B~\|** (resistive or same-PF loads) | 240 V loads add nothing to the neutral |
| Neutral current, mixed PF | I~N~ = \|**I**~A~ − **I**~B~\| as phasors | Different angles: subtract as phasors |
| Load resistance from nameplate | R = E^2^ ÷ P | For lamps and heaters at rated voltage |
| **Open neutral** | E~A~ = 240 × R~A~ ÷ (R~A~ + R~B~); E~B~ = 240 × R~B~ ÷ (R~A~ + R~B~) | Loads become a series voltage divider |
""")

ws.h(1, "3. Going Deeper")
ws.md("""
**Why the neutral current is a difference.** Follow the current at the instant L1 is positive: it flows out L1, through load A, into the neutral node, through load B, and back to L2. If loads A and B draw the same current, all of load A's current continues through load B and none needs the neutral. If load A draws 15 A and load B draws 10 A, the extra 5 A has to return on the neutral. Kirchhoff's current law at the neutral node gives I~N~ = I~A~ − I~B~.

**The open neutral.** If the neutral breaks (a loose service-neutral lug, a corroded utility splice, or a backstabbed receptacle in a multiwire branch circuit), the 120 V loads lose their midpoint reference. Load A and load B are now **in series across 240 V**, and the voltage divides in proportion to their **resistances**:
""")
ws.fig("11_open_neutral.png", "Open neutral turns two 120 V circuits into one 240 V series circuit.", 78)
ws.md("""
A **small** load (high resistance, low wattage) ends up with **most** of the 240 V and is overvoltaged. A **large** load (low resistance) gets a low voltage. Symptoms: lights on one side get very bright while the other side dims, electronics burn out, motors stall. Turning a large load on or off makes the brightness swing.
""")

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* **Balance the panel.** Put roughly equal 120 V load on each line to minimize neutral current and voltage drop.
* **Neutral vs. grounding conductor.** The neutral (grounded conductor, white or gray, NEC 200.6) carries normal return current. The equipment grounding conductor (green or bare) carries current **only** during a fault. They are bonded together only at the service (NEC 250.24(A)(5) and 250.142).
* **Multiwire branch circuit (MWBC):** two ungrounded conductors with a voltage between them, sharing one neutral (NEC Article 100). In a 120/240 V panel the two hots must land on **opposite lines** (adjacent full-size breaker spaces), or the neutral carries the **sum** instead of the difference.
""")

ws.h(1, "5. Worked Examples")
IA, IB, IC = 15, 10, 20
ws.calc([
    ("1", "Line 1 current", "I~L1~ = I~A~ + I~C~", "15 + 20 A", f"{IA + IC} A"),
    ("2", "Line 2 current", "I~L2~ = I~B~ + I~C~", "10 + 20 A", f"{IB + IC} A"),
    ("3", "Neutral current", "I~N~ = \\|I~A~ − I~B~\\|", "\\|15 − 10\\| A", f"{abs(IA - IB)} A"),
    ("4", "Total power", "P = 120I~A~ + 120I~B~ + 240I~C~", "1,800 + 1,200 + 4,800 W", f"{f(120 * IA + 120 * IB + 240 * IC, 0)} W"),
], title="Example A — Load A = 15 A (L1–N), load B = 10 A (L2–N), load C = 20 A (240 V); all resistive",
   note="The 240 V load adds to both line currents but not to the neutral.")
RA = 120 ** 2 / 100; RB = 120 ** 2 / 500
EA = 240 * RA / (RA + RB); EB = 240 * RB / (RA + RB)
ws.calc([
    ("1", "R of 100 W lamp", "R = E² ÷ P", "120² ÷ 100", f"{f(RA)} Ω"),
    ("2", "R of 500 W load", "R = E² ÷ P", "120² ÷ 500", f"{f(RB)} Ω"),
    ("3", "Series current", "I = 240 ÷ (R~A~ + R~B~)", f"240 ÷ {f(RA + RB)}", f"{f(240 / (RA + RB), 3)} A"),
    ("4", "Voltage on 100 W lamp", "E~A~ = 240 × R~A~ ÷ (R~A~ + R~B~)", f"240 × {f(RA)} ÷ {f(RA + RB)}", f"{f(EA)} V"),
    ("5", "Voltage on 500 W load", "E~B~ = 240 × R~B~ ÷ (R~A~ + R~B~)", f"240 × {f(RB)} ÷ {f(RA + RB)}", f"{f(EB)} V"),
    ("6", "Power in 100 W lamp", "P = E² ÷ R", f"{f(EA)}² ÷ {f(RA)}", f"{f(EA ** 2 / RA, 0)} W"),
], title="Example B — Open neutral: a 100 W lamp on L1 and a 500 W heater on L2",
   note="The 100 W lamp gets 200 V and dissipates 278 W: it will burn out quickly. (Real filaments change resistance with temperature, so actual values differ somewhat, but the trend is right.)")
Ia = P(10, 0); Ib = P(10, -36.87)
In = Ia - Ib
ws.calc([
    ("1", "Load A current", "resistive", "", "10∠0° A"),
    ("2", "Load B current", "0.80 PF lagging", "θ = −36.87°", "10∠−36.87° A"),
    ("3", "Neutral current", "**I**~N~ = **I**~A~ − **I**~B~ (phasors)", "10∠0° − 10∠−36.87°", pol(In) + " A"),
], title="Example C — Equal 10 A loads with different PF: why the neutral isn't zero",
   note="Both lines carry 10 A, yet the neutral carries 6.32 A, because the currents are not in phase with each other.")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Open neutral", """
* Overvoltage on lightly loaded circuits (up to nearly 240 V on 120 V equipment), fires in overheated devices, and destroyed electronics. A flickering or "bright-and-dim" complaint is a **neutral problem until proven otherwise**. Check the service neutral connection and the utility drop.
* An open **utility** neutral can also put current on water pipes and gas lines (through the grounding electrode system), and can make metal parts shock someone.
""")
ws.box("danger", "MWBC neutrals are current-carrying", """
* Disconnecting the neutral of a **live** MWBC (for example, to replace a receptacle) puts the loads in series across 240 V, and the open neutral ends can carry **full line voltage**. Turn off **both** hot conductors first (NEC 210.4(B) requires a simultaneous disconnect, such as a 2-pole breaker or handle-tied breakers).
* NEC 300.13(B) requires **pigtailing** the MWBC neutral so that removing a device doesn't open it.
* Both hots on the **same** line makes the neutral carry the **sum** of their currents, which can overload it with no breaker to trip.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **I~N~ = I~A~ − I~B~ only for in-phase (same-PF) loads.** With different power factors, subtract them as phasors (Example C).
* **MWBC from a 208Y/120 V three-phase panel:** two hots are **120° apart**, not 180°, so the neutral carries I~N~ = √(I~A~^2^ + I~B~^2^ − I~A~I~B~). With 10 A on each, the neutral carries **10 A**, not zero. Harmonic currents from electronic loads add on a three-phase neutral (Worksheet 12).
* **High-leg (red-leg) delta** services have a 120/240 V single-phase portion plus a 208 V "wild leg" to neutral (orange, NEC 110.15). Never connect a 120 V load to the high leg.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* Thinking the neutral carries the **sum** of the line currents. It carries the **difference** (when the hots are on opposite lines).
* Assuming each 120 V load stays at 120 V with the neutral open. They become a **series** circuit across 240 V.
* Forgetting that the **lower-wattage** load gets the **higher** voltage when the neutral opens (it has the higher resistance).
* Counting 240 V loads in the neutral current.
* Using √3 with 120/240 V single-phase. The line-to-line voltage is 2 × 120 V.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* **Neutral voltage drop** shows up only with unbalance. Unbalanced loads with a long, small neutral shift the voltages: one side reads high and the other low, even with the neutral intact.
* A **2-pole GFCI or AFCI breaker** is needed for an MWBC that requires that protection, since a single-pole GFCI would see the shared neutral's return current as an imbalance.
* The service neutral is the **only** return path for unbalanced load. Torque its lugs to the specified value (NEC 110.14(D)).
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **NEC Article 100:** *Multiwire Branch Circuit*, *Neutral Conductor*, *Grounded Conductor*.
* **NEC 210.4:** MWBCs. (A) general; (B) disconnecting means: all ungrounded conductors open **simultaneously** at the point of origin; (C) line-to-neutral loads only (with exceptions); (D) grouping of the MWBC conductors.
* **NEC 240.15(B)(1):** handle ties for single-pole breakers.
* **NEC 300.13(B):** device removal must not interrupt the grounded conductor of an MWBC.
* **NEC 200.4 and 200.6:** neutrals not shared except as permitted; identification (white or gray).
* **NEC 220.61:** feeder and service neutral load (maximum unbalance). **NEC 310.15(E):** when the neutral counts as a current-carrying conductor.
* **NEC 250.20(B)(1) and 250.24:** 120/240 V systems must be grounded; bond the neutral at the service.
* **NEC 110.15:** high-leg marking (orange). **NEC 110.14(D):** terminal torque.
""")

def openN(PA, PB):
    RA, RB = 120 ** 2 / PA, 120 ** 2 / PB
    EA, EB = 240 * RA / (RA + RB), 240 * RB / (RA + RB)
    rows = [("1", "Resistances", "R = 120² ÷ P", f"120²/{PA}, 120²/{PB}", f"{f(RA)} Ω, {f(RB)} Ω"),
            ("2", "Current", "I = 240 ÷ (R~A~ + R~B~)", f"240 ÷ {f(RA + RB)}", f"{f(240 / (RA + RB), 3)} A"),
            ("3", f"Voltage on {PA} W load", "240 × R~A~ ÷ R~T~", "", f"{f(EA)} V"),
            ("4", f"Voltage on {PB} W load", "240 × R~B~ ÷ R~T~", "", f"{f(EB)} V")]
    return rows, f"{f(EA)} V and {f(EB)} V"

ws.problem("A 120/240 V panel feeds 22 A of 120 V load on L1, 14 A of 120 V load on L2, and a 30 A, 240 V water heater. All loads are resistive. Find I~L1~, I~L2~, and I~N~.",
           [("1", "I~L1~", "I~A~ + I~C~", "22 + 30", "52 A"), ("2", "I~L2~", "I~B~ + I~C~", "14 + 30", "44 A"),
            ("3", "I~N~", "\\|I~A~ − I~B~\\|", "22 − 14", "8 A")], space=0.9, short="52 A, 44 A, 8 A")
ws.problem("In the Lab 4 setup, two equal 150 W, 120 V lamps are on L1–N and two on L2–N. What is the neutral current? Then two lamps on L2 are removed. What are I~L1~, I~L2~, and I~N~?",
           [("1", "Lamp current", "I = P ÷ E", "150 ÷ 120", "1.25 A"),
            ("2", "Balanced", "I~N~ = 2.5 − 2.5", "", "0 A"),
            ("3", "After removal", "I~L1~ = 2.5, I~L2~ = 0", "", "I~L1~ = 2.5 A, I~L2~ = 0, I~N~ = 2.5 A")],
           space=0.9, short="0 A; then 2.5 A, 0 A, 2.5 A")
r, s = openN(60, 300)
ws.problem("The neutral opens on a circuit with a 60 W lamp on L1 and a 300 W lamp on L2 (both 120 V). Find the voltage across each.", r, space=1.1, short=s)
r, s = openN(1000, 1000)
ws.problem("The neutral opens with equal 1,000 W heaters on each line. What voltage does each get? Why is this case \"safe\"?", r, space=0.9,
           short=s + "; balanced loads split 240 V evenly")
RA5 = 120 ** 2 / 75; RB5 = 120 ** 2 / 1500
EA5 = 240 * RA5 / (RA5 + RB5)
ws.problem("A 75 W TV power supply (treat as resistive) and a 1,500 W space heater are on opposite sides of an MWBC. The shared neutral opens. Find the voltage across the TV and its percent overvoltage.",
           [("1", "R~TV~", "120² ÷ 75", "", f"{f(RA5)} Ω"), ("2", "R~heater~", "120² ÷ 1500", "", f"{f(RB5)} Ω"),
            ("3", "E~TV~", "240 × R~TV~ ÷ R~T~", "", f"{f(EA5)} V"),
            ("4", "% over", "(E − 120) ÷ 120 × 100", "", f"{f((EA5 - 120) / 120 * 100, 1)} %")],
           space=1.0, short=f"{f(EA5)} V ({f((EA5 - 120) / 120 * 100, 1)}% over): the TV is destroyed")
In6 = P(12, 0) - P(8, -60)
ws.problem("Load A (L1–N) draws 12 A at unity PF. Load B (L2–N) draws 8 A at 0.50 PF lagging. Find the neutral current as a phasor.",
           [("1", "I~A~", "", "", "12∠0° A"), ("2", "I~B~", "cos⁻¹ 0.5 = 60°", "", "8∠−60° A"),
            ("3", "I~N~", "I~A~ − I~B~", "12∠0° − 8∠−60°", pol(In6) + " A")],
           space=1.0, short=pol(In6) + " A (not 4 A)")
In7 = math.sqrt(10 ** 2 + 10 ** 2 - 10 * 10)
In7b = math.sqrt(16 ** 2 + 9 ** 2 - 16 * 9)
ws.problem("An MWBC is fed from a 208Y/120 V panel (two phases, 120° apart). Find the neutral current for (a) 10 A on each hot and (b) 16 A and 9 A. Compare with a 120/240 V MWBC.",
           [("a", "I~N~", "√(I~A~² + I~B~² − I~A~I~B~)", "√(10² + 10² − 100)", f"{f(In7)} A"),
            ("b", "I~N~", "√(16² + 9² − 16×9)", "", f"{f(In7b)} A"),
            ("c", "120/240 V comparison", "\\|I~A~ − I~B~\\|", "0 A and 7 A", "")],
           space=1.0, short=f"{f(In7)} A and {f(In7b)} A (vs 0 A and 7 A on 120/240)")
ws.problem("An apprentice lands both hots of a 3-wire MWBC on breakers in the same bus position (same line), each carrying 16 A. What does the neutral carry? Why won't a breaker trip?",
           "Both hots are on the same line, so their currents are **in phase** and the neutral carries their **sum: 32 A**. The neutral has no overcurrent device; each breaker sees only its own 16 A. A 12 AWG neutral (20 A) would overheat. Move one circuit to the opposite line (adjacent space) and add a handle tie or 2-pole breaker (NEC 210.4(B)).",
           space=0.7, short="32 A; neutral is unprotected")
ws.problem("A customer complains that lights get very bright when the clothes dryer starts and dim when the microwave runs. Readings: L1–N = 138 V, L2–N = 102 V, L1–L2 = 240 V. What is the most likely problem and what should you check first?",
           "A **high-resistance or open service neutral**. L1–L2 is normal (240 V), but the 120 V sides are unbalanced and shift with the load: the classic open-neutral symptom. Check the neutral connections at the meter base, the service panel neutral bar (torque), and the utility drop or transformer. Call the utility if the problem is on their side. This is a fire and shock hazard; treat it as urgent.",
           space=0.7, short="Loose/open neutral")
ws.problem("Why does a 240 V water heater not need a neutral, and why does an electric range usually need one?",
           "The water heater's elements are connected **line to line**. Current goes out on L1 and returns on L2. A range has 120 V parts (clock, lights, controls, convenience outlet) connected **line to neutral**, so it needs a neutral (4-wire connection with a separate EGC per NEC 250.140).",
           space=0.6, short="240 V only vs. 120 V controls")

ws.section_problems("Assume resistive loads and a solid neutral unless stated.")
ws.section_answers()
ws.write()
