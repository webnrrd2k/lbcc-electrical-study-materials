# ELECT 280 — Controller Timing (Module 16)

A study guide and an interactive simulator for the controller-programming part of the class: filling out the timing sheets for a 2070 controller running Omni-eX. Both are worked on the course intersection, **Long Beach Blvd & Indianapolis Ave** (split-phased side street; Ø7 and Ø8 not used).

[← Back to ELECT 280](../README.md)

---

## Study guide

**[Controller Timing Study Guide (PDF)](controller_timing_study_guide.pdf)**: 15 letter-size pages with a ruled notes column on every page, made to print and write on. Also as a [web page](https://webnrrd2k.github.io/lbcc-electrical-study-materials/elect_280_traffic_signal_systems_1/controller_timing/controller_timing_study_guide.html).

1. **The big picture:** the four questions the timing sheets answer, and the order to fill them in
2. **Flowchart: the life of one phase:** min green, passage (gap) timing, gap out vs. max out, rest in green, yellow and red clearance
3. **Flowchart: a car on a loop:** Call Phase, Delay, Call, Passage, Extend and locking
4. **Sheet 2.1 Phase Timing:** every row explained, with an example sheet for the intersection
5. **Gap reduction:** TBR, CBR, TTR, Reduce/10 and Min Gap, with a worked example and graph
6. **Sheet 4.1 Vehicle Detectors:** decoding designations like 2I2L, and every loop on the plan matched to its detector number (including why the Ø3 loops in the "Ø8" slots get Call Phase 3)
7. **Sheet 2.2 Phase Options:** recalls, dual entry, detector lock and the rest
8. **Ring and barrier diagram** for the intersection
9. **Sheets 2.4, 2.5 and 2.3:** enabling phases and rings, mutual concurrency, how barriers come from 2.5, and how the sequence sets lead or lag
10. **Sheet 1.3 Startup:** the power-up order (flash, all red, startup phases), startup phases and calls, and why the main street starts in green
11. **Sheet 1.4 Channel Setup:** how phases reach the heads through channels and load switches, the Caltrans default channel table, the filled-in sheet for this intersection, and flash colors
12. **Sheet 1.2 Unit Setup:** Min Yellow, Red Revert (and how it differs from red clearance), Auto Ped Clear under manual control, and Texas Diamond
13. **Self-check questions**, with answers

Manual page references are to the Omni-eX v3.10 manual. Timing values in the examples are samples, not answers: use the values your instructor gives you.

---

## Signal timing simulator

**[Open the simulator](https://webnrrd2k.github.io/lbcc-electrical-study-materials/elect_280_traffic_signal_systems_1/controller_timing/signal_timing_simulator.html)** (runs in any browser; best on a laptop screen) · **[How to use it: Simulator Guide](simulator_guide.md)**

The simulator page also has a **How to use this simulator** panel at the top, with a quick start, a key to the display and a summary of the newest tabs (1.2, 1.3 and 1.4).

Fill in the timing sheets as editable grids and watch a simulated intersection respond:

- **Editable sheets:** 1.2 Unit Setup, 1.3 Startup, 1.4 Channel Setup, 2.1 Phase Timing, 2.2 Phase Options, 2.3 / 2.4 Rings (with signal head → phase wiring), 2.5 Concurrency and 4.1 Vehicle Detectors. Each sheet copies to and pastes from a spreadsheet.
- **The intersection:** the loop layout from the plan (345 ft advance loops, left-turn pockets, side-street loops), cars, pedestrians, and signal and ped heads. The heads are driven through the 1.4 channels, so a channel mistake shows up as a dark head. Click a lane to add a car.
- **Front-panel status:** each phase's interval, the Min, Gap and Max timers counting down, vehicle and ped calls, and a sentence saying why each green is still running.
- **Strip chart:** the last 120 s of both rings (with gap-out and max-out marks), phase calls and detector actuations.
- **Manual control:** a Manual Control Enable switch and an Interval Advance button, to see what Auto Ped Clear protects.
- **Power cycle:** replays the power-up sequence from sheet 1.3: startup flash, startup all red, then the startup phases and startup calls.
- **Checks:** the 1.2, 1.3, 1.4, 2.4 and 2.5 tabs show the ring-and-barrier structure the controller works out, and flag mistakes such as non-mutual concurrency, a phase in two rings, a loop calling a disabled phase, startup phases that can't run together, or heads on a channel that nothing drives.
- **Presets** that each teach one idea: no main-street recall, gap reduction, the "Ø3 loops left on Ø8" mistake, non-locking advance loops, fixed time, right-turn-lane delay, a standard 8-phase side street, a lagging left, a concurrency typo, a startup-phase error, the Caltrans default channel sheet left unchanged, yellow flash with Alt ½ Hz, and a red revert demo.

It's a teaching model, not a full controller: there's no coordination, overlaps, preemption, CBR or variable initial, left turns are protected-only, and right turns aren't modelled.

---

## Flashcards

**[Controller timing flashcards](../flashcards/controller_timing/)**: 79 cards covering every section of the study guide, including sheets 1.2, 1.3 and 1.4. [Study them online](https://webnrrd2k.github.io/lbcc-electrical-study-materials/flashcards/?deck=e280-controller), or download them for Anki, Quizlet or Emacs org-drill.

---

## Files

```
controller_timing/
├── README.md                              (this page)
├── controller_timing_study_guide.pdf      (printable study guide)
├── controller_timing_study_guide.html     (same guide as a web page; source for the PDF)
├── simulator_guide.md                     (how to use the simulator, with exercises)
└── signal_timing_simulator.html           (the simulator: one self-contained page)
```

To rebuild the PDF after editing the HTML: `chromium-browser --headless --no-pdf-header-footer --print-to-pdf=controller_timing_study_guide.pdf controller_timing_study_guide.html`
