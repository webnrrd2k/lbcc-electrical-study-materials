"""Matplotlib drawing helpers for ELECT 212 worksheets (schematics, phasors, waveforms)."""
import math
import os

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from wslib import FIG  # noqa: E402

BLUE, RED, GREEN, ORANGE, GREY, PURPLE = "#1f4e9c", "#c0392b", "#1e8449", "#d35400", "#555555", "#7d3c98"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})


def new(w, h, xlim, ylim):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def save(fig, name):
    fig.savefig(os.path.join(FIG, name), dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return name


def wire(ax, pts, c="k", lw=1.8, ls="-"):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, c=c, lw=lw, ls=ls, solid_capstyle="round", zorder=2)


def dot(ax, x, y, c="k", r=0.07, hollow=False):
    ax.add_patch(plt.Circle((x, y), r, fc="white" if hollow else c, ec=c, lw=1.5, zorder=4))


def label(ax, x, y, s, c="k", size=11, **kw):
    kw.setdefault("ha", "center")
    kw.setdefault("va", "center")
    ax.text(x, y, s, color=c, fontsize=size, zorder=6, **kw)


def arrow(ax, p0, p1, c=RED, lw=1.8, ms=16):
    ax.annotate("", xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, mutation_scale=ms), zorder=6)


def _frame(p0, p1):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = p1 - p0
    L = np.linalg.norm(d)
    u = d / L
    n = np.array([-u[1], u[0]])
    return p0, p1, L, u, n


def resistor(ax, p0, p1, c="k", zig=6, amp=0.15, body=0.6):
    p0, p1, L, u, n = _frame(p0, p1)
    lead = (L - body * L) / 2 if L > 1.2 else 0.2 * L
    pts = [p0, p0 + u * lead]
    seg = (L - 2 * lead) / zig
    for i in range(zig):
        pts.append(p0 + u * (lead + seg * (i + 0.5)) + n * amp * (1 if i % 2 == 0 else -1))
    pts += [p1 - u * lead, p1]
    wire(ax, pts, c=c)


def inductor(ax, p0, p1, c="k", loops=4, bulge=0.22, body=0.6, side=1):
    p0, p1, L, u, n = _frame(p0, p1)
    lead = (L - body * L) / 2
    wire(ax, [p0, p0 + u * lead], c=c)
    wire(ax, [p1 - u * lead, p1], c=c)
    t = np.linspace(0, 1, 300)
    s = lead + t * (L - 2 * lead)
    off = np.abs(np.sin(np.pi * ((t * loops) % 1.0))) * bulge * side
    pts = p0 + np.outer(s, u) + np.outer(off, n)
    ax.plot(pts[:, 0], pts[:, 1], c=c, lw=1.8, zorder=3)


def capacitor(ax, p0, p1, c="k", gap=0.14, plate=0.32):
    p0, p1, L, u, n = _frame(p0, p1)
    m = (p0 + p1) / 2
    a, b = m - u * gap / 2, m + u * gap / 2
    wire(ax, [p0, a], c=c)
    wire(ax, [b, p1], c=c)
    for q in (a, b):
        wire(ax, [q - n * plate, q + n * plate], c=c, lw=2.4)


def ac_source(ax, x, y, r=0.38, c="k"):
    ax.add_patch(plt.Circle((x, y), r, fc="white", ec=c, lw=1.8, zorder=3))
    t = np.linspace(-1, 1, 60)
    ax.plot(x + t * r * 0.6, y + 0.22 * r * np.sin(np.pi * t), c=c, lw=1.5, zorder=4)


def lamp(ax, x, y, r=0.3, c="k"):
    ax.add_patch(plt.Circle((x, y), r, fc="#fff8dc", ec=c, lw=1.6, zorder=3))
    d = r * 0.7
    wire(ax, [(x - d, y - d), (x + d, y + d)], c=c, lw=1.2)
    wire(ax, [(x - d, y + d), (x + d, y - d)], c=c, lw=1.2)


def ground(ax, x, y, c="k"):
    wire(ax, [(x, y), (x, y - 0.2)], c=c)
    for i, w in enumerate((0.3, 0.2, 0.1)):
        wire(ax, [(x - w, y - 0.2 - 0.09 * i), (x + w, y - 0.2 - 0.09 * i)], c=c, lw=1.6)


ELEM = {"R": resistor, "L": inductor, "C": capacitor}


def element(ax, kind, p0, p1, **kw):
    ELEM[kind](ax, p0, p1, **kw)


# ---------------------------------------------------------------- circuits
def series_circuit(name, elems, src="E", w=None):
    """elems: list of (kind, label). Source on left, elements across top and down right side."""
    n = len(elems)
    w = w or max(2.2 * n, 4.4)
    fig, ax = new(1.15 * w, 3.2, (-1.4, w + 1.0), (-0.6, 2.9))
    ac_source(ax, 0, 1.15)
    label(ax, -0.75, 1.15, src, ha="right", size=11)
    wire(ax, [(0, 1.53), (0, 2.3), (0.3, 2.3)])
    wire(ax, [(0, 0.77), (0, 0), (w, 0), (w, 2.3)])
    x = 0.3
    span = (w - 0.3) / n
    for k, (kind, lab) in enumerate(elems):
        element(ax, kind, (x, 2.3), (x + span, 2.3))
        label(ax, x + span / 2, 2.75, lab, size=10.5, va="bottom")
        x += span
    arrow(ax, (0.6, 1.95), (1.4, 1.95), c=RED)
    label(ax, 0.6, 1.62, "I (same everywhere)", c=RED, size=9, ha="left")
    return save(fig, name)


def parallel_circuit(name, elems, src="E", sp=1.9):
    """elems: list of (kind, label). Each branch vertical between top and bottom rails."""
    n = len(elems)
    w = 1.4 + sp * n
    fig, ax = new(1.05 * w + 1, 3.3, (-1.5, w + 0.3), (-0.5, 3.0))
    ac_source(ax, 0, 1.2)
    label(ax, -0.75, 1.2, src, ha="right")
    wire(ax, [(0, 1.58), (0, 2.5), (w - sp + 0.4, 2.5)])
    wire(ax, [(0, 0.82), (0, 0), (w - sp + 0.4, 0)])
    for k, (kind, lab) in enumerate(elems):
        x = 1.4 + sp * k
        element(ax, kind, (x, 2.5), (x, 0))
        dot(ax, x, 2.5)
        dot(ax, x, 0)
        label(ax, x + 0.42, 1.25, lab, ha="left", size=10.5)
    arrow(ax, (0.35, 2.75), (1.1, 2.75))
    label(ax, 0.72, 2.98, "I$_T$", c=RED, size=10)
    return save(fig, name)


# ---------------------------------------------------------------- graphs
def sine_plot(name, waves, cycles=2, title=None, w=7, h=2.6, ylabel=None, marks=None):
    """waves: list of (amplitude, phase_deg, label, color, ls)."""
    fig, ax = plt.subplots(figsize=(w, h))
    t = np.linspace(0, 360 * cycles, 1000)
    for A, ph, lab, c, *ls in waves:
        ax.plot(t, A * np.sin(np.radians(t + ph)), c=c, lw=2, ls=ls[0] if ls else "-", label=lab)
    ax.axhline(0, c="k", lw=0.8)
    ax.set_xticks(range(0, 360 * cycles + 1, 90))
    ax.set_xlabel("electrical degrees")
    if ylabel:
        ax.set_ylabel(ylabel)
    for m in marks or []:
        m(ax)
    ax.grid(alpha=0.3)
    ax.legend(loc="upper right", fontsize=9, framealpha=0.95)
    if title:
        ax.set_title(title, fontsize=11)
    ax.set_xlim(0, 360 * cycles)
    return save(fig, name)


def phasors(name, vecs, title=None, size=3.6, lim=None):
    """vecs: list of (complex, label, color). Drawn from origin."""
    fig, ax = plt.subplots(figsize=(size, size))
    m = lim or max(abs(v) for v, *_ in vecs) * 1.25
    ax.set_xlim(-m * 0.35, m)
    ax.set_ylim(-m, m)
    ax.set_aspect("equal")
    ax.axhline(0, c="k", lw=0.8)
    ax.axvline(0, c="k", lw=0.8)
    for v, lab, c in vecs:
        ax.annotate("", xy=(v.real, v.imag), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=c, lw=2.2, mutation_scale=16))
        ax.text(v.real * 1.06, v.imag * 1.06 + (0.04 * m if v.imag >= 0 else -0.08 * m), lab, color=c,
                fontsize=10, ha="center")
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    if title:
        ax.set_title(title, fontsize=10.5)
    return save(fig, name)


def right_triangle(name, adj, opp, labels, title=None, color=BLUE, size=(4.2, 2.6), angle_label="θ"):
    """labels: (adjacent, opposite, hypotenuse). opp may be negative (capacitive -> drawn downward)."""
    fig, ax = plt.subplots(figsize=size)
    a, o = adj, opp
    ax.plot([0, a, a, 0], [0, 0, o, 0], c=color, lw=2.2)
    s = 0.06 * max(abs(a), abs(o))
    sg = 1 if o >= 0 else -1
    ax.plot([a - s, a - s, a], [0, sg * s, sg * s], c="k", lw=1)
    ax.text(a / 2, -sg * 0.09 * abs(o) - sg * 0.02 * a, labels[0], ha="center", va="top" if sg > 0 else "bottom", fontsize=10)
    ax.text(a + 0.03 * a, o / 2, labels[1], ha="left", va="center", fontsize=10)
    ax.text(a / 2 - 0.05 * a, o / 2 + sg * 0.08 * abs(o), labels[2], ha="right", va="center", fontsize=10, rotation=0)
    th = math.degrees(math.atan2(o, a))
    from matplotlib.patches import Arc
    r = 0.22 * a
    ax.add_patch(Arc((0, 0), 2 * r, 2 * r, theta1=min(0, th), theta2=max(0, th), color=RED, lw=1.5))
    ax.text(r * 1.15 * math.cos(math.radians(th / 2)), r * 1.15 * math.sin(math.radians(th / 2)), angle_label,
            color=RED, fontsize=10, va="center")
    ax.set_aspect("equal")
    ax.axis("off")
    pad = 0.35 * max(abs(a), abs(o))
    ax.set_xlim(-0.15 * a, a + 1.1 * pad)
    ax.set_ylim(min(0, o) - pad * 0.6, max(0, o) + pad * 0.6)
    if title:
        ax.set_title(title, fontsize=10.5)
    return save(fig, name)
