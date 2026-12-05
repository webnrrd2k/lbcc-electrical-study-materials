# Flashcards — ELECT 280: Controller Timing

79 cards. Read the question, answer it in your head, then click it to check.

Study guide for these cards: [controller_timing_study_guide.pdf](../../controller_timing/controller_timing_study_guide.pdf).

- **Study online:** [flashcard page](https://webnrrd2k.github.io/lbcc-electrical-study-materials/flashcards/?deck=e280-controller): shuffle, flip, and mark the cards you know.
- **Download:** [Anki](controller_timing.apkg) · [Quizlet import file](controller_timing_quizlet.txt) (paste into Quizlet's Import box; images are not included) · [Emacs org-drill](controller_timing.org) · [raw card data](controller_timing.json)

## Contents

- [1. The big picture](#1-the-big-picture) (5)
- [2. Sheet 2.1: Phase timing](#2-sheet-21-phase-timing) (12)
- [3. Gap reduction (Reduce/10)](#3-gap-reduction-reduce10) (6)
- [4. Sheet 4.1: Vehicle detectors](#4-sheet-41-vehicle-detectors) (10)
- [5. Sheet 2.2: Phase options](#5-sheet-22-phase-options) (7)
- [6. Sheets 2.3–2.5: Rings, barriers and concurrency](#6-sheets-2325-rings-barriers-and-concurrency) (9)
- [7. Sheet 1.3: Startup](#7-sheet-13-startup) (7)
- [8. Sheet 1.4: Channel setup](#8-sheet-14-channel-setup) (9)
- [9. Sheet 1.2: Unit setup](#9-sheet-12-unit-setup) (8)
- [10. Long Beach Blvd & Indianapolis Ave](#10-long-beach-blvd--indianapolis-ave) (6)

---

## 1. The big picture

<details><summary><b>1.</b> What does a traffic signal controller do, over and over?</summary><br>Gives the green to a phase, ends it safely (green → yellow → red clearance), and moves to the next phase that has a call.<br><br></details>

<details><summary><b>2.</b> What four questions do the controller timing sheets answer?</summary><br>Which phases exist and can run together (2.3–2.5) · how long each part of a phase lasts (2.1) · how each phase behaves (2.2) · what the detectors tell it (4.1). Unit sheets 1.2–1.4 add safety minimums, startup and channel wiring.<br><br></details>

<details><summary><b>3.</b> In what order is it easiest to fill out the timing sheets?</summary><br>Phases and rings (2.4, 2.5, 2.3) → detectors (4.1) → timing (2.1) → options (2.2) → channels (1.4) → startup (1.3) → unit setup (1.2).<br><br><sub>Leave advanced rows at 0 unless you&#x27;re given values.</sub><br><br></details>

<details><summary><b>4.</b> What does &quot;/10&quot; in a row name such as Yel/10 or Pass/10 mean?</summary><br>The value is stored in tenths of a second. A 3.6 s yellow is entered as 36.<br><br></details>

<details><summary><b>5.</b> What is actuated operation?</summary><br>The controller times each green to the traffic it detects: a minimum green, extended by each car, up to a maximum. A fixed-time (pre-timed) signal runs the same green every cycle.<br><br></details>

## 2. Sheet 2.1: Phase timing

<details><summary><b>6.</b> What is Min Grn?</summary><br>The shortest green the phase can show once it starts, even if no more cars arrive. It lets a stopped queue start moving.<br><br></details>

<details><summary><b>7.</b> What is Pass/10 (passage time)?</summary><br>The gap timer. Each car crossing a loop restarts it. If it runs out before the next car, the phase can gap out.<br><br><sub>It runs at the same time as Min Grn, not after it.</sub><br><br></details>

<details><summary><b>8.</b> What is a gap out?</summary><br>The green ends because the passage timer ran out: no car arrived within the allowed gap. Shown as G on the simulator&#x27;s strip chart.<br><br></details>

<details><summary><b>9.</b> What is a max out?</summary><br>The green ends because Max 1 ran out while cars were still extending it. Shown as M on the strip chart.<br><br></details>

<details><summary><b>10.</b> When does the Max 1 timer count down?</summary><br>Only while a conflicting phase has a call. With nobody waiting elsewhere, the green rests and Max 1 stays held.<br><br><sub>At 2 a.m. with no side-street cars, Ø2 can stay green indefinitely.</sub><br><br></details>

<details><summary><b>11.</b> What does a phase do when its green could end but no other phase is calling?</summary><br>It rests in green until a conflicting call arrives.<br><br></details>

<details><summary><b>12.</b> What are Yel/10 and Red/10 on sheet 2.1?</summary><br>Yel/10 is the yellow change interval. Red/10 is the red clearance (all-red) interval before a conflicting phase gets green.<br><br></details>

<details><summary><b>13.</b> How is the minimum yellow set in California?</summary><br>CA MUTCD Table 4D-101(CA), from the 85th-percentile approach speed. If only the posted speed is known, add 7 mph first (10 mph at 25 mph or less).<br><br><sub>35 mph posted → 42 mph → 4.1 s.</sub><br><br></details>

<details><summary><b>14.</b> Long Beach Blvd is posted 35 mph and Indianapolis 30 mph. What sample yellows does the study guide use?</summary><br>4.1 s on Ø2/Ø6 (35 + 7 = 42 mph), 3.7 s on Ø3/Ø4 (30 + 7 = 37 mph), and 3.0 s on the protected lefts.<br><br></details>

<details><summary><b>15.</b> On sheet 2.1, what are the Walk and Ped Clr rows?</summary><br>Walk is the steady walking-person time. Ped Clr is the flashing Don&#x27;t Walk time, long enough to cross at 3.5 ft/s.<br><br></details>

<details><summary><b>16.</b> How long should Ped Clr be for an 80 ft crosswalk?</summary><br>About 23 s: 80 ft ÷ 3.5 ft/s ≈ 22.9 s.<br><br></details>

<details><summary><b>17.</b> Ø4 has a ped call. Min Grn 7, Walk 7, Ped Clr 23. What is the shortest Ø4 green?</summary><br>About 30 s: Walk + Ped Clr (7 + 23). The green can&#x27;t end until the ped clearance finishes.<br><br></details>

## 3. Gap reduction (Reduce/10)

<details><summary><b>18.</b> What does gap reduction do?</summary><br>Shrinks the allowed gap the longer cross traffic has been waiting, so a phase gaps out more easily instead of running to max.<br><br></details>

<details><summary><b>19.</b> In gap reduction (sheet 2.1), what do TBR and TTR mean?</summary><br>TBR = Time Before Reduction: how long a conflicting call must wait before the gap starts shrinking. TTR = Time To Reduce: how long it takes to shrink from Pass/10 down to Min Gap.<br><br></details>

<details><summary><b>20.</b> In gap reduction (sheet 2.1), what is Min Gp/10?</summary><br>The smallest the allowed gap can shrink to during gap reduction.<br><br></details>

<details><summary><b>21.</b> What does Reduce/10 set?</summary><br>The step size. The allowed gap drops by that many seconds at a time. Reduce/10 = 0 means it shrinks smoothly (linearly) instead.<br><br></details>

<details><summary><b>22.</b> Pass 4.0, Min Gap 2.0, TBR 15, TTR 10, Reduce/10 0.5. What is the allowed gap at t = 21 s?</summary><br>3.0 s with 0.5 s steps (it drops at 17.5 and 20 s). With Reduce/10 = 0 it would be 2.8 s (linear).<br><br></details>

<details><summary><b>23.</b> When do the gap-reduction timers TBR and TTR start counting?</summary><br>When a conflicting phase gets a call while this phase is green. If the call goes away, they reset.<br><br></details>

## 4. Sheet 4.1: Vehicle detectors

<details><summary><b>24.</b> How do you decode a detector designation such as 2I2L?</summary><br>Phase 2, Input file I, slot 2, Lower channel. The I file serves Ø1–Ø4 and the J file Ø5–Ø8.<br><br><sub>U and L mean upper and lower channel of the card, not upstream and limit line.</sub><br><br></details>

<details><summary><b>25.</b> On sheet 4.1, what does the Call Phase row do?</summary><br>Routes the detector to a phase. It can send any slot to any phase; 0 turns the detector off.<br><br></details>

<details><summary><b>26.</b> At Long Beach Blvd &amp; Indianapolis, the Ø3 (NB) loops sit in slots that default to Ø8. What goes in their Call Phase, and why?</summary><br>3. Call Phase routes any slot to any phase, and Ø8 isn&#x27;t used here. Left on 8, northbound cars would never be seen.<br><br></details>

<details><summary><b>27.</b> What is the difference between the Call and Passage (Extend) attributes?</summary><br>Call: the detector places a call when its phase is red. Passage: the detector restarts the gap timer when its phase is green.<br><br></details>

<details><summary><b>28.</b> What does a locking detector do?</summary><br>Remembers a call after the car leaves the loop, until the phase is served. A non-locking detector forgets it.<br><br></details>

<details><summary><b>29.</b> On sheet 4.1, what is the difference between Yellow Lock and Red Lock?</summary><br>Red Lock locks calls received during red. Yellow Lock also locks calls received during yellow.<br><br></details>

<details><summary><b>30.</b> Should the 345 ft advance loops on Long Beach Blvd be locking? Why?</summary><br>Yes. A car crosses the advance loop and leaves it long before reaching the stop line, so a non-locking call would be forgotten.<br><br></details>

<details><summary><b>31.</b> What does a detector Delay do?</summary><br>The car must sit on the loop for that many seconds during red before a call is placed. Used on right-turn lanes so a quick right on red doesn&#x27;t bring up the phase.<br><br></details>

<details><summary><b>32.</b> What does a detector Extend (carryover) do?</summary><br>Stretches the detector&#x27;s output for that many seconds after the car leaves the loop, while the phase is green.<br><br></details>

<details><summary><b>33.</b> What happens if a detector calls a phase that 2.4 doesn&#x27;t enable?</summary><br>Its cars are never seen. The phase doesn&#x27;t exist, so the call goes nowhere.<br><br></details>

## 5. Sheet 2.2: Phase options

<details><summary><b>34.</b> What does Min Veh Recall do?</summary><br>Puts a permanent vehicle call on the phase, so it&#x27;s served every cycle for at least Min Grn.<br><br><sub>Usually on the main-street throughs (Ø2 and Ø6).</sub><br><br></details>

<details><summary><b>35.</b> What does Max Veh Recall do?</summary><br>Keeps the Max timer always running, so the phase times to Max 1 every cycle, like a fixed-time signal.<br><br></details>

<details><summary><b>36.</b> What does Ped Recall do?</summary><br>Places a permanent ped call: Walk and flashing Don&#x27;t Walk every cycle, with no button press needed.<br><br></details>

<details><summary><b>37.</b> What does Dual Entry do?</summary><br>When crossing a barrier, starts this phase even if its ring has no call, so the two rings stay paired.<br><br><sub>Set on Ø2 and Ø6 at this intersection.</sub><br><br></details>

<details><summary><b>38.</b> What does the Detector Lock phase option do?</summary><br>Forces every loop on the phase to lock calls. At this intersection, locking is set per loop on 4.1 instead.<br><br></details>

<details><summary><b>39.</b> Min Veh Recall is removed from Ø2 and Ø6 and the intersection empties. What does the signal show?</summary><br>It rests in whatever phase was served last, possibly the side street.<br><br></details>

<details><summary><b>40.</b> Flash Entry / Flash Exit (2.2) vs sheet 1.3 Startup?</summary><br>Flash Entry / Exit set the phases served going into and out of planned flash, such as time-of-day flash. Sheet 1.3 covers power-up.<br><br></details>

## 6. Sheets 2.3–2.5: Rings, barriers and concurrency

<details><summary><b>41.</b> What does sheet 2.4 (Enable / Rings) set?</summary><br>Which phases exist, and which ring each one is in. A phase goes in exactly one ring. Phases in the same ring never run together.<br><br></details>

<details><summary><b>42.</b> What does sheet 2.5 (Concurrency) set, and what rule must it follow?</summary><br>Which phases in other rings may run with each phase. It must be mutual: if row 1 lists 5, row 5 must list 1.<br><br></details>

<details><summary><b>43.</b> What does sheet 2.3 (Sequence) set?</summary><br>The order each ring serves its phases. The order, not the phase number, makes a left turn lead or lag.<br><br></details>

<details><summary><b>44.</b> How do you make the EB left (Ø5) lag instead of lead at this intersection?</summary><br>On 2.3, change the Ring 2 sequence from 5-6 to 6-5.<br><br></details>

<details><summary><b>45.</b> Where do the barriers come from?</summary><br>From 2.5. Phases linked by concurrency form a barrier group; each group is one side of a barrier.<br><br><sub>Here: {1, 2, 5, 6}, then {3}, then {4}.</sub><br><br></details>

<details><summary><b>46.</b> What happens at a barrier?</summary><br>All rings cross together. A ring that is ready early holds its green until every ring is ready.<br><br></details>

<details><summary><b>47.</b> When can a ring back up and serve an earlier phase again?</summary><br>Only within its side of the barrier, and only if nothing is calling on the other side.<br><br></details>

<details><summary><b>48.</b> Why do Ø3 and Ø4 run alone at Long Beach Blvd &amp; Indianapolis?</summary><br>They have no concurrent phases on 2.5 (split phasing), so ring 2 rests in red while each one runs.<br><br></details>

<details><summary><b>49.</b> Row 1 on 2.5 lists Ø5, but row 5 doesn&#x27;t list Ø1. What happens?</summary><br>Concurrency must be mutual, so the controller treats Ø1 and Ø5 as conflicting: the two lefts can no longer run together.<br><br></details>

## 7. Sheet 1.3: Startup

<details><summary><b>50.</b> What sequence does the controller follow at power-up?</summary><br>Startup Flash → Startup All Red → Startup Phases → Next Phase → normal operation.<br><br></details>

<details><summary><b>51.</b> On sheet 1.3, what do the Startup Phases codes . W G Y R mean?</summary><br>. = red, no timers · W = green with Walk · G = green without Walk · Y = yellow · R = red clearance.<br><br></details>

<details><summary><b>52.</b> What rule must the startup phases on sheet 1.3 follow?</summary><br>They must be compatible: one per ring, and concurrent on 2.5.<br><br><sub>Ø2 + Ø3 is invalid: both are in Ring 1 and they conflict.</sub><br><br></details>

<details><summary><b>53.</b> Why start Long Beach Blvd &amp; Indianapolis in Ø2 + Ø6 G?</summary><br>Coming out of flash, the main street (flashing yellow) usually goes green and the side street (flashing red) stays red. 2 and 6 are concurrent and are already the recall phases.<br><br></details>

<details><summary><b>54.</b> Why not start the main street in Y?</summary><br>Drivers who just saw flashing yellow would see a steady yellow and then red, which surprises them.<br><br></details>

<details><summary><b>55.</b> Why turn on Startup Veh Call for every used phase?</summary><br>Detector memory is lost at power-up. A startup call (one cycle only) makes sure every phase is served once, including a car already waiting on a non-locking loop.<br><br></details>

<details><summary><b>56.</b> On sheet 1.3, what happens if Next Phase is left blank?</summary><br>After the startup phases, the controller serves the next phase in the 2.3 sequence that has a call.<br><br></details>

## 8. Sheet 1.4: Channel setup

<details><summary><b>57.</b> What is a channel on sheet 1.4?</summary><br>A controller output that drives one load switch. The path is phase → channel → load switch → field terminals → heads.<br><br></details>

<details><summary><b>58.</b> On sheet 1.4, what do the channel Types V, P, O and E mean?</summary><br>V = vehicle phase (R/Y/G) · P = pedestrian phase (DW/FDW/Walk) · O = vehicle overlap · E = pedestrian overlap.<br><br></details>

<details><summary><b>59.</b> On sheet 1.4, what does the Source row set?</summary><br>The phase (or overlap letter) that drives the channel. Press NO to disable it; disable every channel that isn&#x27;t used.<br><br></details>

<details><summary><b>60.</b> In a Caltrans 332 cabinet, what do channels 1–12 drive by default?</summary><br>The 12 load switches in groups of three: Ø1, Ø2, Ø2P · Ø3, Ø4, Ø4P · Ø5, Ø6, Ø6P · Ø7, Ø8, Ø8P. Channels 13–16 default to Overlaps A–D.<br><br></details>

<details><summary><b>61.</b> On sheet 1.4, what do Flash Red and Flash Yel set? What if a channel has neither?</summary><br>What the channel shows during startup and automatic flash. A channel can&#x27;t be both. With neither, it goes dark.<br><br></details>

<details><summary><b>62.</b> Why are ped channels left blank in the flash rows?</summary><br>Ped heads should be dark during flash.<br><br></details>

<details><summary><b>63.</b> On sheet 1.4, what does Alt ½ Hz do?</summary><br>Flashes the channel on the opposite half of the flash cycle (wig-wag), which also splits the load between the two flasher outputs.<br><br></details>

<details><summary><b>64.</b> What happens if no channel has Flash Red or Flash Yel set?</summary><br>The controller drops CVM and the cabinet does the flash (hard flash).<br><br></details>

<details><summary><b>65.</b> Sheet 1.4 is left at the Caltrans default and the NB heads are wired to load switch 11. What do NB drivers see?</summary><br>Dark heads. Channel 11 is driven by Ø8, which isn&#x27;t enabled. Set its source to 3 (and channel 12 to P 3 for the 3P peds).<br><br></details>

## 9. Sheet 1.2: Unit setup

<details><summary><b>66.</b> What does Min Yellow Time on sheet 1.2 do?</summary><br>Sets an absolute minimum yellow for every phase, overlap and preempt entry (except phases with No Min Yellow on 2.2). Default 3.0 s.<br><br></details>

<details><summary><b>67.</b> Yel/10 for Ø2 is entered as 0.4 s by mistake, and Min Yellow is 3.0 s. What yellow does the street see?</summary><br>3.0 s. Min Yellow catches the typo, but 3.0 s is still too short for 35 mph: fix 2.1 to 4.1 s.<br><br></details>

<details><summary><b>68.</b> What does Red Revert do?</summary><br>Sets the shortest red after a yellow before the same phase can go green again. It prevents green → yellow → green. Default 2.0 s.<br><br></details>

<details><summary><b>69.</b> What is the difference between Red Revert (1.2) and Red/10 (2.1)?</summary><br>Red/10 is red clearance before a different phase gets green. Red Revert is the minimum red before the same phase returns.<br><br></details>

<details><summary><b>70.</b> Give an example of when red revert matters.</summary><br>Ø3 ends for a Ø4 call, the Ø4 car turns right on red and the call disappears, and Ø3 is called right back. Red revert forces at least 2 s of red before Ø3 returns.<br><br></details>

<details><summary><b>71.</b> What does Auto Ped Clear do?</summary><br>Under manual control (MCE on, an officer pressing Interval Advance), Yes means the flashing Don&#x27;t Walk always times in full. No lets Interval Advance cut it short.<br><br><sub>Set it to Yes.</sub><br><br></details>

<details><summary><b>72.</b> What are Manual Control Enable (MCE) and Interval Advance?</summary><br>MCE lets a police officer or technician run the signal by hand from the cabinet. Each press of Interval Advance moves the signal to the next interval.<br><br></details>

<details><summary><b>73.</b> Why should you never toggle Texas Diamond Mode on a working controller?</summary><br>Changing it starts a database initialization that converts the whole database to or from diamond-interchange operation.<br><br></details>

## 10. Long Beach Blvd & Indianapolis Ave

<details><summary><b>74.</b> How is the course intersection phased?</summary><br>Long Beach Blvd: protected lefts Ø1 (WB) and Ø5 (EB) with throughs Ø2 (EB) and Ø6 (WB). Indianapolis is split phased: Ø3 NB, then Ø4 SB. Ø7 and Ø8 aren&#x27;t used.<br><br></details>

<details><summary><b>75.</b> What are the rings at Long Beach Blvd &amp; Indianapolis?</summary><br>Ring 1: 1, 2, 3, 4. Ring 2: 5, 6. Barrier groups {1, 2, 5, 6}, {3} and {4}.<br><br></details>

<details><summary><b>76.</b> At Long Beach Blvd &amp; Indianapolis, which phases get Min Veh Recall and Dual Entry?</summary><br>Ø2 and Ø6, the Long Beach Blvd throughs.<br><br></details>

<details><summary><b>77.</b> At Long Beach Blvd &amp; Indianapolis, which channels change from the Caltrans default on sheet 1.4?</summary><br>Channels 11 and 12 get source 3 (NB heads and 3P are on the Ø8 load switches); channels 4, 10 and 13–16 are disabled. Check the plan&#x27;s conductor schedule to confirm.<br><br></details>

<details><summary><b>78.</b> At Long Beach Blvd &amp; Indianapolis, which crosswalks have ped phases, and how long are they?</summary><br>2P and 6P cross Indianapolis (about 60 ft). 3P and 4P cross Long Beach Blvd (about 80 ft).<br><br></details>

<details><summary><b>79.</b> Where can you practise filling in the controller timing sheets?</summary><br>In the Signal Timing Simulator: one tab per sheet, with a simulated Long Beach Blvd &amp; Indianapolis that responds to your values.<br><br></details>

---

*Generated by `tools/flashcards/build_decks.py` from the JSON file. Edit the JSON, not this page.*
