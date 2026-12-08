# C2 experimental: validation runs on J774A.1 before the course

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

| | |
|---|---|
| ID | C2 experimental (validation, staff) |
| Used in | Before the first course run; not a student protocol |
| Hands-on time | E3 and E4 1 h seed, 1 h challenge, 1 h harvest, plus C5 |
| Wall-clock time | E3 to E6 3 days each |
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
| E3 | LPS dose-response on J774A.1, ± polymyxin B | C5 worked example, C4 LPS dose and polymyxin B control |
| E4 | Polarizer panel ± LPS challenge | C2 menu test, C5 dilution for M(IFNγ) + LPS |
| E5 | Vehicle tolerance, DMSO and ethanol | C2 step 2 |
| E6 | PAMP menu and TAK-242 on J774A.1 | C4 PAMP menu |

## Materials

- J774A.1 stock flask (C1), complete medium and DPBS, warm (C1)
- LPS, E. coli O111:B4 ultrapure, lab stock 2.5 mg/mL
- Polymyxin B, 100× stock at 1 mg/mL in complete medium (final 10 µg/mL)
- IFNγ, IL-4, IL-10, recombinant mouse, stocks at 100 µg/mL `[TODO: confirm the
  IFNγ and IL-10 stock concentrations on the vial; IL-4 is 100 µg/mL in the SOP]`
- PBS for the cytokine working dilutions; DMSO and ethanol for E5
- Plates: 96-well flat-bottom; 96-well V-bottom for clearing supernatants
  (Faust 6091901)
- Invitrogen Mouse IL-6 Uncoated ELISA Kit (88-7064-88)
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

Day 2, 09:00

8. Photograph, harvest and run the ELISA as in E3, steps 8 to 10. Run M(IFNγ) + LPS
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

## E4 and E5 condition sheet

Every condition on the E4/E5 plate (plate map above): why it is there, what it
should show, and how it is measured. All of them are read by IL-6 ELISA (C5);
Griess (X04) is not needed. IL-4 polarization itself does not show in IL-6: on this
plate only its effect on the LPS response is read. Its own readout is qPCR of Arg1,
Chil3, Retnla and Mrc1 (X01), not part of this page.

| Condition | Wells | Why this condition | Expected readout | Test |
|---|---|---|---|---|
| **E4, 96-well** | | | | |
| M(-), no LPS | B2–D2 | baseline of unpolarized cells | IL-6 at baseline | IL-6 ELISA |
| M(-) + LPS | E2–G2 | positive control; the reference every fold change is calculated against | IL-6 high (fold change 1 by definition) | IL-6 ELISA |
| IFNγ, no LPS | B3–D3 | IFNγ alone primes, it gives little output: shows that the IL-6 needs the second signal | IL-6 at baseline | IL-6 ELISA |
| IFNγ + LPS | E3–G3 | priming: signal 1 (IFNγ) plus signal 2 (LPS) | IL-6 above M(-) + LPS (fold change > 1); run neat and 1:5 | IL-6 ELISA |
| IL-4, no LPS | B4–D4 | IL-4 alone polarizes, but not towards IL-6: background check | IL-6 at baseline | IL-6 ELISA |
| IL-4 + LPS | E4–G4 | does M(IL-4) dampen the LPS response? | IL-6 about equal to M(-) + LPS or slightly below (fold change about 1) | IL-6 ELISA |
| IL-10, no LPS | B5–D5 | suppression has nothing to act on without a stimulus: background check | IL-6 at baseline | IL-6 ELISA |
| IL-10 + LPS | E5–G5 | suppression of the LPS response | IL-6 below M(-) + LPS (fold change < 1) | IL-6 ELISA |
| **E5, 96-well** | | | | |
| No solvent, no LPS | B6–D6 | E5 reference without solvent | IL-6 at baseline | IL-6 ELISA |
| No solvent + LPS | E6–G6 | E5 reference for the LPS response | IL-6 high, like M(-) + LPS | IL-6 ELISA |
| DMSO 0.1%, no LPS | B7–D7 | the C2 vehicle dose (ATRA): does the solvent alone make IL-6? | IL-6 at baseline | IL-6 ELISA |
| DMSO 0.1% + LPS | E7–G7 | does the solvent change the LPS response? | IL-6 within 20% of no solvent + LPS | IL-6 ELISA; viability (trypan blue or MTT) |
| DMSO 0.5%, no LPS | B8–D8 | five times the C2 dose: safety margin | IL-6 at baseline | IL-6 ELISA |
| DMSO 0.5% + LPS | E8–G8 | as above, at the margin | IL-6 within 20% of no solvent + LPS; may drop | IL-6 ELISA; viability |
| Ethanol 0.1%, no LPS | B9–D9 | the C2 vehicle dose (PGE2): does the solvent alone make IL-6? | IL-6 at baseline | IL-6 ELISA |
| Ethanol 0.1% + LPS | E9–G9 | does the solvent change the LPS response? | IL-6 within 20% of no solvent + LPS | IL-6 ELISA; viability |
| Ethanol 0.5%, no LPS | B10–D10 | safety margin | IL-6 at baseline | IL-6 ELISA |
| Ethanol 0.5% + LPS | E10–G10 | as above, at the margin | IL-6 within 20% of no solvent + LPS; may drop | IL-6 ELISA; viability |
| **Plate controls** | | | | |
| Medium, no cells | B11–D11 | contamination of medium or reagents; ELISA background | IL-6 below the lowest standard | IL-6 ELISA |

Baseline: at or near the lowest standard of the ELISA, like the M(-) wells without
LPS. The expected directions come from the C2 menu (mostly shown in RAW 264.7) and
are what E4 tests on J774A.1. The 20% limit of E5 is a working threshold
`[TODO: agree with the course lead]`.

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

- After detachment: single cells, viability above 90% (C1). Below that, note it.
- 19 h after seeding: even monolayer; the confluence is the number C1 asks for.
- E3, day 2: LPS 100 wells visibly activated before harvest; if not, ask before
  harvesting.

## Known failure modes

- Polymyxin B tubes no different from LPS: PMB added without the 30 min
  pre-incubation, or LPS dose above what 10 µg/mL neutralises.
- No polarizer effect: cytokine inactive (freeze-thawed aliquot, diluted in PBS
  without vortexing), or the 19 h polarization too short (see E4 callout).

## Output

Per experiment, into the notebook and back into the protocol line it answers:

- E3: IL-6 per LPS dose with and without polymyxin B, the chosen course dose, the
  plot of IL-6 against log LPS; tidy CSV and the output of
  `code/elisa/elisa_standard_curve.R`.
- E4, E5, E6: IL-6 per condition and fold changes, photographs before challenge and
  before harvest; which polarizers, vehicles and PAMPs
  stay on the menu.

Commit one experiment at a time, with the date and the key value in the message.

## Open items with no bench experiment

Not answered by this page, listed so they are not forgotten: J774A.1 lab SOP;
mycoplasma test date of the stock (C1); suppliers and catalogue numbers of the
polarizers, PAMPs and LPS (C2, C4); TNF kit (C5); RNA kit and primer sequences
(X01); Griess reagent (X04); MTT reagents and the GloMax filters (X05); flow
titration times and facility slots (C3).
