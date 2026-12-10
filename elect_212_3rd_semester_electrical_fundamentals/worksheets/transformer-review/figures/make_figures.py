"""Draw the schematic figures used by the transformer worksheets and test review.

Run:  python3 make_figures.py   (writes PNGs next to this file)
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE, RED, GREEN, GREY = "#1f4e9c", "#c0392b", "#1e8449", "#555555"


def new(w, h, xlim, ylim):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_aspect("equal"); ax.axis("off")
    return fig, ax


def wire(ax, pts, c="k", lw=1.8):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, c=c, lw=lw, solid_capstyle="round", zorder=2)


def dot(ax, x, y, c="k", r=0.07, hollow=False):
    ax.add_patch(plt.Circle((x, y), r, fc="white" if hollow else c, ec=c, lw=1.5, zorder=4))


def coil(ax, p0, p1, loops=5, bulge=0.28, side=1, c=BLUE, lw=1.8):
    """Coil from p0 to p1 drawn as half-loops bulging to one side."""
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = p1 - p0; L = np.linalg.norm(d); u = d / L
    n = np.array([-u[1], u[0]]) * side
    t = np.linspace(0, 1, 400)
    s = t * L
    phase = (t * loops) % 1.0
    off = np.abs(np.sin(np.pi * phase)) * bulge
    pts = p0 + np.outer(s, u) + np.outer(off, n)
    ax.plot(pts[:, 0], pts[:, 1], c=c, lw=lw, zorder=3)


def resistor(ax, p0, p1, c="k", zig=6, amp=0.15):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = p1 - p0; L = np.linalg.norm(d); u = d / L; n = np.array([-u[1], u[0]])
    lead = 0.2 * L
    pts = [p0, p0 + u * lead]
    seg = (L - 2 * lead) / zig
    for i in range(zig):
        pts.append(p0 + u * (lead + seg * (i + 0.5)) + n * amp * (1 if i % 2 == 0 else -1))
    pts += [p1 - u * lead, p1]
    wire(ax, pts, c=c)


def label(ax, x, y, s, c="k", size=11, **kw):
    ax.text(x, y, s, color=c, fontsize=size, zorder=5, **kw)


def arrow(ax, p0, p1, c=RED):
    ax.annotate("", xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle="-|>", color=c, lw=1.8, mutation_scale=16), zorder=6)


def save(fig, name):
    fig.savefig(os.path.join(HERE, name), dpi=170, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- buck-boost
def buck_boost(name, boost=True, vin=208, vbb=24, title=None):
    """Isolation transformer rewired as an autotransformer.

    H winding across the source. X winding sits IN SERIES with line 1,
    between the source and the load. Jumper picks boost or buck.
    """
    fig, ax = new(8.2, 4.2, (-0.6, 11.2), (-1.3, 4.4))
    # source
    dot(ax, 0, 3, hollow=True); dot(ax, 0, 0, hollow=True)
    label(ax, -0.5, 1.35, f"{vin} V\nSOURCE", size=11, ha="left")
    # H winding (vertical) across the line
    wire(ax, [(0, 3), (3.5, 3)]); wire(ax, [(0, 0), (3.5, 0)])
    wire(ax, [(3.5, 3), (3.5, 2.6)]); wire(ax, [(3.5, 0), (3.5, 0.4)])
    coil(ax, (3.5, 2.6), (3.5, 0.4), loops=6, side=-1)
    dot(ax, 3.5, 2.6); dot(ax, 3.5, 0.4)
    label(ax, 2.75, 2.5, "H2", c=BLUE); label(ax, 2.75, 0.35, "H1", c=BLUE)
    label(ax, 4.0, 1.4, f"{vin} V", c=BLUE)
    # X winding (horizontal) in series with line 1
    xa, xb = 5.2, 7.6
    near, far = ("X1", "X2") if boost else ("X2", "X1")
    wire(ax, [(3.5, 3), (xa, 3)], c=GREEN, lw=2.6)  # the jumper
    label(ax, 3.6, 3.55, f"jumper H2–{near}", c=GREEN, size=10)
    coil(ax, (xa, 3), (xb, 3), loops=6, side=1)
    dot(ax, xa, 3); dot(ax, xb, 3)
    label(ax, xa - 0.25, 2.55, near, c=BLUE); label(ax, xb - 0.15, 2.55, far, c=BLUE)
    label(ax, (xa + xb) / 2 - 0.1, 3.5, f"{vbb} V", c=BLUE)
    # load
    wire(ax, [(xb, 3), (9.8, 3), (9.8, 2.2)])
    resistor(ax, (9.8, 2.2), (9.8, 0.8))
    wire(ax, [(9.8, 0.8), (9.8, 0), (3.5, 0)])
    label(ax, 10.05, 1.4, "LOAD", size=11)
    vout = vin + vbb if boost else vin - vbb
    label(ax, 10.05, 0.85, f"{vout} V", c=RED, size=13, weight="bold")
    # polarity dots: H1 and X1 are like-polarity (subtractive standard)
    sign = "+" if boost else "−"
    label(ax, 0.3, -1.0,
          f"Load voltage = {vin} {sign} {vbb} = {vout} V   "
          f"({'BOOST: windings add' if boost else 'BUCK: windings oppose'})",
          c=RED, size=11, weight="bold")
    if title:
        label(ax, -0.5, 4.05, title, size=12, weight="bold")
    save(fig, name)


# ---------------------------------------------------------------- isolation
def isolation_vs_auto(name):
    fig, ax = new(8.2, 3.0, (-0.5, 12), (-0.8, 3.4))
    # left: isolation
    label(ax, 0, 3.0, "Isolation (no copper path)", size=11, weight="bold")
    coil(ax, (1.2, 2.4), (1.2, 0.2), loops=6, side=1)
    coil(ax, (2.6, 2.4), (2.6, 0.2), loops=6, side=-1)
    wire(ax, [(0, 2.4), (1.2, 2.4)]); wire(ax, [(0, 0.2), (1.2, 0.2)])
    wire(ax, [(2.6, 2.4), (4.0, 2.4)]); wire(ax, [(2.6, 0.2), (4.0, 0.2)])
    for y in (0.2, 2.4):
        dot(ax, 0, y, hollow=True); dot(ax, 4.0, y, hollow=True)
    label(ax, -0.3, -0.6, "240 V in", c=GREY); label(ax, 3.3, -0.6, "32 V out", c=GREY)
    # right: auto
    label(ax, 6.2, 3.0, "Autotransformer (wired in series)", size=11, weight="bold")
    coil(ax, (7.6, 2.4), (7.6, 0.2), loops=6, side=1)
    coil(ax, (9.0, 2.4), (9.0, 0.2), loops=6, side=-1)
    wire(ax, [(6.2, 2.4), (7.6, 2.4)]); wire(ax, [(6.2, 0.2), (7.6, 0.2)])
    wire(ax, [(7.6, 2.4), (9.0, 0.2)], c=GREEN, lw=2.4)
    wire(ax, [(9.0, 2.4), (11, 2.4)]); wire(ax, [(7.6, 0.2), (11, 0.2)])
    for y in (0.2, 2.4):
        dot(ax, 6.2, y, hollow=True); dot(ax, 11, y, hollow=True)
    label(ax, 8.05, 1.35, "jumper", c=GREEN, size=10)
    label(ax, 5.9, -0.6, "240 V in", c=GREY); label(ax, 10.0, -0.6, "272 V out", c=RED, weight="bold")
    save(fig, name)


# ---------------------------------------------------------------- CT puzzle
def ct_pair(name):
    fig, ax = new(9, 3.6, (-0.6, 13.4), (-1.6, 3.6))
    # primary conductor
    arrow(ax, (-0.4, 2.6), (13.2, 2.6), c="k")
    label(ax, -0.4, 3.25, "120 A primary  →", size=10)
    for cx, smark in ((3.0, "left"), (9.0, "right")):
        ax.add_patch(plt.Polygon([(cx - 0.7, 2.2), (cx, 3.2), (cx + 0.7, 2.2)], closed=False,
                                 fill=False, ec=BLUE, lw=1.8, zorder=3))
        dot(ax, cx - 0.9, 2.75, c=RED, r=0.09)            # primary polarity mark (left)
        sx = cx - 0.9 if smark == "left" else cx + 0.9
        dot(ax, sx, 2.05, c=RED, r=0.09)                    # secondary polarity mark
    # secondary wiring: top run y=1.9, bottom bus y=-0.6
    wire(ax, [(0.5, 2.0), (0.5, 1.2)]); wire(ax, [(0.5, 0.0), (0.5, -0.6)])
    wire(ax, [(0.5, 2.0), (2.3, 2.0)]); wire(ax, [(3.7, 2.0), (8.3, 2.0)])
    wire(ax, [(9.7, 2.0), (12.0, 2.0), (12.0, 1.2)]); wire(ax, [(12.0, 0.0), (12.0, -0.6)])
    wire(ax, [(6.0, 2.0), (6.0, 1.2)]); wire(ax, [(6.0, 0.0), (6.0, -0.6)])
    wire(ax, [(0.5, -0.6), (12.0, -0.6)])
    dot(ax, 6.0, 2.0); dot(ax, 6.0, -0.6)
    for x, n, a in ((0.5, "1", "3.0 A"), (6.0, "3", "6.0 A"), (12.0, "2", "3.0 A")):
        ax.add_patch(plt.Circle((x, 0.6), 0.6, fc="white", ec="k", lw=1.8, zorder=4))
        label(ax, x - 0.12, 0.45, n, size=13, weight="bold")
        label(ax, x + 0.7, 0.45, a, c=RED, size=12, weight="bold")
    # current arrows (instant when primary flows left→right)
    arrow(ax, (1.9, 2.0), (1.0, 2.0)); arrow(ax, (0.5, 1.6), (0.5, 1.3))   # CT1 out of its mark
    arrow(ax, (10.5, 2.0), (11.4, 2.0))                                      # CT2 out of its mark
    arrow(ax, (6.0, -0.15), (6.0, -0.05)); arrow(ax, (6.0, 1.3), (6.0, 1.6))
    arrow(ax, (4.6, 2.0), (3.9, 2.0)); arrow(ax, (7.2, 2.0), (8.1, 2.0))
    label(ax, -0.5, -1.4,
          "Red dots = polarity marks.  Current IN the primary mark → current OUT of the secondary mark.\n"
          "Both CTs pull 3.0 A out of the middle junction, so meter 3 carries 3.0 + 3.0 = 6.0 A.",
          size=10)
    save(fig, name)


# ---------------------------------------------------------------- open neutral
def open_neutral(name):
    fig, ax = new(9, 3.4, (-0.5, 13.5), (-0.6, 3.6))
    for x0, title, opened in ((0, "Neutral intact", False), (7, "Neutral OPEN", True)):
        label(ax, x0, 3.3, title, size=12, weight="bold", c=RED if opened else "k")
        for y, t in ((2.6, "L1"), (1.3, "N"), (0.0, "L2")):
            dot(ax, x0, y, hollow=True); label(ax, x0 - 0.45, y - 0.12, t, size=10)
        wire(ax, [(x0, 2.6), (x0 + 4.5, 2.6), (x0 + 4.5, 2.25)])
        resistor(ax, (x0 + 4.5, 2.25), (x0 + 4.5, 1.65), amp=0.13, zig=4)
        wire(ax, [(x0 + 4.5, 1.65), (x0 + 4.5, 0.95)])
        resistor(ax, (x0 + 4.5, 0.95), (x0 + 4.5, 0.35), amp=0.13, zig=4)
        wire(ax, [(x0 + 4.5, 0.35), (x0 + 4.5, 0), (x0, 0)])
        if opened:
            wire(ax, [(x0, 1.3), (x0 + 2.0, 1.3)]); wire(ax, [(x0 + 2.6, 1.3), (x0 + 4.5, 1.3)])
            label(ax, x0 + 2.05, 1.17, "✕", c=RED, size=16, weight="bold")
            label(ax, x0 + 4.75, 1.85, "2.667 Ω → 68.6 V", c=RED, size=10, weight="bold")
            label(ax, x0 + 4.75, 0.55, "6.667 Ω → 171.4 V", c=RED, size=10, weight="bold")
        else:
            wire(ax, [(x0, 1.3), (x0 + 4.5, 1.3)])
            label(ax, x0 + 4.75, 1.85, "45 A load: 120 V", size=10)
            label(ax, x0 + 4.75, 0.55, "18 A load: 120 V", size=10)
        dot(ax, x0 + 4.5, 1.3)
    label(ax, 0, -0.5, "With the neutral open, the two 120 V loads become ONE series string across 240 V.",
          size=10)
    save(fig, name)


if __name__ == "__main__":
    buck_boost("boost_240_32.png", True, vin=240, vbb=32, title="BOOST: 240 V → 272 V")
    buck_boost("buck_240_32.png", False, vin=240, vbb=32, title="Same parts wired to BUCK: 240 V → 208 V")
    isolation_vs_auto("isolation_vs_auto.png")
    ct_pair("ct_pair_example.png")
    open_neutral("open_neutral.png")
    print("ok")
