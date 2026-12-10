---
title: "ELECT 212 Worksheets — Index"
subtitle: "3rd Semester Fundamentals of AC Electricity · Fall 2026"
lang: en
---

All 20 worksheets in one file: [ELECT212_All_Worksheets.pdf](ELECT212_All_Worksheets.pdf). This set has 20 worksheets that follow the course schedule. Worksheet 00 is a primer, and the rest build from single-element AC circuits up to transformers and testing.

Every worksheet uses the same layout:

1. Main Idea
2. Math
3. Going Deeper
4. Key Supporting Ideas
5. Worked Examples
6. Dangerous Conditions
7. Exceptions
8. Common Pitfalls
9. Easily Overlooked Points
10. Codes, Standards and Vendor Notes

Practice problems follow, then an answer key. The key starts with quick answers, then gives full work in *Step | Quantity | Formula | Work | Result* tables.

| # | Worksheet | Week (date) | Delmar unit | Homework / lab / test |
|---|---|---|---|---|
| 00 | [Primer: DC, algebra, trigonometry](00_primer_dc_algebra_trig.pdf) | Before week 1 | 14 | — |
| 01 | [AC fundamentals and resistive loads](01_ac_fundamentals_resistive_loads.pdf) | 1 (8/31) | 15 | — |
| 02 | [Inductance and inductive reactance](02_inductance_inductive_reactance.pdf) | 1 (8/31) | 16 | Practice No. 1 |
| 03 | [Capacitance and capacitive reactance](03_capacitance_capacitive_reactance.pdf) | 3 (9/14) | 19, 20 | Practice No. 2 |
| 04 | [AC power and power factor](04_ac_power_power_factor.pdf) | 3 (9/14) | 16, 17, 20 | AC Power No. 3 |
| 05 | [Rectangular and polar vector math](05_rectangular_polar_vector_math.pdf) | 4 (9/21) | 14 | Nos. 4, 5 |
| 06 | [Series RL circuits](06_series_rl_circuits.pdf) | 4 (9/21) | 17 | No. 6; Test 1 |
| 07 | [Series RC circuits](07_series_rc_circuits.pdf) | 5 (9/28) | 21 | No. 7; Test 1 |
| 08 | [Series RLC and resonance](08_series_rlc_resonance.pdf) | 5 (9/28) | 23 | No. 8; Test 1 |
| 09 | [Parallel RL and RC circuits](09_parallel_rl_rc_circuits.pdf) | 6 (10/5) | 18, 22 | Nos. 10, 11; Test 2 |
| 10 | [Parallel RLC and PF correction](10_parallel_rlc_pf_correction.pdf) | 7 (10/12) | 24 | No. 12; Labs 1, 2; Test 2 |
| 11 | [120/240 V single-phase three-wire](11_120_240_single_phase_three_wire.pdf) | Lab (October) | 27 | Lab 4 |
| 12 | [Three-phase wye and delta](12_three_phase_wye_delta.pdf) | Labs (October) | 26, 28 | Labs 5, 6, 7 |
| 13 | [Split-phase motors (RSIR, CSIR, dual-voltage)](13_split_phase_motors.pdf) | 8 (10/19) | 33, 34 | Motor problems #1; Lab 3; Test 3 |
| 14 | [Capacitor-run, shaded-pole and multispeed motors](14_capacitor_shaded_pole_multispeed_motors.pdf) | 9 (10/26) | 33 | Motor problems #2, #3; Test 3 |
| 15 | [Synchronous, stepping, universal, servo and torque motors](15_synchronous_stepping_universal_servo_torque.pdf) | 10 (11/2) | 30, 33 | Motor problems #3; Test 3 |
| 16 | [Transformer fundamentals: ratios, ratings and FLC](16_transformer_fundamentals.pdf) | 11 (11/9) | 27 | Transformer practice #1; Labs 9, 10; Test 4 |
| 17 | [Polarity; series and parallel windings](17_polarity_series_parallel.pdf) | 12 (11/16) | 27 | Transformer practice #2; Labs 8, 11; Test 4 |
| 18 | [Special-purpose and three-phase transformers](18_special_and_three_phase_transformers.pdf) | 13 (11/23) | 27, 28, 35 | Transformer practice #2, #3; Lab 12; Test 4 |
| 19 | [Instrument transformers (PT/CT) and testing](19_instrument_transformers_testing.pdf) | 14 (11/30) | 27 | Transformer practice #3; Test 4 (due 12/14) |

**Transformer review:** [four shorter worksheets](transformer-review/) cover buck-boost connections, polarity and CTs, the open neutral, and ratios and rounding. Each is about 5 pages, and they are a quick drill before the transformer test.

**Code references** follow the 2023 NEC. The 2026 NEC renumbers some sections, so check the edition your jurisdiction has adopted. NFPA 70E is cited by article.

**Rebuilding:** `./build.sh` regenerates everything, and `./build.sh 16 17` rebuilds only those worksheets. Every number is computed in `src/wsNN_*.py`, so edit the script, not the `.md` file. The build needs python3 with numpy and matplotlib, plus pandoc and WeasyPrint.
