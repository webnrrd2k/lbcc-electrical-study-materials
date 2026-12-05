# Signal Timing Simulator — User Guide

How to use the [Signal Timing Simulator](https://webnrrd2k.github.io/lbcc-electrical-study-materials/elect_280_traffic_signal_systems_1/controller_timing/signal_timing_simulator.html) to practice filling out the controller timing sheets. The simulator stands in for the controller and the intersection: you type values into the sheets, and a simulated **Long Beach Blvd & Indianapolis Ave** responds. Then you can see what each value actually does.

[← Back to Controller Timing](README.md) · Background for every sheet is in the [Controller Timing Study Guide](controller_timing_study_guide.pdf).

---

## 1. Getting started

1. Open the simulator in a browser on a laptop or desktop. It's a single page: nothing to install, and it works offline once loaded.
2. It opens already running, about 140 s into a run, so the strip chart is full. It starts with the **Example sheet** preset, which uses the values from the study guide.
3. Leave it running and watch one full cycle: Ø1 + Ø5 (the lefts), Ø2 + Ø6 (Long Beach Blvd), then Ø3 (Indianapolis NB), then Ø4 (Indianapolis SB).
4. Then change one value at a time and watch what changes. That's the whole method.

The page also has a **How to use this simulator** panel at the top. Click it to open a short version of this guide.

Nothing you change is saved. Reloading the page starts over from the example sheet. To keep a set of values, copy the sheet into a spreadsheet (see [section 5](#5-copying-sheets-to-and-from-a-spreadsheet)).

---

## 2. The screen, top to bottom

### The intersection (top left)

- **Long Beach Blvd** runs east–west, with 3 through lanes and a left-turn pocket each way. **Indianapolis Ave** runs north–south with 2 lanes each way.
- **Loops** are drawn where they are on the plan: the 345 ft advance loops, the stop-line loops and the left-turn pocket loops. The small numbers are detector numbers from sheet 4.1. A loop **lights blue** while a car is on it.
- **Signal heads** and **ped heads** show what each approach sees. The label under each head is the phase driving it through sheet 1.4. If the channel is off or its phase isn't enabled, the head goes **dark** and the label says *dark*. Cars treat a dark head as a stop.
- **Peds** are dots in the crosswalks. A ped dot **outlined in red** was still in the crosswalk when its phase went yellow. That means Ped Clr is too short.
- **Click a lane** to drop a car there. This is the easiest way to place a call exactly when you want one.

### Controls (under the intersection)

| Control | What it does |
|---|---|
| Pause / Run | Stops and starts the clock |
| Step 1 s | Moves exactly 1 second. Pause first, then step to watch timers count down |
| 1× 2× 5× 10× | Simulation speed |
| **Power cycle** | Restarts the controller the way a power failure would: startup flash, startup all red, then the startup phases from sheet 1.3 |
| Clock | Seconds since power-up |

### Status panel (top right): the controller's front panel

- **Top line:** which phases are green and which barrier group is active. During power-up it says *Startup flash* or *Startup all red* with the time left.
- **One row per phase:**
  - **Int:** the current interval. G green, Y yellow, RC red clearance, R red, **RR** red revert hold (sheet 1.2), FL startup flash, AR startup all red, and *off* when the phase isn't enabled.
  - **Min:** the Min Grn time left.
  - **Gap:** the passage time left / the allowed gap. Gap refills every time a car crosses a loop on this phase. When it reaches 0 the phase can **gap out**. With gap reduction, the number after the slash shrinks.
  - **Max:** the Max 1 time left. It says *held* when no conflicting call exists, because Max only counts while another phase is waiting.
  - **Ped:** Walk or FDW (flashing Don't Walk) with the seconds left.
  - **Calls:** **V** = vehicle call, **P** = ped call.
- **Reason line:** under the table, one sentence per green phase explaining why it's still green. For example: "timing Min Grn", "extending: cars within the 3.0 s gap", "resting: no conflicting call" or "holding at the barrier for the other ring(s)". When you don't understand why the signal is doing something, read this line first.

### Traffic sliders and ped buttons

- Long Beach Blvd through volume, left-turn volume, Indianapolis volume and peds per hour. Cars arrive at random, so no two cycles are the same.
- **Push 2P / 6P / 3P / 4P** press a ped button, the same as a pedestrian would. A button greys out when its crosswalk has no working ped channel on 1.4.

### Timing strip chart · last 120 s

- **Ring 1 and Ring 2:** colored bars showing which phase each ring was timing. Green, yellow and red clearance are drawn in their colors. **G** in the yellow means the phase gapped out, **M** means it maxed out, and **A** means it was ended by Interval Advance under manual control. Pink after a red clearance is a red revert hold. Grey is startup flash, and red across both rings is startup all red.
- **Ø calls:** a black line while the phase had a vehicle call, blue for a ped call.
- **det rows:** a blue mark each time a loop was occupied.

To check a timing value, look at the chart. For example, if Max 1 is 40 s, a phase marked **M** should be green for about 40 s after a conflicting call came in.

### Results by movement and the event log

- **Results** lists each movement with the number of cars served, the average delay per car and how many are waiting right now. Use it to compare two timing plans: run each one for a few minutes at the same volumes.
- **Event log:** a timestamped list of every decision. For example: "Ø2 GAP OUT → barrier", "Barrier crossed → group Ø3", "Startup calls: V1 V2 V3 V4 V5 V6".

---

## 3. The timing sheets (Controller database)

Each tab is one sheet, laid out like the paper sheet. Under the tabs are a hint line, a **Copy this sheet** button and a **Paste values from a spreadsheet** box.

| Tab | Sheet | What you can edit | When it takes effect |
|---|---|---|---|
| **1.2 Unit Setup** | Unit › Unit Setup | Auto Ped Clear, Red Revert, Min Yellow Time, Texas Diamond Mode and Type. Next to it is a cabinet **manual control** panel: a Manual Control Enable switch and an Interval Advance button | Next interval |
| **1.3 Startup** | Unit › Startup | Startup Phases (`.` W G Y R), Next Phase, Startup Veh Call, Startup Ped Call, Startup Flash, Startup All Red | Next **Power cycle** |
| **1.4 Channels** | Unit › Channel Setup | For all 16 channels: Type (V/P/O/E), Source, Alt ½ Hz, Flash Red, Flash Yel. Also the plan's field wiring: which load switch each set of heads and each crosswalk is wired to | Right away (flash colors show at the next Power cycle) |
| **2.1 Phase Timing** | Phases › Phase Timings | Min Grn, Pass/10, Max 1, Yel/10, Red/10, Walk, Ped Clr, TBR, TTR, Reduce/10, Min Gp/10 | Next interval |
| **2.2 Phase Options** | Phases › Phase Options | Min Veh Recall, Max Veh Recall, Ped Recall, Dual Entry, Detector Lock | Right away |
| **2.3 / 2.4 Rings** | Phases › Enable / Sequence | Enable row, ring X's, and each ring's sequence (2.3) | Restarts the controller |
| **2.5 Concurrency** | Phases › Concurrency | The phase-by-phase concurrency grid | Restarts the controller |
| **4.1 Vehicle Detectors** | Detectors › Vehicle | For each loop on the plan: Call Phase, Call, Passage, Yellow Lock, Red Lock, Delay, Extend | Right away |

**Entering values.** Type **seconds** in the "/10" rows: 3.6, not 36. On the real controller, those rows store tenths, so 3.6 s is entered as 36. Click a checkbox cell to mark or clear an X.

**Built-in checks.** The 1.2, 1.3, 1.4, 2.3/2.4 and 2.5 tabs show the **resulting ring-and-barrier structure**: the barrier groups the controller worked out from your sheets, ring by ring. Below it is a list of problems, for example:

- concurrency that isn't mutual (2.5 shows the unmatched cell in amber)
- a phase in two rings, or enabled but in no ring
- two same-ring phases marked concurrent (grey cells on 2.5)
- a loop calling a phase that isn't enabled
- heads wired to a disabled channel, or to one driven by a phase that isn't enabled (the heads go dark)
- an enabled phase with no vehicle channel, or Walk time with no ped channel
- a ped channel set to flash, or a channel that's enabled with no heads wired to it
- startup phases that aren't compatible, such as Ø2 + Ø3
- Min Yellow under 3.0 s, a Yel/10 below Min Yellow, Red Revert under 2 s, Auto Ped Clear set to No, or Texas Diamond Mode turned on

A real controller usually just refuses the entry or behaves oddly. The simulator explains *why*.

---

## 4. Presets

The **Preset** menu above the tabs loads a complete database. Each preset changes one thing from the example sheet, so you can see what that one setting does. The description appears under the menu.

| Preset | What changed | What to watch |
|---|---|---|
| Example sheet (study guide values) | Nothing: the baseline | A normal actuated cycle |
| No main-street recall | Min Veh Recall off on Ø2/Ø6 | At low volume, the signal rests wherever it last served, even on the side street |
| Gap reduction on Ø2/Ø6 | Pass 4.0, TBR 10, TTR 15, Reduce/10 0.5, Min Gap 1.5 | The Gap column's allowed value steps down while a side-street car waits |
| Ø3 loops left on Ø8 (common mistake) | Detectors 22, 23, 26 call Ø8, which isn't enabled | NB cars pile up and are never served. Fix Call Phase on 4.1 |
| Non-locking advance loops, no recall | All loops non-locking, no main-street recall | A car that crosses the 345 ft loop on red is forgotten: it sits at the stop line with no V |
| Max recall everywhere (fixed time) | Max Veh Recall on all phases | Every phase runs to Max 1 whether or not anyone is there. Compare the delay |
| Right-turn-lane delay on Ø4 stop line | Detector 12 Delay = 6 s | A short stop (right on red) doesn't bring up the side street |
| Standard 8-phase side street (NB on Ø8) | Ø3 replaced by Ø8, running with Ø4 | NB and SB run together. Compare the side-street delay with split phasing |
| Lagging Ø1 left | 2.3 Ring 1 = 2, 1, 3, 4 | Same phases, different order: Ø2 runs with Ø5, then Ø1 runs with Ø6 |
| Concurrency typo (row 5 missing Ø1) | One X removed on 2.5 | Amber cell and a check message; Ø1 and Ø5 no longer run together |
| Startup error: Ø2 + Ø3 (1.3) | Ø3 also set to G on sheet 1.3 | The 1.3 tab flags it. On Power cycle the log shows Ø3 skipped |
| Red revert demo (1.2) | No traffic, recall on Ø3 only, and a momentary Ø4 call every 20 s (a car that turns right on red) | Ø3 ends for the call, the call disappears, and Ø3 comes straight back. Change Red Revert (0, 2, 5) and watch the pink hold on the strip chart |
| Caltrans default 1.4 left unchanged | Pre-printed channel sheet: channels 11 and 12 driven by Ø8 | NB heads go **dark** and NB is never served. The 3P button greys out. Fix channels 11 and 12 to source 3 |
| Flash: Long Beach yellow, Alt ½ Hz (1.4) | Channels 2 and 8 flash yellow; Indianapolis channels on Alt ½ Hz | Press Power cycle: the main street flashes yellow, alternating with the side street's red |
| Caltrans default 2.4/2.5 left unchanged | All 8 phases enabled, 3/4 concurrent with 7/8 | The check list shows everything left dangling |

---

## 5. Copying sheets to and from a spreadsheet

- **Copy this sheet** puts the open tab on the clipboard as tab-separated text. Paste it into Excel, LibreOffice Calc or Google Sheets, and it lands in rows and columns that match the paper sheet.
- To load values, select the rows in your spreadsheet, copy them, open **Paste values from a spreadsheet** under the tab, paste, and press **Apply to this sheet**. Rows are matched by their label in the first column ("Min Grn", "Startup Veh Call" and so on), so rows can be in any order and extra rows are ignored.

This is how to save your work: keep one spreadsheet tab per sheet, and paste them back in after reloading the page.

---

## 6. Exercises

Do these in order. Each one takes a few minutes. Start each one from the **Example sheet** preset.

1. **Watch a gap out.** Set Indianapolis to a low volume. Follow Ø3 in the status panel: Min counts down, then Gap refills each time a car crosses a Ø3 loop. When Gap reaches 0, the log says *GAP OUT* and the chart shows **G**.
2. **Force max outs.** Push Long Beach Blvd to 1600 veh/h. Ø2/Ø6 now end with **M**. Raise Max 1 on 2.1 and watch the cycle get longer and the side-street delay go up.
3. **Max only counts with a conflicting call.** Set Indianapolis and the left turns to 0 and pause. Ø2's Max column says *held*. Click a car into an Indianapolis lane and step 1 s at a time: Max starts counting.
4. **Passage time.** Change Ø2's Pass/10 from 3.0 to 1.5, then to 5.0. Short passage gaps out quickly and can cut off platoons. Long passage holds the green for stragglers.
5. **Gap reduction (Reduce/10).** Load *Gap reduction on Ø2/Ø6*. Keep a side-street car waiting and watch the allowed gap in the Gap column step down 0.5 s at a time after TBR. Set Reduce/10 to 0 and watch it shrink smoothly instead.
6. **The Ø8 mistake.** Load *Ø3 loops left on Ø8*. Northbound cars stack up. Fix it on 4.1 by setting Call Phase to 3 for detectors 22, 23 and 26.
7. **Locking matters.** Load *Non-locking advance loops, no recall* and set Long Beach Blvd to about 150 veh/h. Find a car waiting at the stop line with no V. On 4.1, turn Red Lock back on for detectors 2, 3, 4, 16, 17 and 18 (the 345 ft advance loops) and watch the problem go away.
8. **Ped clearance.** Set Ped Clr for Ø3 to 12 s and push 3P a few times. Peds get caught in the crosswalk (red outline): 80 ft ÷ 3.5 ft/s needs about 23 s.
9. **Rings and barriers.** Load *Standard 8-phase side street*. Open the 2.3/2.4 and 2.5 tabs to see exactly what changed, and compare the results table with split phasing.
10. **Concurrency typo.** Load *Concurrency typo*. Find the amber cell on 2.5, read the check message and fix it.
11. **Lead or lag.** Load *Lagging Ø1 left*. Only the 2.3 sequence changed. Watch which left runs with which through on the strip chart.
12. **Power-up.** On the 1.3 tab, press **Power cycle now**. Watch the flash, then the all red, then Ø2 + Ø6 green, and the startup calls sending the first cycle to every phase. Then try these, pressing Power cycle each time:
    - Set Ø2 to **Y**. The main street goes straight from flash to yellow.
    - On the 1.4 tab, change channels 2 and 8 (the Long Beach Blvd throughs) from Flash Red to **Flash Yel**.
    - Turn off every Startup Veh Call and mark **Next Phase** on Ø4. The controller goes straight across the barrier to Ø4.
    - Load *Startup error: Ø2 + Ø3* and read the check.
13. **Channels (1.4).** Open the 1.4 tab and watch the **Output now** row follow the intersection. Then:
    - Load *Caltrans default 1.4 left unchanged*. NB goes dark. Read the check messages, then set the Source for channels 11 and 12 to 3. NB lights up, and the 3P button works again.
    - Disable channel 9 (Source `.`). The north-leg ped heads go dark, and the check says Ø6 has Walk time but no ped channel.
    - Load *Flash: Long Beach yellow, Alt ½ Hz* and press **Power cycle (see flash)**. Watch which channels show FR and which show FY in the Output now row, and how Alt ½ Hz makes them alternate.
    - Clear every Flash Red and Flash Yel and press Power cycle. The check explains that the cabinet now does a hard flash.
14. **Unit setup (1.2).**
    - **Min Yellow:** on 2.1, set Ø2's Yel/10 to 0.4. When Ø2 next ends, the log says Min Yellow holds it to 3.0 s, and the 1.2 checks flag it. Then set it back to 4.1.
    - **Red Revert:** load *Red revert demo*. On the strip chart, Ø3 ends every 20 s and comes straight back. Set Red Revert to 0, 2 and 5 on the 1.2 tab and watch the gap between Ø3's yellow and its next green. Then also set Ø3 Red/10 to 0 on 2.1 with Red Revert 0: green, yellow, green with no red. That's what red revert prevents.
    - **Auto Ped Clear:** push 2P, then tick **Manual Control Enable** on the 1.2 tab. Greens now hold until you press **Interval Advance**. Press it during Walk (the ped heads go to flashing Don't Walk), then again during the flashing Don't Walk. With Auto Ped Clear = Yes, the clearance keeps timing. With No, it's cut short and peds can get caught in the crosswalk.
15. **Fill a sheet yourself.** Reset to the example sheet. Then enter your own instructor's values for 2.1, 2.2 and 4.1 from your homework. Watch for anything that surprises you, and explain it using the reason line and the log.

---

## 7. What the simulator does *not* model

It's a teaching model, not a full controller. Use it to build intuition, not to check a real database.

- No coordination (cycle, splits, offsets), overlaps (a head on an overlap channel stays dark), preemption, CBR or variable initial (Added Init), and no Simultaneous Gap, Soft Recall or most other 2.2 options.
- Left turns are protected-only. Right turns aren't modelled.
- Manual control is simplified: Interval Advance ends Walk or a green (after Min Grn), and yellow and red clearance always time. Real cabinets and agencies differ in the details. Texas Diamond is on the 1.2 tab but does nothing.
- Startup flash is drawn as flashing red or yellow heads, but cars treat flashing red as stop and flashing yellow as go. They don't do a real stop-then-proceed.
- Timing values are samples. On the sheets you turn in, use the values your instructor gives you.

If something looks wrong, check the event log and the reason line first. Then check the [study guide](controller_timing_study_guide.pdf) section for that sheet.
