# C2 experimental: validation runs on J774A.1 before the course

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

| | |
|---|---|
| ID | C2 experimental (validation, staff) |
| Used in | Before the first course run; not a student protocol |
| Hands-on time | E1 1 h + 30 min per count; E2 none beyond C1; E3 and E4 1 h seed, 1 h challenge, 1 h harvest, plus C5 |
| Wall-clock time | E1 4 days; E2 two weeks of normal passaging; E3 to E6 3 days each |
| Resources | hood, incubator shelf, centrifuge, plate centrifuge, Neubauer chamber or Countess III, microscope with camera, plate reader (450 nm), −20 °C and −80 °C |
| Depends on | a J774A.1 stock flask at 60–80% confluence (C1); ELISA plates coated the afternoon before each harvest (C5) |
| Lab SOP | Zindel lab "Polarisation of RAW 264.7 Cell Line", A. Halbach: 202609_V1.0 (LPS ladder, 96-well, IL-6 ELISA) and 261124_V1.1 (cytokine working dilutions, 12-well, qPCR). Both written for RAW 264.7. The SOP wins over this page. |

## Purpose

Turn the `[TODO]`s of the core protocols into numbers measured on J774A.1, in the
course timing: plate with the polarizer on day 0 (C1, C2), challenge on the morning
of day 1 (C4), read IL-6 on day 2 (C5). Experimental values (densities, dilutions,
volumes, harvest) follow the lab SOPs above. Each experiment names the protocol line
it answers; the result goes back into that line.

| Exp | Question | Answers |
|---|---|---|
| E1 | Growth curve in plates: doubling time, confluence at stimulation, 6-well yield, attachment time | C1 step 13, C1 checkpoints and step 14 callout, X05 step 3 |
| E2 | Doubling time of the stock flask from the passaging log | C1 step 13 |
| E3 | LPS dose-response on J774A.1, ± polymyxin B | C5 worked example, C4 LPS dose and polymyxin B control |
| E4 | Polarizer panel ± LPS challenge, optional RNA arm | C2 menu test, C5 dilution for M(IFNγ) + LPS |
| E5 | Vehicle tolerance, DMSO and ethanol | C2 step 2 |
| E6 | PAMP menu and TAK-242 on J774A.1 | C4 PAMP menu |

## Materials

- J774A.1 stock flask (C1), complete medium and DPBS, warm (C1)
- DPBS + 2 mM EDTA, warm, for the detachment comparison in E1
- LPS, E. coli O111:B4 ultrapure, lab stock 2.5 mg/mL
- Polymyxin B, 100× stock at 1 mg/mL in complete medium (final 10 µg/mL)
- IFNγ, IL-4, IL-10, recombinant mouse, stocks at 100 µg/mL `[TODO: confirm the
  IFNγ and IL-10 stock concentrations on the vial; IL-4 is 100 µg/mL in the SOP]`
- PBS for the cytokine working dilutions; DMSO and ethanol for E5
- Plates: 6-well, 12-well (E4 RNA arm), 96-well flat-bottom; 96-well V-bottom for
  clearing supernatants (Faust 6091901)
- Invitrogen Mouse IL-6 Uncoated ELISA Kit (88-7064-88)
- RNA lysis buffer (Promega kit) for the E4 RNA arm
- E6 only: Pam3CSK4, poly(I:C) HMW, R848, CpG ODN 1826, zymosan depleted, TAK-242,
  endotoxin-tested `[TODO: order; suppliers and catalogue numbers as in C4]`

## Before you start

- One experiment per page in the notebook: plate map, clock times, lot numbers,
  passage, and every deviation from this page.
- Vortex the LPS vial before use and between every dilution step; vortex the
  cytokine dilutions too, they stick to the plastic. Make all dilutions fresh on the
  day.
- Outer ring of every 96-well plate: 200 µL DPBS, cells in the inner 60 wells only.
- Coat the ELISA plate the afternoon before each harvest (C5).

## E1 Growth curve in plates

Day 0

1. Detach the stock flask by scraping (C1, steps 9 to 11). If the suspension is not
   single cells at >90% viability, repeat on a second flask with DPBS + 2 mM EDTA,
   **`37 °C, 2–3 min`**, then scrape. Record the method, viability and clumping for
   both.
2. Count twice with trypan blue (C1, step 12).
3. Seed 6-well plates, 2 mL per well: 8 wells at 6 × 10^5 (the C1 flow density)
   and 8 wells at 2 × 10^5 (stays in log phase longer). Seed one 96-well plate,
   6 inner wells at 2 × 10^4 in 200 µL (the C1 ELISA density). Record the seeding
   time as t = 0. Use four 6-well plates, one per time point, so that the plates
   not yet due stay closed in the incubator.
4. Incubate at **`37 °C, 5% CO2`**. Photograph the 96-well wells at 10× at
   **`2 h`** and **`4 h`**: are the cells attached and spreading?

![E1 plate maps: four 6-well plates, one per time point, and the 96-well attachment plate](figures/C2exp_E1_plates.svg)

Day 1 to day 4

5. At about 19, 43, 67 and 91 h, take 2 wells per density: photograph at 10×, note
   the medium colour, scrape each well into 1 mL medium, count twice, record live
   and dead cells. Do not change the medium during the run.
6. Photograph the 96-well wells at 19 and 43 h and estimate confluence.

Analysis

7. Plot ln(live cells per well) against hours. Fit a straight line to the points
   that lie on one (the log phase, usually not the first and last).
   Doubling time = ln 2 / slope. With two points: Td = Δt × ln 2 / ln(N2/N1).
   Example: 6 × 10^5 to 1.5 × 10^6 in 24 h gives Td = 24 × 0.693 / 0.916 = 18 h.

> [!NOTE]
> The lag after scraping counts as part of the course day: the 19 h point is what
> the cells look like at stimulation, whether or not they have started dividing.

## E2 Doubling time of the stock flask

1. At every split for two weeks (C1, Part B), record: date and time, live cells
   harvested, live cells seeded into the new flask, flask size.
2. For each interval: Td = Δt × ln 2 / ln(cells harvested / cells seeded at the
   previous split). Report mean ± SD over at least four intervals and the confluence
   at each harvest.
3. From Td, check the C1 split rule: a 1:3 to 1:5 split every 2 to 3 days should
   bring the flask back to about 80% at the next visit. Write down the ratio that
   does.

## E3 LPS dose-response on J774A.1, ± polymyxin B

Repeats the lab's RAW 264.7 ladder (C5, worked example) on J774A.1 in the course
timing, and validates polymyxin B as the neutralisation control of C4.

Day 0, afternoon

1. Seed 30 inner wells of a 96-well plate at 2 × 10^4 cells in 200 µL: prepare
   7 mL at 1 × 10^5 cells/mL. Three more inner wells get 200 µL medium without cells.
2. Incubate at **`37 °C, 5% CO2, about 19 h`**.

Day 1, 09:00

3. LPS ladder, 100× stocks in complete medium, as in C2:

   | Tube | From | Add | Result | 100× for |
   |---|---|---|---|---|
   | L1 | LPS stock (2.5 mg/mL) | 2 µL + 498 µL medium | 10,000 ng/mL | 100 ng/mL |
   | L2 | L1 | 50 µL + 450 µL medium | 1,000 ng/mL | 10 ng/mL |
   | L3 | L2 | 50 µL + 450 µL medium | 100 ng/mL | 1 ng/mL |
   | L4 | L3 | 50 µL + 450 µL medium | 10 ng/mL | 0.1 ng/mL |

4. Base mixes, 4 mL each: A = 4 mL complete medium; B = 3,960 µL complete medium
   + 40 µL polymyxin B 100×.
5. Stimulation tubes: 700 µL base mix + 7 µL of the 100× LPS (or medium for the
   vehicle). Tubes 1 to 5 from A, tubes 6 to 10 from B, each with vehicle, L4, L3,
   L2, L1. Make tubes 6 to 10 first and let them stand **`room temperature, 30 min`**
   before they go on the cells; make tubes 1 to 5 during the wait.

> [!WARNING]
> Polymyxin B binds lipid A in solution: it has to meet the LPS before the cells
> do. Added separately, it neutralises nothing.

6. Remove the medium and add 200 µL per well, triplicates:

   | Row | Cols 2–4 | Cols 5–7 |
   |---|---|---|
   | B | vehicle | polymyxin B |
   | C | LPS 0.1 | LPS 0.1 + PMB |
   | D | LPS 1 | LPS 1 + PMB |
   | E | LPS 10 | LPS 10 + PMB |
   | F | LPS 100 | LPS 100 + PMB |
   | G | medium, no cells | |

   ![E3 plate map: LPS ladder in rows B to F, polymyxin B in columns 5 to 7, medium-only wells in G2 to G4](figures/C2exp_E3_plate.svg)

7. Incubate at **`37 °C, 5% CO2, 16 h`**. Record the clock time. Coat the ELISA plate
   at 16:30 (C5).

Day 2, 09:00

8. Photograph each condition at 10×.
9. Start the ELISA (C5). While the plate blocks, transfer 180 µL supernatant per
   well to a V-bottom plate, same layout. Centrifuge **`900 × g, 5 min`**.
10. 100 µL cleared supernatant onto the ELISA plate, neat. The rest to −20 °C,
    one freeze-thaw at most.

Reading the result: RAW 264.7 gave below 7.8, about 30, 140 and 320 pg/mL at 0.1,
1, 10 and 100 ng/mL. The course LPS dose is the lowest dose whose neat supernatant
lands in the upper third of the standard curve. Polymyxin B passes if it brings the
LPS wells to near vehicle and leaves the vehicle wells and the morphology unchanged;
if it fails only at 100 ng/mL, note it, because C4 uses it on low-endotoxin
stimuli.

## E4 Polarizer panel ± LPS challenge

Tests the C2 menu on J774A.1 in the course timing (C2 then C4): polarize at
seeding, challenge the next morning with the polarizer kept in the well.

Day 0, afternoon

1. Working dilutions in PBS, vortexed: 5 µL cytokine stock + 495 µL PBS = 1 µg/mL,
   for IFNγ, IL-4 and IL-10. Used 1:50, they give 20 ng/mL in the well.
2. Seeding suspensions, one per condition: 1,470 µL at 1 × 10^5 cells/mL + 30 µL of
   the working dilution, or 30 µL PBS for M(-). Mix by inverting.
3. Plate 200 µL per well, 6 wells per condition (3 for the challenge, 3 without),
   inner wells, 3 medium-only wells. Record the time: start of polarization.
   Plate map with E5 on the same plate: one condition per column, rows B to D
   without challenge, rows E to G for the LPS challenge.

![E4 and E5 plate map: polarizers in columns 2 to 5, solvents in columns 6 to 10, medium-only in B11 to D11](figures/C2exp_E4_E5_plate.svg)

> [!NOTE]
> C2 adds polarizers as 100× stocks in medium (10 µL per mL). This page uses the
> lab SOP's 1:50 dilution in PBS; the final concentration is the same. After this
> run, C2 takes whichever worked.

4. Incubate at **`37 °C, 5% CO2, about 19 h`**.

Optional RNA arm, same day (lab SOP format): seed a 12-well plate at 2.6 × 10^5
cells in 1 mL per well, 3 wells each of M(-), IFNγ, IL-4, IL-10; per condition
3,136 µL at 2.6 × 10^5 cells/mL + 64 µL working dilution (or PBS).

![E4 RNA arm: 12-well plate, one condition per column, triplicates](figures/C2exp_E4_rna_12well.svg)

Day 1, 09:00

5. Photograph one field per condition at 10× before anything is touched: the only
   record of the polarized state before the challenge.
6. LPS L1 as in E3, step 3. Challenge tubes, 707 µL each, one per condition and
   challenge:

   | Tube | Medium | Polarizer 1 µg/mL (or PBS) | L1 (or medium) |
   |---|---|---|---|
   | M(pol), no challenge | 686 µL | 14 µL | 7 µL medium |
   | M(pol) + LPS | 686 µL | 14 µL | 7 µL L1 |

   Final: polarizer 20 ng/mL, LPS 100 ng/mL (or the dose E3 chose).
7. Remove the medium, do not wash, and add 200 µL per well. Incubate
   **`37 °C, 5% CO2, 16 h`**. Coat the ELISA plate at 16:30.
8. RNA arm: wash once with PBS on ice and lyse in Promega lysis buffer, or freeze
   the lysate at −80 °C; record the freezer position per well.

Day 2, 09:00

9. Photograph, harvest and run the ELISA as in E3, steps 8 to 10. Run M(IFNγ) + LPS
   neat and 1:5 (C5).

Reading the result: fold change of each M(pol) + LPS over M(-) + LPS. IFNγ above 1
is priming, IL-10 below 1 is suppression, IL-4 around 1 or slightly below is
expected at the protein level (its test is Arg1 and Retnla by qPCR, X01). Wells
without LPS sit near baseline; one that does not is contaminated. Triplicates are
technical: report mean ± SD, no statistics; repeat on a second day for that.

> [!IMPORTANT]
> **To verify:** the lab SOP polarizes for 24 h after a 24 h attachment and a PBS
> wash; the course polarizes 19 h from seeding. If no polarizer shows an effect,
> repeat E4 with the SOP timing before changing the doses.

## E5 Vehicle tolerance

Fits on the E4 plate (30 more inner wells). Answers whether 0.1% DMSO or ethanol,
the vehicle of dexamethasone, ATRA and PGE2 in C2, changes the cells.

1. At seeding (E4, step 2), make suspensions with no solvent, DMSO 0.1% and 0.5%,
   ethanol 0.1% and 0.5% (1.5 mL each; 1.5 µL or 7.5 µL solvent). They go into
   columns 6 to 10 of the E4 plate map.
2. Challenge with and without LPS as in E4, with the same solvent in the challenge
   tube, triplicates. Read IL-6.
3. Passes at a given percentage if LPS-induced IL-6 is within 20% of the no-solvent
   wells and morphology is unchanged; check viability by trypan blue on one scraped
   well per condition, or by MTT on the emptied wells (X05, step 10).

## E6 PAMP menu and TAK-242

Run when the C4 reagents have arrived. On M(-) cells, in the E3 format and timing,
triplicates, IL-6 at 16 h.

1. Stimuli at the C4 working concentrations: LPS 100 ng/mL, Pam3CSK4 1 µg/mL,
   poly(I:C) 10 µg/mL, R848 1 µg/mL, CpG 1826 1 µM, zymosan 10 µg/mL; vehicle.
2. TAK-242 1 µM or 0.1% DMSO, added **`1 h`** before LPS and Pam3CSK4.
3. Passes if each PAMP gives IL-6 above the vehicle, TAK-242 removes the LPS signal
   and leaves the Pam3CSK4 signal. A PAMP that gives nothing on J774A.1 comes off
   the C4 menu.

## Controls

- Medium-only wells on every plate: contamination of medium or reagents.
- Vehicle wells (PBS for cytokines, medium for LPS, solvent for E5 and E6).
- M(-) + LPS on every challenge plate: the positive control all comparisons use.

## Checkpoints

- After detachment: single cells, viability above 90% (C1). Below that, note it and
  use the EDTA method.
- 19 h after seeding: even monolayer; the confluence is the number C1 asks for.
- E3, day 2: LPS 100 wells visibly activated before harvest; if not, ask before
  harvesting.

## Known failure modes

- Growth curve flat for the first day: lag after scraping. Fit from the second
  point; say so.
- Doubling time from flask and plate differ: the plate wells overgrow or acidify.
  Use the low-density wells.
- Polymyxin B tubes no different from LPS: PMB added without the 30 min
  pre-incubation, or LPS dose above what 10 µg/mL neutralises.
- No polarizer effect: cytokine inactive (freeze-thawed aliquot, diluted in PBS
  without vortexing), or the 19 h polarization too short (see E4 callout).

## Output

Per experiment, into the notebook and back into the protocol line it answers:

- E1, E2: doubling time (plate, flask), split ratio, confluence at 19 h in the
  96-well, live cells per 6-well at 43 h (C1 asks for at least 1 × 10^6), detachment
  method, attachment by 2 h or 4 h.
- E3: IL-6 per LPS dose with and without polymyxin B, the chosen course dose, the
  plot of IL-6 against log LPS; tidy CSV and the output of
  `code/elisa/elisa_standard_curve.R`.
- E4, E5, E6: IL-6 per condition and fold changes, photographs before challenge and
  before harvest, lysate freezer positions; which polarizers, vehicles and PAMPs
  stay on the menu.

Commit one experiment at a time, with the date and the key value in the message.

## Open items with no bench experiment

Not answered by this page, listed so they are not forgotten: J774A.1 lab SOP;
mycoplasma test date of the stock (C1); suppliers and catalogue numbers of the
polarizers, PAMPs and LPS (C2, C4); TNF kit (C5); RNA kit and primer sequences
(X01); Griess reagent (X04); MTT reagents and the GloMax filters (X05); flow
titration times and facility slots (C3).
