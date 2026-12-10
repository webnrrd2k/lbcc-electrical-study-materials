"""Worksheet 17 — Transformer polarity; connecting secondaries in series and parallel; paralleling transformers."""
import math

import matplotlib.pyplot as plt

import figs
from figs import BLUE, RED, GREEN, ORANGE, GREY
from wslib import Worksheet, f, g, n

ws = Worksheet(17, "polarity_series_parallel", "Transformer Polarity and Connecting Windings in Series and Parallel", [
    ("Course week", "Week 12 (11/16): Transformer polarity, connecting secondaries in series, connecting secondaries in parallel"),
    ("Read", "Delmar Unit 27 (polarity, series/parallel windings); class slides *Basic Transformers*"),
    ("Homework / labs / test", "Transformer Practice Problems #2; Lab 8A/8B (Transformer Polarity Testing); Lab 11 (Two Single-Phase Transformers in Parallel); Test No. 4"),
    ("You should be able to", "Read H/X polarity marks; test for additive or subtractive polarity; connect windings in series (aiding or opposing) and in parallel; and state the conditions for paralleling transformers and how they share load."),
])

def polarity_fig(name, additive):
    fig, ax = figs.new(5.6, 3.2, (-0.6, 7.6), (-1.4, 3.4))
    ax.add_patch(plt.Rectangle((1.0, 0.0), 4.6, 2.6, fc="#f2f3f4", ec="k", lw=1.5))
    for x, lab in [(1.8, "H1"), (4.8, "H2")]:
        figs.dot(ax, x, 2.6, c=BLUE, r=0.12); figs.label(ax, x, 3.0, lab, c=BLUE, size=11)
    xs = [(1.8, "X2"), (4.8, "X1")] if additive else [(1.8, "X1"), (4.8, "X2")]
    for x, lab in xs:
        figs.dot(ax, x, 0.0, c=RED, r=0.12); figs.label(ax, x, -0.45, lab, c=RED, size=11)
    figs.wire(ax, [(1.8, 2.6), (1.8, 2.9)], c=BLUE)
    ax.plot([1.8, 0.6, 0.6, 1.8], [2.6, 2.6, 0.0, 0.0], c=GREEN, lw=2, ls="--")
    figs.label(ax, 0.3, 1.3, "jumper", c=GREEN, size=8.5, rotation=90)
    ax.plot([4.8, 6.6, 6.6, 4.8], [2.6, 2.6, 0.0, 0.0], c=ORANGE, lw=1.5)
    ax.add_patch(plt.Circle((6.6, 1.3), 0.35, fc="white", ec=ORANGE, lw=1.5)); figs.label(ax, 6.6, 1.3, "V", c=ORANGE)
    figs.label(ax, 3.3, 1.55, "ADDITIVE" if additive else "SUBTRACTIVE", size=12, c="k")
    figs.label(ax, 3.3, 0.95, "X1 diagonal from H1" if additive else "X1 directly below H1", size=9, c=GREY)
    figs.label(ax, 3.3, -1.1, "V reads E$_H$ + E$_X$" if additive else "V reads E$_H$ − E$_X$", size=10, c=ORANGE)
    figs.save(fig, name)
polarity_fig("17_additive.png", True)
polarity_fig("17_subtractive.png", False)

fig, axs = plt.subplots(1, 2, figsize=(8, 2.6))
for ax, title, mode in zip(axs, ["Series AIDING: X2 to X1 → 120 + 120 = 240 V", "PARALLEL: X1–X1 and X2–X2 → 120 V, 2× current"], ["s", "p"]):
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.5, 6.5); ax.set_ylim(-1.3, 2.3); ax.set_title(title, fontsize=9.5)
    for k, x0 in enumerate([0.5, 3.5]):
        figs.inductor(ax, (x0, 1.2), (x0 + 2, 1.2), loops=4, c=RED, side=-1)
        figs.dot(ax, x0, 1.2, c=RED); figs.dot(ax, x0 + 2, 1.2, c=RED)
        ax.text(x0, 1.55, "X1", ha="center", fontsize=8.5); ax.text(x0 + 2, 1.55, "X2", ha="center", fontsize=8.5)
    if mode == "s":
        figs.wire(ax, [(2.5, 1.2), (3.5, 1.2)], c=GREEN)
        figs.wire(ax, [(0.5, 1.2), (0.5, 0.0)]); figs.wire(ax, [(5.5, 1.2), (5.5, 0.0)])
        ax.text(3.0, -0.2, "240 V output", ha="center", fontsize=9)
    else:
        figs.wire(ax, [(0.5, 1.2), (0.5, 0.2), (3.5, 0.2), (3.5, 1.2)], c=GREEN)
        figs.wire(ax, [(2.5, 1.2), (2.5, 2.0), (5.5, 2.0), (5.5, 1.2)], c=GREEN)
        ax.text(3.0, -0.4, "120 V output (between the two jumpers)", ha="center", fontsize=9)
figs.save(fig, "17_series_parallel.png")

# ---------------------------------------------------------------- content
ws.h(1, "1. The Main Idea")
ws.md("""
A transformer's windings have **polarity**: at any instant, one end of each winding is positive relative to its other end. Polarity marks tell you which ends "match." By standard, terminals are labeled **H1, H2** (high-voltage winding) and **X1, X2** (low-voltage winding). Schematics may show a **dot** instead.

> **The rule:** at the same instant that current flows **into H1** (the marked primary terminal), current flows **out of X1** (the marked secondary terminal). H1 and X1 are positive at the same instant.

You only need polarity when you connect windings **to each other**: windings in series or parallel, transformers in parallel, three-phase banks, buck-boost connections, and CTs and PTs feeding meters and relays. Get it wrong and voltages subtract instead of add, or you create a dead short.

**Additive vs. subtractive** describes the physical **location** of the terminals on the case:
""")
ws.figs([("17_additive.png", "", 46), ("17_subtractive.png", "", 46)])
ws.md("""
* **Subtractive:** X1 is on the **same side** (directly across) as H1. **Additive:** X1 is **diagonally opposite** H1.
* Standard (IEEE C57.12.00): single-phase distribution transformers **≤ 200 kVA with high-voltage windings ≤ 8,660 V** are **additive**. Larger or higher-voltage units are **subtractive**.
""")

ws.h(1, "2. The Math")
ws.md("""
| Situation | Result |
|---|---|
| **Polarity test** (jumper H1 to the X terminal beside it; read H2 to the other X) | Reading = E~H~ + E~X~ → **additive**; reading = E~H~ − E~X~ → **subtractive** |
| **Series aiding** (X2 of one to X1 of the next) | E~T~ = E~1~ + E~2~; current rating = the *lower* winding rating |
| **Series opposing** (X2 to X2) | E~T~ = \\|E~1~ − E~2~\\| |
| **Parallel** (X1 to X1, X2 to X2, identical windings) | E~T~ = E (same); current capacity = I~1~ + I~2~ |
| **Load sharing, parallel transformers** | Each carries load ∝ kVA ÷ %Z: S~1~ = S~T~ × (kVA~1~/%Z~1~) ÷ Σ(kVA/%Z) |
| **Circulating current** (unequal ratios) | I~circ~ ≈ ΔE ÷ (Z~1~ + Z~2~), where Z (Ω) = %Z/100 × E^2^ ÷ VA |
""")

ws.h(1, "3. Going Deeper")
ws.md("""
**Testing polarity (Lab 8).**

* **Method 1, AC voltmeter:** connect H1 to the X terminal **directly across from it** with a jumper. Apply a low AC voltage to the H winding. Measure from H2 to the remaining X terminal. If the meter reads **more** than the applied voltage (E~H~ + E~X~), the unit is **additive**. If it reads **less** (E~H~ − E~X~), it is **subtractive**. Then label X1 accordingly.
* **Method 2, DC "kick" (inductive kick):** connect a DC analog voltmeter (+ to X1 candidate) across the X winding and briefly touch a small battery (+ to H1) across the H winding. If the needle kicks **up** on make, the terminal on + is X1 (same polarity as H1). Use a low-voltage battery: the kick when the battery is removed reverses and can be large (Worksheet 02).
* A **TTR test set** checks ratio and polarity together (NETA acceptance testing).

**Series connections.** Connect one winding's X2 to the next winding's X1 and the voltages **add** (this is exactly how a 120/240 V secondary is made from two 120 V windings). Connect X2 to X2 and they **oppose**, giving the difference (zero for identical windings).

**Parallel connections.** Like-marked terminals together: X1 to X1 and X2 to X2. The voltage is unchanged and the current capacity doubles. **Before closing the last connection, measure across the open gap: it must read about 0 V.** A reading of twice the winding voltage means one winding is reversed, and closing the gap would be a **dead short** across both windings.

**Paralleling two transformers (Lab 11).** Two transformers can share a load only if:

1. **Voltage ratings and turns ratio are identical** (otherwise current circulates between them even with no load).
2. **Polarity is matched** (H1 to H1, X1 to X1).
3. **Percent impedances are about equal** (within about 7.5%; ±10% of each other is a common field limit), so they share load in proportion to their kVA.
4. **Same frequency.** For three-phase: also the same **phase-angle displacement** and **phase sequence**.

A transformer with *lower* %Z takes a *larger* share of the load. A 50 kVA unit with 2%Z paralleled with a 50 kVA unit at 4%Z carries two-thirds of the load and overloads first.
""")
ws.fig("17_series_parallel.png", "Two 120 V windings: series aiding (left) and parallel (right).", 92)

ws.h(1, "4. Key Supporting Ideas")
ws.md("""
* **Dual-voltage primaries** (for example 240 × 480 V) use the same rules: two 240 V coils in **series** (H2 to H3) for 480 V, or in **parallel** (H1–H3, H2–H4) for 240 V.
* Polarity markings are **relative**: what matters is which terminals correspond, not which one you call "1".
* In a three-phase bank, wrong polarity on one can produces wildly wrong line voltages (for example 120 V instead of 208 V on a wye, or a large circulating current in a closed delta). Measure the delta "closing" gap before closing it (Worksheet 18).
""")

ws.h(1, "5. Worked Examples")
ws.calc([
    ("1", "Applied to H winding", "E~H~", "", "120 V"),
    ("2", "Ratio 4:1 → X winding", "E~X~ = E~H~ ÷ 4", "120 ÷ 4", "30 V"),
    ("3", "If additive", "E~H~ + E~X~", "120 + 30", "150 V"),
    ("4", "If subtractive", "E~H~ − E~X~", "120 − 30", "90 V"),
    ("5", "Meter reads 90 V", "compare", "90 < 120", "SUBTRACTIVE"),
], title="Example A — Polarity test on a 480–120 V (4:1) transformer, testing with 120 V on the H winding")
ws.calc([
    ("1", "Series aiding", "E = 120 + 120", "", "240 V"),
    ("2", "Current rating (series)", "same as one winding", "2,000 VA ÷ 120 V per winding", f"{f(2000 / 120)} A"),
    ("3", "Total VA (series)", "240 × 16.67", "", "4,000 VA"),
    ("4", "Parallel", "E = 120 V; I = 2 × 16.67", "", f"{f(4000 / 120)} A at 120 V"),
    ("5", "Total VA (parallel)", "120 × 33.33", "", "4,000 VA"),
], title="Example B — A 4 kVA transformer with two 120 V, 2 kVA secondary windings",
   note="The kVA is the same either way; series trades current for voltage, parallel trades voltage for current.")
S, k1, z1, k2, z2 = 90, 50, 2.0, 50, 3.0
r1, r2 = k1 / z1, k2 / z2
s1 = S * r1 / (r1 + r2); s2 = S * r2 / (r1 + r2)
ws.calc([
    ("1", "kVA ÷ %Z, unit 1", "50 ÷ 2.0", "", f"{f(r1)}"),
    ("2", "kVA ÷ %Z, unit 2", "50 ÷ 3.0", "", f"{f(r2)}"),
    ("3", "Unit 1 share", "S~T~ × r~1~ ÷ (r~1~ + r~2~)", f"90 × {f(r1)} ÷ {f(r1 + r2)}", f"{f(s1)} kVA ({f(s1 / k1 * 100, 0)} %)"),
    ("4", "Unit 2 share", "S~T~ × r~2~ ÷ (r~1~ + r~2~)", f"90 × {f(r2)} ÷ {f(r1 + r2)}", f"{f(s2)} kVA ({f(s2 / k2 * 100, 0)} %)"),
], title="Example C — Two 50 kVA transformers in parallel (2.0%Z and 3.0%Z) share a 90 kVA load",
   note="Unit 1 is overloaded (108%) while the bank as a whole is only at 90%: mismatched %Z wastes capacity.")

ws.h(1, "6. Dangerous Conditions")
ws.box("danger", "Polarity mistakes and parallel hazards", """
* **Reversed winding in parallel = short circuit.** Twice the winding voltage drives current through only the winding impedances, so fault current flows instantly. **Always measure across the last open connection before closing it.**
* **Backfeed through a parallel unit:** with two transformers paralleled on the secondary, opening one primary (or blowing its fuse) does **not** de-energize it. The other transformer backfeeds it through the secondary tie. Isolate **both** primary and secondary of the unit you're working on (NEC 450.6, 450.7).
* **Series opposing** by mistake gives low or zero voltage; motors stall and lights dim. It isn't a short, but it is a fault to find.
* **DC kick test:** the inductive kick when the battery is disconnected can be hundreds of volts on the high-voltage winding. Don't hold the leads.
* **Circulating current** between paralleled units with different ratios heats both transformers even at no load.
""")

ws.h(1, "7. Exceptions to the Rule")
ws.md("""
* **Polarity convention ≠ physical winding direction.** It is purely about the terminal *labels* and their location on the case. A manufacturer can make either polarity by how the leads are brought out.
* **Different kVA sizes can be paralleled** if their %Z values (on their own bases) are about equal. Each then carries load in proportion to its kVA. A ratio of more than about 2:1 in kVA is avoided in practice.
* **Three-phase transformers** with different vector groups (for example Δ-Y vs. Y-Y) can never be paralleled: they have a 30° phase shift between them.
""")

ws.h(1, "8. Common Misunderstandings and Pitfalls")
ws.box("pitfall", "Watch for these", """
* "Current flows **into** the polarity mark on the primary and **into** the mark on the secondary." **False.** It flows **in at H1 and out at X1**.
* "With additive polarity, H1 and X1 are on opposite sides." True: X1 is **diagonally opposite** H1.
* "Secondaries in series give a lower voltage." **False** when aiding: series **adds** voltage. Parallel adds **current**.
* Parallel transformers need the same **voltage rating, ratio, polarity, and %Z** (and frequency). "Same kVA" is *not* required.
* Reading the polarity-test voltmeter backward: higher than applied = **additive**.
""")

ws.h(1, "9. Easily Overlooked Points")
ws.md("""
* A series connection's current rating is limited by the **weakest** winding.
* Parallel windings must have **identical voltages**. Even a few volts' difference circulates a large current, because the only thing limiting it is the small winding impedance.
* Record polarity during acceptance testing: replacement transformers in a bank must match the original units.
""")

ws.h(1, "10. Codes, Standards, and Vendor Notes")
ws.box("code", "References", """
* **IEEE C57.12.00:** terminal markings and the additive/subtractive polarity standard (≤ 200 kVA and ≤ 8,660 V: additive). **IEEE C57.12.90:** polarity and ratio test methods.
* **NEC 450.7:** transformers may be operated in parallel and switched as a unit, provided the overcurrent protection meets 450.3. **NEC 450.6:** secondary ties.
* **NEC 450.3:** overcurrent protection for each transformer.
* **NETA ATS 7.2 (transformers):** turns-ratio and polarity tests (ratio within 0.5% of nameplate).
* **Vendor practice:** dry-type nameplates (Eaton, Square D, Hammond) show the internal connection diagram with H and X numbering for every tap and series/parallel arrangement. Follow the nameplate, not memory.
""")

def pol_test(Eh, ratio, reading):
    Ex = Eh / ratio
    typ = "additive" if abs(reading - (Eh + Ex)) < abs(reading - (Eh - Ex)) else "subtractive"
    return [("1", "E~X~", "E~H~ ÷ ratio", f"{n(Eh)} ÷ {n(ratio)}", f"{f(Ex)} V"),
            ("2", "Additive would read", "E~H~ + E~X~", "", f"{f(Eh + Ex)} V"),
            ("3", "Subtractive would read", "E~H~ − E~X~", "", f"{f(Eh - Ex)} V"),
            ("4", f"Meter reads {n(reading)} V", "", "", typ.upper())], typ
r, t = pol_test(240, 2, 360)
ws.problem("A 240–120 V transformer is polarity-tested with 240 V on the H winding and H1 jumpered to the adjacent X terminal. The meter from H2 to the other X terminal reads 360 V. Additive or subtractive?", r, space=0.9, short=t)
r, t = pol_test(120, 10, 108)
ws.problem("A 10:1 control transformer is tested with 120 V on the H winding. The meter reads 108 V. Additive or subtractive? Which X terminal should be marked X1?", r, space=0.9,
           short=t + "; X1 is the terminal jumpered to H1 (directly across from it)")
ws.problem("Using Lab 8's AC method on a 4:1 transformer with 120 V applied to the H winding, what two readings are possible, and what does each mean?",
           [("1", "E~X~", "120 ÷ 4", "", "30 V"),
            ("2", "Additive", "120 + 30", "", "150 V"),
            ("3", "Subtractive", "120 − 30", "", "90 V")], space=0.8, short="150 V (additive) or 90 V (subtractive)")
ws.problem("Two 120 V, 1.5 kVA windings are connected in series aiding. Find the output voltage, the current rating, and the VA. Repeat for parallel.",
           [("1", "Series voltage", "120 + 120", "", "240 V"),
            ("2", "Series current", "1,500 ÷ 120", "", "12.5 A"),
            ("3", "Series VA", "240 × 12.5", "", "3,000 VA"),
            ("4", "Parallel", "120 V; 2 × 12.5", "", "120 V, 25 A, 3,000 VA")], space=0.9, short="240 V/12.5 A/3 kVA; 120 V/25 A/3 kVA")
ws.problem("Two 24 V secondaries are connected in series, but the output reads 0 V. What happened, and how do you fix it?",
           "They are connected **series opposing** (X2 to X2, or X1 to X1). The voltages cancel: 24 − 24 = 0 V. Reverse one winding (connect X2 of one to X1 of the other) to get **48 V**.",
           space=0.5, short="Series opposing; reverse one winding")
ws.problem("You are paralleling two identical 120 V secondaries. With X1–X1 connected, the voltmeter across the open X2–X2 gap reads 240 V. What do you do?",
           "**Do not close the gap.** 240 V means one winding is reversed (the connection would be series aiding, and closing the gap would short both windings). De-energize, reverse the leads of one winding (so X1 meets X1 and X2 meets X2), re-energize and confirm the gap reads **≈ 0 V**, then de-energize and close it.",
           space=0.6, short="Don't close; one winding is reversed")
ws.problem("A dual-voltage transformer has two 240 V primary coils (H1–H2 and H3–H4). Show the connections for a 480 V supply and for a 240 V supply.",
           "**480 V:** coils in **series**: jumper **H2 to H3**, line to **H1 and H4**. **240 V:** coils in **parallel**: jumper **H1 to H3** and **H2 to H4**, line to H1 and H4. (Check the nameplate; some makers interleave numbering.)",
           space=0.7, short="480: H2–H3; 240: H1–H3 & H2–H4")
ws.problem("List the conditions that must be met before two single-phase transformers can be paralleled.",
           "(1) **Same voltage ratings and turns ratio**, (2) **same polarity** (connected like-to-like), (3) **same (or nearly the same) percent impedance**, plus the **same frequency**. Three-phase units also need the same phase-angle displacement and phase sequence.",
           space=0.6, short="Voltage/ratio, polarity, %Z (and frequency)")
S2, kA, zA, kB, zB = 120, 75, 2.5, 50, 2.5
rA, rB = kA / zA, kB / zB
ws.problem("A 75 kVA (2.5%Z) and a 50 kVA (2.5%Z) transformer are paralleled and serve 120 kVA. How much does each carry? Is either overloaded?",
           [("1", "Ratios", "kVA ÷ %Z", "75/2.5; 50/2.5", f"{f(rA)}; {f(rB)}"),
            ("2", "75 kVA unit", "120 × 30 ÷ 50", "", f"{f(S2 * rA / (rA + rB))} kVA"),
            ("3", "50 kVA unit", "120 × 20 ÷ 50", "", f"{f(S2 * rB / (rA + rB))} kVA")],
           space=0.9, short="72 kVA and 48 kVA (96% each; neither overloaded)")
Z1 = 0.03 * 240 ** 2 / 25000; Z2 = Z1
dE = 4.0
ws.problem("Two 25 kVA, 240 V transformers with 3%Z are paralleled, but one is on a tap that gives 244 V instead of 240 V. Estimate the circulating current with no load.",
           [("1", "Ohmic Z (each)", "Z = %Z/100 × E² ÷ VA", "0.03 × 240² ÷ 25,000", f"{f(Z1, 4)} Ω"),
            ("2", "Circulating current", "ΔE ÷ (Z~1~ + Z~2~)", f"4 ÷ (2 × {f(Z1, 4)})", f"{f(dE / (Z1 + Z2), 1)} A"),
            ("3", "As % of FLC", "÷ (25,000 ÷ 240)", "", f"{f(dE / (Z1 + Z2) / (25000 / 240) * 100, 1)} %")],
           space=1.0, short=f"≈{f(dE / (Z1 + Z2), 0)} A ({f(dE / (Z1 + Z2) / (25000 / 240) * 100, 0)}% of FLC) with no load")
ws.problem("True or False: (a) If current flows into a primary polarity mark, current flows into the secondary polarity mark at the same instant. (b) Secondaries in series produce a lower voltage. (c) Secondaries in parallel produce a higher current capacity. (d) Additive units have H1 and X1 on opposite (diagonal) corners.",
           "(a) **False**: out of the secondary mark. (b) **False** (when connected aiding). (c) **True.** (d) **True.**",
           space=0.5, short="F, F, T, T")

ws.section_problems()
ws.section_answers()
ws.write()
