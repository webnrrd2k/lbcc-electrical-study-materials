---
title: "Worksheet 05 — Rectangular and Polar (Vector) Math"
subtitle: "ELECT 212 · 3rd Semester Fundamentals of AC Electricity"
lang: en
---

<div class="meta">

| | |
|---|---|
| **Course week** | Week 4 (9/21): Rectangular/polar vector math |
| **Read** | Delmar Unit 14 (Basic Trigonometry and Vectors) |
| **Homework** | 212 Polar & Rectangular Conversion No. 4; 212 Polar & Rectangular Add Subtract Mult Div No. 5 |
| **You should be able to** | Convert between rectangular (a + jb) and polar (M∠θ) in any quadrant; add, subtract, multiply, and divide phasors; and use the calculator's complex mode. |

</div>

# 1. The Main Idea

In AC circuits, quantities have both a **size** and a **phase angle**. A voltage of 120 V at 0° and a current of 10 A lagging by 30° cannot be combined with ordinary arithmetic. We treat each one as a **phasor**, an arrow with a length and a direction, and do arithmetic on the arrows. There are two equivalent ways to write a phasor:

* **Rectangular form, a + jb:** walk *a* units along the horizontal ("real") axis, then *b* units along the vertical ("j", or imaginary) axis. In circuit terms, *a* is the **resistive** part and *b* is the **reactive** part (+j inductive, −j capacitive). Example: Z = 4 + j3 Ω means 4 Ω of resistance in series with 3 Ω of inductive reactance.
* **Polar form, M∠θ:** the arrow's length (magnitude M) and its angle θ, measured counter-clockwise from the positive real axis. Example: Z = 5∠36.87° Ω.

They are the **same arrow** described two ways, and converting between them is a right-triangle problem.

<figure><img src="figures/05_complex_plane.png" style="width:62%"/><figcaption>The complex plane. +j points up (inductive), −j points down (capacitive).</figcaption></figure>

# 2. The Math

## 2.1 Converting

| Direction | Formulas |
|---|---|
| **Polar → rectangular** | a = M × cos θ &nbsp;&nbsp; b = M × sin θ |
| **Rectangular → polar** | M = √(a^2^ + b^2^) &nbsp;&nbsp; θ = tan^−1^(b ÷ a), **then correct for the quadrant** |

**The quadrant rule.** tan^−1^ only returns angles between −90° and +90° (quadrants I and IV). When *a* is **negative** (quadrants II and III), the calculator's answer is 180° off:

* Quadrant II (a < 0, b > 0): θ = tan^−1^(b/a) **+ 180°**
* Quadrant III (a < 0, b < 0): θ = tan^−1^(b/a) **− 180°** (or + 180°; the two forms are equivalent)

Always sketch the point first so you know which quadrant the answer must land in. The calculator's **Pol(** function and complex mode handle the quadrant automatically.

## 2.2 Arithmetic

| Operation | Easiest form | Rule |
|---|---|---|
| **Add / subtract** | Rectangular | Add (or subtract) the real parts, then the j parts: (a~1~ + jb~1~) + (a~2~ + jb~2~) = (a~1~ + a~2~) + j(b~1~ + b~2~) |
| **Multiply** | Polar | **Multiply** magnitudes, **add** angles: M~1~∠θ~1~ × M~2~∠θ~2~ = (M~1~M~2~)∠(θ~1~ + θ~2~) |
| **Divide** | Polar | **Divide** magnitudes, **subtract** angles: M~1~∠θ~1~ ÷ M~2~∠θ~2~ = (M~1~/M~2~)∠(θ~1~ − θ~2~) |
| Reciprocal | Polar | 1 ÷ (M∠θ) = (1/M)∠−θ |

**Why j?** In math, j = √−1 (engineers use *j* because *i* means current). Multiplying by j rotates an arrow 90° counter-clockwise, so j × j = j^2^ = −1 is a 180° rotation. That is why an inductor's voltage (I × jX~L~) leads its current by 90°.

## 2.3 Using a calculator (Casio fx-115ES PLUS, the instructor's model)

* **Pol(a, b)** (SHIFT +) returns r and θ. **Rec(r, θ)** (SHIFT −) returns a and b. Results are stored in variables X and Y (RCL X, RCL Y).
* **Complex mode:** MODE 2 (CMPLX). Type j as the **i** key (ENG). Type the angle symbol with SHIFT (−) → **∠**. To convert the answer: SHIFT 2 → 3 (▶r∠θ) or 4 (▶a+bi).
* In complex mode you can type an entire expression such as (12∠30) × (5 − 2i) ÷ (8∠−45) and get the answer in one step.
* **Check the angle unit is D (degrees)** in the status bar.

# 3. Going Deeper

**Why does this make AC easy?** With phasors, Ohm's law and Kirchhoff's laws work **exactly as in DC**: E = I × Z, Z~series~ = Z~1~ + Z~2~, 1/Z~parallel~ = 1/Z~1~ + 1/Z~2~. The only difference is that each quantity is a complex number. Series impedances add in rectangular form. Ohm's law divides in polar form. The angle of the result is the phase angle, and its cosine is the power factor.

**Reading a phasor answer.** If you divide E = 120∠0° V by Z = 30∠53.13° Ω, you get I = 4∠−53.13° A. The negative angle tells you the current *lags* the voltage by 53.13°, so the circuit is inductive with PF = cos 53.13° = 0.60.

# 4. Key Supporting Ideas

* Positive angle on Z → inductive. Negative angle on Z → capacitive. 0° → resistive.
* The angle of **I relative to E** is the negative of Z's angle (for a 0° source).
* **Power as a phasor:** S = E × I* (I* is the *conjugate*: same magnitude, opposite angle). Then S = W + jVAR. This is a handy check but is not required on tests.
* Three-phase systems use phasors 120° apart: 1∠0°, 1∠−120°, 1∠120° (Worksheet 12).

# 5. Worked Examples

<div class="keep">

**Example A — Polar to rectangular: 86∠−115°**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Real part | a = M cos θ | 86 × cos(−115°) | **-36.35** |
| 2 | j part | b = M sin θ | 86 × sin(−115°) | **-77.94** |
| 3 | Result | a + jb |  | **-36.35 − j77.94** |

*Quadrant III: both parts negative. The cosine and sine signs handle this automatically.*

</div>

<div class="keep">

**Example B — Rectangular to polar: −12 + j16 (quadrant II)**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Magnitude | M = √(a² + b²) | √((−12)² + 16²) | **20.00** |
| 2 | Raw angle | tan⁻¹(b ÷ a) | tan⁻¹(16 ÷ −12) | **-53.13°** |
| 3 | Quadrant fix | Q II: add 180° | -53.13° + 180° | **126.87°** |
| 4 | Result | M∠θ |  | **20.00 ∠ 126.87°** |

*Without step 3 you would answer 20∠−53.13°, which points the opposite way.*

</div>

<div class="keep">

**Example C — Addition: 17∠45° + 22∠70°**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Convert 17∠45° | a + jb | 17cos45°, 17sin45° | **12.02 + j12.02** |
| 2 | Convert 22∠70° | a + jb | 22cos70°, 22sin70° | **7.52 + j20.67** |
| 3 | Add | (a~1~ + a~2~) + j(b~1~ + b~2~) | (12.02 + 7.52) + j(12.02 + 20.67) | **19.55 + j32.69** |
| 4 | Back to polar | M∠θ | Pol(19.55, 32.69) | **38.09 ∠ 59.13°** |

*Notice the magnitude 38.09 is less than 17 + 22 = 39, because the arrows don't point the same way.*

</div>

<div class="keep">

**Example D — Multiply and divide: 17∠45° and 22∠70°**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Multiply | (M~1~M~2~)∠(θ~1~ + θ~2~) | (17 × 22)∠(45° + 70°) | **374.00 ∠ 115.00°** |
| 2 | Divide | (M~1~/M~2~)∠(θ~1~ − θ~2~) | (17 ÷ 22)∠(45° − 70°) | **0.7727 ∠ -25.0000°** |

</div>

<div class="keep">

**Example E — Ohm's law with phasors: 120∠0° V across Z = 18 + j24 Ω**

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Z in polar | Pol(18, 24) | √(18² + 24²) ∠ tan⁻¹(24/18) | **30.00 ∠ 53.13°** |
| 2 | Current | I = E ÷ Z | 120∠0° ÷ 30.00 ∠ 53.13° | **4.00 ∠ -53.13°** |
| 3 | Power factor | PF = cos θ | cos 53.13° | **60.0 % lag** |

</div>

# 6. Dangerous Conditions

::: {.box .danger}
**Math errors become field errors**

Vector math has no physical hazard of its own. But a quadrant or sign error in a fault-current, voltage-drop, or relay-setting calculation can lead to undersized equipment or protection that never trips. Sketch every phasor, sanity-check the angle, and have calculations that matter checked by a second person.
:::

# 7. Exceptions to the Rule

* **Angles can be written more than one way:** 210° = −150°, and 300° = −60°. Both are correct; most answer keys use the angle between −180° and +180°.
* A **negative magnitude** is legal but uncommon: −5∠30° = 5∠210°. Avoid it in answers.
* Purely real or purely imaginary numbers: 0 + j10 = 10∠90°; 0 − j10 = 10∠−90°; −8 + j0 = 8∠180°. tan^−1^ fails when a = 0 (division by zero), so recognize these by inspection.

# 8. Common Misunderstandings and Pitfalls

::: {.box .pitfall}
**Watch for these**

* **Quadrant errors** with tan^−1^ when the real part is negative. Sketch first.
* **Adding polar magnitudes directly** (17∠45° + 22∠70° ≠ 39∠115°). Convert to rectangular to add.
* **Multiplying angles** instead of adding them, or dividing angles instead of subtracting them.
* Calculator left in **RAD** or **GRAD** mode.
* Writing capacitive reactance as +jX~C~. It is **−jX~C~**.
* Rounding the rectangular parts before converting back. Use the stored X/Y values.
:::

# 9. Easily Overlooked Points

* The power-factor angle is the angle **between** E and I. If E is not at 0°, subtract the angles: θ = θ~E~ − θ~I~.
* In series circuits use **Z** (add in rectangular). In parallel circuits it is often easier to use **admittance** Y = 1/Z, because parallel admittances add.
* Polar form is the natural way to *read* an answer (size and phase). Rectangular form is the natural way to *build* one (resistance plus reactance).

# 10. Codes, Standards, and Vendor Notes

::: {.box .code}
**References**

* **NEC Chapter 9, Table 9, Note 2:** effective impedance for voltage drop is Z~e~ = R cos θ + X~L~ sin θ, a direct application of phasor projection. Table 9 lists R and X~L~ for conductors in PVC, aluminum, and steel conduit.
* **IEEE 1459:** phasor definitions of power. **IEEE 242 (Buff Book) and IEEE 551 (Violet Book):** fault and protection calculations, all done with phasors.
* **Calculator:** the Casio fx-115ES PLUS manual's "Complex Number Calculations (CMPLX)" section. TI-36X Pro: use the 2nd ▶ menu (▶Polar, ▶Rect).
:::

<div class="pagebreak"></div>

# Practice Problems

Give angles between −180° and +180°. Calculator in DEG mode. Round magnitudes to 2 decimals (4 for small numbers).

<div class="prob"><span class="pn">1.</span> Convert to rectangular form: (a) 12.3∠30° (b) 53∠160° (c) 25∠−45° (d) 0.05∠−20° (e) 50∠216°</div>

<div style="height:1.3in"></div>

<div class="prob"><span class="pn">2.</span> Convert to polar form: (a) 25 + j25 (b) −25 − j5 (c) −25 + j5 (d) 2 − j4 (e) 700 + j200 (f) −69.4 − j40</div>

<div style="height:1.4in"></div>

<div class="prob"><span class="pn">3.</span> Add or subtract, answering in polar form: (a) 152∠75° + 75∠−55° (b) 96∠−30° + 41∠−57° (c) 84∠−64° − 19∠120°</div>

<div style="height:1.5in"></div>

<div class="prob"><span class="pn">4.</span> Find 10∠53.1° + (4 + j2) in polar form.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">5.</span> Multiply: (a) 96∠−30° × 41∠−57° (b) 84∠−64° × 19∠120° (c) 3∠20° × 2∠−45°</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">6.</span> Multiply (3.8 − j1.5)(6 − j2.3). Give the answer in both forms.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">7.</span> Divide: (a) 17∠45° ÷ 22∠70° (b) 96∠−30° ÷ 41∠−57° (c) 84∠−64° ÷ 19∠120°</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">8.</span> Divide (−10 + j20) ÷ (2 − j1). Watch the quadrant of the numerator.</div>

<div style="height:1.0in"></div>

<div class="prob"><span class="pn">9.</span> A load with Z = 30 + j40 Ω is connected to 240∠0° V. Find Z in polar form, the current (polar), the PF, and whether it leads or lags.</div>

<div style="height:0.9in"></div>

<div class="prob"><span class="pn">10.</span> Two impedances in series: Z~1~ = 12 + j16 Ω and Z~2~ = 8 − j31 Ω. Find Z~T~ in both forms. Is the circuit inductive or capacitive?</div>

<div style="height:0.8in"></div>

<div class="prob"><span class="pn">11.</span> Without a calculator, write in polar form: (a) 0 + j15 (b) 0 − j8 (c) −20 + j0 (d) 7 + j0</div>

<div style="height:0.6in"></div>

<div class="prob"><span class="pn">12.</span> A student converts −25 − j5 and writes 25.50∠11.31°. What went wrong, and what is the correct answer?</div>

<div style="height:0.6in"></div>

<div class="pagebreak"></div>

# Answer Key (worked)

**Quick answers:** **1.** 10.65 + j6.15; -49.80 + j18.13; 17.68 − j17.68; 0.0470 − j0.0171; -40.45 − j29.39 · **2.** 35.36 ∠ 45.00°; 25.50 ∠ -168.69°; 25.50 ∠ 168.69°; 4.47 ∠ -63.43°; 728.01 ∠ 15.95°; 80.10 ∠ -150.04° · **3.** 118.63 ∠ 46.03°; 133.83 ∠ -37.99°; 102.96 ∠ -63.26° · **4.** 14.14 ∠ 44.98° · **5.** 3,936.00 ∠ -87.00°; 1,596.00 ∠ 56.00°; 6.00 ∠ -25.00° · **6.** 26.25 ∠ -42.51° = 19.35 − j17.74 · **7.** 0.7727 ∠ -25.0000°; 2.3415 ∠ 27.0000°; 4.4211 ∠ 176.0000° · **8.** 10.00 ∠ 143.13° = -8.00 + j6.00 · **9.** 50.00 ∠ 53.13° Ω; 4.80 ∠ -53.13° A; 60% lagging · **10.** 20.00 − j15.00 = 25.00 ∠ -36.87° Ω; capacitive (negative angle) · **11.** 15∠90°; 8∠−90°; 20∠180°; 7∠0° · **12.** 25.50 ∠ -168.69°

---

<div class="ans"><span class="pn">1.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | 12.30∠30° | a = M cos θ; b = M sin θ | 12.30cos(30°), 12.30sin(30°) | **10.65 + j6.15** |
| b | 53.00∠160° | a = M cos θ; b = M sin θ | 53.00cos(160°), 53.00sin(160°) | **-49.80 + j18.13** |
| c | 25.00∠-45° | a = M cos θ; b = M sin θ | 25.00cos(-45°), 25.00sin(-45°) | **17.68 − j17.68** |
| d | 0.05000∠-20° | a = M cos θ; b = M sin θ | 0.05000cos(-20°), 0.05000sin(-20°) | **0.0470 − j0.0171** |
| e | 50.00∠216° | a = M cos θ; b = M sin θ | 50.00cos(216°), 50.00sin(216°) | **-40.45 − j29.39** |

</div>

<div class="ans"><span class="pn">2.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | 25 + j25 | M = √(a² + b²); θ with quadrant fix | Q I | **35.36 ∠ 45.00°** |
| b | -25 − j5 | M = √(a² + b²); θ with quadrant fix | Q III (−180°) | **25.50 ∠ -168.69°** |
| c | -25 + j5 | M = √(a² + b²); θ with quadrant fix | Q II (+180°) | **25.50 ∠ 168.69°** |
| d | 2 − j4 | M = √(a² + b²); θ with quadrant fix | Q IV | **4.47 ∠ -63.43°** |
| e | 700 + j200 | M = √(a² + b²); θ with quadrant fix | Q I | **728.01 ∠ 15.95°** |
| f | -69.40 − j40 | M = √(a² + b²); θ with quadrant fix | Q III (−180°) | **80.10 ∠ -150.04°** |

</div>

<div class="ans"><span class="pn">3.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | 152∠75° + 75∠-55° | convert, combine, convert back | (39.34 + j146.82) + (43.02 − j61.44) = 82.36 + j85.38 | **118.63 ∠ 46.03°** |
| b | 96∠-30° + 41∠-57° | convert, combine, convert back | (83.14 − j48.00) + (22.33 − j34.39) = 105.47 − j82.39 | **133.83 ∠ -37.99°** |
| c | 84∠-64° − 19∠120° | convert, combine, convert back | (36.82 − j75.50) − (-9.50 + j16.45) = 46.32 − j91.95 | **102.96 ∠ -63.26°** |

</div>

<div class="ans"><span class="pn">4.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Convert | 10cos53.1°, 10sin53.1° |  | **6.00 + j8.00** |
| 2 | Add | real + real; j + j | 6.00 + j8.00 + (4 + j2) | **10.00 + j10.00** |
| 3 | Polar | Pol |  | **14.14 ∠ 44.98°** |

</div>

<div class="ans"><span class="pn">5.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | 96∠-30° × 41∠-57° | (M~1~M~2~)∠(θ~1~ + θ~2~) | (96 × 41)∠(-30° + -57°) | **3,936.00 ∠ -87.00°** |
| b | 84∠-64° × 19∠120° | (M~1~M~2~)∠(θ~1~ + θ~2~) | (84 × 19)∠(-64° + 120°) | **1,596.00 ∠ 56.00°** |
| c | 3∠20° × 2∠-45° | (M~1~M~2~)∠(θ~1~ + θ~2~) | (3 × 2)∠(20° + -45°) | **6.00 ∠ -25.00°** |

</div>

<div class="ans"><span class="pn">6.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | First in polar | Pol(3.8, −1.5) |  | **4.09 ∠ -21.54°** |
| 2 | Second in polar | Pol(6, −2.3) |  | **6.43 ∠ -20.97°** |
| 3 | Product | multiply M, add θ | 4.09 × 6.43 ∠ (-21.54° + -20.97°) | **26.25 ∠ -42.51°** |
| 4 | Rectangular | Rec |  | **19.35 − j17.74** |

</div>

<div class="ans"><span class="pn">7.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| a | 17∠45° ÷ 22∠70° | (M~1~/M~2~)∠(θ~1~ − θ~2~) | (17 ÷ 22)∠(45° − (70°)) | **0.7727 ∠ -25.0000°** |
| b | 96∠-30° ÷ 41∠-57° | (M~1~/M~2~)∠(θ~1~ − θ~2~) | (96 ÷ 41)∠(-30° − (-57°)) | **2.3415 ∠ 27.0000°** |
| c | 84∠-64° ÷ 19∠120° | (M~1~/M~2~)∠(θ~1~ − θ~2~) | (84 ÷ 19)∠(-64° − (120°)) | **4.4211 ∠ 176.0000°** |

</div>

<div class="ans"><span class="pn">8.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Numerator polar | Q II: tan⁻¹ + 180° | Pol(−10, 20) | **22.36 ∠ 116.57°** |
| 2 | Denominator polar | Q IV | Pol(2, −1) | **2.24 ∠ -26.57°** |
| 3 | Divide | M~1~/M~2~ ∠ θ~1~ − θ~2~ | 22.36/2.24 ∠ (116.57° − (-26.57°)) | **10.00 ∠ 143.13°** |
| 4 | Rectangular | Rec |  | **-8.00 + j6.00** |

</div>

<div class="ans"><span class="pn">9.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Z polar | Pol(30, 40) |  | **50.00 ∠ 53.13°** |
| 2 | Current | I = E ÷ Z | 240∠0° ÷ 50.00 ∠ 53.13° | **4.80 ∠ -53.13°** |
| 3 | PF | cos θ | cos 53.13° | **60 % lag** |

</div>

<div class="ans"><span class="pn">10.</span>

| Step | Quantity | Formula | Work | Result |
|:-:|---|---|---|:-:|
| 1 | Add | (R~1~ + R~2~) + j(X~1~ + X~2~) | (12 + 8) + j(16 − 31) | **20.00 − j15.00** |
| 2 | Polar | Pol(20, −15) |  | **25.00 ∠ -36.87°** |

</div>

<div class="ans"><span class="pn">11.</span>

\(a) **15∠90°** (b) **8∠−90°** (c) **20∠180°** (d) **7∠0°**. A number on an axis points straight along that axis.

</div>

<div class="ans"><span class="pn">12.</span>

The student used tan⁻¹(−5 ÷ −25) = tan⁻¹(0.2) = 11.31° and did not correct for the quadrant. The point (−25, −5) is in **quadrant III**, so θ = 11.31° − 180° = **−168.69°** (or 191.31°). Correct answer: **25.50 ∠ -168.69°**.

</div>
