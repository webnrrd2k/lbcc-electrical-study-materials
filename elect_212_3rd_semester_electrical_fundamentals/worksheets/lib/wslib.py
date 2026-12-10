"""Helpers for building ELECT 212 worksheets as Markdown (pandoc -> WeasyPrint).

Every number shown in a worksheet is computed here in Python, never typed by hand.
Markdown conventions: X~L~ = subscript, x^2^ = superscript, ::: {.box .danger} = callout.
"""
import re
import cmath
import math
import os
import textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "figures")
SQ3 = math.sqrt(3)
PI = math.pi

# ------------------------------------------------------------------ numbers
_PREFIX = [(1e9, "G"), (1e6, "M"), (1e3, "k"), (1, ""), (1e-3, "m"), (1e-6, "µ"), (1e-9, "n"), (1e-12, "p")]


def f(x, d=2):
    """Fixed decimals with thousands separators."""
    if abs(x) < 0.5 * 10 ** (-d):
        x = 0.0
    return f"{x:,.{d}f}"


def g(x, s=4):
    """Significant figures, plain notation (no exponent), thousands separators."""
    if x == 0:
        return "0"
    mag = math.floor(math.log10(abs(x)))
    d = max(s - 1 - mag, 0)
    v = round(x, d)
    return f"{v:,.{d}f}"


def n(x):
    """Clean display of a given value: 120 -> '120', 1200 -> '1,200', 2.5 -> '2.5', 56.5487 -> '56.55'."""
    if abs(x - round(x)) < 1e-9:
        return f"{int(round(x)):,}"
    if abs(x) >= 100:
        return f"{x:,.2f}"
    return f"{x:,.4f}".rstrip("0").rstrip(".") if abs(x) < 1 else f"{x:,.3f}".rstrip("0").rstrip(".")


def eng(x, unit="", s=4):
    """Engineering prefix: eng(0.0047,'A') -> '4.700 mA'."""
    if x == 0:
        return f"0 {unit}".strip()
    for k, p in _PREFIX:
        if abs(x) >= k * 0.9995:
            return f"{g(x / k, s)} {p}{unit}".strip()
    k, p = _PREFIX[-1]
    return f"{g(x / k, s)} {p}{unit}".strip()


def ang(theta_deg, d=2):
    return f"{f(theta_deg, d)}°"


def pol(z, d=2, unit=""):
    """Polar string of complex z: '5.00 ∠ 36.87°'."""
    m, a = abs(z), math.degrees(cmath.phase(z))
    u = f" {unit}" if unit else ""
    return f"{f(m, d)}{u} ∠ {f(a, d)}°"


def rect(z, d=2, unit=""):
    sign = "+" if z.imag >= 0 else "−"
    u = f" {unit}" if unit else ""
    return f"{f(z.real, d)} {sign} j{f(abs(z.imag), d)}{u}"


def P(mag, deg):
    """Complex number from polar (degrees)."""
    return cmath.rect(mag, math.radians(deg))


def deg(z):
    return math.degrees(cmath.phase(z))


def par(*zs):
    """Parallel combination of impedances / resistances."""
    return 1 / sum(1 / z for z in zs)


# ------------------------------------------------------------------ markdown
def dd(s):
    return textwrap.dedent(s).strip("\n")


def calc_table(rows, note=None):
    """rows: (step, quantity, formula, work, result). Result is bolded."""
    out = ["| Step | Quantity | Formula | Work | Result |", "|:-:|---|---|---|:-:|"]
    for st, q, fo, w, r in rows:
        out.append(f"| {st} | {q} | {fo} | {w} | **{r}** |")
    s = "\n".join(out)
    if note:
        s += f"\n\n*{note}*"
    return s


def table(header, rows, align=None):
    align = align or ["---"] * len(header)
    out = ["| " + " | ".join(header) + " |", "|" + "|".join(align) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)


class Worksheet:
    """Accumulates sections; problems keep their worked answers together."""

    def __init__(self, num, slug, title, meta):
        self.num, self.slug, self.title, self.meta = num, slug, title, meta
        self.parts, self.problems = [], []

    # content -------------------------------------------------------
    def md(self, s):
        self.parts.append(dd(s))

    def h(self, level, s):
        self.parts.append("#" * level + " " + s)

    def eq(self, s):
        self.parts.append(f'<div class="eq">{s}</div>')

    def fig(self, name, caption, width=70):
        self.parts.append(f'<figure><img src="figures/{name}" style="width:{width}%"/>'
                          f"<figcaption>{caption}</figcaption></figure>")

    def figs(self, items):
        """Side-by-side figures: [(name, caption, width%)]."""
        cells = "".join(f'<figure style="display:inline-block;width:{w * 0.95:.1f}%;vertical-align:top;margin:0 0.8%">'
                        f'<img src="figures/{n}" style="width:100%"/><figcaption>{c}</figcaption></figure>'
                        for n, c, w in items)
        self.parts.append(f'<div style="text-align:center">{cells}</div>')

    def box(self, kind, title, body):
        self.parts.append(f"::: {{.box .{kind}}}\n**{title}**\n\n{dd(body)}\n:::")

    def calc(self, rows, note=None, title=None):
        s = (f"**{title}**\n\n" if title else "") + calc_table(rows, note)
        self.parts.append(f'<div class="keep">\n\n{s}\n\n</div>')

    def pagebreak(self):
        self.parts.append('<div class="pagebreak"></div>')

    # problems -----------------------------------------------------
    def problem(self, text, answer, space=1.2, short=None):
        """answer: markdown (may include calc tables). short: one-line final answer."""
        self.problems.append((dd(text), dd(answer) if isinstance(answer, str) else answer, space, short))

    def section_problems(self, intro=None, start_new_page=True):
        if start_new_page:
            self.pagebreak()
        self.h(1, "Practice Problems")
        if intro:
            self.md(intro)
        for i, (t, a, sp, sh) in enumerate(self.problems, 1):
            self.parts.append(f'<div class="prob"><span class="pn">{i}.</span> {t}</div>')
            if sp:
                self.parts.append(f'<div style="height:{sp}in"></div>')

    def section_answers(self):
        self.pagebreak()
        self.h(1, "Answer Key (worked)")
        quick = [f"**{i}.** {sh}" for i, (t, a, sp, sh) in enumerate(self.problems, 1) if sh]
        if quick:
            self.md("**Quick answers:** " + " · ".join(quick))
            self.md("---")
        for i, (t, a, sp, sh) in enumerate(self.problems, 1):
            body = a if isinstance(a, str) else calc_table(a)
            if body.startswith("("):
                body = "\\" + body
            self.parts.append(f'<div class="ans"><span class="pn">{i}.</span>\n\n{body}\n\n</div>')

    # output -------------------------------------------------------
    def write(self):
        head = dd(f"""
        ---
        title: "Worksheet {self.num:02d} — {self.title}"
        subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
        lang: en
        ---
        """)
        meta = "\n".join(f"| **{k}** | {v} |" for k, v in self.meta)
        meta = f'<div class="meta">\n\n| | |\n|---|---|\n{meta}\n\n</div>'
        text = head + "\n\n" + meta + "\n\n" + "\n\n".join(self.parts) + "\n"
        # pandoc sub/superscripts cannot contain bare spaces: escape them
        text = re.sub(r"~([A-Za-z0-9°][A-Za-z0-9° ]* [A-Za-z0-9° ]*[A-Za-z0-9°])~",
                      lambda m: "~" + m.group(1).replace(" ", "\\ ") + "~", text)
        text = re.sub(r"\^([A-Za-z0-9(−-][A-Za-z0-9()−/ -]* [A-Za-z0-9()−/ -]*[A-Za-z0-9)])\^",
                      lambda m: "^" + m.group(1).replace(" ", "\\ ") + "^", text)
        path = os.path.join(ROOT, f"{self.num:02d}_{self.slug}.md")
        with open(path, "w") as fh:
            fh.write(text)
        print("wrote", path)
        return path


# ------------------------------------------------------------------ circuit solvers
def _u(x, unit, d=2):
    """Pick fixed or engineering notation depending on size."""
    if x != 0 and (abs(x) < 0.1 or abs(x) >= 1e4):
        return eng(x, unit, 4)
    return f"{f(x, d)} {unit}"


def series_solve(E, R, XL=0.0, XC=0.0):
    """Full series R/L/C solution. Returns (rows, values dict)."""
    X = XL - XC
    Z = math.hypot(R, X)
    I = E / Z
    th = math.degrees(math.atan2(X, R))
    PF = R / Z
    v = dict(Z=Z, I=I, th=th, PF=PF, ER=I * R, EL=I * XL, EC=I * XC, VA=E * I, W=I * I * R,
             VARL=I * I * XL, VARC=I * I * XC, VAR=I * I * X)
    xs = []
    if XL and XC:
        zf, zw = "Z = √(R² + (X~L~ − X~C~)²)", f"√({n(R)}² + ({n(XL)} − {n(XC)})²)"
    elif XL:
        zf, zw = "Z = √(R² + X~L~²)", f"√({n(R)}² + {n(XL)}²)"
    else:
        zf, zw = "Z = √(R² + X~C~²)", f"√({n(R)}² + {n(XC)}²)"
    rows = [("1", "Impedance", zf, zw, _u(Z, "Ω")),
            ("2", "Current (I~T~ = I~R~ = I~L~ = I~C~)", "I = E ÷ Z", f"{n(E)} V ÷ {g(Z, 5)} Ω", _u(I, "A", 3)),
            ("3", "Voltage across R", "E~R~ = I × R", f"{g(I, 5)} A × {n(R)} Ω", _u(v['ER'], "V"))]
    ix = 4
    if XL:
        rows.append((str(ix), "Voltage across L", "E~L~ = I × X~L~", f"{g(I, 5)} A × {n(XL)} Ω", _u(v['EL'], "V"))); ix += 1
    if XC:
        rows.append((str(ix), "Voltage across C", "E~C~ = I × X~C~", f"{g(I, 5)} A × {n(XC)} Ω", _u(v['EC'], "V"))); ix += 1
    rows += [(str(ix), "Power factor", "PF = R ÷ Z", f"{n(R)} ÷ {g(Z, 5)}", f"{f(PF * 100, 2)} %"),
             (str(ix + 1), "Phase angle", "θ = cos⁻¹(PF)", f"cos⁻¹({f(PF, 4)})",
              f"{f(abs(th))}° {'lag' if th > 0.005 else 'lead' if th < -0.005 else ''}".strip()),
             (str(ix + 2), "Apparent power", "VA = E × I", f"{n(E)} V × {g(I, 5)} A", _u(v['VA'], "VA")),
             (str(ix + 3), "True power", "W = I² × R", f"{g(I, 5)}² × {n(R)}", _u(v['W'], "W"))]
    ix += 4
    if XL and XC:
        rows.append((str(ix), "Net reactive power", "VARs = I² × (X~L~ − X~C~)", f"{g(I, 5)}² × {n(X)}", _u(abs(v['VAR']), "VAR")))
    elif XL:
        rows.append((str(ix), "Reactive power", "VARs~L~ = I² × X~L~", f"{g(I, 5)}² × {n(XL)}", _u(v['VARL'], "VAR")))
    else:
        rows.append((str(ix), "Reactive power", "VARs~C~ = I² × X~C~", f"{g(I, 5)}² × {n(XC)}", _u(v['VARC'], "VAR")))
    return rows, v


def parallel_solve(E, R=None, XL=None, XC=None):
    """Full parallel R/L/C solution (ideal branches). Returns (rows, values dict)."""
    IR = E / R if R else 0.0
    IL = E / XL if XL else 0.0
    IC = E / XC if XC else 0.0
    IX = IL - IC
    IT = math.hypot(IR, IX)
    Z = E / IT
    th = math.degrees(math.atan2(IX, IR))  # +: current lags (inductive)
    PF = IR / IT
    v = dict(IR=IR, IL=IL, IC=IC, IT=IT, Z=Z, th=th, PF=PF, VA=E * IT, W=E * IR, VAR=E * IX, VARL=E * IL, VARC=E * IC)
    rows, ix = [], 1
    for name, x, sym in (("R", R, "I~R~ = E ÷ R"), ("L", XL, "I~L~ = E ÷ X~L~"), ("C", XC, "I~C~ = E ÷ X~C~")):
        if x:
            cur = E / x
            rows.append((str(ix), f"Current in {name} branch", sym, f"{n(E)} V ÷ {n(x)} Ω", _u(cur, "A", 3))); ix += 1
    if IL and IC:
        itf, itw = "I~T~ = √(I~R~² + (I~L~ − I~C~)²)", f"√({g(IR, 5)}² + ({g(IL, 5)} − {g(IC, 5)})²)"
    elif IL:
        itf, itw = "I~T~ = √(I~R~² + I~L~²)", f"√({g(IR, 5)}² + {g(IL, 5)}²)"
    else:
        itf, itw = "I~T~ = √(I~R~² + I~C~²)", f"√({g(IR, 5)}² + {g(IC, 5)}²)"
    if not R:
        itf, itw = "I~T~ = |I~L~ − I~C~|", f"|{g(IL, 5)} − {g(IC, 5)}|"
    rows += [(str(ix), "Total current", itf, itw, _u(IT, "A", 3)),
             (str(ix + 1), "Impedance", "Z = E ÷ I~T~", f"{n(E)} V ÷ {g(IT, 5)} A", _u(Z, "Ω")),
             (str(ix + 2), "Power factor", "PF = I~R~ ÷ I~T~", f"{g(IR, 5)} ÷ {g(IT, 5)}", f"{f(PF * 100, 2)} %"),
             (str(ix + 3), "Phase angle", "θ = cos⁻¹(PF)", f"cos⁻¹({f(PF, 4)})",
              f"{f(abs(th))}° {'lag' if th > 0.005 else 'lead' if th < -0.005 else ''}".strip()),
             (str(ix + 4), "Apparent power", "VA = E × I~T~", f"{n(E)} V × {g(IT, 5)} A", _u(v['VA'], "VA")),
             (str(ix + 5), "True power", "W = E × I~R~", f"{n(E)} V × {g(IR, 5)} A", _u(v['W'], "W"))]
    ix += 6
    if IL and IC:
        rows.append((str(ix), "Net reactive power", "VARs = E × (I~L~ − I~C~)", f"{n(E)} × {g(IX, 5)}", _u(abs(v['VAR']), "VAR")))
    elif IL:
        rows.append((str(ix), "Reactive power", "VARs~L~ = E × I~L~", f"{n(E)} × {g(IL, 5)}", _u(v['VARL'], "VAR")))
    else:
        rows.append((str(ix), "Reactive power", "VARs~C~ = E × I~C~", f"{n(E)} × {g(IC, 5)}", _u(v['VARC'], "VAR")))
    return rows, v


def short_series(v, has_L=True, has_C=False):
    s = f"Z = {_u(v['Z'], 'Ω')}, I = {_u(v['I'], 'A', 3)}, E~R~ = {_u(v['ER'], 'V')}"
    if has_L:
        s += f", E~L~ = {_u(v['EL'], 'V')}"
    if has_C:
        s += f", E~C~ = {_u(v['EC'], 'V')}"
    return s + f", PF = {f(v['PF'] * 100, 2)}%, θ = {f(abs(v['th']))}°, {_u(v['VA'], 'VA')}, {_u(v['W'], 'W')}, {_u(abs(v['VAR']), 'VAR')}"


def short_parallel(v):
    s = []
    for k, lab in (("IR", "I~R~"), ("IL", "I~L~"), ("IC", "I~C~")):
        if v[k]:
            s.append(f"{lab} = {_u(v[k], 'A', 3)}")
    return ", ".join(s) + f", I~T~ = {_u(v['IT'], 'A', 3)}, Z = {_u(v['Z'], 'Ω')}, PF = {f(v['PF'] * 100, 2)}%, θ = {f(abs(v['th']))}°, {_u(v['VA'], 'VA')}, {_u(v['W'], 'W')}, {_u(abs(v['VAR']), 'VAR')}"
