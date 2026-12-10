# Transformer Review Worksheets (ELECT 212)

These are four short worksheets for reviewing transformers before the final transformer test. Each one has a one-page explanation with a worked example, a page of practice problems, and an answer key that shows the work.

| # | Worksheet | Covers | Goes with |
|---|---|---|---|
| 1 | [Buck-boost (autotransformer) connections](ws1_buck_boost.pdf) | Choosing the jumper for buck or boost, load voltage, transformer VA, Lab 12A/12B circuits | Worksheet 18, Lab 12 |
| 2 | [Polarity marks and current transformers](ws2_polarity_and_cts.pdf) | Current direction at the polarity marks, additive vs. subtractive, series aiding and opposing, two CTs sharing a meter wire | Worksheets 17 and 19, Lab 8 |
| 3 | [120/240 V three-wire systems and the open neutral](ws3_three_wire_open_neutral.pdf) | Line and neutral currents, open-neutral voltages, transformer loading | Worksheets 11 and 18, Lab 4 |
| 4 | [Ratios, currents, multi-tap windings and rounding](ws4_ratios_and_rounding.pdf) | Turns ratio, full-load current, CT ratios and wraps, volts per turn, why not to round early | Worksheets 16 and 19 |

The Markdown versions (`.md`) are the source files. To rebuild a PDF, run `./build.sh ws1_buck_boost.md`. This needs pandoc and WeasyPrint. To redraw the figures, run `python3 figures/make_figures.py`.

[← Back to the worksheet index](../README.md)
