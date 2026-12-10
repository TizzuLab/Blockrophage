# C2 experimental: validation runs on J774A.1 before the course

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

| | |
|---|---|
| ID | C2 experimental (validation, staff) |
| Used in | Before the first course run; not a student protocol |
| Hands-on time | E3: 1 h seed, 1 h challenge, 1 h harvest, plus C5. E4 and E5 each: 1 h seed, 1 h challenge, 1.5 h harvest and lysis, plus C5 and X01 |
| Wall-clock time | E3 to E6 3 days each; E4 and E5 each plus about 2 days for the qPCR (X01) |
| Resources | hood, incubator shelf, centrifuge, plate centrifuge, Neubauer chamber or Countess III, microscope with camera, plate reader (450 nm), −20 °C and −80 °C; for E4 and E5 the qPCR equipment of X01 |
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
| E4 | Polarizer panel ± LPS challenge, IL-6 and qPCR from the same wells | C2 menu test, C5 dilution for M(IFNγ) + LPS |
| E5 | Vehicle tolerance, DMSO and ethanol | C2 step 2 |
| E6 | PAMP menu and TAK-242 on J774A.1 | C4 PAMP menu |

## Materials

- J774A.1 stock flask (C1), complete medium and DPBS, warm (C1)
- LPS, E. coli O111:B4 ultrapure, lab stock 2.5 mg/mL
- Polymyxin B, 100× stock at 1 mg/mL in complete medium (final 10 µg/mL)
- IFNγ, IL-4, IL-10, recombinant mouse, stocks at 100 µg/mL `[TODO: confirm the
  IFNγ and IL-10 stock concentrations on the vial; IL-4 is 100 µg/mL in the SOP]`
- PBS for the cytokine working dilutions; DMSO and ethanol for E5
- Plates: 96-well flat-bottom and V-bottom (Faust 6091901) for E3 and E6; five
  two 12-well plates for E4, three for E5; 1.5 mL tubes for the supernatants;
  a fresh 96-well plate and adhesive foil for the frozen E3 supernatants
- Invitrogen Mouse IL-6 Uncoated ELISA Kit (88-7064-88)
- E4 and E5: RNA lysis buffer and RNA kit `[TODO: the lab's RNA SOP]`; cDNA and
  qPCR reagents and primers as in X01 (E4: Arg1, Chil3, Retnla, Mrc1, Nos2, Gapdh,
  Rps29; E5: Nos2, Gapdh, Rps29)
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

4. Base mixes, 4 mL each:

   | Base mix | Complete medium | Polymyxin B 100× (1 mg/mL) | Polymyxin B final |
   |---|---|---|---|
   | A | 4,000 µL | – | – |
   | B | 3,960 µL | 40 µL | 10 µg/mL |

5. Stimulation tubes, 707 µL each (enough for 3 wells of 200 µL). Make tubes 6 to
   10 first and let them stand **`room temperature, 30 min`** before they go on the
   cells; make tubes 1 to 5 during the wait.

   | Tube | Base mix | + 7 µL of | LPS final | Polymyxin B final | Wells |
   |---|---|---|---|---|---|
   | 6 | 700 µL B | medium | 0 | 10 µg/mL | B5–B7 |
   | 7 | 700 µL B | L4 | 0.1 ng/mL | 10 µg/mL | C5–C7 |
   | 8 | 700 µL B | L3 | 1 ng/mL | 10 µg/mL | D5–D7 |
   | 9 | 700 µL B | L2 | 10 ng/mL | 10 µg/mL | E5–E7 |
   | 10 | 700 µL B | L1 | 100 ng/mL | 10 µg/mL | F5–F7 |
   | 1 | 700 µL A | medium | 0 | – | B2–B4 |
   | 2 | 700 µL A | L4 | 0.1 ng/mL | – | C2–C4 |
   | 3 | 700 µL A | L3 | 1 ng/mL | – | D2–D4 |
   | 4 | 700 µL A | L2 | 10 ng/mL | – | E2–E4 |
   | 5 | 700 µL A | L1 | 100 ng/mL | – | F2–F4 |

   Each well then holds about 2 µg polymyxin B (200 µL at 10 µg/mL). The 7 µL of
   LPS dilutes it to 9.9 µg/mL, which is negligible.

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
10. 100 µL cleared supernatant onto the ELISA plate, neat. Freeze the rest
    (about 70 µL per well) as a reserve: transfer it to a fresh 96-well plate in
    the same layout without touching the pellet, seal with adhesive foil, label
    plate and foil with "C2exp E3", the date and your initials, and store at
    **`−20 °C`** (up to `[TODO: weeks at −20 °C, the C5 kit insert]`; at
    **`−80 °C`** for longer). One freeze-thaw at most.

> [!TIP]
> If the ELISA cannot run on Day 2, freeze all the cleared supernatant at step 9
> and run C5 later. Thaw on ice, mix, and centrifuge **`900 × g, 5 min`** again
> before loading: freezing precipitates debris that sticks to the ELISA plate.

Reading the result: RAW 264.7 gave below 7.8, about 30, 140 and 320 pg/mL at 0.1,
1, 10 and 100 ng/mL. The course LPS dose is the lowest dose whose neat supernatant
lands in the upper third of the standard curve. Polymyxin B passes if it brings the
LPS wells to near vehicle and leaves the vehicle wells and the morphology unchanged;
if it fails only at 100 ng/mL, note it, because C4 uses it on low-endotoxin
stimuli.

## E4 Polarizer panel ± LPS challenge

Tests the C2 menu (IFNγ, IL-4, IL-10) on J774A.1 in the course timing: polarize at
seeding, challenge with LPS the next morning, the polarizer stays in the well. Every
well gives both readouts: the supernatant goes to the IL-6 ELISA (C5), the cells to
qPCR (X01). Two 12-well plates: plate 1 without LPS, plate 2 with LPS.

![E4 plate map: two 12-well plates, M(-), IFNγ, IL-4 and IL-10 in columns 1 to 4, triplicates, plate 1 without and plate 2 with LPS](figures/C2exp_E4_12well.svg)

Day 0, afternoon

1. Count the stock flask (C1) and dilute to 2.6 × 10^5 live cells/mL in complete
   medium: 30 mL, 7.8 × 10^6 live cells (one T75 at 70–80%).
2. Working dilutions, 1 µg/mL: 5 µL cytokine stock (100 µg/mL) + 495 µL PBS,
   vortexed, one each for IFNγ, IL-4 and IL-10.
3. Seeding suspensions, 7 mL each, mixed by inverting:

   | Suspension | Cells at 2.6 × 10^5/mL | Working dilution | PBS | Final | Wells |
   |---|---|---|---|---|---|
   | E4-S1 M(-) | 6,860 µL | – | 140 µL | – | col 1 of plates 1 and 2 |
   | E4-S2 IFNγ | 6,860 µL | 140 µL IFNγ | – | 20 ng/mL | col 2 of plates 1 and 2 |
   | E4-S3 IL-4 | 6,860 µL | 140 µL IL-4 | – | 20 ng/mL | col 3 of plates 1 and 2 |
   | E4-S4 IL-10 | 6,860 µL | 140 µL IL-10 | – | 20 ng/mL | col 4 of plates 1 and 2 |

   Plate 1 mL per well (2.5 × 10^5 cells). Rock in a cross pattern (C1). Record
   the time: start of polarization.
4. Incubate at **`37 °C, 5% CO2, about 19 h`**.

> [!NOTE]
> C2 adds polarizers as 100× stocks in medium; this page uses the lab SOP's 1:50
> dilution in PBS. The final concentration is the same; C2 takes whichever worked.

Day 1, 09:00

5. Photograph one field per well at 10× before anything is touched.
6. Fresh working dilutions as in step 2, and LPS L1: 2 µL LPS stock (2.5 mg/mL) +
   498 µL medium = 10,000 ng/mL, vortexed. Challenge tubes, 3,535 µL each (3 wells
   of 1 mL plus extra); polarizer or PBS first, L1 last:

   | Tube | Medium | Working dilution | PBS | L1 | Medium instead of L1 | Onto |
   |---|---|---|---|---|---|---|
   | E4-T1 M(-) | 3,430 µL | – | 70 µL | – | 35 µL | plate 1, col 1 |
   | E4-T2 M(-) + LPS | 3,430 µL | – | 70 µL | 35 µL | – | plate 2, col 1 |
   | E4-T3 IFNγ | 3,430 µL | 70 µL IFNγ | – | – | 35 µL | plate 1, col 2 |
   | E4-T4 IFNγ + LPS | 3,430 µL | 70 µL IFNγ | – | 35 µL | – | plate 2, col 2 |
   | E4-T5 IL-4 | 3,430 µL | 70 µL IL-4 | – | – | 35 µL | plate 1, col 3 |
   | E4-T6 IL-4 + LPS | 3,430 µL | 70 µL IL-4 | – | 35 µL | – | plate 2, col 3 |
   | E4-T7 IL-10 | 3,430 µL | 70 µL IL-10 | – | – | 35 µL | plate 1, col 4 |
   | E4-T8 IL-10 + LPS | 3,430 µL | 70 µL IL-10 | – | 35 µL | – | plate 2, col 4 |

   Final: polarizer 20 ng/mL, LPS 100 ng/mL (or the dose E3 chose).
7. Remove the medium, do not wash, add 1 mL per well. Incubate
   **`37 °C, 5% CO2, 16 h`**. Coat the ELISA plate at 16:30 (C5).

Day 2, 09:00

8. Photograph one field per well at 10×.
9. Supernatant: 900 µL per well into a labelled 1.5 mL tube (e.g. "E4 P1 A1 M(-)
   2027-03-03"), centrifuge **`900 × g, 5 min`**. Of the cleared supernatant,
   150 µL go to the ELISA; the rest goes, without touching the pellet, into two
   tubes of about 375 µL at **`−20 °C`** (up to `[TODO: weeks at −20 °C, the C5
   kit insert]`; **`−80 °C`** for longer). One freeze-thaw at most.
10. Cells, plate by plate, right after their supernatant is off: wash once with
    1 mL cold PBS, lyse in the well in RNA lysis buffer `[TODO: kit and volume per
    well, the lab's RNA SOP]`, transfer to a labelled tube, **`−80 °C`**. Record
    the box position of every tube.

> [!WARNING]
> Work one plate at a time: washed wells left without liquid dry out, and their RNA
> degrades.

> [!TIP]
> No ELISA on Day 2? Freeze the 150 µL too and run C5 later. Thaw on ice, mix, and
> centrifuge **`900 × g, 5 min`** again before loading.

11. ELISA (C5): wells without LPS neat, LPS wells 1:5, IFNγ + LPS also 1:25, in
    assay diluent `[TODO: confirm the dilutions in the first run]`. The 12-well
    holds 2.6 times more cells per mL than the 96-well of C5, so M(-) + LPS lands
    above the top standard when run neat. 27 wells plus the standard curve in
    duplicate: one ELISA plate.
12. qPCR (X01, steps 2 to 8) on every lysate: Arg1, Chil3, Retnla, Mrc1 (IL-4),
    Nos2 (IFNγ and LPS); housekeepers Gapdh and Rps29. ΔΔCt against M(-) without
    LPS. 24 lysates × 7 genes in duplicate plus controls: one 384-well plate.

> [!NOTE]
> X01 lyses 6 h after the challenge; here the cells are lysed at 16 h, so that ELISA
> and qPCR come from the same well. The polarization genes and Nos2 are still up at
> 16 h; Il6 mRNA has passed its peak, so IL-6 is read as protein.

What each condition should show:

| Condition | Plate, col | Why | IL-6 (ELISA) | Genes (qPCR) |
|---|---|---|---|---|
| M(-), no LPS | 1, col 1 | baseline; the qPCR reference | baseline | reference (1) |
| M(-) + LPS | 2, col 1 | positive control; the ELISA reference | high (1) | Nos2 up |
| IFNγ, no LPS | 1, col 2 | IFNγ alone primes, little output | baseline | Nos2 slightly up |
| IFNγ + LPS | 2, col 2 | priming: IFNγ plus LPS | above M(-) + LPS (> 1) | Nos2 highest |
| IL-4, no LPS | 1, col 3 | IL-4 polarizes on its own | baseline | Arg1, Chil3, Retnla, Mrc1 up |
| IL-4 + LPS | 2, col 3 | does M(IL-4) dampen LPS? | about M(-) + LPS (about 1) | IL-4 genes up; Nos2 below M(-) + LPS |
| IL-10, no LPS | 1, col 4 | nothing to suppress without a stimulus | baseline | about 1 |
| IL-10 + LPS | 2, col 4 | suppression of the LPS response | below M(-) + LPS (< 1) | Nos2 below M(-) + LPS |

Baseline: at or near the lowest ELISA standard. Fold changes in brackets: ELISA
against M(-) + LPS, qPCR against M(-) without LPS. The directions come from the C2
menu and the literature (mostly RAW 264.7). Triplicates are technical: report
mean ± SD, no statistics; repeat on a second day for that. A well without LPS that
is clearly positive in the ELISA is contaminated.

> [!IMPORTANT]
> **To verify:** the lab SOP polarizes for 24 h after a 24 h attachment and a PBS
> wash; the course polarizes 19 h from seeding. If no polarizer shows an effect,
> repeat E4 with the SOP timing before changing the doses.

## E5 Vehicle tolerance, DMSO and ethanol

Answers whether 0.1% DMSO or ethanol, the vehicle of dexamethasone, ATRA and PGE2 in
C2, changes the cells; 0.5% is the safety margin. Same timing and readouts as E4,
without polarizer. Three 12-well plates: plate 1 without LPS, plate 2 with LPS,
plate 3 for ethanol 0.5% and the wells without cells.

![E5 plate map: three 12-well plates, no solvent, DMSO 0.1% and 0.5%, ethanol 0.1% in columns 1 to 4 of plates 1 (no LPS) and 2 (+ LPS), ethanol 0.5% and medium-only wells on plate 3](figures/C2exp_E5_12well.svg)

Day 0, afternoon

1. Count the stock flask (C1) and dilute to 2.6 × 10^5 live cells/mL in complete
   medium: 38 mL, 9.9 × 10^6 live cells (one or two T75 at 70–80%).
2. Seeding suspensions, 7 mL each, mixed by inverting. Every tube gets 35 µL of
   additive, so all hold the same number of cells. DMSO and ethanol undiluted,
   cell-culture grade; pipette slowly and rinse the tip in the suspension.

   | Suspension | Cells at 2.6 × 10^5/mL | DMSO | Ethanol | Medium | Final | Wells |
   |---|---|---|---|---|---|---|
   | E5-S1 no solvent | 6,965 µL | – | – | 35 µL | 0 | col 1 of plates 1 and 2 |
   | E5-S2 DMSO 0.1% | 6,965 µL | 7 µL | – | 28 µL | 0.1% | col 2 of plates 1 and 2 |
   | E5-S3 DMSO 0.5% | 6,965 µL | 35 µL | – | – | 0.5% | col 3 of plates 1 and 2 |
   | E5-S4 ethanol 0.1% | 6,965 µL | – | 7 µL | 28 µL | 0.1% | col 4 of plates 1 and 2 |
   | E5-S5 ethanol 0.5% | 6,965 µL | – | 35 µL | – | 0.5% | cols 1 and 2 of plate 3 |

   Plate 1 mL per well (2.6 × 10^5 cells); plate 3, col 3 gets 1 mL medium without
   cells. Rock in a cross pattern (C1). Record the time.
3. Incubate at **`37 °C, 5% CO2, about 19 h`**.

Day 1, 09:00

4. Photograph one field per well at 10×.
5. LPS L1: 2 µL LPS stock (2.5 mg/mL) + 498 µL medium = 10,000 ng/mL, vortexed.
   Challenge tubes, 3,500 µL each (3 wells of 1 mL plus extra), with the same
   solvent as at seeding; solvent first, L1 last:

   | Tube | Medium | DMSO | Ethanol | L1 | Medium instead of L1 | Onto |
   |---|---|---|---|---|---|---|
   | E5-T1 no solvent | 3,465 µL | – | – | – | 35 µL | plate 1, col 1 |
   | E5-T2 no solvent + LPS | 3,465 µL | – | – | 35 µL | – | plate 2, col 1 |
   | E5-T3 DMSO 0.1% | 3,461.5 µL | 3.5 µL | – | – | 35 µL | plate 1, col 2 |
   | E5-T4 DMSO 0.1% + LPS | 3,461.5 µL | 3.5 µL | – | 35 µL | – | plate 2, col 2 |
   | E5-T5 DMSO 0.5% | 3,447.5 µL | 17.5 µL | – | – | 35 µL | plate 1, col 3 |
   | E5-T6 DMSO 0.5% + LPS | 3,447.5 µL | 17.5 µL | – | 35 µL | – | plate 2, col 3 |
   | E5-T7 ethanol 0.1% | 3,461.5 µL | – | 3.5 µL | – | 35 µL | plate 1, col 4 |
   | E5-T8 ethanol 0.1% + LPS | 3,461.5 µL | – | 3.5 µL | 35 µL | – | plate 2, col 4 |
   | E5-T9 ethanol 0.5% | 3,447.5 µL | – | 17.5 µL | – | 35 µL | plate 3, col 1 |
   | E5-T10 ethanol 0.5% + LPS | 3,447.5 µL | – | 17.5 µL | 35 µL | – | plate 3, col 2 |

   Final: solvent as at seeding, LPS 100 ng/mL (or the dose E3 chose). Half
   microlitres can be rounded to the next microlitre. The wells without cells get
   1 mL fresh medium.
6. Remove the medium, do not wash, add 1 mL per well. Incubate
   **`37 °C, 5% CO2, 16 h`**. Coat the ELISA plate at 16:30 (C5).

Day 2, 09:00

7. Photograph one field per well at 10×.
8. Supernatant and cells as in E4, steps 9 and 10, labelled with "E5" (e.g.
   "E5 P1 B2 DMSO 0.1% 2027-03-03"). The wells without cells give supernatant only.
9. ELISA (C5): wells without LPS neat, LPS wells 1:5 `[TODO: confirm in the first
   run]`. 33 wells plus the standard curve in duplicate: one ELISA plate, or the
   free wells of the E4 plate if both run on the same day.
10. qPCR (X01, steps 2 to 8) on every lysate: Nos2 (the LPS response); Gapdh and
    Rps29 (housekeepers, the cell-number check). ΔΔCt against no solvent without
    LPS. 30 lysates × 3 genes in duplicate plus controls: one 384-well plate.

What each condition should show:

| Condition | Plate, col | Why | IL-6 (ELISA) | Genes (qPCR) |
|---|---|---|---|---|
| No solvent, no LPS | 1, col 1 | reference | baseline | reference (1) |
| No solvent + LPS | 2, col 1 | reference for the LPS response | high | Nos2 up |
| DMSO 0.1%, no LPS | 1, col 2 | C2 vehicle dose (dexamethasone, ATRA): does the solvent act alone? | baseline | as no solvent |
| DMSO 0.1% + LPS | 2, col 2 | does the solvent change the LPS response? | within 20% of no solvent + LPS | as no solvent + LPS |
| DMSO 0.5%, no LPS | 1, col 3 | five times the C2 dose: safety margin | baseline | as no solvent |
| DMSO 0.5% + LPS | 2, col 3 | as above, with LPS | within 20%; may drop | as no solvent + LPS; may drop |
| Ethanol 0.1%, no LPS | 1, col 4 | C2 vehicle dose (PGE2): does the solvent act alone? | baseline | as no solvent |
| Ethanol 0.1% + LPS | 2, col 4 | does the solvent change the LPS response? | within 20% of no solvent + LPS | as no solvent + LPS |
| Ethanol 0.5%, no LPS | 3, col 1 | safety margin | baseline | as no solvent |
| Ethanol 0.5% + LPS | 3, col 2 | as above, with LPS | within 20%; may drop | as no solvent + LPS; may drop |
| Medium, no cells | 3, col 3 | contamination; ELISA background | below the lowest standard | none |

A solvent percentage passes if the LPS-induced IL-6 is within 20% of the no-solvent
wells `[TODO: threshold to agree with the course lead]`, Nos2 is within the
no-solvent wells, and morphology is unchanged. RNA yield (NanoDrop) and housekeeper
Cp are the cell-number check: a solvent that kills cells gives less RNA and a later
housekeeper Cp.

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

- Medium-only wells on every 96-well plate, and on plate 3 of E5: contamination of
  medium or reagents.
- Vehicle wells (PBS for cytokines, medium for LPS, solvent for E5 and E6).
- M(-) + LPS (E3, E4, E6) and no solvent + LPS (E5): the positive control all
  comparisons use.
- qPCR: no-RT control per sample, no-template control per primer pair (X01).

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
- E4: IL-6 per condition and fold changes; Cp table and ΔΔCt per gene and
  condition; NanoDrop values; freezer positions of the lysates and the frozen
  supernatants; photographs before challenge and before harvest; which polarizers
  stay on the menu.
- E5: the same for the solvent conditions; which solvent percentages pass.
- E6: IL-6 per condition and fold changes, photographs before challenge and
  before harvest; which PAMPs stay on the menu.

Commit one experiment at a time, with the date and the key value in the message.

## Open items with no bench experiment

Not answered by this page, listed so they are not forgotten: J774A.1 lab SOP;
mycoplasma test date of the stock (C1); suppliers and catalogue numbers of the
polarizers, PAMPs and LPS (C2, C4); TNF kit (C5); RNA kit and primer sequences
(X01); Griess reagent (X04); MTT reagents and the GloMax filters (X05); flow
titration times and facility slots (C3).
