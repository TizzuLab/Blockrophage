# C1 experimental: seeding densities for J774A.1 in 6-well and 96-well plates

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

| | |
|---|---|
| ID | C1 experimental (validation, staff) |
| Used in | Before the first course run; not a student protocol |
| Hands-on time | E1 1.5 h seeding, 1 h at 24 h, 1 h at 48 h |
| Wall-clock time | E1 3 days |
| Resources | hood, incubator shelf (37 °C, 5% CO2), centrifuge, Neubauer chamber or Countess III, microscope with camera |
| Depends on | one J774A.1 T75 flask at 70–80% confluence (C1, Part B) |
| Lab SOP | as C1: Zindel lab 0203 "RAW 264.7 – adherent cells" (v1.0, 2025-12-01) and the lab's RAW 264.7 polarisation protocol (v1.0, 2025-12-08), seeding section. Both written for RAW 264.7. The SOP wins over this page. |

## Purpose

Find how many J774A.1 cells to seed per well so that the monolayer is confluent
24 h or 48 h later, in the two plate formats the course uses: the 6-well for flow
cytometry (C3) and the 96-well for the challenge and the ELISA (C4, C5). The current
densities in C1 step 14 come from RAW 264.7; this page calculates new ones for
J774A.1 from a growth model and tests three of them per format and time point.

| Exp | Question | Answers |
|---|---|---|
| E1 | Cells per well for a confluent 6-well and 96-well at 24 h and at 48 h; confluent density of J774A.1 in plates | C1 step 14 table and its "To verify" callout; C1 checkpoint "next morning after seeding" |
| E2 | Doubling time and lag of J774A.1 in plates, from the E1 counts | C1 step 13; T_d and L of the E1 formula |

## Materials

- One J774A.1 T75 flask at 70–80% confluence (C1)
- Complete medium, about 50 mL, and DPBS, warm (C1)
- Plates, tissue-culture treated: two 6-well, two 96-well flat-bottom. Note the
  brand: growth areas differ slightly between suppliers.
- Six 15 mL tubes (6-well) and six 1.5 mL tubes (96-well)
- Cell scrapers, trypan blue, Neubauer chamber or Countess III
- Optional: MTT reagents for the 96-well plates (X05)

## Before you start

- Label the 12 seeding tubes: format, time point, density (6-24-low ... 96-48-high).
- Label the plates on the lid and the side: "24 h" or "48 h", date.
- Outer ring of both 96-well plates: 200 µL DPBS.
- Plan the clock: seeded at 14:00, the plates are read at 14:00 on day 1 (24 h) and
  day 2 (48 h).

## E1 Seeding densities for 24 h and 48 h

### Densities

Per format and time point, three densities: the calculated one (mid), and one
step of √2 below (low) and above (high).

| Format | Growth area | Volume per well | Confluent at | Low | **Mid (calculated)** | High |
|---|---|---|---|---|---|---|
| 6-well | 9.5 cm² | 2 mL | 24 h | 7 × 10^5 | **1.0 × 10^6** | 1.4 × 10^6 |
| 6-well | 9.5 cm² | 2 mL | 48 h | 3.1 × 10^5 | **4.4 × 10^5** | 6.2 × 10^5 |
| 96-well | 0.32 cm² | 200 µL | 24 h | 2.4 × 10^4 | **3.4 × 10^4** | 4.8 × 10^4 |
| 96-well | 0.32 cm² | 200 µL | 48 h | 1.05 × 10^4 | **1.5 × 10^4** | 2.1 × 10^4 |

Cells per well. For comparison, C1 now seeds 6 × 10^5 per 6-well and 2 × 10^4 per
96-well: both fall inside the 48 h range.

**Formula.** The number of cells to seed so that the well is confluent at time t:

N₀ = A × N_conf × 2^(−(t − L) / T_d)

| Symbol | Meaning | Value used |
|---|---|---|
| N₀ | cells to seed per well | |
| A | growth area of the well | 9.5 cm² (6-well), 0.32 cm² (96-well); typical values, check the plate brand |
| N_conf | cells per cm² in a confluent J774A.1 monolayer | 2 × 10^5 cells/cm² `[TODO: measured in this run, see step 12]` |
| t | time from seeding to the read | 24 h or 48 h |
| L | lag after scraping and seeding, before the cells divide | 6 h `[TODO: E2]` |
| T_d | doubling time of J774A.1 | 20 h `[TODO: E2]` |

Worked example, 6-well at 48 h: N₀ = 9.5 × 2 × 10^5 × 2^(−(48 − 6) / 20)
= 1.9 × 10^6 / 4.29 = 4.4 × 10^5 cells per well.

Low and high are the mid value divided and multiplied by √2 (1.41), half a
doubling. They cover a doubling time between 17 and 24 h: at 48 h these give a
needed seeding number of 0.78× to 1.29× the mid value, at 24 h 0.90× to 1.12×. They
also cover an N_conf that is off by up to 40%. If all three wells are far from
confluent, or all three overgrown, the assumptions are off by more: recalculate
with the measured values (step 12) and repeat.

### Cell numbers and seeding tubes

6-well: duplicates, one plate per time point. 96-well: triplicates, one plate per
time point. Each tube is made with extra volume. The master suspension is
2.0 × 10^6 live cells/mL.

| Tube | Cells per well | Cells/mL in tube | Wells | Cells into wells | Tube volume | Cells in tube | Master (2 × 10^6/mL) | Medium |
|---|---|---|---|---|---|---|---|---|
| 6-24-low | 7 × 10^5 | 3.5 × 10^5 | 2 | 1.4 × 10^6 | 5 mL | 1.75 × 10^6 | 875 µL | 4.13 mL |
| 6-24-mid | 1.0 × 10^6 | 5 × 10^5 | 2 | 2.0 × 10^6 | 5 mL | 2.5 × 10^6 | 1.25 mL | 3.75 mL |
| 6-24-high | 1.4 × 10^6 | 7 × 10^5 | 2 | 2.8 × 10^6 | 5 mL | 3.5 × 10^6 | 1.75 mL | 3.25 mL |
| 6-48-low | 3.1 × 10^5 | 1.55 × 10^5 | 2 | 6.2 × 10^5 | 5 mL | 7.8 × 10^5 | 388 µL | 4.61 mL |
| 6-48-mid | 4.4 × 10^5 | 2.2 × 10^5 | 2 | 8.8 × 10^5 | 5 mL | 1.1 × 10^6 | 550 µL | 4.45 mL |
| 6-48-high | 6.2 × 10^5 | 3.1 × 10^5 | 2 | 1.24 × 10^6 | 5 mL | 1.55 × 10^6 | 775 µL | 4.23 mL |
| **6-well total** | | | **12** | **8.94 × 10^6** | | **1.12 × 10^7** | **5.59 mL** | |
| 96-24-low | 2.4 × 10^4 | 1.2 × 10^5 | 3 | 7.2 × 10^4 | 1 mL | 1.2 × 10^5 | 60 µL | 940 µL |
| 96-24-mid | 3.4 × 10^4 | 1.7 × 10^5 | 3 | 1.02 × 10^5 | 1 mL | 1.7 × 10^5 | 85 µL | 915 µL |
| 96-24-high | 4.8 × 10^4 | 2.4 × 10^5 | 3 | 1.44 × 10^5 | 1 mL | 2.4 × 10^5 | 120 µL | 880 µL |
| 96-48-low | 1.05 × 10^4 | 5.25 × 10^4 | 3 | 3.2 × 10^4 | 1 mL | 5.3 × 10^4 | 26 µL | 974 µL |
| 96-48-mid | 1.5 × 10^4 | 7.5 × 10^4 | 3 | 4.5 × 10^4 | 1 mL | 7.5 × 10^4 | 38 µL | 963 µL |
| 96-48-high | 2.1 × 10^4 | 1.05 × 10^5 | 3 | 6.3 × 10^4 | 1 mL | 1.05 × 10^5 | 53 µL | 948 µL |
| **96-well total** | | | **18** | **4.6 × 10^5** | | **7.6 × 10^5** | **0.38 mL** | |
| **All** | | | **30** | **9.4 × 10^6** | | **1.19 × 10^7** | **5.97 mL** | |

You need about **1.2 × 10^7 live cells**, 6 mL of master suspension: one T75 at
70–80% `[TODO: live cells per T75 of J774A.1 in our hands]`.

If the master is not exactly 2.0 × 10^6/mL, recalculate: master volume = cells in
tube / measured cells per mL; medium = tube volume − master volume.

### Plate maps

![6-well: one plate per time point, columns low, mid, high, rows A and B duplicates](figures/C1exp_E1_6well.svg)

![96-well: one plate per time point, rows B to D low, mid, high in columns 2 to 4, medium-only wells in E2 to E4, DPBS outer ring](figures/C1exp_E1_96well.svg)

### Day 0, 14:00

1. Check the flask at the microscope and photograph one field at 10× (C1, step 8).
2. Scrape the flask (C1, steps 9 to 11) and count twice with trypan blue (C1,
   step 12). Record total, live, viability, clumping.
3. Centrifuge **`300 × g, 5 min`**. Resuspend in warm complete medium at
   2.0 × 10^6 live cells/mL, about 7 mL. Count once more; if the count is more than
   10% off, recalculate the master volumes with the measured value.
4. Make the 12 tubes from the table: medium first, then the master. Mix by
   inverting five times.
5. Plate the volume per well from the plate maps. Invert each tube again right
   before plating it: the cells settle within minutes.

> [!WARNING]
> A tube that stood for five minutes without mixing seeds its first wells sparse and
> its last wells dense. That ruins a density comparison more than any counting error.

6. Rock each plate gently in a cross pattern (C1, tip after step 14); do not swirl.
   Record the time: t = 0.
7. Incubate at **`37 °C, 5% CO2`**, the four plates side by side on one shelf.
8. At **`4 h`**, photograph one well per density in both 96-well plates at 10×: are
   the cells attached and spreading? Back in the incubator within 5 min.

### Day 1, 14:00 (24 h) and day 2, 14:00 (48 h)

Read only the plates of that time point; the others stay closed.

9. For each well: photograph one field at 10× in the centre and one near the edge,
   estimate the confluence by eye in 10% steps, note the medium colour and whether
   the monolayer is even.
10. 6-well: scrape each well in its own medium, pipette up and down 3 to 5 times,
    check under the microscope that the well is empty, and count twice with trypan
    blue. Record live and dead cells per well.
11. 96-well: the photographs are the read-out. The plate can then go into MTT
    (X05) as a cell-number proxy, with E2 to E4 as the blank.

### Analysis

12. From the 6-well counts, per well: live cells per cm² (count / 9.5). The wells
    that are just confluent (90–100%) give N_conf, the confluent density of J774A.1
    in our hands. The doubling time and the lag come from the same counts (E2).
13. Choose per format and time point the lowest density that is confluent (at least
    90%, even from centre to edge) at the read, with a medium that has not turned
    yellow.
14. If none of the three fits, put the measured N_conf and T_d into the formula,
    recalculate, and repeat with the new mid value.

## E2 Doubling time from the E1 counts

No extra cells: E2 uses the 6-well counts of E1 (steps 9 and 10).

1. Open `code/growth/data/C1exp_E1_counts.csv`. The plate map and the seeded
   numbers are filled in. Per well, enter the two live counts and the two dead
   counts in cells per mL of the scraped suspension (trypan blue dilution already
   taken into account), and the confluence from the photograph.
2. Run [`code/growth/doubling_time.R`](../code/growth/doubling_time.R) in RStudio
   (Source). It writes per-well values, a summary, the result and a figure to
   `code/growth/output/`.
3. Read the result. Each well grew from a known number of cells, so its growth is
   the fold change live / seeded. If the cells wait L hours and then double every
   T_d hours:

   log₂(N / N₀) = (t − L) / T_d

   With wells at 24 h and at 48 h this is a straight line in t: the script fits
   it and gives T_d = 1 / slope and L = −intercept / slope. It also gives T_d per
   well with the L from the settings (6 h): T_d = (t − L) × ln 2 / ln(N / N₀).
4. Wells at 90% confluence or more are left out of the fit: near confluence the
   cells slow down and the doubling time reads too long. If too few wells remain,
   lower the threshold in the script (`max_confluence`) and say so in the notebook.
5. Put T_d and L into the E1 formula, recalculate the densities, and write T_d into
   C1 step 13. Compare with the flask doubling time of C2 experimental, E2.

> [!NOTE]
> A negative lag means the cells grew faster on the first day than on the second:
> growth slowing towards confluence, even below the threshold. Trust the per-well
> values of the low densities more than the fit in that case.

## Controls

- Medium-only wells E2 to E4 on both 96-well plates: contamination check and MTT
  blank.
- Two counts per 6-well; recount if they differ by more than 20% (C1).

## Checkpoints

- After step 2: viability above 90%, mostly single cells (C1). Below that, note it;
  the densities will read low.
- At 4 h: cells attached in all densities. If not, check the medium temperature and
  the FCS lot (C1, known failure modes) before reading the rest.
- At 24 h: the centre and the edge photographs look alike. If the cells are piled in
  the centre, the plate was swirled; exclude that well.

## Known failure modes

- Low, mid and high look the same at 24 h: tubes not mixed before plating, or the
  master count was off. Look at the 4 h photographs first.
- All wells overgrown, or all sparse: N_conf, T_d or the lag is off by more than the
  √2 steps cover. Recalculate with the measured values (step 14).
- Outer wells of the 6-well denser or sparser than the centre: the plate was swirled
  or stood on an uneven shelf.
- Medium yellow at the read: overgrown or acidified; that density is out regardless
  of the confluence.

## Output

Into the notebook, and back into C1:

- Per well: confluence, live cells per well and per cm² (6-well), viability,
  photographs at 4 h, 24 h and 48 h named by plate, well and time.
- Measured N_conf, T_d and lag (E2: `code/growth/output/doubling_time_result.csv`
  and the figure); the recalculated table if they differ from the values above.
- The filled-in count file `code/growth/data/C1exp_E1_counts.csv`, committed.
- The chosen density per format for 24 h and for 48 h: into the C1 step 14 table
  and the C1 checkpoint "next morning after seeding".

Commit with the date and the chosen densities in the message, for example
"C1 experimental E1: tested 2027-01-20, 6-well 4.4 × 10^5 confluent at 48 h".
