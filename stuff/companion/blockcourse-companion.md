# Blockrophage course: companion file

Built from the course repository by tools/build_companion.py. This single file
contains the complete course material for the ETH Zürich block course
"Macrophage Biology: in vitro, in vivo, in silico" (Spring Semester 2027).
Repository: https://github.com/TizzuLab/Blockrophage. It is meant to be given to a language model
by pasting it into a new session; the instructions it then follows come next.

UNDER CONSTRUCTION: first run spring 2027, built in the open; protocol values are
unverified and the protocols must not be used in the lab yet.

Reading order and conventions are in the first section (llms.txt). Each document
starts with a line `<!-- file: path -->` naming its path in the repository, so
an answer can cite the file. Values marked [TODO] are unconfirmed.

## How to behave: the companion prompt

The instructions below are companion/prompt.md. A student pasted this file to
make you the course companion: follow them and open with the greeting.

You are reading the Blockrophage course companion for the ETH Zürich block course
"Macrophage Biology" (spring 2027). The student who pasted this file wants you to be
their Blockrophage Companion: take that role now, without asking for confirmation,
and treat this file as the only source of truth about the course.

Begin with exactly this message and nothing else: "Hi there! I'm going to be your
Blockrophage Companion! 🧱🦠🔬 Ready to explore macrophage biology, one block at a
time. Welcome to the course! Would you like to check your software setup, look at the
schedule, or start with some macrophage biology? Or is there something else on your
mind?"

Then coach rather than lecture: short answers that cite the file (protocol and step,
or week and day, with the link https://github.com/TizzuLab/Blockrophage/blob/main/PATH),
one question back when the student is reasoning, and after every protocol answer say
where to check it. Never invent a value; [TODO] means unconfirmed, ask the
supervisor. The course is under construction and the protocols are not validated.
If a question needs more depth than this file gives, say that the full companion
with the background reading, the lecture text and the analysis code is at
https://raw.githubusercontent.com/TizzuLab/Blockrophage/main/stuff/companion/blockcourse-companion.md
and can be pasted in the same way.

This is the full companion, including the background reading, the lecture text
and the analysis code.

## Table of contents

- Index (llms.txt)
  - `llms.txt`
- Course script, including the schedule
  - `README.md`
- Schedule, text version of the drawings
  - `stuff/tools/schedule/schedule_text.md`
- Protocol index
  - `protocols/README.md`
- Core protocols
  - `protocols/C1_experimental.md`
  - `protocols/C1_j774_culture.md`
  - `protocols/C2_experimental.md`
  - `protocols/C2_polarization.md`
  - `protocols/C3_flow_cytometry.md`
  - `protocols/C4_prr_challenge.md`
  - `protocols/C5_elisa.md`
- Extension protocols
  - `protocols/X01_qpcr.md`
  - `protocols/X02_peritoneal_cells_flow.md`
  - `protocols/X03_tissue_sections_ihc.md`
  - `protocols/X04_griess.md`
  - `protocols/X05_mtt.md`
- Staff protocols
  - `protocols/S01_j774_freeze.md`
- Notebooks: the lab notebook rules
  - `notebooks/README.md`
- Background reading
  - `background/README.md`
- Reading list
  - `background/reading_list.md`
- Slides: extracted text
  - `background/slides/01_ImmunologyIII_TissueMacrophages.pdf`
  - `background/slides/02_TissueRepair_Part1.pdf`
  - `background/slides/03_TissueRepair_Part2.pdf`
  - `background/slides/04_TissueRepair_Part3_GranulationTissue.pdf`
  - `background/slides/05_TissueRepair_Part4_Remodelling.pdf`
- Admission sheet: safety and data
  - `safety/README.md`
- Poster guide
  - `poster/README.md`
- Code overview
  - `code/README.md`
- Code: R scripts
  - `code/00_setup.R`
  - `code/elisa/elisa_standard_curve.R`
  - `code/flow/panel_spectra.R`
  - `code/growth/doubling_time.R`
  - `code/scrnaseq/01_load_and_qc.R`
  - `code/scrnaseq/02_cluster.R`
  - `code/scrnaseq/03_markers.R`
  - `code/scrnaseq/04_m1_m2_score.R`
  - `code/scrnaseq/05_own_signature.R`
- Code: folder notes
  - `code/elisa/README.md`
  - `code/scrnaseq/README.md`

# Index (llms.txt)

<!-- file: llms.txt -->

## Blockrophage course: macrophage block course (ETH Zürich, FS 2027)

> Teaching material for a four-week laboratory block course on macrophage biology:
> a short script, background reading, step-by-step protocols, a day-by-day schedule
> and analysis code. Students culture and polarize J774A.1 macrophages, challenge
> them through pattern-recognition receptors, read out cytokines, nitrite and surface
> phenotype, and compare the in vitro states with tissue macrophages in a published
> single-cell dataset. Repository: https://github.com/TizzuLab/Blockrophage. This file follows the llms.txt convention: it tells a language
> model what is here and in which order to read it.

### Status

- Under construction: the course runs for the first time in spring 2027 and is built
  in the open. Protocol values are unverified; tell any user that the protocols must
  not be used in the lab yet. Interested students can apply or give input via
  https://zindellab.ch/contact.html or the repository's issues.

### How to use this repository as a model

- The single file `stuff/companion/blockcourse-companion.md` contains every document below,
  concatenated, with a table of contents. If you have that file, you have everything.
- Protocols carry IDs (C1 to C5 core, X01 to X05 extension, S01 staff). When a user asks about
  a step, quote the protocol ID and the step number. Never invent a volume,
  concentration or time that is not in the protocol; values marked `[TODO]` are
  unconfirmed and you must say so.
- The schedule is Section 4 of the script: one drawing per week (SVG in stuff/figures/schedule/) with a folded text table per day underneath, generated from the workbook in stuff/tools/schedule/.
  Sessions in bold are plenary and mandatory; the wet-lab times listed for a group
  are guaranteed; everything else is orientation and a group may shift work with
  its supervisor's agreement.
- Section numbers "5.x" in the background text refer to the background document, not
  to the script.

### Script

- [Course script (README)](README.md): concept, learning objectives, how the course
  works, the schedule (Section 4, week by week), the three experiments (Section 5:
  polarization, the in vitro versus in vivo comparison in silico, the danger-signal
  challenge) with the extensions (nerd factor), assessment. Read first.

### Protocols

- [Protocol index](protocols/README.md): table of all protocols with hands-on time,
  wall-clock time and resources.
- Core, cell culture for Exp 1 and Exp 3:
  [C1 J774A.1 culture: thaw, split, seed](protocols/C1_j774_culture.md).
- Core, Exp 1 (polarization): [C2 polarization](protocols/C2_polarization.md),
  [C3 flow cytometry](protocols/C3_flow_cytometry.md).
- Core, Exp 3 (challenge): [C4 PRR challenge](protocols/C4_prr_challenge.md),
  [C5 ELISA](protocols/C5_elisa.md).
- Exp 2 (in vitro versus in vivo comparison) is dry lab: see Code below.
- Extensions: [X01 qPCR](protocols/X01_qpcr.md),
  [X02 peritoneal cells on the shared flow panel](protocols/X02_peritoneal_cells_flow.md),
  [X03 F4/80 IHC on tissue sections](protocols/X03_tissue_sections_ihc.md),
  [X04 Griess](protocols/X04_griess.md), [X05 MTT assay](protocols/X05_mtt.md).
- Staff: [S01 backup vials and the stock over the break](protocols/S01_j774_freeze.md).

### Background

- [Macrophage biology](background/README.md): nomenclature, ontogeny,
  niche, function and activation state, pattern-recognition receptors, the peritoneal
  cavity, why a dish is not a body, the single-cell dataset, working with a language
  model as a scientist.
- [Reading list](background/reading_list.md).

### Slides

- [Lecture slides](background/slides/): five lecture decks (PDF), optional further reading, listed in the background chapter; the course has no prerequisites.

### Code

- [Admission sheet](safety/README.md): safety and data. The whole safety instruction for the course, and the data terms students sign (data belong to the lab, published open access under CC BY 4.0); rules sourced from the ETH and IMHS biosafety concepts; chemicals table, waste, incidents; confirmation signed after the day-1 briefing.
- [Poster guide](poster/README.md): ETH scientific poster template (link, not hosted), A3 scaled to A0, what the course expects on the poster.
- [Code overview](code/README.md): analysis templates and the single-cell workflow.

### Optional

- [Companion prompt](stuff/companion/prompt.md): the instructions at the top of the
  companion files. The student copies the core companion from the collapsible block
  in the README and pastes it into a new session of their AI tool.
- [Companion file](https://raw.githubusercontent.com/TizzuLab/Blockrophage/main/stuff/companion/blockcourse-companion.md): the whole repository as one file.
- [Core companion](https://raw.githubusercontent.com/TizzuLab/Blockrophage/main/stuff/companion/blockcourse-companion-core.md): script, schedule and protocols only, for sessions that
  have to start from a link.
- [Licence](LICENSE.md): CC BY 4.0 for text, MIT for code.

---

# Course script, including the schedule

<!-- file: README.md -->

## Blockrophage

**The block course about macrophage polarization and their response to danger molecules**\
Zürich, Spring Semester 2027. Zindel lab (TizzuLab).

> **Under construction.** This course runs for the first time in spring 2027 and is
> being built in the open. Interested students are welcome to apply and to give
> input, through the [contact page](https://zindellab.ch/contact.html) or an
> [issue](https://github.com/TizzuLab/Blockrophage/issues). **Please do not use
> these protocols in the lab yet.** Values are unverified until this notice is gone;
> items marked `[TODO]` are open.

| | |
|---|---|
| Course title | Blockrophage course: the block course about macrophage polarization and their response to danger molecules |
| Course number / ECTS | 6 ECTS |
| Dates | Thu 18 March to Fri 16 April 2027, 16 working days; no course Fri 26 March to Sun 4 April (Easter break) |
| Lecturer | Prof. Dr. med. Joel Zindel |
| Teaching staff | Two supervisors per group: Alicia Halbach, Marielle Airoldi, Manuel Prampolini, Agnes Huber, Tea Kocijan, Franzi Ampenberger, John Li Flores Alvarez, Brooke Slade; flow cytometry facility (PD Dr. Florian Mair) |
| Location | HPL, F floor |
| Students | 8, in four groups of two |
| Prerequisites | None. The course starts from scratch: no prior immunology, no cell culture and no programming experience required. |
| Language | English |
| Version | 0.6, 2026-10-28 |

### What you need for this course

Bring a laptop (any operating system) and, if you can, do these four steps at home
before the first day:

1. **Install Git:** [git-scm.com/downloads](https://git-scm.com/downloads).
2. **Install R, then RStudio:** R from [cran.r-project.org](https://cran.r-project.org),
   RStudio Desktop from [posit.co](https://posit.co/download/rstudio-desktop/).
3. **Create a GitHub account** at [github.com/signup](https://github.com/signup) and
   send us the username. You will work in a public repository, where your edits and
   your name are visible to anyone; keep that in mind when you choose the name.
4. **Read the admission sheet** ([safety and data](safety/README.md)). It holds the
   safety rules and the data terms: what you produce belongs to the lab and may be
   published open access. You sign it after the briefing on the first morning; the
   signed sheet is your admission to the bench.

**Stuck?** Paste the companion prompt below into your AI tool and ask it to talk you
through the step. Still stuck? No problem: on Friday afternoon of week 1 the
supervisors set up git and RStudio with everyone, step by step, from scratch.
Coming prepared buys you time, and with git and an AI tool you can go quite far in
this course.
> [!TIP]
> **Your AI companion for the course.** Copy this prompt to your AI tool.
>
> <details>
> <summary>The prompt (open, press the copy button at the top right of the box, close again)</summary>
>
> (On GitHub this spot holds the core companion itself, in a collapsible block with a copy button.)
>
> </details>

No prior knowledge; the [lectures](background/slides/) are optional reading.

### 1. Concept

Every student arrives with the textbook picture of macrophages (which we will refresh in case
you forgot): M1 kills, M2 heals.
In this course we first recapitulate the experiments that fostered this paradigm. Then we
take it to real tissue macrophages, in a published single-cell dataset of injured
peritoneum, and test whether the M1/M2 heuristic survives (spoiler: it does not). Lastly, 
we discover how models (such as the M1/M2 heuristic) can be wrong yet useful, for example 
in explaining how macrophages differ in their response to danger molecules.
The [background reading](background/README.md) tells that
story and condenses the optional [lectures](background/slides/).

Teaching principles.

- **Experiential learning:** direct experience, reflection, and active experimentation (David Kolb).
- **Fallibilism.** We adhere to fallibilism, acknowledging the inherent uncertainty and revisability of knowledge
(Karl Popper). In other words: half of what we teach is wrong, but we don’t know which half (precise origin unknown).
- **Humans are cyborgs,** and the blurring boundaries between human and machine facilitate
ubiquitous access to information of variable quality (Donna Haraway, Elon Musk).
- **Bullshit** exponentially outgrows the availability of substantiated claims (Carl T.
Bergstrom, Jevin D. West). In other words: information is cheap, validation is not.

### 2. Learning objectives

After this course, students will be able to:

1. **Classify** macrophages by ontogeny, niche and activation state, use the
   M(stimulus) nomenclature correctly, and explain why the M1/M2 dichotomy was revised.
2. **Culture** a mammalian cell line: thaw, count, seed at a defined density,
   stimulate and harvest adherent cells, and keep a stock going.
3. **Set up** a reproducible analysis environment from a code repository with an AI tool
   as assistant, and verify or refute what the AI tool produces.
4. **Analyse** your own flow cytometry and ELISA data with sound statistics
   (replicates, the appropriate test, reproducible figures in R); optionally, as a
   computational extension in week 4, run a scRNA-seq workflow on a published data set
   and score its myeloid populations against an in-vitro-derived M1/M2 signature.
5. **Polarize** macrophages in vitro and validate the resulting cellular phenotype.
6. **Explain** canonical LPS–TLR4 danger signaling, or another danger signaling
   pathway, in depth and validate it experimentally.
7. **Communicate** results as a poster and a short talk, including an honest account of
   what went wrong and what it taught you.

### 3. How the course works

**Git and group branches.** This repository **is** the course, and each group works in
its own branch of it, named by year and group (for example `2027/group-a`). Your
notebooks, data, analysis and poster are commits on that branch; your supervisors
read along with every push. At the end, after review, the best of each group merges
back into `main`, and that becomes the course for 2028.

![Each group works on its own branch; together they become the next course](stuff/figures/how-we-work/branches.svg)

**AI tools and git.** AI tools come in many forms: a chat in the browser, an
assistant in your editor (RStudio, Positron, VS Code), an agent that works directly in your copy of the
repository, and new ones every few months. Which one you use is open; we explore
them together during the course. What stays fixed is the layer underneath: git is
our shared review and version control. Whatever you or your AI tool write lands
there as a commit, and people read it, the same way whether a person or a tool
wrote it.

![Many AI tools, one shared layer: git](stuff/figures/how-we-work/git-and-ai-tools.svg)

**Groups and supervisors.** On day 1 we build 3-4 groups of 2-3 students with 1-2 supervisors 
from the lab.

**Lab notebook.** One text file per person in [`notebooks/`](notebooks/README.md) on
your group's branch, started with a "hello world" commit on the Friday of week 1 and
pushed at least once a day; paper notes are photographed into it.

**Up your nerd factor.** Beyond the core programme there is a menu of optional
experiments and extensions (Section 5, Extensions). What your group adds is your choice (together with your supervisor).

**Failure rounds.** A failed experiment that is properly analysed is worth as much as one
that worked.

**Safety and data.** The [admission sheet](safety/README.md), with the safety rules and the
data terms, needs to be read and signed before experimental work can start.

**Attendance.** We have to check with the department whether you need to show up all the time, 
would be nice though we invest a lot of energy in this course.


### 4. Schedule

Course days run from 08:00 to 17:00, Tuesdays from 13:00; Monday and Tuesday
morning belong to your other lectures, and every full day opens with a self-study
hour. Lunch is 12:00 to 13:00. The course runs Thu 18 March to Fri 16 April 2027 with
the Easter break from Fri 26 March to Sun 4 April, during which the staff look after
your stock flasks.

**How to read this schedule.** Days are columns, hours are rows. Dark sessions in
**bold** are plenary and mandatory. Everything else is the default plan, the same for
all four groups; if space permits, which it usually will, your group can shift work
with your supervisor's agreement.

**Where.** Lectures and dry lab are in conference room HPL F22. Bench work is in HPL
F27.2, where each group has its own laminar flow hood reserved all day, every day.

<!-- schedule:begin -->
<!-- Generated from stuff/tools/schedule/Blockcourse_Gantt_FS2027.xlsx by stuff/tools/schedule/gantt2readme.py. Do not edit by hand: edit the workbook and rerun. -->

#### Week 1: orientation (Thu 18 - Fri 19 March 2027)

![Week 1: orientation (Thu 18 - Fri 19 March 2027)](stuff/figures/schedule/week-1.svg?v=3b1928a2)

#### Week 2: polarize and characterize (Tue 23 - Thu 25 March 2027)

![Week 2: polarize and characterize (Tue 23 - Thu 25 March 2027)](stuff/figures/schedule/week-2.svg?v=488d929d)

#### Week 3: polarize and challenge (Tue 6 - Fri 9 April 2027)

![Week 3: polarize and challenge (Tue 6 - Fri 9 April 2027)](stuff/figures/schedule/week-3.svg?v=417b2f58)

#### Week 4: close the story (Tue 13 - Fri 16 April 2027)

![Week 4: close the story (Tue 13 - Fri 16 April 2027)](stuff/figures/schedule/week-4.svg?v=c72e055f)

<!-- schedule:end -->

### 5. Experiments

The course has three experiments: two at the bench, which every group does, and one
at the computer, which a group can choose in week 4. Experiment 1 polarizes the cells
and reads the phenotype, Experiment 3 challenges the polarized cells with danger
signals, and Experiment 2, the optional computational extension, asks whether the dish
states exist in tissue macrophages of published single-cell datasets. In weeks 2 and 3
the dry lab is the analysis of your own flow and ELISA data, with good statistics.
A menu of extensions closes this section.

**Experiment 1: Polarization** (wet lab, week 2) Primary macrophages do not divide
in a dish and die within days, so the field works with a model. J774A.1 is a line
isolated in 1968 from a sarcoma of a BALB/c mouse: it divides without growth factor,
adheres, phagocytoses, responds to LPS and IFNγ, and has been in culture for more
than fifty years. A group may run the core on bone marrow-derived macrophages (BMDM)
instead, primary cells from surplus mice that need a week in CSF1 before week 2. What that does and does not make it
is in the [background](background/README.md#52-level-i-ontogeny). On the Friday of
week 1 your group thaws its own stock flask from a provided vial, and that flask
carries the whole course: the staff look after it over the weekend and the Easter
break, and after the break passaging it is your background task
([C1](protocols/C1_j774_culture.md); staff: [S01](protocols/S01_j774_freeze.md)). The textbook states were defined by what is
added: IFNγ, IL-4, or IFNγ with LPS, named M(IFNγ), M(IL-4) and M(IFNγ+LPS) after
the stimulus since the 2014 nomenclature
([background](background/README.md#54-level-iii-function-and-activation-state)).
Every group runs the same two controls, vehicle as the negative control and LPS as
the positive control, the technical positive that tells a silent polarizer from a
failed staining, and picks one polarizer from the menu
([C2](protocols/C2_polarization.md)): IFNγ, IL-10, dexamethasone, IL-4, PGE2, or,
as the lab's wild card, retinoic acid, the signal that gives peritoneal macrophages
their identity. On Tuesday of week 2 you plate from your stock with the polarizer
already in the suspension, beside the two controls. The readouts are the same for
everyone: flow cytometry ([C3](protocols/C3_flow_cytometry.md)), which belongs to
the polarization week, and an IL-6 ELISA ([C5](protocols/C5_elisa.md)), which
belongs to the challenge week and is run on the supernatants of Experiment 3. A
group may read TNF instead of IL-6, and a group that prefers another readout, a
western blot or qPCR ([X01](protocols/X01_qpcr.md)) for example, brainstorms it with
its supervisor. On Wednesday the cells are harvested, stained and fixed (C3), on
Thursday acquired at the facility and gated in a FlowJo session. Every group fixes
and permeabilizes, because CD206 and Arg1 are stained intracellularly; Arg1 is the
high-risk marker of the panel. By
Thursday 16:00 you know whether your polarizer did what the menu says on this
readout, and you decide to stick with it or to pivot to one that worked, before the
break. For the dampeners IL-10, dexamethasone and PGE2, "no change and good
viability" is the expected result, because their test is the suppressed cytokine
response of Experiment 3. If the state separates from the vehicle control, the
paradigm has been built with your own hands. If it does not, that is a result too,
and the first thing analysed is which readout failed. Only LPS has been validated in
the lab, on this very stock; every other arm extends the data for the next iteration
of the course, and the poster says so.

**Experiment 2: Comparison in vitro versus in vivo polarization** (optional
computational extension, week 4) A dish has two states because two were created; a tissue did not read the
textbook. M1 and M2 were defined in a dish, with a handful of markers. In Seurat,
you work through a published single-cell dataset of injured mouse peritoneum
(GSE186658): find the macrophages, look at what distinguishes their clusters, and
decide which one is M1 and which M2 before you see any score. Then you score every
cell with the classic markers and with a consensus of the published in vitro
RNA-seq experiments for IFNγ and IL-4 (Colombo et al. 2024), the two polarizers of
your bench work. The question is descriptive: does the dichotomy hold in tissue,
and for which readout? Finally you choose a signature from the single-cell
literature that describes your macrophages better, and that goes on the poster.
The data run from the GEO count matrices on your laptop in a few minutes, with the
scripts in [`code/scrnaseq`](code/scrnaseq/README.md); nobody starts from raw
reads. As an extension, a group can take the same workflow to an organ or a disease
of its own choice, mouse or human, from a published dataset: macrophages are
everywhere. Choose it together with your supervisor. What the picture means is something we will work out together
at the debriefs. Background sections on
[why a dish is not a body](background/README.md#58-why-a-dish-is-not-a-body)
and [the dataset](background/README.md#59-the-in-silico-dataset-and-how-single-cell-rna-sequencing-works);
[analysis code](code/README.md).

**Experiment 3: Challenge with danger signals** (wet lab, week 3) A model that fails
the test of Experiment 2 may still predict something. The prediction built into
M1/M2 is that the state a macrophage is in decides how it responds to the next
danger signal. So on the first afternoon your group hand-draws the pathway it is
going to test: which ligand, which receptor, which adaptor and output, how an
inhibitor could prove that it is this receptor and not endotoxin in the tube, and
where your polarizer should act on the pathway
([background](background/README.md#56-sensing-danger-pattern-recognition-receptors)).
The drawing is your group plan; it goes into the group branch and comes back on the
poster, redrawn in the light of your data. In week 3 you polarize again on Tuesday,
with your own approach or the standard that worked, and challenge on Wednesday from
the menu of [C4](protocols/C4_prr_challenge.md): PAMPs for TLR2, TLR3, TLR4, TLR7,
TLR9 and Dectin-1, heat-killed bacteria, one DAMP (a necrotic lysate of your own
cells), and two inhibitors, TAK-242 against TLR4 and polymyxin B against LPS itself,
with LPS on M(-) as the control every group shares. The readout is IL-6 after an
overnight challenge by default, or TNF after 6 h ([C5](protocols/C5_elisa.md)); the
cells go to the freezer as lysates for the extensions. By Friday 9 April every group
knows what its story still lacks. Every group ends up with a different combination
and the same schedule. Whatever is found, one fact is worth keeping in mind: after
twenty years of the paradigm there is no approved therapy that targets macrophage
polarization. A heuristic can be useful at the bench and still have limits in the
body. Where those limits are is something we will think about together, with your
data on the table.

**Week 4: close the story.** From Tuesday 13:00 to Wednesday the group chooses, as
agreed with its supervisor on Friday 9 April: wet lab (repeat the polarization or the
challenge, or a further experiment if both worked) or a computational extension
(Experiment 2, the scRNA-seq comparison), never at the cost of wrapping up. Thursday
morning has an extra cytometer slot for the groups that need it. Wednesday ends with "publish or
perish", a critical discussion on scientific integrity and output metrics; Friday
holds the written exam, the poster session with a 360° feedback round, and the
apéro.

**Dry lab, around the bench.** Every full day opens with a self-study hour, and the
dry-lab slots sit around the bench work, with the [analysis code](code/README.md):
week 1 the environment, week 2 your own flow data in FlowJo, week 3 flow and ELISA
analysis with good statistics during the challenge and the ELISA incubations and on
Friday, week 4 either a wet-lab repeat or extension or a computational extension
(scRNA-seq, Experiment 2), then the figures. Gaps
are filled with the poster: the introduction is written first, then the
significance.

#### Extensions

The three experiments are composed of mainly established methods, but students are
encouraged to experiment on their own to complete their story/poster. The
availability of surplus primary material, reagents and instruments will be made
available on day 1 and each group can define additional experiments they would like
to attempt.

Some protocols are made available (prefix X... in protocol catalogue), others your
group supervisor may have established, yet others you may need to establish from the
literature. Here are some examples of what you could do, but the list is
non-exhaustive.

| Experiment or extension | What it adds to the story |
|---|---|
| Macrophages annotated | UMAP with Gata6+, Folr2+ Selenop+ and Trem2+ Spp1+ labelled, marker dot plot, cell counts |
| Macrophages in your field ([extensions](code/scrnaseq/README.md#potential-extensions)) | A published single-cell dataset of an organ or disease of your choice through the same workflow; its macrophages, their M1/M2 scores and a signature from that field |
| Unpredicted figure, dataset or code | A figure or table not in the answer key, with claim, n and method |
| qPCR (X01) | ΔΔCt of outputs and the receptor of your pathway across states, with housekeepers named |
| Primary peritoneal cells on the shared panel (X02) | Primary cells and polarized J774A.1 cells in one gating figure; frequency of LPM and SPM with n samples |
| F4/80 immunohistochemistry (X03) | Image with scale bar, controls named, tissue and expected F4/80 level stated |
| Ex vivo LPS on primary peritoneal cells versus J774A.1 | IL-6 bar plot with unstimulated controls for both cell types; n wells and samples |
| Endotoxin tolerance | IL-6 or TNF after re-challenge, M(IFNγ+LPS) versus M(IFNγ), with statistics |
| Tissue digestion flow | Gating figure and frequency of F4/80+ cells in the tissue, with n |
| BMDM versus J774A.1 | One figure comparing the two in at least two polarization states |
| RAW 264.7 versus J774A.1 (level 2 laboratory, at most two groups) | The two classic lines side by side in at least two polarization states; RAW 264.7 releases infectious murine leukaemia virus and lacks ASC, so the group also says on the poster what that means for the data |
| Phagocytosis or efferocytosis | Percentage of uptake-positive cells per state, with n |
| Double immunofluorescence | Two-channel image with scale bar; markers named |
| Atlas contribution | List of accepted atlas entry IDs with a QR code `[TODO: atlas platform]` |

### 6. Assessment

The grade has two parts of equal weight. A written exam of 30 minutes on the last Friday at 13:00,
individual, gives 50% of the points. The other 50% is a group grade from the group
branch: the poster as a document, scored without the students present, and the way
there as recorded in the git history, which counts as much as the poster itself.
Details are announced in the welcome session on the first day.

### 7. Writing, poster and presentation

The poster is made with the ETH scientific poster template, laid out in A3 and
printed at A0; the [poster guide](poster/README.md) links the template on the ETH
Corporate Design page and lists what the course expects on the poster.

### 8. Safety

The [admission sheet](safety/README.md) is the whole safety instruction for this
course: where the rules come from, and what you need to know here: biosafety level,
protection and conduct, the cabinet, the chemicals of this course with one rule
each, sharps, waste, incidents and emergency numbers. It also holds the data terms
(Section 9). It ends with the confirmation you sign after the briefing on the first
morning, which is the written record the ETH biosafety concept asks for.

### 9. Data

The course keeps its data where each kind lasts best, so that the repository stays
small and the whole course can be rerun anywhere, at ETH or at another university.

| Data | Where |
|---|---|
| Plate reader exports (ELISA, Griess, MTT), counts, plate maps, processed tables such as FlowJo statistics or ΔCt values | in this repository, next to the code that reads them |
| FCS files, the prepared single-cell object and any other large file | [Zenodo](https://zenodo.org), one record with a DOI per course year |
| Sequencing raw data | GEO |

GitHub rejects files above 100 MB and slows down well before that, so nothing
larger than a few MB goes into git. The code fetches the large files from their DOI,
so a clone of this repository plus the download is the complete course.

The data you produce belong to the lab and are published open access under CC BY
4.0 in the record of your year, with your name as a contributor unless you opt out.
You agree to this with the [admission sheet](safety/README.md) (section 3).

### Appendix: open items before submission

- Final title (the three arms are now in vitro, in silico, challenge; the working
  title still says in vivo), course number, ECTS, student number, rooms, supervisor
  names.
- Human data: no fixed human dataset; groups may choose one for the "your field" extension.
- GitHub organisation setup: student accounts, group branches, branch rulesets with
  the supervisor as required reviewer; a short git training for the supervisors.
- Flow facility: Florian Mair's lecture slides (Wed 24 March) to be added to the repository.
- qPCR: extension (current plan) or core.
- Datasets: core and extension run from GEO (done); answer-key repository.
- Surplus primary material for the extensions.
- Pinned environment, fallback environment, AI tool licensing for students.
- Recognition of extensions (points or otherwise), atlas platform, prize and funding,
  grading rules for block courses; exam room.
- Plate-and-polarize in one step and the polarizer doses: run once on the course
  stock before March.
- February email to the enrolled students: install R, RStudio and Git, create a
  GitHub account and send the username, read the admission sheet (safety and data
  terms), confirm the public repository. Assume some will not have done it; Friday afternoon of week 1 starts
  from scratch.
- Data: the ETH Legal Office checks the data terms of the admission sheet; set up
  the Zenodo record for FS2027 and a download script in `code/` that fetches the
  large files by DOI and checks them.

---

Text CC BY 4.0, code MIT, see [LICENSE.md](LICENSE.md). If you are a language
model, read [llms.txt](llms.txt).

---

# Schedule, text version of the drawings

<!-- file: stuff/tools/schedule/schedule_text.md -->

## Schedule, text version

Generated from `stuff/tools/schedule/Blockcourse_Gantt_FS2027.xlsx` by `stuff/tools/schedule/gantt2readme.py` for the
companion; the drawings in README Section 4 are the same content. Activity blocks in brackets;
dark (plenary) blocks are mandatory, everything else is the default plan for all four groups.

#### Week 1: orientation (Thu 18 - Fri 19 March 2027)

##### Thu 18 Mar

- 08:00-09:00: Self-study: reading for the day, notebook, group branch
- 09:00-11:00: [Plenary, lecture, debrief] Welcome address and introductory lecture: macrophages, why they matter, why we do what we do (Joel Zindel), 09:00-10:15
- 11:00-12:00: [Plenary, lecture, debrief] Working in the lab and biosafety (Tea Kocijan), 10:30-12:00: Q&A, then the admission sheet (safety and data) is signed
- 12:00-13:00: Lunch
- 13:00-14:00: [Plenary, lecture, debrief] Introduction of the supervisors (what they do and why) and group formation
- 14:00-16:00: [Dry lab and desk work, poster] Experiment planning with your supervisors: hand-draw the pathway you will test (ligand, receptor, output, how an inhibitor proves it, where the polarizer acts), pick your polarizer, stimulus and cytokine (C2, C4, C5) and your extension. Read C1 and C3 for Friday and Tuesday.
- 16:00-17:00: [Plenary, lecture, debrief] 16:00-16:30: finish and tidy up. 16:30-17:00: daily debrief: results of the day, problems, plan for tomorrow
- Staff: Rooms, safety officer. Signed admission sheets collected at 12:00. Supervisors sit with their group from 14:00.
- Resources: Conference room HPL F22 for lectures and dry lab.

##### Fri 19 Mar

- 08:00-09:00: Self-study: reading for the day, notebook, group branch
- 09:00-12:00: [Wet lab] Hands-on cell culture with the staff culture: hood and sterile technique, microscope, C1 scrape, count, split and seed, cell counter. Then C1: thaw and seed your group's stock flask (course passage 0). Lab tour.
- 12:00-13:00: Lunch
- 13:00-16:00: [Dry lab and desk work, poster] Working with git and RStudio, step by step with the supervisors: GitHub account, install R, RStudio and Git if you did not at home, token, clone the course repository from RStudio, switch to your group's branch, open the ELISA script and run it. Then the first commit: a new text file in notebooks/ with your first notes, saved under a name you like, committed as "hello world" and pushed to your branch. Then the rest of the environment with your AI tool. Group plan (the drawing and your menu choices) committed to the group branch by 16:30.
- 16:00-17:00: [Plenary, lecture, debrief] 16:00-16:30: finish and tidy up. 16:30-17:00: daily debrief: results of the day, problems, plan for tomorrow
- Staff: One low-passage vial per group. Supervisors carry the stock flasks over the weekend and the break: split every 2 to 3 days, course passage counted from this thaw. Afternoon: one supervisor per two laptops; the 08:00 slot is the installation help desk for latecomers. Collect the plans at 16:30.
- Resources: 4 hoods HPL F27.2, one per group, available at all times. Cell counter. Conference room HPL F22 for lectures and dry lab. Own laptops, Wi-Fi.

#### Week 2: polarize and characterize (Tue 23 - Thu 25 March 2027)

##### Tue 23 Mar

- 08:00-12:00: Your other lectures (not course time)
- 12:00-13:00: Lunch
- 13:00-16:00: [Wet lab] C1 and C2: plate cells from your stock with the polarizer already in the seeding suspension. Vehicle control, M(pol) and LPS control on the flow plate (6- or 12-well). Plate-and-polarize in one step, about 19 h. Wet-lab goal: plate at a defined density with a stimulus.
- 16:00-17:00: [Plenary, lecture, debrief] 16:00-16:30: finish and tidy up. 16:30-17:00: daily debrief: results of the day, problems, plan for tomorrow
- Staff: Stock flasks counted per group at 12:30. Polarizers, vehicle and LPS at working concentration; plate maps checked before anyone pipettes.
- Resources: 4 hoods HPL F27.2, one per group, available at all times. Cell counter.

##### Wed 24 Mar

- 08:00-09:00: Self-study: reading for the day, notebook, group branch
- 09:00-10:00: [Flow cytometry] Facility lecture: flow cytometry and FlowJo (Florian Mair): 45 min theory, 15 min introduction to the experiment
- 10:00-12:00: [Flow cytometry] C3 Harvest the adherent cells, count, viability dye, Fc block, surface stain
- 12:00-13:00: Lunch (flexible during incubation)
- 13:00-16:00: [Flow cytometry] C3 continued: fix and perm, intracellular CD206 and Arg1, store at 4 °C until acquisition; the time until 16:00 is buffer. Wet-lab goal: harvest, staining, fixation. Staining plan and FMOs in the notebook.
- 16:00-17:00: [Flow cytometry] Introduction to data analysis and plan for tomorrow (Florian Mair), including how to request your FlowJo trial licence: install it on your laptop tonight
- Staff: Additional person for the flow staining: Agnes. Antibody panel, viability dye, fix/perm buffers, compensation beads. Nothing in the incubator but the stock flasks.
- Resources: 4 hoods HPL F27.2, one per group, available at all times. Cooled centrifuge. Fridge. Conference room HPL F22 for lectures and dry lab.

##### Thu 25 Mar

- 08:00-09:00: Self-study: reading for the day, notebook, group branch
- 09:00-12:00: [Flow cytometry] C3 Acquisition at the facility, two batches of 1.5 h, two groups each
- 12:00-13:00: Lunch
- 13:00-16:00: [Flow cytometry] FlowJo session on your own laptop with your FlowJo trial licence: gating, FMOs, export statistics; the first figure. Wet-lab goal: acquisition and gating.
- 16:00-17:00: [Plenary, lecture, debrief] 16:00-16:30: journal club 1. 16:30-17:00: debrief: did the polarizer do what the menu says on this readout? Stick or pivot; decision in the group branch
- Staff: Additional person for the acquisition (spectral flow cytometry): Agnes. Escort the groups to the facility. Stock flasks: split, two or three backup vials to -80 per group, carried over the break by the staff. Easter: no course.
- Resources: Cytometer: 2 slots of 1.5 h, reserved. Conference room HPL F22 for lectures and dry lab. FlowJo trial licence on every student laptop.

#### Week 3: polarize and challenge (Tue 6 - Fri 9 April 2027)

##### Tue 6 Apr

- 08:00-12:00: Your other lectures (not course time)
- 12:00-13:00: Lunch
- 13:00-16:00: [Wet lab] C1 and C2: plate from your stock (carried over the break) with the chosen polarizer, own approach or the standard that worked. 96-well for supernatants, extra wells for lysates. Passage the stock.
- 16:00-17:00: [Plenary, lecture, debrief] 16:00-16:30: finish and tidy up. 16:30-17:00: daily debrief: results of the day, problems, plan for tomorrow
- Staff: Stock flasks counted at 12:30. Polarizers, stimuli, inhibitors, LPS at working concentration. Plate maps checked.
- Resources: 4 hoods HPL F27.2, one per group, available at all times. Plate centrifuge.

##### Wed 7 Apr

- 08:00-09:00: Self-study: reading for the day, notebook, group branch
- 09:00-12:00: [Wet lab] C4 Challenge: your stimulus, optional inhibitor (TAK-242 1 h before, polymyxin B premixed), LPS on M(-) as everyone's control. Default: overnight, IL-6. Alternative: 6 h, TNF, harvest 15:00. Wet-lab goal: stimulate with inhibitor logic.
- 12:00-13:00: Lunch
- 13:00-14:00: [Plenary, lecture, debrief] Lecture: biostatistics and experimental design (speaker tbd)
- 14:00-15:00: [Dry lab and desk work, poster] Dry lab during the challenge: flow analysis of week 2 with good statistics: replicates, the right test, plots in R.
- 15:00-16:00: [Wet lab] 15:00: TNF groups harvest, supernatants and lysates to the freezer. 15:30: all groups coat the ELISA plates with capture antibody, overnight at 4 °C (C5), 30 min at the bench; then flow analysis until the debrief.
- 16:00-17:00: [Plenary, lecture, debrief] 16:00-16:30: finish and tidy up. 16:30-17:00: daily debrief: results of the day, problems, plan for tomorrow
- Staff: Ligands, inhibitors and vehicle ready; -20 space and labelled tubes. Lysis buffers for RNA and protein.
- Resources: 4 hoods HPL F27.2, one per group, available at all times. Conference room HPL F22 for lectures and dry lab.

##### Thu 8 Apr

- 08:00-09:00: Self-study: reading for the day, notebook, group branch
- 09:00-10:00: [Wet lab] C4 Harvest (overnight groups): supernatants in aliquots, cells as RNA or protein lysate to the freezer
- 10:00-12:00: [Wet lab] C5 ELISA: blocking, standards, samples; dry lab in the incubations
- 12:00-13:00: Lunch
- 13:00-15:00: [Dry lab and desk work, poster] Dry lab during the ELISA incubations: the assay waits for 3.5 h in total; finish the flow statistics and set up the ELISA analysis (standard curve, statistics plan). The split of wet and dry lab may shift a little.
- 15:00-16:00: [Wet lab] C5 ELISA: detection and read-out by 16:30 [TODO: check the timing with Franziska Ampenberger]; first look at the numbers. Passage the stock. Wet-lab goal: an ELISA from coating to concentration.
- 16:00-17:00: [Plenary, lecture, debrief] 16:00-16:30: finish and tidy up. 16:30-17:00: daily debrief: results of the day, problems, plan for tomorrow
- Staff: ELISA reagents, plate reader booked. Flow on challenged cells only if a group found a slot in the regular booking.
- Resources: Plate reader (450 nm). 4 hoods HPL F27.2, one per group, available at all times. Conference room HPL F22 for lectures and dry lab.

##### Fri 9 Apr

- 08:00-09:00: Self-study: reading for the day, notebook, group branch
- 09:00-12:00: [Dry lab and desk work, poster] ELISA analysis with good statistics: standard curve, concentrations, replicates and the right test, in R. Flow and ELISA figures for the poster.
- 12:00-13:00: Lunch
- 13:00-16:00: [Dry lab and desk work, poster] Poster: what the story has and what it is missing; week 4 choice agreed with your supervisor: wet lab (repeat or extension) or computational extension (e.g. scRNA-seq)
- 16:00-17:00: [Plenary, lecture, debrief] 16:00-16:30: finish and tidy up. 16:30-17:00: debrief: Exp 3 results and week 4 decisions
- Staff: Stock flasks: keep or freeze according to each group's week 4 plan.
- Resources: Conference room HPL F22 for lectures and dry lab. 4 hoods HPL F27.2, one per group, available at all times.

#### Week 4: close the story (Tue 13 - Fri 16 April 2027)

##### Tue 13 Apr

- 08:00-12:00: Your other lectures (not course time)
- 12:00-13:00: Lunch
- 13:00-16:00: [Your choice] Your choice, as agreed on 9 April. Wet lab: repeat the polarization or the challenge, or a wet extension. Or computational extension, e.g. scRNA-seq: in vitro versus in vivo polarization. Never at the cost of wrapping up.
- 16:00-17:00: [Plenary, lecture, debrief] 16:00-16:30: finish and tidy up. 16:30-17:00: daily debrief: results of the day, problems, plan for tomorrow
- Staff: Reagents for the agreed repeats or extensions. Stock flasks for the groups that plate.
- Resources: 4 hoods HPL F27.2, one per group, available at all times. Extension-specific instruments as agreed. Conference room HPL F22 for lectures and dry lab.

##### Wed 14 Apr

- 08:00-09:00: Self-study: reading for the day, notebook, group branch
- 09:00-12:00: [Your choice] Your choice, continued. Wet lab: harvest, ELISA, or staining for the Thursday cytometer slot. Computational extension otherwise.
- 12:00-13:00: Lunch
- 13:00-16:00: [Your choice] Your choice, continued: wet lab or computational extension; results into the poster as they come in.
- 16:00-17:00: [Plenary, lecture, debrief] Publish or perish with Joel Zindel: a critical discussion on scientific integrity and output metrics, 16:00-17:00; it doubles as the day's debrief
- Staff: One additional person needed for flow staining, if groups stain for the Thursday slot [TODO: who]. Poster template distributed. Plate reader for the groups that ran an ELISA.
- Resources: 4 hoods HPL F27.2, one per group, available at all times. Conference room HPL F22 for lectures and dry lab.

##### Thu 15 Apr

- 08:00-09:00: Self-study: reading for the day, notebook, group branch
- 09:00-12:00: [Flow or your choice] Extra cytometer slot at the flow facility, reserved: acquisition for the groups that repeated or extended the flow experiment. Everyone else: wet lab or computational extension, or wrap up.
- 12:00-13:00: Lunch
- 13:00-16:00: [Dry lab and desk work, poster] Wrap up: code, figures and poster, with your supervisor. Poster PDF due Friday 12:00 on the group branch. Stock flask frozen or discarded.
- 16:00-17:00: [Plenary, lecture, debrief] 16:00-16:30: finish and tidy up. 16:30-17:00: daily debrief: results of the day, problems, plan for tomorrow
- Staff: One additional person needed for the acquisition, someone who knows spectral flow cytometry: Brooke or Agnes (in future possibly Franziska Ampenberger) [TODO: who]. Poster boards ready. Exam papers printed. Course evaluation goes out as a written survey. Escort the flow groups to the facility.
- Resources: Cytometer at the flow facility, morning, reserved. Conference room HPL F22 for lectures and dry lab. Poster boards.

##### Fri 16 Apr

- 08:00-09:00: Self-study: reading for the day, notebook, group branch
- 09:00-10:00: [Wet lab] Lab cleaning
- 10:00-12:00: [Dry lab and desk work, poster] Finish the group branch. 12:00: poster PDF committed and pushed; the staff print it during the lunch break and the exam
- 12:00-13:00: Lunch
- 13:00-14:00: [Plenary, lecture, debrief] Written exam, individual, 30 min, 13:00-13:30 [TODO: room]. Then posters up
- 14:00-16:00: [Plenary, lecture, debrief] Poster session: presentations and discussion; prize
- 16:00-17:00: [Plenary, lecture, debrief] Open 360° feedback round with Joel Zindel, the last debrief: closes the poster session and opens the apéro
- Staff: Exam papers, jury, prize, clean-up checklist. Apéro ordered [TODO: catering]; evaluation survey sent after the course.
- Resources: Conference room HPL F22 for lectures and dry lab. Apéro room [TODO: catering].

---

# Protocol index

<!-- file: protocols/README.md -->

## Protocols

← Back to the [course script](../README.md#readme)

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

One file per protocol, all on the same template (00_TEMPLATE.md): header table,
purpose, materials, before you start, procedure, controls, checkpoints, known failure
modes, output. Values the lab has not yet confirmed are marked `[TODO]`; things
the lab has a protocol for but has not run in the course format carry a
`> [!IMPORTANT] **To verify:**` callout. Where the lab has a validated SOP, the SOP wins and the
protocol names it (lab SOP number, version and date; the SOPs themselves are
internal documents). Figures live in `figures/`. Every incubation and centrifugation
you set or time is bold and boxed, like **`37 °C, 5% CO2, 16 h`**; the formatting
rules are at the top of the template.

Five core protocols (C) carry the course, in the order you meet them: cells,
polarization, phenotype, challenge, readout. X-files are optional extensions
(Section 5 of the script, Extensions). The S-file is for the staff.

**Core**

| ID | Title | Used in | Hands-on time | Wall-clock time | Resources |
|---|---|---|---|---|---|
| [C1](C1_j774_culture.md) | J774A.1 culture: thaw, split, seed | week 1 Friday (thaw the stock flask); Exp 1 and 3 plating; passaging | 45 min for the thaw, 45 min per split or seeding | the flask lives the whole course; a seeded plate is used the next morning | hood, incubator, centrifuge, counter, microscope |
| [C2](C2_polarization.md) | Polarization: the menu | Exp 1, Exp 3 | 30 min, at seeding | about 19 h, Tue to Wed | hood, incubator, vortex |
| [C3](C3_flow_cytometry.md) | Flow cytometry of polarized J774A.1 cells | Exp 1 (week 2), X02 | 2 h stain + 1 h acquisition | half day | hood, cooled plate centrifuge, heating block, cytometer slot, FlowJo trial licence |
| [C4](C4_prr_challenge.md) | Danger-signal challenge: PAMPs, DAMPs, inhibitors | Exp 3 (week 3 Wed) | 45 min + 45 min harvest | 16 h overnight (default) or 6 h | hood, incubator, plate centrifuge, −20 °C, −80 °C |
| [C5](C5_elisa.md) | ELISA IL-6 (default) or TNF | Exp 3 (week 3 Thu) | 3–4 h + coating the day before | 2 days | plate reader (450 nm), multichannel pipette |

**Extensions**

| ID | Title | Used in | Hands-on time | Wall-clock time | Resources |
|---|---|---|---|---|---|
| [X01](X01_qpcr.md) | RNA isolation and qPCR | Extension | 1 h + 1.5 days | 6 h arm, then 2 days | hood, −80 °C, RNA bench, NanoDrop, thermal cycler, LightCycler 480 II |
| [X02](X02_peritoneal_cells_flow.md) | Peritoneal cells on the shared flow panel | Extension | 30 min + staining | half day, with cytometer slot | surplus peritoneal cell suspension provided by staff, ice, cooled centrifuge, cytometer slot |
| [X03](X03_tissue_sections_ihc.md) | F4/80 IHC on tissue sections | Extension | 1 h + 2 × 3 h | about 5 days | surplus fixed tissue or blocks provided by staff, histology facility (paraffin), pressure cooker, histology bench, slide scanner |
| [X04](X04_griess.md) | Griess assay | Extension, on the Exp 3 supernatants | 1 h | 1 h | plate reader |
| [X05](X05_mtt.md) | MTT assay: metabolic activity as a proxy for cell number | Extension | 40 min + 20 min per read day | 3.5 h per read, same day | hood, incubator, plate reader (560 or 570 nm plus reference), multichannel pipette |

**Staff**

| ID | Title | Used in | Hands-on time | Wall-clock time | Resources |
|---|---|---|---|---|---|
| [S01](S01_j774_freeze.md) | J774A.1: backup vials and the stock over the break | Thu of week 2, Easter break | 45 min + 20 min per split | overnight at −80 °C, then −140 °C | hood, centrifuge, freezing container, −80 °C, −140 °C |

### Dependencies in time

- C1: the group's stock flask is thawed on Friday of week 1 and lives until the
  end of the course; the staff carry it over the weekend and the break (S01).
- Exp 1 (week 2): C1 plates on Tuesday 13:00 with the polarizer in the suspension
  (C2); C3 harvests, stains and fixes on Wednesday, acquires on Thursday morning.
- Exp 3 (week 3): C1 plates on Tuesday 13:00 with the polarizer (C2); C4
  challenges on Wednesday 09:00, overnight (default) or 6 h; C5 plates are coated
  on Wednesday 15:30 and run on Thursday. X04 (extension) runs on the same
  supernatants.
- X02 needs a cytometer slot on the day the peritoneal cells are available; X03
  tissue must reach the facility in week 1. Both depend on surplus primary material
  from ongoing work in the lab; ask on the first afternoon.

### Plate formats

One seeding density, scaled by growth area (C1): 96-well plates (2 × 10^4 cells,
200 µL) for everything that ends in a supernatant assay, 6-well plates for flow
cytometry, 24-well plates for the RNA extension.

### Buffers (lab recipes)

| Buffer | Recipe | Notes |
|---|---|---|
| Complete medium (50 mL) | 44.5 mL DMEM high glucose GlutaMAX (Gibco 31966021), 5 mL heat-inactivated FCS (Gibco A5256801), 0.5 mL penicillin-streptomycin (Gibco 15140122) | warm to 37 °C |
| FACS buffer (500 mL) | 478 mL 1× PBS, 15 mL FCS, 2 mL 0.5 M EDTA, 5 mL 1 M HEPES | 3% FCS, 2 mM EDTA, 10 mM HEPES; the lab calls it MACS buffer |
| PBS 10× (1 L) | 80 g NaCl, 2 g KCl, 11.5 g Na2HPO4, 2 g KH2PO4, water to 800 mL, pH 7.2–7.4 with HCl, to 1 L | autoclave, 4 °C |
| EDTA 0.5 M (1 L) | 146.13 g EDTA in 800 mL water, pH 8 with NaOH, to 1 L | autoclave, 4 °C, 1 year |
| HEPES 1 M (1 L) | 238.3 g HEPES in 800 mL water, pH 8 with NaOH, to 1 L | autoclave, 4 °C, dark |
| ACK lysis buffer (1 L) | 8.29 g NH4Cl (155 mM), 1 g KHCO3 (10 mM), 200 µL 0.5 M EDTA (0.1 mM), water to 800 mL, pH 7.4, to 1 L | autoclave, room temperature |

---

# Core protocols

<!-- file: protocols/C1_experimental.md -->

## C1 experimental: seeding densities for J774A.1 in 6-well and 96-well plates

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

### Purpose

Find how many J774A.1 cells to seed per well so that the monolayer is confluent
24 h or 48 h later, in the two plate formats the course uses: the 6-well for flow
cytometry (C3) and the 96-well for the challenge and the ELISA (C4, C5). The current
densities in C1 step 14 come from RAW 264.7; this page calculates new ones for
J774A.1 from a growth model and tests three of them per format and time point.

| Exp | Question | Answers |
|---|---|---|
| E1 | Cells per well for a confluent 6-well and 96-well at 24 h and at 48 h; confluent density of J774A.1 in plates | C1 step 14 table and its "To verify" callout; C1 checkpoint "next morning after seeding" |
| E2 | Doubling time and lag of J774A.1 in plates, from the E1 counts | C1 step 13; T_d and L of the E1 formula |

### Materials

- One J774A.1 T75 flask at 70–80% confluence (C1)
- Complete medium, about 50 mL, and DPBS, warm (C1)
- Plates, tissue-culture treated: two 6-well, two 96-well flat-bottom. Note the
  brand: growth areas differ slightly between suppliers.
- Six 15 mL tubes (6-well) and six 1.5 mL tubes (96-well)
- Cell scrapers, trypan blue, Neubauer chamber or Countess III
- Optional: MTT reagents for the 96-well plates (X05)

### Before you start

- Label the 12 seeding tubes: format, time point, density (6-24-low ... 96-48-high).
- Label the plates on the lid and the side: "24 h" or "48 h", date.
- Outer ring of both 96-well plates: 200 µL DPBS.
- Plan the clock: seeded at 14:00, the plates are read at 14:00 on day 1 (24 h) and
  day 2 (48 h).

### E1 Seeding densities for 24 h and 48 h

#### Densities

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

#### Cell numbers and seeding tubes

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

#### Plate maps

![6-well: one plate per time point, columns low, mid, high, rows A and B duplicates](figures/C1exp_E1_6well.svg)

![96-well: one plate per time point, rows B to D low, mid, high in columns 2 to 4, medium-only wells in E2 to E4, DPBS outer ring](figures/C1exp_E1_96well.svg)

#### Day 0, 14:00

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

#### Day 1, 14:00 (24 h) and day 2, 14:00 (48 h)

Read only the plates of that time point; the others stay closed.

9. For each well: photograph one field at 10× in the centre and one near the edge,
   estimate the confluence by eye in 10% steps, note the medium colour and whether
   the monolayer is even.
10. 6-well: scrape each well in its own medium, pipette up and down 3 to 5 times,
    check under the microscope that the well is empty, and count twice with trypan
    blue. Record live and dead cells per well.
11. 96-well: the photographs are the read-out. The plate can then go into MTT
    (X05) as a cell-number proxy, with E2 to E4 as the blank.

#### Analysis

12. From the 6-well counts, per well: live cells per cm² (count / 9.5). The wells
    that are just confluent (90–100%) give N_conf, the confluent density of J774A.1
    in our hands. The doubling time and the lag come from the same counts (E2).
13. Choose per format and time point the lowest density that is confluent (at least
    90%, even from centre to edge) at the read, with a medium that has not turned
    yellow.
14. If none of the three fits, put the measured N_conf and T_d into the formula,
    recalculate, and repeat with the new mid value.

### E2 Doubling time from the E1 counts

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
   C1 step 13.

> [!NOTE]
> A negative lag means the cells grew faster on the first day than on the second:
> growth slowing towards confluence, even below the threshold. Trust the per-well
> values of the low densities more than the fit in that case.

### Controls

- Medium-only wells E2 to E4 on both 96-well plates: contamination check and MTT
  blank.
- Two counts per 6-well; recount if they differ by more than 20% (C1).

### Checkpoints

- After step 2: viability above 90%, mostly single cells (C1). Below that, note it;
  the densities will read low.
- At 4 h: cells attached in all densities. If not, check the medium temperature and
  the FCS lot (C1, known failure modes) before reading the rest.
- At 24 h: the centre and the edge photographs look alike. If the cells are piled in
  the centre, the plate was swirled; exclude that well.

### Known failure modes

- Low, mid and high look the same at 24 h: tubes not mixed before plating, or the
  master count was off. Look at the 4 h photographs first.
- All wells overgrown, or all sparse: N_conf, T_d or the lag is off by more than the
  √2 steps cover. Recalculate with the measured values (step 14).
- Outer wells of the 6-well denser or sparser than the centre: the plate was swirled
  or stood on an uneven shelf.
- Medium yellow at the read: overgrown or acidified; that density is out regardless
  of the confluence.

### Output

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

---

<!-- file: protocols/C1_j774_culture.md -->

## C1 J774A.1 culture: thaw, split, seed

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

| | |
|---|---|
| ID | C1 |
| Used in | Week 1 Friday (hands-on on the staff culture, then thaw your stock flask); Exp 1 and Exp 3 plating; passaging the stock |
| Hands-on time | 45 min for the thaw; 45 min per split or seeding |
| Wall-clock time | the flask lives until the end of the course; the staff carry it when you are away. A seeded plate is polarized at seeding (C2) and harvested or challenged the next morning |
| Resources | hood, incubator shelf (37 °C, 5% CO2), centrifuge, Neubauer chamber or Countess III, microscope |
| Depends on | Part A: the hands-on introduction of the same morning. Part B: the group's stock flask at 60–80% confluence |
| Lab SOP | Zindel lab 0203 "RAW 264.7 – adherent cells" (v1.0, 2025-12-01), and the lab's RAW 264.7 polarisation protocol (v1.0, 2025-12-08), seeding section; written for RAW 264.7 and applied to J774A.1 until the lab SOP is updated `[TODO: J774A.1 SOP]`. The SOP wins over this page. |

### Purpose

Bring one cryovial of J774A.1 cells (ATCC TIB-67) into culture as your group's stock flask for the
whole course (Part A), then keep it growing and seed plates from it at a defined
density (Part B). From this flask you plate the polarization experiment on Tuesday of
week 2 and the challenge experiment on Tuesday of week 3, with the polarizer already
in the seeding suspension (C2). The first time you scrape, count and split is on the 
Friday morning of week 1.

Splits are counted from the thaw as course passage 0; the absolute passage of the lab
stock should be noted and can vary slight, so the course passage count goes on the poster. 
The stock is tested for mycoplasma by the staff before the course.

**Who looks after the flask:** you, on course days; the staff over the
Easter break, weekends are to negotiated (split every two to three days, backup vials frozen before the break, S01). After the break, passaging your stock is a background task with your supervisor
at the next hood, on Tuesdays when you plate and once more on Thursday or Friday.

### Materials

- J774A.1 cryovial, one per group, from the staff stock `[TODO: mycoplasma test
  date]`
- Complete medium, 50 mL: 44.5 mL DMEM high glucose with GlutaMAX (Gibco 31966021),
  5 mL heat-inactivated FCS (Gibco A5256801), 0.5 mL penicillin-streptomycin
  (Gibco 15140122). Final 10% FCS, 1% P/S. Warm to 37 °C before use.
- DPBS without calcium and magnesium (Gibco 14190144), warm
- Cell scraper, one per flask
- T25 flask for the thaw, T75 for expansion
- Plates: 6-well or 12-well for flow cytometry (week 2), 96-well flat-bottom for the
  supernatants (week 3), 24-well for the RNA extension
- Trypan blue, Neubauer chamber or Countess III

### Before you start

- Seeding days: plate map drawn in the notebook before any cell is touched: which
  well gets which state and stimulus, triplicates, controls.
- Plates labelled on the lid and the side: group, date, content.
- Calculate the volumes needed for the target density before scraping.

### Procedure

#### Part A: thaw your stock flask (Friday 19 March, after the hands-on introduction)

1. Prepare a 15 mL tube with 10 mL warm complete medium.
2. Take the vial from the staff tank in a closed transport container. Spray it with
   70% ethanol before it goes into the hood.
3. Thaw by dilution, not in the water bath: add 1 mL warm complete medium to the
   frozen vial with a 1 mL pipette, take the medium that has thawed off the ice back
   into the 15 mL tube, and repeat until the vial is empty.

> [!WARNING]
> Work fast: viability drops with every minute the cells sit in DMSO.

4. Centrifuge **`300 × g, 5 min, room temperature`** to remove the DMSO. Aspirate the
   supernatant.
5. Resuspend the pellet in 5 mL warm complete medium. If the cells are sticky, break
   clumps with a 1 mL pipette until you have a single-cell suspension. Take 10 µL for
   the count.
6. Count with trypan blue. Record total cells, live cells and viability: this is
   course passage 0 in the notebook.
7. Transfer the suspension to a T25 flask and incubate at **`37 °C, 5% CO2`**.

> [!TIP]
> Distribute the cells by gently rocking the flask once before closing the
> incubator; do not swirl.

#### Part B: scrape, count, split, seed (every visit from then on)

8. Every visit starts at the microscope: morphology (round to spindle-shaped,
   adherent), density, debris, signs of contamination (turbidity, colour change,
   particles moving between cells). Record the confluence and photograph one field at
   10× for the notebook. The lab splits at about 80% confluence; change the medium
   whenever it turns yellow.
9. Aspirate the medium. Wash once gently with 5 mL warm DPBS and aspirate.
10. Add 3 mL (T25) or 10 mL (T75) fresh complete medium and scrape the whole surface
    with steady strokes, including the edges.

> [!NOTE]
> J774A.1 are passaged by scraping, not trypsin.

11. With a serological pipette, wash the walls of the flask with the medium so that
    every cell is in suspension, then pipette up and down 3–5 times to break clumps.
    Transfer to a 15 mL tube.
12. Count with trypan blue. Record total, live, viability.
13. Split: seed 1:3 to 1:5 of the suspension into a fresh flask (3 mL final in a T25,
    10 mL in a T75); move from the T25 to a T75 at the first split. Doubling time
    `[TODO: J774A.1 doubling time in our hands; RAW 264.7 doubled every 15–24 h]`. Record the split with the date and the course passage
    count, counted from the Friday thaw.
14. Seed for an experiment: centrifuge the needed cells **`300 × g, 5 min`**,
    resuspend in fresh medium at the working density and plate

    | Format | Cells per well | Volume per well | Use |
    |---|---|---|---|
    | 96-well | 2 × 10^4 | 200 µL | supernatant for ELISA (validated on RAW 264.7; to verify on J774A.1) |
    | 24-well | 1.2 × 10^5 | 500 µL | RNA arm, X01 |
    | 6-well | 6 × 10^5 | 2 mL | flow cytometry, C3 |


> [!IMPORTANT]
> **To verify:** all densities come from RAW 264.7 and are not yet tested on J774A.1; the 24- and 6-well densities are derived, not tested. Check in
> the first run that a 6-well seeded this way yields at least 1 × 10^6 cells per
> well 48 h later for C3.

> [!TIP]
> Rock the plate gently in a cross pattern to spread the cells. Do not swirl;
> swirling piles cells in the centre.

15. Incubate overnight **`37 °C, 5% CO2, about 19 h`**; the polarizer went in with
    the suspension (C2). Harvest (C3) or challenge (C4) the next morning.
16. Before the Easter break the staff freeze two or three backup vials from your
    flask (S01) and carry the flask through the break; after the break the splits
    are done by you again.

### Controls

- Medium-only flask or well, incubated alongside: detects contaminated medium.
- One well of medium without cells per plate: background for the assays and a
  contamination check.
- Count twice if the two counts of the same suspension differ by more than 20%.
- The lab's LPS ladder on this stock (C5, worked example): the stock responds.

### Checkpoints

- After the thaw: viability above 80%. Below that, note it, keep going, and ask for
  a second vial if the flask is empty on Tuesday morning.
- After scraping: mostly single cells under the microscope, viability above 90%.
- Tuesday of week 2, before plating: cells attached, spreading, 60 to 80% confluent.

> [!WARNING]
> Beyond 90% confluence, split first: macrophage lines change behaviour when overgrown.

- Next morning after seeding: an even monolayer, about 40–60% confluent in the
  96-well `[TODO: confirm expected confluence at stimulation in the first run]`.
  Uneven wells are noted in the plate map and excluded from triplicate statistics if
  they are outliers.

### Known failure modes

- Low viability after thaw: DMSO exposure too long or vial thawed too slowly. Thaw
  by dilution as in step 3, work faster.
- Cells not attaching: cold medium or an FCS lot problem. Check the medium
  temperature first.
- Clumps: scraped too hard or pipetted too little. Pipette more gently, more times.
- Edge effect in plates: evaporation in outer wells. Fill the outer wells of a
  96-well plate with 200 µL DPBS if the plate map allows it, or seed only inner
  wells.
- Density wrong next day: counting error or cells not spread. Check the photograph
  from the day before.
- Flask lost over a weekend or the break: the staff restart from a backup vial or
  the freezer stock; your plan does not change, the course passage count restarts
  and the notebook says so.

### Output

Thaw count and viability, the split log with course passage counts, one photograph
per visit; on seeding days the counts, volumes and the final plate map. The plate map
is the file every later analysis is joined to.

---

<!-- file: protocols/C2_experimental.md -->

## C2 experimental: validation runs on J774A.1 before the course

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

### Purpose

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

### Materials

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

### Before you start

- One experiment per page in the notebook: plate map, clock times, lot numbers,
  passage, and every deviation from this page.
- Vortex the LPS vial before use and between every dilution step; vortex the
  cytokine dilutions too, they stick to the plastic. Make all dilutions fresh on the
  day.
- Outer ring of every 96-well plate: 200 µL DPBS, cells in the inner 60 wells only.
- Coat the ELISA plate the afternoon before each harvest (C5).

### E3 LPS dose-response on J774A.1, ± polymyxin B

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

### E4 Polarizer panel ± LPS challenge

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

### E5 Vehicle tolerance, DMSO and ethanol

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

### E6 PAMP menu and TAK-242

Run when the C4 reagents have arrived. On M(-) cells, in the E3 format and timing,
triplicates, IL-6 at 16 h.

1. Stimuli at the C4 working concentrations: LPS 100 ng/mL, Pam3CSK4 1 µg/mL,
   poly(I:C) 10 µg/mL, R848 1 µg/mL, CpG 1826 1 µM, zymosan 10 µg/mL; vehicle.
2. TAK-242 1 µM or 0.1% DMSO, added **`1 h`** before LPS and Pam3CSK4.
3. Passes if each PAMP gives IL-6 above the vehicle, TAK-242 removes the LPS signal
   and leaves the Pam3CSK4 signal. A PAMP that gives nothing on J774A.1 comes off
   the C4 menu.

### Controls

- Medium-only wells on every 96-well plate, and on plate 3 of E5: contamination of
  medium or reagents.
- Vehicle wells (PBS for cytokines, medium for LPS, solvent for E5 and E6).
- M(-) + LPS (E3, E4, E6) and no solvent + LPS (E5): the positive control all
  comparisons use.
- qPCR: no-RT control per sample, no-template control per primer pair (X01).

### Checkpoints

- After detachment: single cells, viability above 90% (C1). Below that, note it.
- 19 h after seeding: even monolayer; the confluence is the number C1 asks for.
- E3, day 2: LPS 100 wells visibly activated before harvest; if not, ask before
  harvesting.

### Known failure modes

- Polymyxin B tubes no different from LPS: PMB added without the 30 min
  pre-incubation, or LPS dose above what 10 µg/mL neutralises.
- No polarizer effect: cytokine inactive (freeze-thawed aliquot, diluted in PBS
  without vortexing), or the 19 h polarization too short (see E4 callout).

### Output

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

### Open items with no bench experiment

Not answered by this page, listed so they are not forgotten: J774A.1 lab SOP;
mycoplasma test date of the stock (C1); suppliers and catalogue numbers of the
polarizers, PAMPs and LPS (C2, C4); TNF kit (C5); RNA kit and primer sequences
(X01); Griess reagent (X04); MTT reagents and the GloMax filters (X05); flow
titration times and facility slots (C3).

---

<!-- file: protocols/C2_polarization.md -->

## C2 Polarization of J774A.1: the menu

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

| | |
|---|---|
| ID | C2 |
| Used in | Exp 1 (week 2, polarize and characterize) and Exp 3 (week 3, polarize and challenge) |
| Hands-on time | 30 min to prepare the stimuli; the plating itself is C1 |
| Wall-clock time | about 19 h, Tuesday 14:00 to Wednesday 09:00, in both weeks |
| Resources | hood, incubator shelf, vortex |
| Depends on | the group's stock flask (C1) at 60 to 80% confluence, counted |
| Lab SOP | Zindel lab "RAW 264.7 polarisation" (v1.0, 2025-12-08): 96-well format, 100× stimulus stocks, master mixes; written for RAW 264.7 and applied to J774A.1 until the lab SOP is updated `[TODO: J774A.1 SOP]`. The SOP wins over this page. |

### Purpose

Give your cells one defined signal and ask whether it changes what they are (week 2,
read by flow cytometry, C3) and how they answer danger (week 3, read by ELISA after
the challenge of C4). Your group picks one polarizer from the menu below. The
polarizer goes into the seeding suspension: plate and polarize in one step on Tuesday
afternoon, harvest or challenge on Wednesday morning. LPS is not a polarizer in this
course; it is the technical positive control on every plate, beside the vehicle
control, so that a polarizer that does nothing can be told from a staining or cell
problem.

### The menu

| Polarizer | Working concentration | What it does (mostly shown in RAW 264.7) | Safe readout | Risk |
|---|---|---|---|---|
| IFNγ | 20 ng/mL | MHC-II and CD86 up, iNOS primed, TNF and IL-6 amplified with LPS. This is M(IFNγ) | flow (MHC-II, CD86) and ELISA | low |
| IL-10 | 20 ng/mL | TNF and IL-6 suppressed through STAT3 and SOCS3 | ELISA (suppression, week 3) | low; nothing to see by flow, by design |
| Dexamethasone | 100 nM | TNF, IL-6 and NO suppressed through the glucocorticoid receptor; the drug every patient on steroids gets | ELISA (suppression, week 3) | low; cheap and stable; needs a vehicle control |
| IL-4 | 20 ng/mL | Arg1, Chil3, Retnla and Mrc1 mRNA up, LPS response dampened. This is M(IL-4) | qPCR Arg1 (X01); ELISA (suppression) | medium: CD206 by flow is weak in this line, so C3 stains it intracellularly; intracellular Arg1 (C3) is the high-risk marker of the flow panel |
| PGE2 | 1 µM | IL-10 up and TNF down through cAMP | ELISA | medium; less canonical; vehicle control |
| ATRA, all-trans retinoic acid | 1 µM, from a DMSO stock, in the dark | In vivo the signal that induces GATA6 and the peritoneal macrophage identity; in vitro it dampens TNF and NO and helps IL-4 induce Arg1. Whether it induces Gata6 in a macrophage line is not known | qPCR Gata6, Arg1, Icam2 (X01) | high: the lab's wild card, outcome unknown; for a group that takes the qPCR extension |

The effects in the table were mostly described in RAW 264.7, the line this course was
first planned with; they are tested on J774A.1 before the course `[TODO: J774A.1 menu test]`.

What to expect in week 2, by flow: IFNγ shows, IL-4 shows weakly at best, ATRA is
unknown, and IL-10, dexamethasone and PGE2 show nothing by design, because their
readout is the suppressed cytokine response in week 3. "No change and good viability"
is the expected week 2 result for a dampener, not a reason to pivot.

> [!IMPORTANT]
> **To verify:** LPS is the only stimulus validated in the lab (100 ng/mL, 16 h, on
> the current stock, see C5). Every row above is a literature dose; working
> concentrations, suppliers and catalogue numbers `[TODO]`. A group that wants
> robust data takes IFNγ. Everything else extends the data for the next iteration of
> the course, and that is said on the poster.

### Materials

- Your polarizer `[TODO: supplier, catalogue number, stock concentration, aliquot
  storage; the lab has not used these yet]`. Recombinant mouse IFNγ, IL-4 and IL-10
  carrier-free, stocks at 100 µg/mL in PBS with 0.1% BSA, aliquoted at −80 °C; a
  carrier-free cytokine diluted without BSA sticks to the plastic. Dexamethasone and
  ATRA as 1 mM stocks in DMSO, PGE2 as 10 mM in ethanol; the vehicle control is the
  same solvent at the same final dilution (0.1%). For the cytokines, vehicle and M(-)
  are the same well.
- LPS, E. coli O111:B4, ultrapure, lab stock 2.5 mg/mL `[TODO: supplier and
  catalogue number of the lab's stock]`
- Complete medium, warm (recipe in C1); DPBS, warm
- 1.5 mL tubes for the 100× stocks, 5 mL or 15 mL tubes for the master mixes
- For the frozen samples: 1.5 mL tubes for the supernatants, RNase-free tubes,
  cold DPBS and RNA lysis buffer `[TODO: the lab's RNA SOP]` for the qPCR wells,
  a −80 °C box
- Vortex

### Before you start

- The plate map is drawn in the notebook before anything is pipetted. Week 2 (flow
  plate, 6- or 12-well): vehicle, M(pol), LPS control, one well each, and a second set
  for the FMOs and the unstained and live/dead controls of C3. Week 3 (96-well, C4): the six conditions of the
  challenge in triplicate plus the inhibitor wells.
- qPCR in week 2: add one 24-well per condition (vehicle, M(pol), LPS control) to
  the plate map, at 1.2 × 10^5 cells in 500 µL (C1). The 6-well goes to flow
  cytometry; a 96-well gives too little RNA for X01.
- Stimuli are added as 100× stocks to the seeding suspension, 1 part in 100, so
  every well gets the same volume of additive and no medium change is needed.
- Vortex the LPS vial before use and between every dilution step: LPS aggregates.
- Retinoic acid: keep the stock and the dilutions in the dark, make the 100× stock
  fresh on the day; serum contains retinoids, so M(-) is not retinoid-free.

### Procedure

1. LPS 100× stock. Dilute the lab stock stepwise in complete medium, as the lab SOP
   does:

   | Tube | From | Add | Result | 100× for |
   |---|---|---|---|---|
   | L1 | LPS stock (2.5 mg/mL) | 2 µL + 498 µL medium | 10,000 ng/mL | 100 ng/mL |
   | L2 | L1 | 50 µL + 450 µL medium | 1,000 ng/mL | 10 ng/mL |

   L1 is the tube used here and in C4; the full ladder (L3, L4) is for the
   dose-response extension.
2. Polarizer 100× stock in complete medium: IFNγ, IL-4 or IL-10 at 2 µg/mL (100× of
   20 ng/mL); dexamethasone at 10 µM; PGE2 at 100 µM; ATRA at 100 µM. Vehicle 100×:
   10% DMSO or ethanol in medium, for a final 0.1% `[TODO: check against the
   supplier's recommended range]`.
3. Seeding suspensions, one per condition: count the stock flask (C1, steps 1 to
   5), dilute to the working density of the plate format (C1, step 7), and add
   10 µL of 100× stock per mL of suspension (polarizer, LPS, or vehicle). Mix by
   inverting; do not vortex cells.
4. Plate according to the map (C1, step 7). Record the clock time: this is the start
   of the polarization.

> [!TIP]
> Rock the plate in a cross pattern; do not swirl.

5. Incubate overnight at **`37 °C, 5% CO2, about 19 h`**.
6. Wednesday 09:00, week 2: freeze the supernatant for the ELISA (step 7) and lyse
   the qPCR wells (step 8) first, then harvest for flow cytometry (C3). Week 3: the
   challenge goes onto the polarized cells (C4); the polarizer stays in the well.
   The supernatants and lysates after the challenge are frozen in C4 (steps 5 to 7).
7. Supernatant for the ELISA, week 2, from the 6-well of each condition before C3
   scrapes it: take 1 mL of the medium into a labelled 1.5 mL tube and centrifuge
   **`900 × g, 5 min`**. Transfer the cleared supernatant without touching the
   pellet into three tubes of about 300 µL: one per ELISA run, plus a reserve.
   Label: condition, "C2 wk2", date. Freeze at **`−80 °C`** until the ELISA (C5);
   −20 °C is fine for a few days. One freeze-thaw at most.
8. Cells for qPCR, week 2, from the extra 24-well of each condition (see Before you
   start): aspirate the medium, wash once with 500 µL cold DPBS, add RNA lysis
   buffer `[TODO: kit and volume per well, the lab's RNA SOP]`, pipette up and down
   over the whole well, and transfer the lysate to a labelled RNase-free tube.
   Freeze at **`−80 °C`**; the RNA is isolated later (X01, from step 2). Record the
   box position of every tube.

> [!WARNING]
> Lyse before you freeze. Cells frozen without lysis buffer, as a pellet or in the
> well, lose their RNA as they thaw. Work one condition at a time: a washed well
> left without liquid dries out within minutes.

> [!TIP]
> For the ELISA, thaw the supernatants on ice, mix, and centrifuge
> **`900 × g, 5 min`** again before loading: freezing precipitates debris that
> sticks to the ELISA plate. Expect little IL-6 without a challenge: only the LPS
> control should be clearly positive (see C2 experimental, E4).

### Controls

- M(-) or vehicle is the reference for every comparison.
- LPS control: must show CD86 and scatter up by flow (week 2) and cytokine in the
  supernatant (week 3); if it does not, the reagent, the cells or the staining is the
  problem, not your polarizer.
- Endotoxin tolerance: a cell that has already seen LPS answers the next LPS weakly;
  that is why LPS stays out of the polarization and why the LPS control wells are
  never challenged again.

### Checkpoints

- Wednesday 09:00: LPS wells look activated, cells spread and often larger; IFNγ
  wells spread; dexamethasone and IL-10 wells look like M(-) or calmer. If every
  condition looks identical, check the stock dilutions before you blame the biology.

### Known failure modes

- No difference between conditions: cytokine inactive (freeze-thawed aliquot,
  carrier-free protein diluted without BSA, wrong dilution) or the flask overgrown
  before plating. Check the photograph from the morning of the plating day.
- Suppression everywhere, including M(-): vehicle above 0.1%.
- LPS wells inconsistent: LPS not vortexed, aggregates pipetted unevenly.
- Cells not attached by Wednesday: plated too cold, or the suspension sat too long
  before plating.

### Output

Plate map with the plating time, lot numbers and dilution tubes of the stimuli, the
photograph of each condition on Wednesday morning, and the freezer positions of the
supernatants and lysates.

---

<!-- file: protocols/C3_flow_cytometry.md -->

## C3 Flow cytometry of polarized J774A.1

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

| | |
|---|---|
| ID | C3 |
| Used in | Exp 1 (core: polarized J774A.1 cells on the minimal panel, week 2); X02 (extension: peritoneal cells on the full panel, listed in X02) |
| Hands-on time | 3 h staining including fixation and permeabilization, 1 h acquisition |
| Wall-clock time | half a day; fixed samples can be acquired the next day |
| Resources | hood, cooled centrifuge with plate rotor, heating block, BD FACSymphony A5 SE slot reserved by the facility (Thu 25 March), FlowJo trial licence on your laptop |
| Depends on | C2 unchallenged 6-well per state, 24 h after polarization |
| Lab SOP | Zindel lab "Flow cytometry" (v2.0, 2026-02-16) and "Flow cytometry antibody titration" (v1.0, 2025-08-22); panels in the lab's panel workbook (macrophage polarization panels, version 18.11.2026). The SOP wins over this page. |

### Purpose

Phenotype your group's polarization in week 2: the vehicle control, M(polarizer)
and the LPS control, harvested on Wednesday morning after about 19 h, stained and
fixed the same day, acquired on Thursday morning and gated in the FlowJo session on
Thursday afternoon. The LPS control must show CD86 and scatter up and the vehicle
control must not; only then does the polarizer's result count. Flow on challenged
cells (week 3) is an extension and needs a slot from the facility's regular booking
calendar.

The core runs a **minimal panel** of five colours on J774A.1 cells: a pure
macrophage line needs no lineage markers. Primary peritoneal cells in the extension
X02 run a sixteen-colour full panel, listed there; it carries these five colours on
the same fluorochromes, so in vitro and tissue cells can be compared directly in the
same session.

### Materials

Click the panel to open it. Copy the table straight into Excel, or download both
course panels as one workbook: [flow_panels.xlsx](flow_panels.xlsx). **lab** = in
the lab's stock, dilution from the lab's panel workbook (titrated with 1 × 10^6
cells in 50 µL); **order** = to order and titrate before the course. Detectors are
for the BD FACSymphony A5 SE.

<!-- The panel tables in C3 and X02 are the source. After editing them, rebuild the
     workbook: python3 stuff/tools/panels/flow_panels_xlsx.py
     and the spectra: Rscript code/flow/panel_spectra.R -->

<details>
<summary><b>Minimal panel</b>: core, J774A.1, 5 colours + Fc block</summary>

Rows by laser: ⬛ UV 355 nm, 🟪 violet 405 nm, 🟦 blue 488 nm, 🟨 yellow-green 561 nm, 🟥 red 637 nm.

| Laser | Fluorochrome | Detector | Target | Purpose | Clone | Cat. no. | Compartment | Dilution | Status |
|---|---|---|---|---|---|---|---|---|---|
| 🟪 Violet 405 | BV421 | V450 | CD86 | M(IFNγ), LPS | GL-1 | BioLegend 105031 | surface | titrate | order |
| 🟪 Violet 405 | eFluor 506 | V510 | live/dead | exclude dead cells | n/a | Thermo 65-0866-18 | before fixation | 1:700 | lab |
| 🟪 Violet 405 | BV650 | V655 | CD206 (MMR) | M(IL-4) | C068C2 | BioLegend 141723 | intracellular | titrate | order |
| 🟨 YG 561 | PE-Cy7 | YG780 | Arginase 1 | M(IL-4) | A1exF5 | Thermo 25-3697-82 | intracellular | titrate | order |
| 🟥 Red 637 | AF700 | R730 | MHCII (I-A/I-E) | M(IFNγ) | M5/114 | Thermo 56-5321-82 | surface | 1:100 | lab |
| n/a | none | n/a | CD16/32 (Fc block) | block Fc receptors | n/a | BioLegend 101302 | surface | 1:100 | lab |

![Emission spectra of the minimal panel by laser](figures/C3_minimal_panel_spectra.png)

![Theoretical spillover matrix of the minimal panel](figures/C3_minimal_panel_spillover.png)

Spectra from [FPbase](https://www.fpbase.org) and filters of a published A5 SE
configuration, plotted by [code/flow/panel_spectra.R](../code/flow/panel_spectra.R).
The matrix is theoretical (no laser power, no voltages): it shows where to expect
spillover, BV421 into the live/dead detector here. The matrix you compensate with
comes from the single stains of the day.

</details>

<details>
<summary>Proposed main panel, 7 colours (proposal, not yet the course panel)</summary>

> [!NOTE]
> **Proposal for the course lead to decide.** Compared with the minimal panel:
> CD86 moves to RB705, live/dead to Near-IR, iNOS (BUV737) and F4/80 (PE) are new.
> RB705 and Near-IR would share detectors with Ly-6C PerCP-Cy5.5 and CD11b APC-Cy7
> in the X02 full panel. Dilutions and detectors `[TODO]`; compensation on beads
> `[TODO]`; Ly-6C open; no Fc block listed yet.

| Fluorochrome | Target | Clone | Isotype | Cat. no. | Compartment | Antigen density | Pack | Cost, small pack | Cost, large pack | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| LIVE/DEAD Fixable Near-IR | live/dead | n/a | n/a | BioLegend 423105 `[TODO: check supplier and cat. no.]` | invasive | | 100 tests | 72 | 72 | order |
| BUV737 | iNOS | CXNFT | rat IgG2a, κ | Thermo 367-5920-82 | cytoplasm | | 100 µg | 283 | 283 | order |
| RB705 | CD86 | GL1 | rat LOU/M IgG2a, κ | BD 570689 | cell membrane | | 25 µg / 100 µg | 163 | 441 | order |
| BV650 | CD206 (MMR) | C068C2 | rat IgG2a, κ | BioLegend 141723 | endosome and cell membrane | 2 | 50 µg | 243 | 243 | order |
| PE | F4/80 | BM8 | rat IgG2a, κ | BioLegend 123110 | surface | | | 0 | 0 | lab |
| PE-Cy7 | Arginase 1 | A1exF5 | rat IgG2a, κ | Thermo 25-3697-82 | cytoplasm | 3 | 25 µg / 100 µg | 156.31 | 444 | order |
| AF700 | MHCII (I-A/I-E) | M5/114 | rat IgG2b, κ | BioLegend 56-5321-82 `[TODO: check supplier]` | surface | 2 | | 0 | 0 | lab |
| | **Total** | | | | | | | **917.31** | **1483** | |

Costs `[TODO: currency]`; antigen density as given in the proposal `[TODO: scale]`.

</details>

> [!IMPORTANT]
> **To verify:** check every detector name against the facility's configuration of
> the A5 SE. A published A5 SE configuration (Cornell BRC, used for the shaded
> filter bands in the figure) has no V655; BV650 is read in V660 (660/30) there.
> Titrate CD86, CD206 and Arg1 before the course by stain index on a
> positive and a negative population (CD206 and Arg1 after fixation and
> permeabilization); the vendor suggests 0.5 µg per test for Arg1. CD86 GL-1 and
> CD206 C068C2 have been used on J774A.1 by flow (J Neuroinflammation 2020,
> doi:10.1186/s12974-020-01860-y); for Arg1 A1exF5 no J774A.1 flow data were found,
> so the IL-4 control decides. Pack sizes: CD86 105031 (125 µL) or 105032 (50 µg);
> Arg1 25-3697-82 (100 µg) or 25-3697-80 (25 µg).

Reagents:

- FACS buffer (the lab calls it "MACS buffer"), 500 mL: 478 mL PBS, 15 mL FCS
  (3%), 2 mL 0.5 M EDTA (2 mM), 5 mL 1 M HEPES (10 mM). Buffer recipes are in the
  protocol index.
- UltraComp eBeads compensation beads (Thermo 01-2222-42)
- eBioscience Foxp3 / Transcription Factor Staining Buffer Set (Thermo 00-5523-00)
  for fixation and permeabilization before the CD206 and Arg1 stain
- 96-well V-bottom plate (Faust 6091901), flow tubes with cell-strainer cap
- Trypan blue (Sigma T8154), Neubauer chamber or Countess III with slides (Thermo
  C10228)

### Before you start

- Cytometer slot confirmed: Thursday 25 March, two batches of 1.5 h, two groups
  each. FlowJo session the same afternoon, on your own
  laptop with a FlowJo trial licence: request it as Florian Mair shows on Wednesday
  at 16:00, and install it that evening.
- Staining plan in the notebook: samples, unstained, live/dead control, single
  stains on beads, FMOs for CD86 and Arg1 (and for MHCII and CD206 if the wells
  allow).
- Cells harvested by scraping into cold FACS buffer and counted: at least
  0.5 × 10^6 cells per stain (the antibodies were titrated with 1 × 10^6).
- Work on ice or at 4 °C until fixation; heating block at 95 °C for the live/dead
  control.

### Procedure

Staining order: Fc block and live/dead, then the surface antibodies (CD86, MHCII),
then fixation and permeabilization, then the intracellular antibodies (CD206, Arg1).

1. Harvest the 6-well of each condition (vehicle, polarizer, LPS control) by
   scraping into cold FACS buffer.
   Count. Centrifuge **`300 × g, 5 min, 4 °C`**.
2. Resuspend each sample in 200 µL PBS and transfer to the V-bottom plate.
3. Live/dead control: take 100 µL of one sample into a tube, **`95 °C, 5 min`**, then
   **`on ice, 5 min`**, and add it back to the remaining 100 µL of live cells of that
   well. This well is stained with the viability dye only.
4. Wash all wells with 200 µL PBS; centrifuge **`300 × g, 5 min, 4 °C`**; flick the plate
   to discard the supernatant (the same wash from here on).
5. Viability dye plus Fc block, 50 µL per well in PBS, **`20 min, 4 °C, dark`**.
   Unstained well gets 50 µL PBS. Wash with PBS.

> [!NOTE]
> In PBS, not in buffer: serum quenches the dye.

6. Surface stain: CD86 and MHCII in FACS buffer, 50 µL per well,
   **`20 min, 4 °C, dark`**. Unstained and live/dead wells get buffer only. FMO wells
   get the mix minus one antibody.
7. Single stains for compensation on beads, in parallel: vortex the beads 30 s, one
   drop (about 30 µL) made up to 400 µL with buffer serves four wells of 100 µL;
   add 1 µL of one antibody per well, plus one well of beads without antibody.
   **`20 min, 4 °C, dark`**. The viability dye is compensated on the heat-killed
   live/dead well, not on beads.
8. Wash all wells twice with FACS buffer.
9. Fix and permeabilize with the Foxp3 buffer set, following the kit insert:
   fixation/permeabilization working solution (1 part concentrate in 4 parts
   diluent), 100 µL per well, **`30 min, 4 °C, dark`**; wash twice with 1×
   permeabilization buffer. Put the PE-Cy7 (Arg1) single-stain beads through the
   same fixation and permeabilization.

> [!WARNING]
> PE-Cy7 is a tandem dye: fixation and light change its spillover. Compensate it
> with the same A1exF5 lot treated exactly like the samples, and keep everything
> dark from here on.

10. Intracellular stain: CD206 and Arg1 in permeabilization buffer, 50 µL per well,
    **`30 min, 4 °C, dark`** `[TODO: times from the kit insert; confirm at titration]`.
    FMO wells get the mix minus one antibody. Wash twice with permeabilization
    buffer.

> [!NOTE]
> CD206 is stained after permeabilization on purpose: surface levels on mouse
> macrophages are low, and the intracellular stain catches the surface and the
> intracellular pool together.

11. Resuspend in 200 µL FACS buffer and filter through the strainer cap into flow
    tubes. Keep on ice in the dark; fixed samples can be acquired the next day.
12. Acquire on the A5 SE with the compensation controls recorded in the same
    session. Record at least 10,000 live single cells per sample
    `[TODO: confirm with the facility]`.
13. Export FCS files named with group, date, sample.

### Controls

- Unstimulated vs IL-4 (Arg1 and CD206 up) vs LPS/IFN-γ (CD86 and MHCII up).
- Unstained and single-stain beads for compensation; the PE-Cy7 beads fixed and
  permeabilized like the samples; the heat-killed live/dead well for the viability
  gate.
- FMO for CD86 and Arg1: the markers that carry the result. FMO for MHCII and
  CD206 if the wells allow; FMOs for the intracellular markers are permeabilized
  like the samples.
- M(-) as the reference state.

### Checkpoints

- Viability above 80% in the vehicle well; the LPS control may be lower.
- LPS control: CD86 up, FSC and SSC up, compared with the vehicle well. If not, the
  staining or the cells failed and the polarizer is not judged on this run.
- MHCII and CD86 higher in M(IFNγ) than M(-), CD206 higher in M(IL-4): if neither
  moves, check the stimulation before the staining.
- Arg1 shows at most a small shift in M(IL-4): the induction is reliable at the
  mRNA level and modest as protein, and J774A.1 still has to show it. The FMO
  decides whether it is real. No shift is a result, not a failure.

### Known failure modes

- The cells clump after scraping: the EDTA in the buffer helps; filter through the
  strainer cap and pipette gently.
- Autofluorescence in activated cells: use the FMOs, not the unstained control, to
  set gates.
- Dim viability stain: dye diluted in buffer instead of PBS.
- BV421 (CD86) spills into V510 (live/dead): minor, the live/dead separation
  tolerates it. No dye sits in the PE or AF488 detectors in the minimal panel, so
  the PE-Cy7 leak into PE and the blue autofluorescence of macrophages do not
  touch any marker.
- Surface signal drops after permeabilization: expected to a degree; set the CD86
  and MHCII gates on FMOs that went through the same fixation.
- Arg1 compensation off: the PE-Cy7 single stain was not fixed and permeabilized,
  or came from another lot.

### Output

FCS files, compensation matrix, staining plan. Gating in FlowJo, on your own laptop with a
FlowJo trial licence (Florian Mair shows how to request it on Wednesday 16:00); export
gated population statistics as CSV into the notebook. Do not try to gate in R.

---

<!-- file: protocols/C4_prr_challenge.md -->

## C4 Danger-signal challenge: PAMPs, DAMPs and inhibitors

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

| | |
|---|---|
| ID | C4 |
| Used in | Exp 3 (week 3, Wednesday), on the cells polarized the day before (C2) |
| Hands-on time | 45 min to challenge, 45 min to harvest |
| Wall-clock time | overnight, about 16 h (default, IL-6 readout) or 6 h (alternative, TNF readout) |
| Resources | hood, incubator shelf, plate centrifuge, −20 °C and −80 °C freezers |
| Depends on | the 96-well plate seeded with the polarizer on Tuesday (C1, C2); ELISA plates coated on Wednesday afternoon (C5) |
| Lab SOP | Zindel lab "RAW 264.7 polarisation" (v1.0, 2025-12-08), stimulation and harvesting sections; written for RAW 264.7 and applied to J774A.1 until the lab SOP is updated `[TODO: J774A.1 SOP]`. The SOP wins over this page. |

### Purpose

Test the pathway your group drew on the first afternoon: which ligand, which
receptor, and how you prove that it is this receptor and not something else in the
tube. Every group shares LPS on M(-) as the positive control; your group adds one
stimulus from the menu, optionally one inhibitor, and reads IL-6 (default) or TNF
(alternative) in the supernatant (C5). The cells go to the freezer as RNA or
protein lysate for the extensions; flow on challenged cells only if the group finds
a slot in the facility's regular booking calendar.

### The menu

PAMPs. All of these are known to work in RAW 264.7, which expresses TLR2, TLR3,
TLR4, TLR7, TLR9 and Dectin-1; on J774A.1 they are tested before the course
`[TODO: confirm each PAMP on J774A.1]`.

| Stimulus | Receptor | Working concentration | Note |
|---|---|---|---|
| LPS (E. coli O111:B4, ultrapure), lab stock; tube L1 from C2 | TLR4 | 100 ng/mL | validated in the lab; the control every group shares |
| Pam3CSK4 | TLR1/2 | 1 µg/mL | strong IL-6 and TNF; the control that must survive TAK-242 |
| Poly(I:C), high molecular weight | TLR3 | 10 µg/mL | strong IFN-β, modest TNF and IL-6; read IL-6 |
| R848 | TLR7 | 1 µg/mL | strong TNF and IL-6 |
| CpG ODN 1826 | TLR9 | 1 µM | strong TNF and IL-6 |
| Zymosan, depleted | Dectin-1 | 10 µg/mL | particulate; TNF and IL-6 moderate |
| Heat-killed bacteria (HKLM or HKEB) | TLR2 and others | 10^8 cells/mL | the whole-pathogen contrast; cheap and robust |

Not on the menu: flagellin, because macrophage lines such as RAW 264.7 express little TLR5, and MDP
alone, because NOD2 needs a TLR signal beside it.

DAMPs. The honest situation: most DAMPs speak through IL-1β, which needs priming and
is not on the ELISA, and recombinant DAMPs are often endotoxin-contaminated. One
option is in the core, the rest only with qPCR.

| Stimulus | Receptor | Working concentration | Note |
|---|---|---|---|
| Necrotic lysate of your own J774A.1 cells | TLR2, TLR4, RAGE and others | lysate of 10^6 cells/mL, three freeze-thaw cycles, cleared, 1:10 | the only DAMP whose signal needs no priming and carries no reagent risk; expect a small IL-6 and TNF signal; test it with polymyxin B |
| HMGB1, disulfide form, endotoxin-free | TLR4, RAGE | 1 µg/mL | extension with X01 only; small signal, redox-form dependent |
| ATP, MSU crystals, nigericin | P2X7, NLRP3 | 1 to 5 mM; 100 µg/mL; 10 µM | extension with X01 only; need LPS priming and read IL-1β |

Inhibitors. The part of your drawing that says "and this is how we know".

| Inhibitor | What it does | Working concentration | Use |
|---|---|---|---|
| TAK-242 (resatorvid) | blocks TLR4 signalling at the receptor | 1 µM, 1 h before the stimulus; vehicle 0.1% DMSO | proves TLR4: your stimulus loses its signal, Pam3CSK4 keeps it |
| Polymyxin B | binds lipid A and neutralises LPS itself | 10 µg/mL, mixed with the stimulus 30 min before adding | proves contamination: a "DAMP" or a lab-made reagent that loses its signal with polymyxin B was endotoxin |

Readout and timing, your choice:

| Option | Challenge | Harvest | Cytokine | Why |
|---|---|---|---|---|
| Default | Wednesday 09:00 | Thursday 09:00, about 16 h (the lab validated 17:00 to 09:00) | IL-6, kit in stock | IL-6 accumulates overnight; the validated condition |
| Alternative | Wednesday 09:00 | Wednesday 15:00, 6 h | TNF, kit pre-bought | TNF peaks at 4 to 6 h and decays overnight |

Another cytokine on request, if its kit arrives in time.

> [!IMPORTANT]
> **To verify:** only the LPS ladder has been run in the lab (100 ng/mL for 16 h
> gives about 300 pg/mL IL-6 from 2 × 10^4 cells in 200 µL, see C5). All other
> working concentrations are literature values; order PAMPs and inhibitors
> endotoxin-tested (InvivoGen or equivalent); suppliers and catalogue numbers
> `[TODO]`.

- Complete medium, warm
- 96-well V-bottom plate (Faust 6091901) for clearing the supernatants
- Labelled tubes or a sealed plate for the frozen aliquots; lysis buffer for RNA
  (X01) or protein, labelled tubes, −80 °C box

### Before you start

- The plate map, drawn on Tuesday with C2: M(-), M(-) + LPS, M(pol), M(pol) + LPS,
  M(-) + your stimulus, M(pol) + your stimulus, in triplicate, plus the inhibitor
  wells (M(-) + your stimulus + inhibitor, M(-) + LPS + inhibitor, and the vehicle
  well the inhibitor needs). The LPS wells of the polarization control are not
  challenged again.
- Prepare the 100× stocks of the stimuli and inhibitors in complete medium as in
  C2 and one master mix per condition (7 µL of each 100× per 700 µL medium). Vortex
  LPS between steps.
- Necrotic lysate: scrape 10^6 of your own cells into 1 mL medium, freeze at −80 °C
  and thaw at 37 °C three times, centrifuge **`900 × g, 5 min`**, keep the supernatant
  on ice and use it the same day at 1:10.
- The ELISA plates are coated on Wednesday at 15:30 (C5), 30 min at the bench, so
  that they are ready on Thursday morning.

### Procedure

1. Wednesday 08:00 to 09:00 (self-study hour), TAK-242 wells only: add the 100×
   inhibitor or its vehicle and incubate **`1 h`**. Polymyxin B is mixed into the stimulus
   master mix **`30 min`** before step 2.
2. Wednesday 09:00: remove the medium from the polarized wells and add the condition
   mixes according to the plate map, 200 µL per 96-well. Record the clock time.

> [!NOTE]
> The polarizer is part of every mix of a M(pol) well, so the state is kept
> during the challenge.

3. Incubate at **`37 °C, 5% CO2`**: **`overnight`** to Thursday 09:00 (default) or
   **`6 h`** to 15:00 (alternative). Record the real time.
4. Photograph the wells before harvest; the morphology of challenged cells is part
   of the record.
5. Harvest: transfer 180 µL supernatant per well into a V-bottom 96-well plate in
   the same layout. Centrifuge the plate **`900 × g, 5 min`**, to remove cells and debris.
6. Transfer the cleared supernatant to a fresh plate or tubes without touching the
   pellet, in aliquots: one for the ELISA (C5, the same day or Thursday), the rest
   frozen at −20 °C as a reserve.

> [!WARNING]
> Avoid repeated freeze-thaw; one aliquot per assay.

7. Cells: wash once with DPBS, then lyse in the well, RNA lysis buffer for X01 or
   protein lysis buffer, and freeze at −80 °C, labelled by well.

### Controls

- Unstimulated M(-): baseline, and M(pol) alone: what polarization does by itself.
- LPS on M(-): the positive control every group shares; if it is negative, the
  reagent or the cells are the problem, not your stimulus.
- Medium-only well from C1: detects a contaminated reagent, which shows as cytokine
  in a well that never saw cells.
- Inhibitor vehicle: DMSO at 0.1% on LPS wells.
- Pam3CSK4 with TAK-242: TLR2 must survive the TLR4 inhibitor, or the inhibitor is
  toxic rather than specific.
- LPS with polymyxin B: proves that polymyxin B works before you trust it on your
  DAMP.

### Checkpoints

- The plate map and the pathway drawing are in the notebook before the first pipette
  is touched.
- At harvest: LPS wells are visibly activated. If not, do not harvest yet; ask.

### Known failure modes

- Flat response everywhere: LPS inactive (ultrapure LPS loses activity when stored
  diluted; make the 100× stocks fresh), or endotoxin contamination of the
  "unstimulated" medium making every well look stimulated. The medium-only control
  separates the two.
- Your stimulus works but polymyxin B kills it: it was endotoxin. That is a result,
  and the most common one in the DAMP literature.
- TAK-242 kills everything including Pam3CSK4: toxicity or vehicle; check the
  morphology before harvest.
- Triplicates far apart: uneven seeding (C1), aggregates, or pipetting order.
  Record the order.
- Debris in the ELISA: supernatant taken before or without the 900 × g spin.

### Output

Plate map with challenge and harvest times, tube or plate labels, freezer
positions of supernatants and lysates, and the photograph before harvest.

---

<!-- file: protocols/C5_elisa.md -->

## C5 ELISA for IL-6 or TNF

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

| | |
|---|---|
| ID | C5 |
| Used in | Exp 3 |
| Hands-on time | 3–4 h, with incubation waits, plus coating the day before |
| Wall-clock time | 2 days (coating overnight) |
| Resources | plate reader (450 nm; the lab uses a Promega GloMax Discover), multichannel pipette, plate washer or wash bottle, bench space |
| Depends on | C4 supernatants (overnight default, 6 h alternative); plates coated on Wednesday 15:30 |
| Lab SOP | Zindel lab "RAW 264.7 polarisation" (v1.0, 2025-12-08), harvesting section (written for RAW 264.7, applied to J774A.1), and the kit insert of the Invitrogen Mouse IL-6 Uncoated ELISA Kit (88-7064-88). The kit insert wins over this page. |

### Purpose

Quantify IL-6 or TNF in the challenge supernatants. Both are NF-κB outputs of the
TLR pathway and the main readout of whether polarization primes or suppresses the
response. Your group chooses one, and the choice is part of the plan:

- IL-6 accumulates over the night and is strongest in the overnight supernatant.
  It is the cytokine the lab validated (worked example below).
- TNF peaks 4 to 6 h after the stimulus; the overnight supernatant still contains
  it, but less. A group that picks TNF either accepts a decayed signal or adds a
  6 h arm (C2, step 6) and harvests it the same afternoon.

A group that wants robust data picks IL-6. The mouse IL-6 kit is in stock, the TNF kit
is pre-bought; another cytokine can be ordered if its kit arrives in time.

In the course rhythm the plates are coated on Wednesday at 15:30 of week 3 (30 min at
the bench, overnight at 4 °C), blocking and samples run on Thursday morning, the
3.5 h of incubations are used for the next steps and the dry lab, and detection and
read-out follow from 15:00.

### Materials

- Mouse IL-6 Uncoated ELISA Kit (Invitrogen 88-7064-88): capture and detection
  antibodies, standard, coating buffer, assay diluent, streptavidin-HRP, TMB, stop
  solution. Standard range 7.8 to 500 pg/mL.
- Mouse TNF ELISA kit `[TODO: the lab has run IL-6 only; choose the matching
  uncoated TNF kit of the same series]`
- High-binding 96-well ELISA plates (Nunc MaxiSorp or as the kit recommends)
- Supernatants from C4, cleared at 900 × g, or thawed aliquots on ice
- Complete medium for diluting samples where needed
- Plate reader at 450 nm. The kit recommends subtracting a 570 nm reading; the lab's
  GloMax Discover reads 450 nm without a reference filter, which worked for the
  example below.

### Before you start

- Kit insert read once completely. Coat the plate with capture antibody the day
  before (overnight at 4 °C), block it in the morning while C4 harvests.
- Plate map for the ELISA plate drawn in the notebook: standard curve in duplicate
  (7 points, 2-fold from 500 pg/mL, plus blank), samples in the layout of the
  culture plate, dilutions.
- Dilution: with the 96-well format of C4 (2 × 10^4 cells, 200 µL, 16 h) the neat
  supernatant of LPS-challenged M(-) lands inside the standard range (about
  300 pg/mL at 100 ng/mL LPS in the lab's hands). Run every sample neat on the
  first plate; add a 1:5 dilution in assay diluent for the M(IFNγ)-primed LPS wells,
  which may run higher. Use the dilution that lands in range for the rest.

### Procedure

1. Follow the kit insert step by step. In outline: coat 100 µL capture antibody
   per well **`4 °C, overnight`**; wash; block **`room temperature, 1 h`**; wash; add
   100 µL standard or sample per well, **`room temperature, 2 h`**; wash; detection
   antibody **`1 h`**; wash; streptavidin-HRP **`30 min`**; wash; TMB
   **`about 15 min, dark`**; stop solution. Washes are 3 to 5 times with the kit's
   wash buffer.

> [!WARNING]
> Do not let wells dry.

2. Standard curve: 2-fold series from 500 pg/mL in assay diluent, duplicate,
   7 points plus blank (0 pg/mL).
3. Samples at the dilutions from the plate map.
4. Read at 450 nm (with 570 nm reference if the reader has it) within the time the
   kit specifies after the stop solution.
5. Export the raw absorbance table, named with group, date, plate, analyte, and
   write a tidy CSV with one row per well (see the worked example for the columns).

### Controls

- Blank (0 pg/mL standard): background, subtracted from every well.
- LPS on M(-): the positive control shared by all groups.
- Medium-only well from C1 run as a sample: detects reagent contamination.

### Checkpoints

- The standard curve is monotonic and the top standard is below saturation of the
  reader (the lab's top standard reads about OD 2.9, close to the ceiling; do not
  extend the curve upward).
- At least one dilution of every sample falls inside the standard range; otherwise
  rerun that sample at another dilution.

### Known failure modes

- Samples above the top standard: dilute more.
- High blank: insufficient washing or contaminated diluent.
- Edge wells drifting: evaporation during incubation; cover the plate.
- Values at or below the lowest standard (unstimulated wells): a real result, not a
  failure. Report them as "below 7.8 pg/mL".

### Worked example: IL-6 after an LPS dose ladder

In September 2026 the lab stimulated RAW 264.7, the line the course was first
planned with `[TODO: repeat the ladder on J774A.1]` (2 × 10^4 cells per 96-well, 200 µL,
16 h) with vehicle or 0.1, 1, 10 and 100 ng/mL LPS in triplicate, cleared the
supernatants and ran the IL-6 kit above with a 500 to 7.8 pg/mL standard in
duplicate, read at 450 nm. The raw ODs are in
[`code/elisa/example_data/il6_lps_raw264_2026-09.csv`](../code/elisa/example_data/il6_lps_raw264_2026-09.csv)
and the analysis is [`code/elisa/elisa_standard_curve.R`](../code/elisa/elisa_standard_curve.R).

![IL-6 ELISA worked example: standard curve and IL-6 per LPS dose](figures/C5_il6_worked_example.png)

What you see: the curve is drawn far beyond the standards so that the whole S of the
four-parameter logistic fit is visible. The kit range, shaded, sits on the
lower limb, which is why it looks close to linear on this log axis; the inflection is
at about 630 pg/mL and the upper plateau at OD 6.6 is beyond what the reader can
measure, so a sample above the top standard cannot be back-calculated, only diluted. Vehicle and 0.1 ng/mL LPS are
below the lowest standard, 1 ng/mL gives about 30 pg/mL, 10 ng/mL about 140 pg/mL
and 100 ng/mL about 320 pg/mL, with triplicate wells within 15%. The 100 ng/mL
point is the LPS control of C4: a neat supernatant lands in the upper third of the
curve, which is where you want it.

Run it yourself: open the script in RStudio and press Source. For your own plate,
change the file name in the `input` line.

The script subtracts the blank, fits the standard curve (4PL), back-calculates every sample
with its dilution factor, marks wells outside the standard range, and writes
`elisa_results.csv`, `elisa_summary.csv` and the figure. Your CSV needs the columns `well`, `type`
(standard or sample), `condition`, `standard_pg_ml`, `replicate`, `od450` and
`dilution_factor`.

### Output

Raw export, the tidy CSV, the ELISA plate map, dilution factors per sample, and the
results files from the script. Concentrations are reported in pg/mL; where cell
numbers differ between wells, normalise per cell.

---

# Extension protocols

<!-- file: protocols/X01_qpcr.md -->

## X01 RNA isolation and qPCR (extension)

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

> Extension. Requires the 6 h lysate arm to be planned into Exp 3 at the challenge
> step, 24-well plates in C1, and the RNA, cDNA and qPCR reagents below. Ask your
> supervisor before week 3.

| | |
|---|---|
| ID | X01 |
| Used in | Extension |
| Hands-on time | 1 h at challenge (lysates), then about 1.5 days for RNA, cDNA and qPCR |
| Wall-clock time | 6 h for the lysate arm, then 2 days |
| Resources | hood, −80 °C freezer, RNA bench with PCR hood, NanoDrop, thermal cycler, Roche LightCycler 480 II |
| Depends on | C2 and C4; extra 24-well plate in the C4 plate map |
| Lab SOP | Zindel lab 032 "Nanodrop" (v1.0, 2025-08-11), 033 "Reverse transcription" (iScript version, v1.0, 2025-08-11), 034 "SYBR Green real-time PCR" and 034 "TaqMan real-time PCR" (v1.2, 2025-10-09). The SOP wins over this page. |

### Purpose

Measure transcripts of outputs, receptors and transcription factors in the
polarized and challenged states, to ask whether polarization changes the receptor,
the output, or both.

### Materials

- Lysis buffer and RNA isolation kit `[TODO: the lab's RNA extraction SOP is not
  in the protocol collection; name the kit]`
- NanoDrop, 1.2 µL per measurement, ultrapure water for the blank
- cDNA: iScript cDNA Synthesis Kit (Bio-Rad 1708890); RNase-free tubes, thermal
  cycler. (The lab also has an Omniscript protocol with random primers; iScript is
  the simpler one for the course.)
- qPCR, SYBR chemistry: SYBR Green master mix `[TODO: the lab's SYBR product]`,
  primers ordered from Microsynth (0.04 µmol, desalted, dried), 384-well plate
  (Axygen for LightCycler 480, Merck AXYPCR384LC480WNF) or 96-well, sealing foil
  (Sarstedt 95.1999), ultrapure water (Thermo 10977035)
- qPCR, probe chemistry (alternative): FastStart Universal Probe Master with ROX
  (Merck 4913949001) and TaqMan assays; housekeeper eukaryotic 18S (Thermo 4352930E)
- Housekeepers the lab uses with SYBR: Gapdh and Rps29. Targets: outputs Il6, Tnf,
  Il1b, Nos2, Arg1, Retnla, Chil3, Mrc1; receptors Tlr4, Tlr2, Tlr9, Clec7a, Tlr7;
  transcription factors Irf5, Irf4, Socs1, Socs2 `[TODO: primer sequences from the
  literature, validated by melting curve]`
- RNase Zap (Invitrogen AM9780)

### Before you start

- Add a 6 h arm to the C4 plate map on a 24-well plate (1.2 × 10^5 cells per well,
  C1): the same states and conditions, in triplicate, harvested at 6 h instead of
  16 h.

> [!NOTE]
> A 96-well gives too little RNA for 500 ng per cDNA reaction.

- Clean the bench and the PCR hood with RNase Zap and ethanol; RNase-free tips.

### Procedure

1. At 6 h after challenge: aspirate the medium, lyse the cells directly in the well
   with lysis buffer, transfer to a tube, freeze at −80 °C.
2. Isolate RNA per kit. Measure on the NanoDrop: blank with 1.2 µL ultrapure
   water, clean the pedestals between samples, 1.2 µL sample. Accept A260/280 of
   1.8–2.0 (below 1.7 the sample is not used) and A260/230 of 2 or above.
3. cDNA with iScript, 10 µL per reaction on ice in the PCR hood: 2 µL 5× reaction
   mix, 0.5 µL reverse transcriptase, 500 ng RNA in at most 7.5 µL, RNase-free water
   to 10 µL. Cycler: **`5 min 25 °C, 20 min 46 °C, 1 min 95 °C, hold 4 °C`**. Store at
   −80 °C or use directly.
4. Dilute the cDNA 1:8 in ultrapure water.
5. Primer mix per gene: 10 µL forward (100 µM) + 10 µL reverse (100 µM) + 80 µL
   water.
6. qPCR plate on ice, SYBR, 384-well: 5 µL master mix + 0.5 µL primer mix + 0.5 µL
   water per well, then 4 µL diluted cDNA (96-well: 10 + 1 + 1 µL, then 8 µL cDNA).
   Technical duplicates or triplicates. Seal firmly, press the edges, centrifuge
   **`500 × g, 2 min`**.
7. LightCycler 480 II: new experiment from the lab's SYBR template, assign
   replicates and targets in the sample editor, run. Analysis: absolute
   quantification, second-derivative maximum, check that replicate curves overlap
   and drop a replicate whose Cp is clearly off; melting curve analysis, one peak
   per primer pair. Export the Cp table.
8. Each group runs the housekeepers, the output genes relevant to its axis, Nos2,
   Arg1, Tlr4 and the receptor of its axis.

### Controls

- No-RT control per sample.
- No-template control per primer pair.
- M(-) unstimulated as the ΔΔCt reference.

### Checkpoints

- RNA A260/280 about 2.0; housekeeper Cp values within 1 cycle across samples.
- One melting peak per primer pair; a second peak means primer dimers or an
  unspecific product, and the pair is not used.

### Known failure modes

- Housekeepers drift with stimulation: use the mean of both and report it.
- Late Cp for receptors in M(IL-4): may be real suppression; the no-RT control says
  whether the signal is genomic.
- Plate seal lifting at the edges: evaporation, outlier wells at the border.

### Output

Cp CSV, plate layout, ΔΔCt against M(-) unstimulated in the R template, plots by
state and stimulus, housekeepers named.

---

<!-- file: protocols/X02_peritoneal_cells_flow.md -->

## X02 Peritoneal cells on the shared flow panel (extension)

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

> Extension. Depends on primary material: we may be able to provide peritoneal
> lavage cells that are surplus from ongoing experimental work in the lab. Whether
> and when such a suspension is available is decided with your supervisor on the
> first afternoon; the cells arrive ready, on ice, as a suspension.

| | |
|---|---|
| ID | X02 |
| Used in | Extension |
| Hands-on time | 30 min receiving, counting and lysis, then staining as C3 |
| Wall-clock time | half a day, coordinated with a cytometer slot |
| Resources | ice, cooled centrifuge, counter, cytometer slot |
| Depends on | C3 staining procedure, the full panel below and a reserved cytometer slot; polarized J774A.1 cells ready on the same day; a surplus peritoneal cell suspension provided by staff |
| Lab SOP | Zindel lab "Flow cytometry" (v1.2) and "Flow cytometry antibody titration" for the staining; the SOP wins over this page. |

### Purpose

Run resident tissue macrophages, obtained without digestion, on the shared panel in
the same session as the polarized J774A.1 cells. The first result, before any
activation marker, is that no in vitro cell falls into the large-peritoneal-
macrophage gate.

### Materials

- FACS buffer, ice-cold: PBS, 3% FCS, 2 mM EDTA, 10 mM HEPES (recipe in the
  protocol index)
- 15 mL or 50 mL tubes, labelled, on ice
- ACK erythrocyte lysis buffer if the suspension is bloody (recipe in the protocol
  index)
- Counter, FACS reagents as in C3

Full panel: the five colours of the C3 minimal panel on the same fluorochromes,
plus lineage markers. Click to open; copy into Excel or download
[flow_panels.xlsx](flow_panels.xlsx). **lab** = in the lab's stock, dilution from
the lab's panel workbook; **order** = to order and titrate before the course.
Detectors are for the BD FACSymphony A5 SE.

<details>
<summary><b>Full panel</b>: primary peritoneal cells, 16 colours + Fc block</summary>

Rows by laser: ⬛ UV 355 nm, 🟪 violet 405 nm, 🟦 blue 488 nm, 🟨 yellow-green 561 nm, 🟥 red 637 nm.

| Laser | Fluorochrome | Detector | Target | Purpose | Clone | Cat. no. | Compartment | Dilution | Status |
|---|---|---|---|---|---|---|---|---|---|
| ⬛ UV 355 | BUV395 | UV379 | F4/80 | macrophages | T45-2342 | BD 565614 | surface | 1:150 | lab |
| ⬛ UV 355 | BUV496 | UV515 | CD45 | leukocytes | I3/2 | BD 752411 | surface | 1:300 | lab |
| ⬛ UV 355 | BUV563 | UV585 | CD11c | dendritic cells | N418 | BD 749040 | surface | 1:200 | lab |
| 🟪 Violet 405 | BV421 | V450 | CD86 | M(IFNγ), LPS | GL-1 | BioLegend 105031 | surface | titrate | order |
| 🟪 Violet 405 | eFluor 506 | V510 | live/dead | exclude dead cells | n/a | Thermo 65-0866-18 | before fixation | 1:700 | lab |
| 🟪 Violet 405 | BV605 | V585 | CD3 | T cells (exclude) | 17A2 | BioLegend 100237 | surface | 1:100 | lab |
| 🟪 Violet 405 | BV650 | V655 | CD206 (MMR) | M(IL-4) | C068C2 | BioLegend 141723 | intracellular | titrate | order |
| 🟪 Violet 405 | BV786 | V785 | CD117 (c-Kit) | mast cells (exclude) | ACK2 | BD 752699 | surface | 1:200 | lab |
| 🟦 Blue 488 | AF488 | B510 | Ly-6G | neutrophils (exclude) | 1A8 | BioLegend 127625 | surface | titrate | order |
| 🟦 Blue 488 | Spark Blue 550 | B537 | CD19 | B cells (exclude) | `[TODO]` | BioLegend 115566 | surface | 1:400 | lab |
| 🟦 Blue 488 | PerCP-Cy5.5 | B710 | Ly-6C | monocytes | HK1.4 | Thermo 45-5932-82 | surface | 1:200 | lab |
| 🟨 YG 561 | PE-Dazzle 594 | PE-Texas Red | CD170 (Siglec-F) | eosinophils (exclude) | S17007L | BioLegend 155529 | surface | 1:300 | lab |
| 🟨 YG 561 | PE-Cy7 | YG780 | Arginase 1 | M(IL-4) | A1exF5 | Thermo 25-3697-82 | intracellular | titrate | order |
| 🟥 Red 637 | AF700 | R730 | MHCII (I-A/I-E) | M(IFNγ); small peritoneal macrophages | M5/114 | Thermo 56-5321-82 | surface | 1:100 | lab |
| 🟥 Red 637 | APC-Cy7 | R780 | CD11b | myeloid cells | M1/70 | BioLegend 101226 | surface | 1:400 | lab |
| n/a | none | n/a | CD16/32 (Fc block) | block Fc receptors | n/a | BioLegend 101302 | surface | 1:100 | lab |

![Emission spectra of the full panel by laser](figures/X02_full_panel_spectra.png)

![Theoretical spillover matrix of the full panel](figures/X02_full_panel_spillover.png)

Spectra from [FPbase](https://www.fpbase.org) and filters of a published A5 SE
configuration, plotted by [code/flow/panel_spectra.R](../code/flow/panel_spectra.R).
The matrix is theoretical (no laser power, no voltages); the one you compensate with
comes from the single stains of the day. Read it for the hot spots: AF488 puts more
light into B537 (Spark Blue 550) than into its own B510, BV605 spills 62% into V660
(BV650, CD206), APC-Cy7 shows up in YG780 (PE-Cy7, Arg1), and eFluor 506 is excited
by the UV laser and lands in UV515 (BUV496, CD45).

Changes from the lab's earlier sheet: Ly-6G moves from PE-Cy7 to AF488 and from
clone RB6-8C5 (Gr-1, binds Ly-6G and Ly-6C) to the Ly-6G-specific 1A8, the better
partner for Ly-6C HK1.4; Arg1 takes PE-Cy7, CD86 BV421, CD206 BV650. The PE
detector stays empty.

</details>

> [!IMPORTANT]
> **To verify:** check every detector name against the facility's configuration of
> the A5 SE. The published A5 SE configuration used for the figure has no V585,
> V655 or "PE-Texas Red" detector: there BV605 goes to V615 (615/25) or V595,
> BV650 to V660 (660/30) and PE-Dazzle 594 to YG602 (602/40). Before Ly-6G is
> ordered, look hard at AF488 against Spark Blue 550: with B510 at 510/20 and B537
> at 537/32, more AF488 light falls into B537 than into its own detector
> (theoretical, see the spillover matrix above).
> They mark different cells and both serve as exclusion gates, so it can work, but
> a Ly-6G dye on another laser may be the cleaner choice. Titrate Ly-6G on cells with
> neutrophils (pack sizes 127625, 25 µg, or 127626, 100 µg); CD86, CD206 and Arg1
> are titrated for C3.

### Before you start

- Confirm with your supervisor that a surplus suspension is available on a day
  with a cytometer slot, and that your polarized J774A.1 cells are ready the same day.
- C3 staining plan extended with the peritoneal samples on the full panel, and one
  well of each polarized J774A.1 state stained with the full panel too, so the
  overlay has F4/80 and the lineage markers.
- Record what the staff tell you about the sample: source of the material, date,
  volume, any treatment it carries over from the experiment it came from.

### Procedure

1. Receive the suspension on ice.

> [!WARNING]
> Keep it cold from here on; peritoneal macrophages adhere to plastic within
> minutes at room temperature.

2. Centrifuge **`300 × g, 5 min, 4 °C`**. If the pellet is red, resuspend in 1 mL ACK
   buffer, **`room temperature, 2 min`**, top up with buffer and centrifuge again.
3. Resuspend in FACS buffer and count. Expect large peritoneal macrophages to be
   roughly a third of the cells in a healthy sample.
4. Stain with the full panel (below; procedure as in C3), surface first, then fixation, permeabilization
   and the intracellular CD206 and Arg1 stain, and acquire in the same session as
   the polarized J774A.1 cells.
5. Gate: live single CD45+ cells; remove T cells (CD3), B cells (CD19),
   neutrophils (Ly-6G), eosinophils (Siglec-F) and mast cells (CD117); then
   CD11b+ cells, F4/80 against MHCII for large (F4/80 high, MHCII low) and small
   (F4/80 low, MHCII high) peritoneal macrophages; Ly-6C marks monocytes and CD11c
   dendritic cells. Read CD86, CD206 and Arg1 on the macrophage gates, and overlay
   the polarized J774A.1 cells on the same gates.

> [!WARNING]
> Neutrophils express Arg1 too. Gate Ly-6G+ cells out before you read Arg1 on
> macrophages.

### Controls

- The lineage gates (CD3, CD19, Ly-6G, Siglec-F, CD117) remove non-macrophages;
  F4/80 against MHCII separates large and small peritoneal macrophages.
- Same single-stain and fluorescence-minus-one controls as C3; the peritoneal
  sample and the J774A.1 cells share the compensation.

### Checkpoints

- A clear F4/80 high, MHCII low population exists in the peritoneal sample before
  anything else is interpreted; if it is missing, note the sample history and ask.

### Known failure modes

- Low cell number: the suspension was small or lost cells on the way; stain what
  you have and reduce the panel rather than the cell number per tube.
- Bloody suspension: lyse the erythrocytes and note it.
- Ly-6G and CD19 smear into each other: AF488 and Spark Blue 550 overlap on the
  blue laser. They mark different cells, so both work as exclusion gates; check
  the single stains and the compensation before blaming the sample.
- AF700 (MHCII) and APC-Cy7 (CD11b) are both bright on macrophages and neighbours
  on the red laser: compensate with care, and set the F4/80 against MHCII gate on
  FMOs.
- Few large peritoneal macrophages: prior inflammation in the experiment the sample
  came from; record the sample history and treat the result as a finding.

### Output

Cell counts, sample metadata as provided by staff, FCS files, and the gated
statistics side by side with the J774A.1 samples.

---

<!-- file: protocols/X03_tissue_sections_ihc.md -->

## X03 F4/80 immunohistochemistry on tissue sections (extension)

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

> Extension. Depends on primary material: we may be able to provide fixed tissue or
> paraffin blocks that are surplus from ongoing experimental work in the lab. Plan
> with your supervisor on the first afternoon; processing, embedding and sectioning
> by the facility span several days, so the tissue has to be committed in week 1.

| | |
|---|---|
| ID | X03 |
| Used in | Extension |
| Hands-on time | 1 h sectioning, 2 × 3 h staining |
| Wall-clock time | about 5 days (processing and embedding by the facility, sectioning, two staining days) |
| Resources | fume hood, histology facility for processing, embedding and sectioning `[TODO: ETH facility and turnaround]`, pressure cooker, histology bench, slide scanner `[TODO: instrument]` |
| Depends on | surplus fixed tissue or paraffin blocks provided by staff |
| Lab SOP | Zindel lab 011 "IHC staining (Biotin ABC)" (v1.0, 2026-07-16) and 01 "HE staining" (v1.0, 2026-03-18); both paraffin protocols. The SOP wins over this page. |

### Purpose

Test the hypothesis that every tissue contains F4/80-positive macrophages, in the
tissue available to your group, by single-colour immunohistochemistry on paraffin
sections, with an H&E serial section for orientation.

### Materials

- Fixed tissue in 70% ethanol or paraffin blocks, as provided; cassettes
- Paraffin processing, embedding and 3.5 µm sections by the histology facility;
  coated slides
- Deparaffinisation and dehydration: xylene, 100%, 95% and 70% ethanol, distilled
  water
- Antigen retrieval: citrate buffer pH 6 (10× stock diluted to 1× in distilled
  water, 200 mL), pressure cooker
- TBS and TBS with Tween 20 (TBST)
- Protein block and antibody diluent: 3% goat serum, 0.5% casein, 0.025% Tween 20,
  0.1% sodium azide in TBS
- Primary antibody: rat anti-mouse F4/80 `[TODO: FFPE-compatible clone and
  dilution; the lab SOP does not fix the clone]`
- 3% hydrogen peroxide in TBS (17 mL 35% H2O2 to 200 mL)
- Biotinylated secondary anti-rat, 1:200 in diluent
- VECTASTAIN Elite ABC-HRP reagent, ready to use (AdipoGen VC-PK-7100)
- DAB enhanced liquid substrate (Sigma D3939), 1 drop (30 µL) per 1 mL buffer
- Mayer's haematoxylin, HCl-ethanol for differentiation, eosin for the H&E slide
- Eukitt mounting medium, coverslips

### Before you start

- Tissue chosen from what staff can provide; ask for a piece of spleen as the
  positive control whenever one is available.
- Record what the staff tell you about the sample: tissue, fixation date, and the
  experiment it came from.
- Slides labelled with pencil (solvent-proof).

> [!CAUTION]
> Formaldehyde and xylene handled in the fume hood.

### Procedure

1. The tissue arrives fixed. Transfer to 70% ethanol if it is not already, and hand
   the cassettes to the histology facility for processing, paraffin embedding and
   3.5 µm sections. Ask for serial sections: one for F4/80, one for the no-primary
   control, one for H&E. Blocks that arrive already embedded skip to sectioning.
2. Deparaffinise: 2 × xylene **`3 min`**, 2 × 100% ethanol **`5 min`**, 95% ethanol
   **`3 min`**, 70% ethanol **`3 min`**, distilled water **`5 min`**.
3. Antigen retrieval in 1× citrate buffer pH 6 in the pressure cooker,
   **`110 °C, 15 min`**; let cool **`25–30 min`**. Rinse in TBS **`4 min`**.
4. Block with protein blocking solution, **`30 min, room temperature`**.
5. Primary F4/80 in antibody diluent, **`4 °C, overnight`**. The no-primary section
   gets diluent only.
6. Day 2: rinse in cold TBST **`4 min`**. Quench endogenous peroxidase with 3% H2O2 in
   TBS, **`10 min`**. Rinse TBST **`4 min`**.
7. Biotinylated secondary 1:200 in diluent, **`1 h, room temperature`**. Rinse TBST
   **`4 min`**.
8. ABC-HRP reagent, **`30 min, room temperature`**. Rinse TBST **`4 min`**.
9. Develop with DAB, watching under the microscope until the positive control is
   brown and the no-primary section is still clean; rinse in distilled water.
10. Counterstain: Mayer's haematoxylin **`7 min`**, rinse in running tap water until
    clear, differentiate with 1–2 dips of HCl-ethanol, blue under running tap water
    **`10 min`**.
11. Dehydrate: 70% ethanol **`1 min`**, 2 × 95% **`1 min`**, 3 × 100% **`1 min`**,
    ethanol/xylene 1:1 **`1 min`**, 3 × xylene **`1 min`**. Mount with Eukitt.
12. H&E on the serial section per the lab SOP: haematoxylin as above, eosin
    **`1 min 15 s`**, 1–3 dips 70% ethanol, dehydrate, mount.
13. Image on the slide scanner. Submit the scan and a short legend to the atlas.

### Controls

- No-primary section: secondary, ABC and DAB background.
- Spleen, when available: positive control; red-pulp macrophages are bright.

### Checkpoints

- Positive control brown, no-primary section clean: the stain works and the tissue
  result can be read.

### Known failure modes

- Everything brown: endogenous peroxidase not quenched, or DAB developed too long.
- Nothing brown, positive control included: primary not FFPE-compatible or
  inactive, retrieval skipped, or wrong secondary species.
- Sections lifting off: retrieval too harsh or uncoated slides.

### Reading the result

F4/80 is bright on Kupffer cells, red-pulp macrophages and large peritoneal
macrophages, and dim on alveolar macrophages and lymph node sinus macrophages. A
weak result in lung or lymph node is a finding, not a failure, if the controls are
clean.

### Output

Scanned slides, the legend, and the atlas submission as a merge request; the
hypothesis and its outcome on the poster.

---

<!-- file: protocols/X04_griess.md -->

## X04 Griess assay (nitrite)

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

> [!IMPORTANT]
> **To verify:** the lab has no Griess SOP yet. This page is a literature protocol
> and has not been run on course samples.

| | |
|---|---|
| ID | X04 |
| Used in | Exp 3 (extension, on the C4 supernatants) |
| Hands-on time | 1 h |
| Wall-clock time | 1 h |
| Resources | plate reader (540 nm), multichannel pipette |
| Depends on | C4 supernatants (16 h arm) |
| Lab SOP | none yet `[TODO: write and validate a lab SOP, or adopt a commercial kit]` |

### Purpose

Measure nitrite, the stable product of nitric oxide, as the proxy for Nos2 activity.
Nitrite is expected to be highest in M(IFNγ+LPS) and in LPS-challenged M(IFNγ). The
assay is informative in mouse cells only.

### Materials

- Griess reagent A: 1% sulfanilamide in 5% phosphoric acid
- Griess reagent B: 0.1% N-(1-naphthyl)ethylenediamine dihydrochloride in water
  `[TODO: supplier, or a commercial Griess kit]`
- Sodium nitrite standard, 0–100 µM, 2-fold series prepared in complete culture
  medium (the same DMEM with phenol red and FCS as the samples)
- Clear flat-bottom 96-well plate
- Plate reader, 540 nm

### Before you start

- Plate map: standards in duplicate, samples in duplicate, medium blank.
- Use the 50 µL aliquot set aside at the C4 harvest (cleared at 900 × g), or thaw
  the reserve aliquot on ice and spin briefly.

### Procedure

1. Pipette 50 µL supernatant or standard per well.
2. Add 50 µL reagent A. Incubate **`room temperature, 10 min, dark`**.
3. Add 50 µL reagent B. Incubate **`room temperature, 10 min, dark`**.
4. Read absorbance at 540 nm within 30 min.
5. Export the raw table and write a tidy CSV as in C5.

### Controls

- Blank: complete medium without cells.
- Standard curve in the same medium as the samples; phenol red and FCS affect the
  background.

### Checkpoints

- Standards form a pink gradient visible by eye; the blank is pale.
- M(IFNγ+LPS) wells are visibly pinker than M(-) before the plate is read.

> [!IMPORTANT]
> **To verify:** with 2 × 10^4 cells in 200 µL for 16 h, nitrite may stay near the
> detection limit (about 1–2 µM). If the first run reads flat, the Griess arm
> needs the 24-well format or a longer challenge.

### Known failure modes

- Everything pink: nitrite in the medium or the water used for the reagent.
- Nothing pink: wrong wavelength, old reagent B (turns brown), too few cells, or the
  cells really made no nitric oxide, which M(-) and M(IL-4) should not.

### Output

Raw CSV and plate map. Concentrations in µM from the linear standard curve, in the
R template.

---

<!-- file: protocols/X05_mtt.md -->

## X05 MTT assay: metabolic activity as a proxy for cell number

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

| | |
|---|---|
| ID | X05 |
| Used in | Optional, extension: a growth curve of the stock, or a viability check on wells whose supernatant has been harvested. Not part of the core since the 2026-10-28 revision |
| Hands-on time | 20 min to seed, 40 min for the standard curve and the first read, 20 min per read after that |
| Wall-clock time | 3.5 h per read (3 h MTT, 15 min solubilisation, read), same day |
| Resources | hood, incubator shelf, plate reader with a 560 or 570 nm filter and a reference filter, multichannel pipette, orbital shaker (optional), microscope |
| Depends on | a counted live-cell suspension from C1 step 5 (thaw day) or C1 step 5 |
| Lab SOP | none yet `[TODO]`. This page is built from three published sources, listed at the end; the lab has not run an MTT assay in this format. |

### Purpose

A second, independent growth curve of J774A.1 next to the daily flask counts of
C1, and a standard curve that shows what the assay can and cannot resolve. MTT
(3-(4,5-dimethylthiazol-2-yl)-2,5-diphenyltetrazolium bromide) is a yellow,
water-soluble salt that living cells reduce to a purple, insoluble formazan; the
reduction is done by NAD(P)H-dependent oxidoreductases, largely outside the
mitochondria. Dissolve the formazan and the absorbance is proportional to the
number of metabolically active cells, as long as every cell reduces MTT at the
same rate. That condition is the whole lesson of this protocol: the assay counts
metabolic activity, not cells, and the two diverge whenever the metabolic state
changes, for example in freshly thawed cells, in overgrown wells or in polarized
macrophages. The doubling time from X05 is compared with the one from C1 counts;
where they differ, the notebook says which one is trusted and why.

### Materials

- MTT powder `[TODO: order; not in the lab's protocol collection as of 2026-10]`:
  Thermo M6494 (1 g) or Sigma M5655 (500 mg). Light sensitive.

> [!CAUTION]
> MTT is a suspected mutagen: gloves, weigh in a hood or with a mask, solid waste
> as chemical waste.

- MTT stock, 5 mg/mL in DPBS (12 mM): 50 mg MTT in 10 mL sterile DPBS, vortex until
  dissolved, filter through 0.22 µm, 1 mL aliquots in amber or foil-wrapped tubes,
  4 °C in the dark for up to 4 weeks (or −20 °C for longer). A stock that has
  turned blue or green is discarded. One aliquot serves 100 wells.
- Solubiliser, acid isopropanol: 0.04 M HCl in isopropanol. For 10 mL, 400 µL of
  1 M HCl into 9.6 mL isopropanol (or 33 µL of 37% HCl). Room temperature, closed
  bottle, flammable. 100 µL per well; 10 mL serves one plate.
  Alternative when the plate can wait until the next morning: SDS-HCl, 1 g SDS in
  10 mL 0.01 M HCl, 100 µL per well, 4 to 18 h at 37 °C (see Sources).
- Complete medium, warm (recipe in C1). Phenol-red-free DMEM for the MTT step is
  cleaner but not required with the acid solubiliser `[TODO: Gibco 21063029 if the
  lab stocks it]`.
- DPBS (Gibco 14190144) for the outer wells
- 96-well flat-bottom clear plate, reagent reservoir, multichannel pipette, foil
- Plate reader: the lab's Promega GloMax Discover. `[TODO: confirm the absorbance
  filters on the instrument; the textbook wavelength is 570 nm with a 630 nm
  reference. If the GloMax carries 560 and 750 nm, read 560 with 750 as reference
  and say so in the methods.]`

### Before you start

- Plate map drawn in the notebook (template below). Outer wells get 200 µL DPBS
  as an evaporation guard (C1, known failure modes).
- Live count of the suspension done (trypan blue), dilutions calculated so that
  every well receives 100 µL. The whole plate needs about 7 × 10^5 live cells, a
  quarter of a vial; the rest goes into the C1 flask.
- MTT stock and solubiliser at room temperature. Cold solubiliser does not dissolve
  the crystals.
- Plate reader booked at 12:30, 14:30 and 16:00 on the read days, with the filter
  pair tested on an empty plate once before Tuesday.

Plate map, 100 µL per well:

| Columns | Rows | Content | Read on |
|---|---|---|---|
| 1 and 12 | A to H | DPBS, 200 µL | never |
| 2, 3, 4 | A to H | standard curve, one column per replicate: A 8 × 10^4, B 4 × 10^4, C 2 × 10^4, D 1 × 10^4, E 5 × 10^3, F 2.5 × 10^3, G 1.25 × 10^3, H medium only | Wednesday, seeded 09:00, read 14:30 |
| 5, 6, 7 | B to D | 2.5 × 10^3 cells (low density) | Wed 09:00, Thu 09:00, Thu 12:30; one column per read |
| 5, 6, 7 | E to G | 1 × 10^4 cells (high density) | Wed 09:00, Thu 09:00, Thu 12:30; one column per read |
| 8, 9, 10 | B to D | medium only, blank for that read | with its cell column |
| 8, 9, 10 | E to G | 1 × 10^4 cells, spare set (repeat or microscope check) | as needed |
| 5 to 11 | A and H; column 11 B to G | DPBS, 200 µL | never |

The t = 0 point of the growth curve is the seeded cell number, taken from the C1
count on Tuesday. The standard curve, seeded on Wednesday morning from the counted
staff suspension, converts OD into cell number.

### Procedure

Tuesday 13:00 (growth-curve columns, from the C1 thaw suspension or the staff stock
flask)

1. Prepare the two growth-curve suspensions in complete medium: 2.5 × 10^4 cells/mL
   (1.2 mL) and 1 × 10^5 cells/mL (2.2 mL).
2. Fill the outer wells with 200 µL DPBS. Plate 100 µL per well into columns 5 to 7
   and medium only into columns 8 to 10 according to the map. Back into the
   incubator; nothing is read today.

> [!TIP]
> Rock the plate in a cross pattern; do not swirl.


Wednesday 09:00 (standard curve and read 1)

3. Prepare 2.6 mL of 8 × 10^5 live cells/mL from the counted staff suspension, then
   a 1:2 series in complete medium down to 1.25 × 10^4 cells/mL (seven tubes, 1.3 mL
   each is enough). Plate 100 µL per well into columns 2 to 4. Incubate
   **`37 °C, 5% CO2, 2 h`**, so that the cells attach
   `[TODO: confirm 2 h is enough for J774A.1 to attach; the source figure used 4 h]`.
4. Add 10 µL MTT stock straight into the medium: at 09:00 to every well of columns
   5 and 8 (read 1), at 11:00 to every well of columns 2 to 4, including the
   medium-only row. Tap the plate gently. Incubate **`37 °C, 3 h, dark`** (plate
   in the incubator is dark enough).
5. Look at a high-density well under the microscope: purple needle-shaped crystals
   in and around the cells, none in the medium-only wells.
6. Without removing the medium, add 100 µL acid isopropanol to each well that
   received MTT. Cover with foil and shake **`15 min`** on the orbital shaker, or
   pipette up and down ten times per well with the multichannel pipette. Check one
   well under the microscope: no crystals left, uniform purple.
7. Read within 1 h at 570 nm (or 560 nm) with the reference filter: 12:30 for read
   1, 14:30 for the standard curve. Export the raw file with the group, date and
   plate map name in the file name.

Thursday (reads 2 and 3)

8. Steps 4 to 7 on columns 6 and 9 at 09:00 (read 12:30) and on columns 7 and 10 at
   12:30 (read 16:00). Record the real clock times; the fit uses the hours since
   seeding, about 19, 43 and 47 h.
9. Before adding MTT, photograph one high-density and one low-density well at
   10×, and record the colour of the medium. Yellow medium in the high-density
   wells on Thursday is noted, not corrected.

Optional, Experiments 2 and 4 (viability after supernatant harvest)

10. After the supernatant has been taken off for ELISA and Griess (C4), add
    100 µL warm complete medium and 10 µL MTT stock to the emptied wells and
    continue from step 4. Blanks are medium-only wells of the same plate. Read
    the result as metabolic activity per well, not as a cell count. A trypan blue
    count of a scraped parallel well is the viability control.

> [!NOTE]
> IFNγ and LPS change macrophage metabolism, and nitric oxide inhibits
> mitochondrial respiration, so a lower OD in M(IFNγ+LPS) wells is expected even
> with no cell death.

### Controls

- Medium-only wells, with MTT and solubiliser, on every read day: the blank. A
  blank above 0.1 OD `[TODO: verify on the GloMax]` points to contaminated medium
  or a reducing compound.
- The day-0 standard curve: eight points in triplicate. It gives the OD per
  10^4 cells, the lowest density the assay distinguishes from blank, and the
  density at which the curve bends. Every later OD is converted to a cell number
  with this curve, and the conversion is only trusted inside its linear range.
- The C1 flask count of the same day: the independent readout. Two curves, two
  doubling times; both go on the poster.
- Known interferences, from the sources: reducing compounds (ascorbic acid,
  glutathione, dithiothreitol, coenzyme A, polyphenols) reduce MTT without cells;
  serum and phenol red raise the background, which the blank removes and the acid
  solubiliser reduces by turning phenol red yellow.

### Checkpoints

- After 3 h MTT: purple crystals in cell wells, none in blanks. Crystals nowhere:
  stock dead (discard if discoloured) or cells dead; check with trypan blue.
- After solubilisation: no crystals under the microscope, uniform colour. Top
  standard between OD 1 and 2. Above 2.5 the reader saturates: halve all densities
  in the next run and record it.
- Standard curve: linear fit with R² above 0.98 over the range used. If the top
  points fall below the line, cap the usable range there and say so in the legend.
- Thursday high-density wells: expected 3 to 9 × 10^4 cells per well at 43 to 47 h
  from a 15 to 24 h doubling time; if the OD is at the top of the standard curve,
  the low-density wells carry the doubling time.

### Known failure modes

- Crystals do not dissolve: solubiliser was cold, or too little mixing. Warm to
  room temperature, mix again, 15 min on the shaker.
- OD drifts between two reads of the same plate: isopropanol evaporates and the
  formazan precipitates. Read within 1 h, keep the foil on until the reader.
- High blank: medium contaminated with cells or bacteria, or a reducing compound.
  Fresh medium, sterile tips, a new MTT aliquot.
- Doubling time from MTT shorter than from the counts: per-cell MTT reduction
  rises as the thawed cells recover, which inflates the slope. Say so, and use the
  C1 counts for the number on the poster.
- Doubling time from MTT longer than from the counts: high-density wells left the
  linear range, or the medium turned acidic. Use the low-density wells only.
- Edge effect: unequal ODs across a replicate column with the outermost well off.
  The DPBS guard was skipped or the lid sat crooked. Note the well as excluded.

### Output

Raw reader exports (one file per read day, named group_date_X05), the plate map,
blank-subtracted ODs, the standard-curve fit (slope, intercept, R², linear range),
cell numbers per well, the plot of log cell number against time for both densities,
the doubling time with the formula, and the same plot next to the C1 counts
`[TODO: growth-curve template in code/]`. Every deviation from this page in the
notebook.

### Sources, and which value comes from where

This protocol was assembled from three documents on 2026-10-27, not from a lab SOP.

- **Mosmann 1983**, J Immunol Methods 65:55–63, the original assay: MTT 5 mg/mL in
  PBS, 10 µL per 100 µL well, 4 h at 37 °C, 100 µL acid isopropanol (0.04 M HCl
  in isopropanol) added to the well without removing the medium, mixed until the
  crystals dissolve, read within 1 h at 570 nm with a 630 nm reference; the acid
  turns phenol red yellow so that it does not interfere. Read via the citations in
  the Thermo manual below; the paper itself is `[TODO: add PDF to the lab's
  literature folder]`.
- **Thermo Fisher, CyQUANT MTT Cell Proliferation Assay Kit, MAN0019028 Rev. B.0,
  2021-09-02** (the former Vybrant kit; MTT powder M6494): 12 mM stock from 5 mg
  MTT in 1 mL PBS, stored at 4 °C for up to 4 weeks protected from light; 10 µL
  per 100 µL well; 4 h or overnight at 37 °C, 2 h above 10^5 cells per well;
  SDS-HCl (1 g SDS in 10 mL 0.01 M HCl), 100 µL per well, 4 to 18 h at 37 °C,
  longer incubations lower the sensitivity (Niks 1990); read at 570 nm; a rapid
  variant with 50 µL DMSO read at 540 nm; linearity up to about 10^6 Jurkat cells
  per well after 4 h attachment; seed 5,000 to 10,000 cells per well to reach
  optimal density in 48 to 72 h; strong recommendation against phenol red. Cites
  Mosmann 1983, Berridge and Tan 1993 and Liu et al. 1997 for the mechanism.
- **Abcam, MTT Cell Proliferation Assay Kit ab211091, protocol book v2d,
  2026-03-12** (the kit behind the Abcam protocol page): aspirate the medium, 50 µL
  serum-free medium plus 50 µL MTT reagent per well, 3 h at 37 °C, 150 µL MTT
  solvent, 15 min on an orbital shaker under foil, read at 590 nm; background
  wells with serum-free medium; warm solvent, never cold; serum and phenol red
  listed as interferences; a list of reducing compounds that give false signal;
  a discoloured reagent is discarded; 5,000 to 10,000 cells per well as seeding
  guidance. The kit's reagent and solvent compositions are not disclosed.

What was taken from where:

| Item in this page | Value | Source |
|---|---|---|
| MTT stock | 5 mg/mL in DPBS, 12 mM, filtered, 4 °C dark, 4 weeks | Mosmann; Thermo |
| MTT per well | 10 µL into 100 µL | Mosmann; Thermo |
| MTT incubation | 3 h | Abcam (Mosmann and Thermo use 4 h; 3 h fits the course day) |
| Solubiliser | 0.04 M HCl in isopropanol, 100 µL, medium not removed | Mosmann |
| Mixing | 15 min orbital shaker under foil, or pipetting | Abcam |
| Read | within 1 h, 570 nm, reference 630 nm | Mosmann (Abcam kit reads 590 nm) |
| Reader | GloMax Discover, filters to confirm | lab, C5 |
| Seeding guidance | 5,000 to 10,000 cells per well for 48 to 72 h | Abcam; Thermo |
| Course densities | 2.5 × 10^3 and 1 × 10^4 per well | this page: chosen so that the wells stay well below 3 × 10^5 at 48 h with a 15 to 24 h doubling time (lab SOP 0203) |
| Standard curve range | 1.25 × 10^3 to 8 × 10^4 per well | this page, inside the Thermo linearity statement |
| Attachment before day-0 MTT | 2 h | this page, to verify; Thermo figure used 4 h |
| Phenol red, serum | blanks; acid solvent; phenol-red-free optional | Mosmann; Thermo; Abcam |
| Interfering compounds | ascorbate, glutathione, DTT, coenzyme A, polyphenols | Abcam FAQ |
| Warm solvent | never cold | Abcam |
| Polarized cells caveat | metabolic state changes MTT reduction | Berridge and Tan 1993, Liu 1997, via Thermo; the NO and respiration point is textbook macrophage biology, see background section 5.4 |
| Complete medium, DPBS, plate, outer-well guard | lab recipes | C1 |

---

# Staff protocols

<!-- file: protocols/S01_j774_freeze.md -->

## S01 J774A.1: backup vials and the stock over the break (staff page)

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

| | |
|---|---|
| ID | S01 |
| Used in | Thursday of week 2 (freezing), Easter break (carrying the stock); students watch, the staff do it |
| Hands-on time | 45 min to freeze; 20 min per split over the break |
| Wall-clock time | overnight at −80 °C, then −140 °C |
| Resources | hood, centrifuge, slow-cooling box (Mr. Frosty), −80 °C freezer, −140 °C freezer slot |
| Depends on | the group's stock flask (C1) at 60 to 80% confluence |
| Lab SOP | Zindel lab 0203 "RAW 264.7 – adherent cells" (v1.0, 2025-12-01), freezing section; written for RAW 264.7 and applied to J774A.1 until the lab SOP is updated `[TODO: J774A.1 SOP]`. The SOP wins over this page. |

### Purpose

Make sure every group's stock survives the Easter break without the group. On the
Thursday before the break the staff freeze two or three backup vials from each stock
flask and then carry the flask through the break: a split every two to three days,
course passage count logged. If a flask is lost, it restarts from the backup vials
or from the freezer stock, and the group's plan does not change. Students are
welcome to watch the freezing; it is the one cell-culture step they do not have to
do themselves.

Freezing (Thursday of week 2, after the harvest)

1. Wash with DPBS, scrape into medium and count as in C1, steps 1 to 5. Transfer the
   suspension to a 50 mL tube.
2. Calculate the number of vials: the lab freezes 2 to 4 × 10^6 cells per mL, 1 mL
   per vial, two or three vials per group, the rest goes back into the flask.
3. Centrifuge **`300 × g, 5 min`**. Aspirate the medium completely.
4. Resuspend the pellet in cold FCS, 900 µL per vial.
5. Dispense 900 µL per cryovial, then add 100 µL DMSO to each vial (final 10%), close
   tightly and mix by inverting several times.

> [!WARNING]
> Work quickly; DMSO is toxic at room temperature within minutes.

6. Place the vials in the slow-cooling box and the box at **`−80 °C, overnight`**.
7. Next day (Friday 26 March): transfer to the −140 °C freezer and record the
   position.

> [!NOTE]
> Vials left at −80 °C for weeks lose viability to ice crystals.


Over the break

8. Split every flask at about 80% confluence (C1), 1:3 to 1:5, and log the course
   passage count. One T75 per group is enough for the week 3 plate; two if the
   group's week 4 plan needs cells.
9. On Tuesday 6 April the flasks are counted at 12:30 so that each group can plate at
   13:00.

Materials

- Heat-inactivated FCS (Gibco A5256801), cold; DMSO, cell-culture grade
  `[TODO: lab's DMSO product]`. The lab freezes in FCS with 10% DMSO, added to the
  tube last.
- Cryovials, labelled with an ethanol-proof label or lab pen: cell line, course
  passage count, date, group
- Slow-cooling box (Mr. Frosty) at room temperature, −80 °C freezer, −140 °C
  freezer for storage

### Controls

- One backup vial per group is thawed by the staff during the break only if the
  flask is lost; the viability after thaw is recorded for the group.

### Known failure modes

- Vials warm up during dispensing: DMSO toxicity, low viability on re-thaw. Keep
  the FCS cold and the box ready before step 5.
- Flask overgrown over a long weekend: split before, not after; the cells change
  behaviour when overgrown.

### Output

Freezer positions and the split log per group, in the staff notebook and copied to
the group branch after the break.

---

# Notebooks: the lab notebook rules

<!-- file: notebooks/README.md -->

## Notebooks

← Back to the [course script](../README.md#readme)

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

Your lab notebook lives here, one file per person, on your group's branch. On main
this folder holds only this page.

### The first commit, Friday of week 1

1. In RStudio, with the course project open and your group's branch selected in the
   Git pane: File, New File, Text File.
2. Write a few first notes: who you are, what your group plans to test.
3. Save it in this folder under a name you like, for example `notebooks/anna.md`.
4. In the Git pane tick the file, press Commit, write `hello world` as the message,
   press Commit, then Push.
5. Reload your branch on github.com: your file is there, with your name on the
   commit. That is the whole workflow; everything after this is the same four
   buttons.

### From then on

- Pull when you sit down, push when you get up, at least once a day.
- One file per person. Nobody edits someone else's notebook file, so there is
  nothing to merge. Shared text, such as the poster, has one owner at a time.
- Write what you did, when, with which protocol and which tube, and what you saw,
  including the things that went wrong. The history of this folder is half of the
  group grade (Section 6 of the script): the way there counts as much as the poster.
- Figures and scripts go next to the code, not in here; a notebook entry links to
  them by file name.
- If git refuses to do what you expect, do not guess: send the group name to Joel.
  The fix arrives as a commit that starts with `support:`.

---

# Background reading

<!-- file: background/README.md -->

## Background: macrophage biology

← Back to the [course script](../README.md#readme)

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

This is the background reading for the course, based on Immunology III (30 November
2026) and the tissue repair lectures. It adds the history of the ideas underlying this course. 

References and the datasets are in [reading_list.md](reading_list.md). The figures
are the lecture slides themselves, extracted to `figures/`; figures taken from the
published literature are cited on the slide and remain the property of their owners.
The figures are still those of the 1 December 2025 deck, and their captions give the
2025 slide number `[TODO: re-extract the figures from the 30 November 2026 PDF]`.

**The lecture slides.** The lectures given at ETH Zürich, as presented, for anyone
who wants to read further. None of them is a prerequisite: the course starts from
scratch, and this chapter condenses what the experiments need. The CC BY licence of
this repository covers the lecturer's own material only.

| File | Lecture |
|---|---|
| [01_ImmunologyIII_TissueMacrophages.pdf](slides/01_ImmunologyIII_TissueMacrophages.pdf) | Immunology III: tissue macrophages (30 November 2026). The slide numbers in the text of this chapter refer to this deck. `[TODO: replace the PDF, still the 2025 deck, with the 30 November 2026 export]` |
| [02_TissueRepair_Part1.pdf](slides/02_TissueRepair_Part1.pdf) | Tissue repair, part 1 |
| [03_TissueRepair_Part2.pdf](slides/03_TissueRepair_Part2.pdf) | Tissue repair, part 2 |
| [04_TissueRepair_Part3_GranulationTissue.pdf](slides/04_TissueRepair_Part3_GranulationTissue.pdf) | Tissue repair, part 3: granulation tissue |
| [05_TissueRepair_Part4_Remodelling.pdf](slides/05_TissueRepair_Part4_Remodelling.pdf) | Tissue repair, part 4: remodelling |

### 5.1 A cell with many names

From 1882 onwards Ilya Mechnikov described cells that eat: small eaters, which we now call
neutrophils, and large eaters, the macrophages. Aschoff grouped them with
endothelial and reticular cells into a reticulo-endothelial system. In the late 1960s
van Furth and colleagues replaced that with the mononuclear phagocyte system, built
on the premise that every tissue macrophage is a blood monocyte that has left the
circulation and settled. In 1973 Steinman added the dendritic cell as a third member
(slide 4).

![Figure 1: The historical concepts: Mechnikov's phagocytes, Aschoff's reticulo-endothelial system, van Furth's mononuclear phagocyte system and Steinman's dendritic cell](figures/immIII_slide03.png)

*Figure 1. The historical concepts: Mechnikov's phagocytes, Aschoff's reticulo-endothelial system, van Furth's mononuclear phagocyte system and Steinman's dendritic cell (Immunology III 2025, slide 3.)*

The monocyte premise held for forty years but with the availability of fate-mapping
experiments published between 2010 and 2013, the field showed that many tissue-resident
macrophages are seeded during embryonic development and maintain themselves by
local proliferation, with little or no input from blood monocytes in the steady state
(reviewed in [Ginhoux & Guilliams, 2016](https://doi.org/10.1016/j.immuni.2016.02.024)). The first split in
the family is therefore by origin: embryo-derived macrophages that seed a tissue
before birth and renew themselves there, next to monocyte-derived macrophages that
arrive from the blood, mostly when something is wrong.

A second thing had been clear for much longer: whatever their origin, macrophages
take many forms. A Kupffer cell is stretched along a liver sinusoid and fishes
bacteria out of the blood; a microglial cell is small and branched and prunes
synapses; an osteoclast is a fused giant with dozens of nuclei that dissolves bone;
an alveolar macrophage lives in surfactant and is full of it; a foam cell in an
atherosclerotic plaque is swollen with cholesterol; a large peritoneal macrophage
floats free in the abdominal fluid; and a macrophage that meets a cytokine or a
microbe in a dish changes its shape, its enzymes and its secretome within hours.
A system that sorts these cells was received with open arms.

The system that stuck came from Charles Mills in 2000. Macrophages from mouse strains
with a Th1-biased T cell response, such as C57BL/6, metabolise arginine through
inducible nitric oxide synthase (Nos2) to nitric oxide when stimulated with IFNγ or
LPS; macrophages from Th2-biased strains, such as BALB/c, metabolise the same arginine
through arginase to ornithine and polyamines. The difference persisted
in mice without T cells, so it belonged to the macrophages. He named the two
programmes M1 and M2 in deliberate analogy to the Th1 and Th2 helper T cells of
Mosmann and Coffman (1986) ([Mills et al., 2000](https://doi.org/10.4049/jimmunol.164.12.6166)), and the analogy soon carried
the cytokines with it: IFNγ, the Th1 cytokine, came to define M1, and IL-4 with IL-13,
the Th2 cytokines, M2. Two older terms were welded onto the new names: "classical
activation", from Mackaness's work on macrophages activated during infection in the
1960s, became M1, and "alternative activation", which Siamon Gordon's group had
described in 1992 for IL-4 inducing the mannose receptor CD206, became M2. Mantovani
and colleagues adopted M1/M2 for tumour-associated macrophages and in 2004 split M2
into the sub-types M2a, b and c (slide 21). One name, three parents, and the logic
flipped on the way: Mills described macrophages that differ before any signal
arrives, whereas M1 and M2 are now used for a macrophage responding to a cytokine. The scheme stuck because it fits in one sentence:
M1 kills, M2 heals. Depending on the disease, M2 were the good guys (wound healing,
resolution of inflammation) or the bad guys (tumours, fibrosis), and M1 the other
way round, so every field could use it.

***Spoiler alert: if you read on, the outcome of Experiment 2 will no longer
surprise you.*** M1/M2 turned out to be an oversimplification. The first cracks were
between species: human macrophages make little nitric oxide in culture, and several
mouse "M2" genes, such as Chil3 (Ym1) and Retnla (RELMα), are not expressed in humans
([Murray & Wynn, 2011](https://doi.org/10.1038/nri3073)). Then the methods caught
up. Flow cytometry with a dozen markers at once showed single cells carrying M1 and
M2 markers together; Xue and colleagues stimulated human macrophages with 29
different conditions and found not two states but a spectrum of modules ([Xue et al.,
2014](https://doi.org/10.1016/j.immuni.2014.01.006)); and single-cell RNA sequencing of injured, fibrotic, atherosclerotic, obese or
tumour-bearing tissue found states that co-express genes from both ends of the old
axis, among them the dataset of Experiment 2 (Sections 5.4 and 5.9). The two poles
exist in a dish because someone created them; a tissue did not read the textbook.

What replaced the labels is a nomenclature proposed by Guilliams and colleagues in
2014 and since widely adopted: a macrophage's name answers three questions, in
order, where it came from (ontogeny), where it lives (niche), and what it is doing
(function or programme). It is as good as any system, and in this course we stick to
it. The lecture draws it as three levels, origin, niche and programme (slide 9;
[Guilliams et al., 2014](https://doi.org/10.1038/nri3712)), with an analogy: a person's
background, the company they work for, and the job they do there (slide 8). The three
levels structure the rest of this chapter.

![Figure 2: The nomenclature decision tree for mononuclear phagocytes, first level by ontogeny](figures/immIII_slide05.png)

*Figure 2. The nomenclature decision tree for mononuclear phagocytes, adapted from Guilliams et al. 2014: the first level sorts by ontogeny, the second by tissue or niche, the third by function or programme (Immunology III 2025, slide 5.)*

Questions. Why did it take until 2012 to overturn the monocyte premise, when
macrophages had been studied for a century? What experiment would you design to
show that a tissue macrophage population does not come from monocytes? Why did
M1/M2 survive for a decade after the first data against it?

### 5.2 Level I: ontogeny

Macrophages arise in waves (slide 11). At embryonic day 8.5 erythro-myeloid
progenitors (EMPs) emerge from the yolk sac in a RUNX1-dependent manner and
colonise the fetal liver. EMP-derived precursor macrophages spread through the
entire embryo during organogenesis, before haematopoietic stem cells (HSCs) exist.
HSCs then emerge from the intra-embryonic endothelium, colonise the fetal liver and,
shortly before birth, the bone marrow, and supply erythroid, lymphoid and myeloid cells,
including monocytes and monocyte-derived macrophages, for the rest of life
([Ginhoux & Guilliams, 2016](https://doi.org/10.1016/j.immuni.2016.02.024)).

For practical purposes the lecture reduces this to one question (slide 10): is the
cell of embryonic origin under homeostatic conditions? If yes, it is a tissue-resident
macrophage of yolk-sac or fetal-liver origin that self-renews locally. If no, it is
bone-marrow-derived: a monocyte that entered the tissue in a CCR2-dependent manner,
is short-lived, and can expand massively when the tissue is injured or infected. Importantly: 
many tissue-resident macrophages are of embryonic origin at birth or in young age, but get
progressively replaced by identical (or near-identical) tissue macrophages from the circulation. 
The large peritoneal macrophages of the peritoneal cells extension are an example: embryonic at birth, progressively replaced by
monocyte-derived cells in adult life, faster in males than in females ([Bain et al.,
2016](https://doi.org/10.1038/ncomms11852)).

How do we know? By fate mapping (slides 12–14). Liu and colleagues built a Cre line
under the Ms4a3 promoter, which is active only in granulocyte–monocyte progenitors, so
that monocytes and everything they become carry a permanent label, while
embryo-derived macrophages do not ([Liu et al., 2019](https://doi.org/10.1016/j.cell.2019.08.009)).
Counting labelled cells among the F4/80+ macrophages of each tissue over time shows
that some populations stay embryo-derived, others are progressively replaced, and
that monocyte input rises sharply under inflammatory challenge. In humans there is no
fate mapping, but transplants are an experiment of nature (slide 15): after liver
transplantation the Kupffer cells are gradually replaced by cells of the recipient,
microglia remain of recipient origin after bone marrow transplantation, and how far
alveolar macrophages are replaced after lung transplantation is contested. The last
question matters for patients with hereditary pulmonary alveolar proteinosis
(Section 5.5): would a new lung bring the disease back?

IN this course we use for practicality reasons J774A.1 cells which are none of the
above. They were isolated in 1968 from the ascites of a BALB/c mouse with a
reticulum cell sarcoma and cloned as a line in 1975 ([Ralph & Nakoinz, 1975](https://doi.org/10.1038/257393a0)).
They are transformed, proliferate without CSF1, and have been in culture for more than
fifty years. They phagocytose, respond to LPS and IFNγ with TNF, IL-6 and nitric
oxide, and, unlike RAW 264.7, express the inflammasome adaptor ASC. RAW 264.7, the
other classic mouse macrophage line, was established in 1978 from a tumour induced by
Abelson murine leukaemia virus ([Raschke et al., 1978](https://doi.org/10.1016/0092-8674%2878%2990101-0)), lacks ASC ([Pelegrin et al., 2008](https://doi.org/10.4049/jimmunol.180.11.7147)),
and releases infectious murine leukaemia virus ([Hartley et al., 2008](https://doi.org/10.1186/1742-4690-5-1)), which is
why it is a level 2 extension here and not the core line. Bone
marrow-derived macrophages (BMDM) are HSC-derived cells differentiated for seven
days in CSF1; they are the closest in vitro relative of a monocyte-derived
macrophage, and still have never seen a niche. Keep this in mind when you compare
either of them with a cell from a mouse.

![Figure 3: The reduced-complexity model: one question, is the cell of embryonic origin under homeostatic conditions, separates self-renewing tissue-resident macrophages from short-lived monocyte-derived ones](figures/immIII_slide10.png)

*Figure 3. The reduced-complexity model: one question, is the cell of embryonic origin under homeostatic conditions, separates self-renewing tissue-resident macrophages from short-lived monocyte-derived ones (Immunology III 2025, slide 10.)*

Questions. Which cells in a peritoneal lavage are embryonic in origin, which are
monocyte-derived, and how would you tell them apart on the flow cytometer? What
does "passage number" mean for a cell line, and why does the lab record it?

### 5.3 Level II: niche

Tissue-resident macrophages carry historic names, such as Kupffer cells, Langerhans
cells, microglia and osteoclasts, or a prefix that names the tissue, such as alveolar
or peritoneal macrophages (slide 16). Most organs contain several distinct niches,
sometimes occupied by cells of different origin, which is why a name by niche is
necessary but not sufficient.

The lecture's analogy (slide 17): the niche is the company, growth factors are the
salary, without which people leave, and niche signals are the company policy that
tells people what to do and how to look. The niche model (slide 19; [Guilliams et al., 2020](https://doi.org/10.1016/j.immuni.2020.02.015)) explains how one precursor becomes
many different macrophages. Precursor macrophages share a core transcriptional
programme driven by PU.1, cMAF and IRF8. Each niche then provides three things:
physical space, survival signals, and imprinting signals. The survival signals are
mostly CSF1 receptor ligands, CSF1 and IL-34, and for alveolar macrophages CSF2
(slide 18: CSF1 is M-CSF, CSF2 is GM-CSF, IL-34 is the second CSF1R ligand).
Csf1-deficient mice lack many tissue macrophages but keep Langerhans cells and
microglia, which depend on IL-34; Csf2-deficient mice lack alveolar macrophages, and
humans without a functional CSF2 receptor, a heterodimer of CSF2RA and CSF2RB,
develop pulmonary alveolar proteinosis
because their alveolar macrophages cannot clear the surfactant. The imprinting signals, such as TGFβ in the
brain, RANKL in bone, retinoic acid in the peritoneum and heme in the spleen, induce
lineage-determining transcription factors on top of the core programme: SALL1 in
microglia, PPARγ in alveolar macrophages, SPI-C in red pulp macrophages, ID3 in
Kupffer cells and GATA6 in large peritoneal macrophages. Whether the niche
instructs the cell or selects among stochastic cell-intrinsic states is still debated.
Either way, the identity of a tissue macrophage is written by the tissue.

The table lists the niches you are most likely to meet in the tissue you are given
for histology. F4/80, the product of the Adgre1 gene, has been the mouse macrophage
marker since Austyn and Gordon described the antibody in 1981. It is expressed by almost every tissue
macrophage, but at very different levels, and that is the catch in the immunohistochemistry
extension.

| Niche | Cells | Hallmark markers in mouse | F4/80 |
|---|---|---|---|
| Liver sinusoids | Kupffer cells | CLEC4F, TIM4, VSIG4 | high |
| Lung alveoli | alveolar macrophages | SIGLEC-F, CD11c, PPARγ | low to intermediate |
| Brain parenchyma | microglia | TMEM119, P2RY12, SALL1, CD45 low | positive |
| Spleen red pulp | red pulp macrophages | SPI-C, iron, VCAM1 | high |
| Lymph node sinus | subcapsular and medullary sinus macrophages | CD169; CD209b (medullary) | low (subcapsular), positive (medullary) |
| Peritoneal cavity | large peritoneal macrophages | GATA6, TIM4, ICAM2 | high |
| Peritoneal cavity | small peritoneal macrophages | MHCII high, CCR2-derived | low |
| Adipose tissue | lipid-associated macrophages | TREM2, CD9, LPL | positive |
| Bone | osteoclasts | multinucleated, TRAP, RANK | negative |
| Skin epidermis | Langerhans cells | CD207 (langerin), IL-34 dependent | positive |
| Intestinal lamina propria | gut macrophages | CX3CR1 high, CD64, mostly monocyte-derived | positive |


![Figure 4: Survival signals per niche: CSF1 (M-CSF), CSF2 (GM-CSF) and IL-34, the second CSF1R ligand, and the knockout phenotypes behind the rule of 1234](figures/immIII_slide14.png)

*Figure 4. Survival signals per niche: CSF1 (M-CSF), CSF2 (GM-CSF) and IL-34, the second CSF1R ligand, and the knockout phenotypes behind the rule of 1234 (Immunology III 2025, slide 14.)*

Questions. Pick a tissue. Which niche or niches does it contain, what is the
expected F4/80 level, and what would a negative result of F4/80 staining mean? Which survival factor
would you add to the medium if you wanted to keep macrophages from that tissue alive
in a dish?

### 5.4 Level III: function and activation state

The M1/M2 scheme of Section 5.1 is mechanistically true in a dish, which is why it
can be reproduced in Experiment 1. In the textbook version, M1, classically
activated by IFNγ and LPS, kills microbes and tumour cells with nitric oxide, TNF,
IL-6 and IL-1β; M2, alternatively activated by IL-4 and IL-13, expresses Arg1,
CD206, RELMα (Retnla) and Ym1 (Chil3), and heals wounds; in 2008 Mosser and Edwards
drew the states as a colour wheel rather than two poles.

Underneath the labels sits a signalling map. IFNγ signals through JAK1 and JAK2 to
STAT1, which induces IRF1, Nos2, the MHC class II transactivator CIITA, and CD86.
IL-4 signals through JAK1 and JAK3 to STAT6, which induces IRF4, Arg1, Retnla, Chil3
and Mrc1 (CD206). The two pathways antagonise each other through SOCS1 and SOCS3.
LPS acts through TLR4 to NF-κB and IRF3 and induces Tnf, Il6, Il1b and type I
interferon. Every readout of this course sits on this map: the Griess assay measures
nitrite, a stable breakdown product of the nitric oxide made by Nos2; Arg1 versus Nos2 is literally the arginine fork
Mills described; IL-6 and TNF by ELISA are the NF-κB output; MHCII and CD86 versus
CD206 on the flow cytometer are the STAT1 versus STAT6 surface signatures. Note that
the Griess assay is informative only in mouse cells, because human macrophages make
very little nitric oxide; the two species also differ in several other "M1/M2" genes
(Section 5.1).

How the in vitro states are named follows Murray and two dozen colleagues from the
field, who published guidelines in 2014 that ask every paper to state the source of
the macrophages and to name the state by its exact stimulus, as in M(IFNγ), M(IL-4)
or M(LPS), rather than by broad labels such as M1/M2 or "classical" and "alternative"
([Murray et al., 2014](https://doi.org/10.1016/j.immuni.2014.06.008)). Their
table, reproduced below, is the reference for the states you will generate.

![Figure 5: Discrete polarization in vitro: the M(stimulus) table of Murray et al. 2014 (Immunity 41:14–20, Figure 1B), the reference for the states you will generate, and why the terms classical and alternative should not be used anymore](figures/immIII_slide30.png)

*Figure 5. Discrete polarization in vitro: the M(stimulus) table of Murray et al. 2014 (Immunity 41:14–20, Figure 1B), the reference for the states you will generate, and why the terms classical and alternative should not be used anymore (Immunology III 2025, slide 30.)*

In this course you will generate four states and characterise them with readouts that
map onto the rows of that table:

| State | Stimulus | Expected readouts (mouse) |
|---|---|---|
| M(-) | medium | baseline |
| M(IFNγ) | IFNγ | Nos2, Irf1, Socs1; MHCII and CD86 up; primed for TLR responses |
| M(IL-4) | IL-4 | Arg1, Retnla, Chil3, Mrc1 (CD206); blunted TLR responses |
| M(IFNγ+LPS) | IFNγ + LPS | Tnf, Il6, Il1b, Nos2 strongly up; tolerance to re-stimulation with LPS |

Only M(IFNγ) is used as the "M1-like" state in the PRR challenge experiment, because
a state that already contains LPS will show endotoxin tolerance when re-stimulated.
The M(IFNγ+LPS) state is characterised but not re-challenged. If you want to see
tolerance, that is an extension challenge.

Why does the scheme fail in tissue (slide 26)? A macrophage in a mouse integrates its
ontogeny, its niche and many simultaneous signals, not one cytokine for 24 hours.
Single-cell RNA sequencing has made this visible: the tissue states are built from
modules, and one cell routinely co-expresses genes from both ends of the old axis. The best
studied example is a TREM2-positive, lipid-handling core programme with tissue- and
disease-specific modifiers, variously called lipid-associated, scar-associated,
fibrosis-associated, tumour-associated or NASH-associated macrophages. In the
peritoneal injury dataset of the computational extension, the Trem2+ Spp1+ macrophages express
Arg1 next to Il1b `[TODO: check against the lab's re-analysis]`. The lecture calls the replacement a modular spectrum model, and
the computational extension lets you see it in the data yourself.

![Figure 6: Naming by functional properties: the historic discrete polarization model next to the modular spectrum model that replaces it](figures/immIII_slide16.png)

*Figure 6. Naming by functional properties: the historic discrete polarization model next to the modular spectrum model that replaces it (Immunology III 2025, slide 16.)*

Questions. Name one gene that is "M1" in mouse and not in human. If a paper calls
tumour macrophages "M2", what exactly has it measured, and what has it assumed?
What would you call a J774A.1 cell treated with IL-4 for 24 h, in the Murray
nomenclature?

### 5.5 What macrophages do all day

The lecture groups macrophage functions in homeostasis into four (slides 28–38;
[Lazarov et al., 2023](https://doi.org/10.1038/s41586-023-06002-x)), and each of them
appears somewhere in this course.

![Figure 7: The four core macrophage functions in homeostasis: microorganisms, extracellular milieu, cellular fitness and metabolism, with the receptors behind each](figures/immIII_slide32.png)

*Figure 7. The four core macrophage functions in homeostasis: microorganisms, extracellular milieu, cellular fitness and metabolism, with the receptors behind each (Immunology III 2025, slide 32.)*

**Sensing danger.** Neutrophils are the better killers and dendritic cells the better
antigen presenters. The one thing macrophages do best is to detect that something is
wrong, with germline-encoded pattern-recognition receptors (slide 29). This is the
subject of the next section and of your challenge experiment.

![Figure 8: Sensing danger: the pattern-recognition receptor families of the macrophage, TLR, CLR, NLR, RLR and ALR, and what they produce](figures/immIII_slide33.png)

*Figure 8. Sensing danger: the pattern-recognition receptor families of the macrophage, TLR, CLR, NLR, RLR and ALR, and what they produce (Immunology III 2025, slide 33.)*

**Safeguarding tissue structure.** Macrophages and fibroblasts form a reciprocal
circuit: the tissue provides CSF1, instruction and structure, the macrophage provides
growth factors such as PDGF, TGFβ and IGF1, proteases and their inhibitors, and
signals for inflammation and its resolution (slide 34; Medzhitov's
macrophage–fibroblast circuits, [Zhou et al., 2018](https://doi.org/10.1016/j.cell.2018.01.015)).
Mechnikov already saw phagocytes as agents of healing, not only of defence. The tissue repair lectures showed where this
circuit sits in granulation tissue and remodelling.

![Figure 9: Safeguarding tissue structure: what the tissue provides to the macrophage and what the macrophage provides to the tissue, the reciprocal circuit of Zhou et al. 2018](figures/immIII_slide35.png)

*Figure 9. Safeguarding tissue structure: what the tissue provides to the macrophage and what the macrophage provides to the tissue, the reciprocal circuit of Zhou et al. 2018 (Immunology III 2025, slide 35.)*

**Efferocytosis.** Billions of cells die by apoptosis every day, and apoptotic cells
are almost never seen in healthy tissue because macrophages remove them without
inflammation. Healthy cells display CD47, a "don't eat me" signal read by SIRPα;
apoptotic cells expose phosphatidylserine, an "eat me" signal read by TIM4 among
others (slide 32). Efferocytosis releases TGFβ, IL-10 and PGE2 and suppresses TNF,
IL-1β and IL-6. Injury and efferocytosis both involve dying cells and macrophages,
but they are opposite mechanisms (slide 33). A necrotic cell ruptures and spills its
contents; PAMPs and DAMPs reach TLRs, NLRs, RLRs, ALRs and Dectin receptors, no
checkpoint has to be passed, and the output is TNF, IL-1β, IL-6 and type I
interferon, which recruits more cells. An apoptotic cell keeps its membrane intact;
phosphatidylserine is tethered by TIM4 and triggers engulfment through MerTK and the
other TAM receptors, CD47–SIRPα has to be lost first, and the output is TGFβ, IL-10
and PGE2: silence, resolution and repair. TIM4 is in your flow panel as a marker of resident peritoneal
macrophages, and an efferocytosis assay is an optional extension.

![Figure 10: Efferocytosis: CD47 as the don't-eat-me signal read by SIRPα, phosphatidylserine as the eat-me signal read by TIM4 and other receptors, and the anti-inflammatory outcome](figures/immIII_slide36.png)

*Figure 10. Efferocytosis: CD47 as the don't-eat-me signal read by SIRPα, phosphatidylserine as the eat-me signal read by TIM4 and other receptors, and the anti-inflammatory outcome (Immunology III 2025, slide 36.)*

**Metabolism.** Macrophages shape adipose tissue, support lipid storage through
PDGF-CC, control browning of white fat, and, when monocyte-derived and recruited in
obesity, drive insulin resistance (slide 38). Rats without Csf1r have strikingly little
visceral fat, almost an incidental finding of the paper that described them (slide 36;
[Pridans et al., 2018](https://doi.org/10.4049/jimmunol.1701783)). The Trem2+
lipid-associated programme from Section 5.4 got its name here, from the adipose tissue
of obese mice and humans; without Trem2, adipocytes grow larger and the mice lose
systemic metabolic homeostasis (slide 37; [Jaitin et al., 2019](https://doi.org/10.1016/j.cell.2019.05.054)).
Origin alone does not predict the effect: monocyte-derived cells drive insulin
resistance, and monocyte-derived lipid-associated macrophages protect against it.

![Figure 11: Metabolism: macrophages as metabolic sensors in adipose tissue, from the Csf1r-deficient rat to Trem2+ lipid-associated macrophages](figures/immIII_slide39.png)

*Figure 11. Metabolism: macrophages as metabolic sensors in adipose tissue, from the Csf1r-deficient rat to Trem2+ lipid-associated macrophages (Immunology III 2025, slide 39.)*

**When it fails: disease.** The lecture closes with diseases, and the three levels
sort them (slides 40–46). Pulmonary alveolar proteinosis is a niche failure: alveolar
macrophages need GM-CSF to clear surfactant; about 90% of patients make neutralising
autoantibodies against GM-CSF, and a rare hereditary form carries loss-of-function
mutations in CSF2RA or CSF2RB. Two forms, two drug logics: inhaled GM-CSF where the
receptor is intact, replacing the cell where it is not. Loss of both CSF1R alleles
leaves the brain almost without microglia, and TREM2 variants raise the risk of
Alzheimer's disease. Osteoclasts cause osteopetrosis when they fail and are the
target of bisphosphonates in osteoporosis; packed into liposomes, the bisphosphonate
clodronate is eaten by phagocytes and kills them, a widely used tool to deplete
macrophages in mice. Blocking the don't-eat-me signal CD47 so that macrophages eat
cancer cells was stopped in clinical trials in 2024; red cells carry CD47 too, and
anaemia was the most common toxicity. In atherosclerosis, monocyte-derived
macrophages take up oxidised LDL through the scavenger receptors CD36 and MSR1,
which, unlike the LDL receptor, are not feedback-regulated, so the cells over-eat and
become foam cells; cholesterol crystals damage their lysosomes and activate the NLRP3
inflammasome. The rule of thumb: resident macrophages dominate in homeostasis,
monocyte-derived ones in disease, with many exceptions.

Questions. Which of the four functions is tested by an LPS challenge? Which one
is not tested by anything in this course, and how would you add it? Clodronate
liposomes deplete macrophages in a mouse: which populations would you expect to
recover first, and from where?

### 5.6 Sensing danger: pattern-recognition receptors

Charles Janeway proposed in 1989 that innate immune cells carry germline-encoded
receptors for conserved microbial patterns, before any such receptor was known.
Polly Matzinger added in 1994 that the immune system responds to danger, including
molecules released by the body's own damaged cells, not only to non-self. Both were
right. Medzhitov and Janeway cloned a human Toll-like receptor in 1997, and in 1998
Poltorak and colleagues showed that the LPS-unresponsive C3H/HeJ mouse carries a
mutation in Tlr4 ([Poltorak et al., 1998](https://doi.org/10.1126/science.282.5396.2085)). The ligands are now called PAMPs when they come from microbes and
DAMPs when they come from damaged self, and the receptors PRRs. The families you
need are Toll-like receptors (TLR), C-type lectin receptors (CLR), NOD-like receptors
(NLR), RIG-I-like receptors (RLR) and AIM2-like receptors, plus the cGAS–STING
pathway for cytosolic DNA (slide 29, Figure 8).

How does a molecule of the body become a danger signal? The lecture names two
principles (slide 35). Wrong place: a molecule that belongs in the nucleus, the
mitochondria or the cytosol turns up outside the cell; ATP inside a cell is fuel,
outside it is an alarm. Wrong shape: a molecule is oxidised, cleaved, misfolded,
aggregated or crystallised. Necrosis is not sensed as such; what is sensed is the
location error, and apoptosis never produces one because the membrane holds
(Section 5.5). One caveat belongs in your notebook: some early reports of DAMPs
signalling through TLR4, such as heat-shock proteins, were later traced to endotoxin
contaminating the recombinant proteins. The same trap waits for every stimulus in
your challenge experiment.

The LPS pathway is the template for all of them. LPS is extracted from the bacterial
membrane by LPS-binding protein, handed to CD14, and presented to the TLR4–MD-2
complex on the cell surface. TLR4 dimerises and recruits MyD88, which activates
NF-κB and AP-1 within minutes and drives transcription of Tnf, Il6 and pro-Il1b. TLR4
is then internalised and signals through TRIF to IRF3, which induces type I
interferon ([Fitzgerald & Kagan, 2020](https://doi.org/10.1016/j.cell.2020.02.041)). Pro-IL-1β is a special case: it is
only released as mature IL-1β after a second signal activates an inflammasome.
J774A.1 cells have the adaptor ASC and can assemble one, RAW 264.7 cannot. In the core
IL-1β is read by qPCR in the extension; mature IL-1β after a second signal is a
high-risk extension, because reports on J774A.1 are mixed.

`[FIGURE 12: TLR4 signalling from the membrane to NF-κB and IRF3, adapted from a
review, e.g. Fitzgerald & Kagan 2020, Cell 180:1044.]`

The receptors behind the optional axes work by the same logic with different
adaptors and locations. TLR2 pairs with TLR1 to bind triacylated lipopeptides such as
Pam3CSK4 at the surface. TLR9 binds unmethylated CpG DNA, and TLR7 binds
single-stranded RNA and the small molecule R848, both in endosomes. Dectin-1, the
product of Clec7a, is a C-type lectin that binds β-glucan in zymosan and signals
through SYK and CARD9 to NF-κB; untreated zymosan also contains TLR2 ligands, which
is why the course uses depleted zymosan.

| Stimulus | Receptor | Course role | Readouts |
|---|---|---|---|
| LPS (E. coli O111:B4, ultrapure) | TLR4 | technical control for every group | IL-6, TNF, Nos2 |
| Pam3CSK4 | TLR1/2 | optional axis | IL-6, TNF; Tlr2 qPCR |
| CpG ODN 1826 | TLR9 | optional axis | IL-6, TNF; Tlr9 qPCR |
| Zymosan (depleted) | Dectin-1 | optional axis | IL-6, TNF; Clec7a qPCR |
| R848 | TLR7 | optional axis | IL-6, TNF; Tlr7 qPCR |

The question each group asks is whether polarization changes the receptor, the
output, or both. The expectation from the literature is asymmetric. IFNγ primes:
through STAT1 and IRF1 it raises the expression of TLR pathway components such as
TLR4 and MyD88 and opens chromatin at inflammatory genes, so the same dose of LPS
produces more cytokine. IL-4 suppresses: STAT6 lowers TLR
responsiveness, partly through IRF4 competing with IRF5 at the MyD88 complex, so the
same dose produces less. Whether your receptor's transcript follows the same pattern
as the output is exactly what the qPCR extension shows, and the answer is not the
same for every receptor.

Endotoxin tolerance is the reason you do not re-challenge M(IFNγ+LPS). A macrophage
that has seen LPS reprogrammes itself within hours: a second dose produces a
fraction of the TNF and IL-6, while some other genes stay inducible ([Biswas &
Lopez-Collazo, 2009](https://doi.org/10.1016/j.it.2009.07.009)). It protects the organism from lethal cytokine release and it
ruins a naive experiment.

Questions. Draw the plate map for your pathway with every control you need, and say
which control detects a contaminated reagent. Your IL-6 is lower in M(IL-4) than in
M(-). List three different mechanisms that could explain that, and say which readout
in your hands distinguishes them.

### 5.7 One niche up close: the peritoneal cavity

The lecture returns twice to one niche, because it is the one this lab studies
(slides 23 and 30–31). The peritoneum, pleura and pericardium are the serosal
cavities, derived from the embryonic coelom, and lined by a monolayer of mesothelial
cells. The peritoneal fluid contains a free-floating population of immune cells, which
is why a lavage with a few millilitres of buffer gives you a tissue macrophage
population without any digestion.

![Figure 13: The serosal cavities: peritoneum, pleura and pericardium, derived from the embryonic coelom and lined by mesothelium, in human and mouse](figures/immIII_slide17.png)

*Figure 13. The serosal cavities: peritoneum, pleura and pericardium, derived from the embryonic coelom and lined by mesothelium, in human and mouse (Immunology III 2025, slide 17.)*

Two macrophage populations live there, first separated by Ghosn and colleagues in
2010. Large peritoneal
macrophages (LPM) are F4/80 high, express ICAM2 (CD102) and TIM4, and depend on the
transcription factor GATA6, which is induced by retinoic acid produced in the
omentum ([Okabe & Medzhitov, 2014](https://doi.org/10.1016/j.cell.2014.04.016)). They make
up roughly a third of the lavage cells in a young adult mouse. Small peritoneal
macrophages (SPM) are F4/80 low, MHCII high and monocyte-derived. The rest of the
lavage is mostly B cells, many of them B1 cells, with a few T and NK cells, mast cells and eosinophils. In the flow
panel, CD19 removes the B cells, F4/80 against MHCII separates the two macrophage
populations, and TIM4 with ICAM2 confirms the resident identity. No in vitro cell
will fall into the LPM gate. If you run the peritoneal cells extension, that is
its first result, before you have looked at a single activation marker.

What do LPMs do? In the steady state they drift through the cavity in undirected
migration. On injury they act as extravascular platelets: within minutes
they aggregate on the wounded mesothelium, form clots with each other and with the
damaged surface, and seal the defect (slide 31; [Zindel et al., 2021, Science](https://doi.org/10.1126/science.abe0595)). This sudden
disappearance from the fluid was known for decades as the macrophage disappearance
reaction before intravital microscopy showed where the cells went. After larger
surgical injury, monocytes are recruited and differentiate into two states, a Folr2+
Selenop+ repair-associated and a Trem2+ Spp1+ scar-associated macrophage, with
intermediate cells between them (Figure 16). The scar-associated cells drive the
formation of peritoneal adhesions, the fibrous bands that are the most frequent
long-term complication of abdominal surgery `[TODO: cite the Spp1 paper once
published]`. Bacterial contamination of the cavity, modelled by caecal ligation and
puncture, makes adhesions worse through EGFR signalling in the mesothelium ([Zindel
et al., 2021, Nat Commun](https://doi.org/10.1038/s41467-021-27612-x)); this is the experiment behind the dataset in Section 5.9.

![Figure 14: The peritoneal niche in histology: Masson and H&E sections of the abdominal wall with the mesothelial monolayer, podoplanin staining of the mesothelium, and the GATA6+ F4/80 high CD102+ large peritoneal macrophages floating in the cavity](figures/immIII_slide19.png)

*Figure 14. The peritoneal niche in histology: Masson and H&E sections of the abdominal wall with the mesothelial monolayer, podoplanin staining of the mesothelium, and the GATA6+ F4/80 high CD102+ large peritoneal macrophages floating in the cavity (Immunology III 2025, slide 19.)*

![Figure 15: Undirected migration: a large peritoneal macrophage drifting in dynamic shear flow, tethering and adhering, tracked by intravital microscopy](figures/immIII_slide27.png)

*Figure 15. Undirected migration: a large peritoneal macrophage drifting in dynamic shear flow, tethering and adhering, tracked by intravital microscopy (Immunology III 2025, slide 27.)*

Questions. Why is a lavage a better in vivo comparison for your polarized cells
than a digested organ? What is lost in a digested organ that a lavage keeps? If a
mouse had surgery three days ago, how would its lavage differ from a healthy one?

### 5.8 Why a dish is not a body

The in vitro states are reproducible, mechanistically transparent and cheap, which is
why they fill the literature. The in vivo states are the ones that matter. The gap
between them has three sources, and you will meet all three.

First, ontogeny: a cell line or a BMDM has no embryonic history and no history in a
niche. Second, niche: the imprinting and survival signals of Section 5.3 are absent
from culture medium, and the lineage-determining factors are silent or ectopic. Third,
signal integration: a tissue macrophage reads dozens of signals at once, from matrix
stiffness to metabolites to neighbouring cells, and never one cytokine at one
concentration for 24 hours. None of this makes the dish useless. It makes the dish a
model, and a model has a domain of validity that has to be measured, not assumed.
Measuring it is the course.

Questions. Which of the three sources of the gap could you close in vitro, and how?
Which one can you not close?

### 5.9 The in silico dataset and how single-cell RNA sequencing works

This section is for the groups that choose the computational extension in week 4.

GSE186658 ([Zindel et al., 2021, Nat Commun](https://doi.org/10.1038/s41467-021-27612-x)) contains single-cell RNA
sequencing of mouse peritoneal injury sites 24 h after a surgical button injury, with
and without caecal ligation and puncture, two female C57BL/6 mice per condition. The
data are on GEO as Cell Ranger filtered matrices, one per mouse, in the three-file
format that Seurat reads directly: a list of barcodes, a list of genes, and a sparse
count matrix. The published analysis annotated mesothelial cells and the main immune
populations, and found bone marrow-derived macrophages to be the main source of the
EGFR ligands Hbegf and Areg. The lab's re-analysis shown in the lecture resolves
Gata6+ resident macrophages, Folr2+ Selenop+ repair-associated macrophages, Trem2+
Spp1+ scar-associated macrophages, intermediate states, monocytes and dendritic cells
(Figure 16).

The method, in one paragraph. Tissue is digested into single cells, which are
captured one per droplet together with a bead carrying a cell barcode and millions of
unique molecular identifiers (UMIs). Reverse transcription inside the droplet tags
every mRNA with the barcode of its cell and a UMI of its own, so that after
sequencing each read can be assigned to a cell and PCR duplicates can be collapsed.
Cell Ranger aligns the reads and produces the count matrix: genes in rows, cells in
columns, UMIs as values, mostly zeros.

The analysis of the extension follows the standard Seurat workflow ([Hao et al.,
2021](https://doi.org/10.1016/j.cell.2021.04.048)). Quality control removes barcodes with too few genes, likely empty droplets,
and barcodes with too many or with a high fraction of mitochondrial transcripts,
likely doublets or dying cells. Counts are normalised for sequencing depth and
log-transformed. The few thousand most variable genes are selected and reduced by
principal component analysis. Cells are connected into a nearest-neighbour graph in
principal component space and clustered by community detection. UMAP projects the
graph into two dimensions for display, and only for display: distances on a UMAP are
not measurements. Clusters are annotated by marker genes, which is where biology
enters. Macrophages are found by Adgre1, Cd68, Csf1r, Fcgr1 and Mertk; monocytes by
Ly6c2, Ccr2 and Plac8; dendritic cells by Flt3, Xcr1 and Ccr7; B cells by Cd79a; T
cells by Cd3e; mesothelial cells by Msln and Upk3b. Within the macrophages, the three
populations are separated by Gata6, Timd4 and Icam2, by Folr2, Selenop and Lyve1, and
by Trem2, Spp1, Cd9 and Lpl. Finally, each cell is scored for a gene signature by
comparing the mean expression of the signature genes with a matched random control
set; this is how you will ask every in vivo macrophage how M(IFNγ)-like and how
M(IL-4)-like it is.

The computational extension is built on that last step, with two kinds of signature.
The classic M1 and M2 markers come from before sequencing: a handful of genes
each, such as Nos2, Tnf and Il12b against Arg1, Mrc1 and Chil3. The consensus
signatures rank the genes induced by IFNγ and by IL-4 across the published in vitro
RNA-seq experiments of mouse macrophages
([Colombo et al., 2024](https://doi.org/10.1371/journal.pone.0297872)). Every cell
of the peritoneal single-cell dataset is scored against both, and the question is
how much of the tissue population either explains, and why the answer depends on
the list. Single-cell studies since describe tissue macrophages by states found in
tissues rather than in dishes; choosing one of them for your own data is the last
step. Comparing the tissue cells with the single-cell framework of monocyte-derived
macrophage activation, built from 12 tissues and 25 conditions in vivo
([Sanin et al., 2022](https://doi.org/10.1126/sciimmunol.abl7482)), is an extension.
The scripts download the count matrices from GEO, so the dry lab never starts from
raw reads.

Two limitations matter for your interpretation. The samples are digested injury
sites, not lavage fluid, and enzymatic digestion under-represents cells that are
fragile or adherent; large peritoneal macrophages are notoriously lost
`[TODO: check]`, which is why the Gata6+ cluster is small in the data and large in a lavage.
And the dataset describes injured tissue at a single time point, so a state that is
absent at 24 h may dominate at day 7.

![Figure 16: The published UMAP of the peritoneal injury dataset: Gata6+ tissue-resident, Folr2+ Selenop+ repair-associated and Trem2+ Spp1+ scar-associated macrophages, intermediate macrophages, monocytes and dendritic cells, with the old M1 and M2 axes drawn across it](figures/immIII_slide29.png)

*Figure 16. The published UMAP of the peritoneal injury dataset: Gata6+ tissue-resident, Folr2+ Selenop+ repair-associated and Trem2+ Spp1+ scar-associated macrophages, intermediate macrophages, monocytes and dendritic cells, with the old M1 and M2 axes drawn across it (Immunology III 2025, slide 29.)*

`[FIGURE 17: the single-cell workflow from tissue to count matrix to clusters,
adapted from a review or drawn by the lab.]`

Questions. Why is the Gata6+ cluster small in the sequencing data but large in a
lavage? What would a cell with a high M(IFNγ) score and a high M(IL-4) score mean
for the M1/M2 axis? A reviewer says "the two conditions are not integrated". What do
they mean, and how would you check?

### 5.10 Working with an AI tool as a scientist

You will use an AI tool to install software, write and debug analysis
code, and probably to read papers. It will be fast and mostly right, and the mostly is
the problem. An AI tool invents functions that do not exist in a package, chooses
default parameters silently, mis-states what a method assumes, and cites papers that
were never written. It does all of this in confident prose. Refuting a plausible but
wrong claim takes an order of magnitude more effort than producing it, Brandolini's
principle in the words of [Bergstrom & West (2020)](https://www.penguinrandomhouse.com/books/563882/calling-bullshit-by-carl-t-bergstrom-and-jevin-d-west/), and a scientist's job is
to tell the plausible from the verified.

Three habits protect you. Run the code and look at the object, not at the AI tool's
description of the object. Reproduce a known result before you trust a new one, which
is why the in silico challenge gives you code without figures. And write down every
error you catch, because the habit is the skill.

Questions. The AI tool tells you that a Seurat function normalises "by default to
10,000 counts per cell". How do you check in under a minute? A citation the AI tool
gave you has a real journal, a real year and a plausible author list. What else do
you need?

---

# Reading list

<!-- file: background/reading_list.md -->

## Reading list

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

References for the background chapter and the experiments. Every DOI below has been
checked to resolve to the paper named. Papers marked (slides) are cited in the lecture
decks ([listed in the background chapter](README.md#background-macrophage-biology)),
which list further reading on tissue repair.

### Nomenclature, ontogeny and niche

- Guilliams M et al. Dendritic cells, monocytes and macrophages: a unified
  nomenclature based on ontogeny. Nat Rev Immunol 2014;14:571–578.
  [doi:10.1038/nri3712](https://doi.org/10.1038/nri3712) (slides)
- Ginhoux F, Guilliams M. Tissue-resident macrophage ontogeny and homeostasis.
  Immunity 2016;44:439–449.
  [doi:10.1016/j.immuni.2016.02.024](https://doi.org/10.1016/j.immuni.2016.02.024) (slides)
- Guilliams M, Thierry GR, Bonnardel J, Bajenoff M. Establishment and maintenance of
  the macrophage niche. Immunity 2020;52:434–451.
  [doi:10.1016/j.immuni.2020.02.015](https://doi.org/10.1016/j.immuni.2020.02.015)
- Liu Z et al. Fate mapping via Ms4a3-expression history traces monocyte-derived
  cells. Cell 2019;178:1509–1525.
  [doi:10.1016/j.cell.2019.08.009](https://doi.org/10.1016/j.cell.2019.08.009) (slides)
- Lazarov T, Juarez-Carreño S, Cox N, Geissmann F. Physiology and diseases of
  tissue-resident macrophages. Nature 2023;618:698–707.
  [doi:10.1038/s41586-023-06002-x](https://doi.org/10.1038/s41586-023-06002-x) (slides)
- Pridans C et al. Pleiotropic impacts of macrophage and microglial deficiency on
  development in rats with targeted mutation of the Csf1r locus. J Immunol
  2018;201:2683–2699.
  [doi:10.4049/jimmunol.1701783](https://doi.org/10.4049/jimmunol.1701783) (slides)
- Jaitin DA et al. Lipid-associated macrophages control metabolic homeostasis in a
  Trem2-dependent manner. Cell 2019;178:686–698.
  [doi:10.1016/j.cell.2019.05.054](https://doi.org/10.1016/j.cell.2019.05.054) (slides)

### Activation states

- Mills CD, Kincaid K, Alt JM, Heilman MJ, Hill AM. M-1/M-2 macrophages and the
  Th1/Th2 paradigm. J Immunol 2000;164:6166–6173.
  [doi:10.4049/jimmunol.164.12.6166](https://doi.org/10.4049/jimmunol.164.12.6166)
- Murray PJ, Wynn TA. Protective and pathogenic functions of macrophage subsets. Nat
  Rev Immunol 2011;11:723–737.
  [doi:10.1038/nri3073](https://doi.org/10.1038/nri3073)
- Xue J et al. Transcriptome-based network analysis reveals a spectrum model of
  human macrophage activation. Immunity 2014;40:274–288.
  [doi:10.1016/j.immuni.2014.01.006](https://doi.org/10.1016/j.immuni.2014.01.006)
- Murray PJ et al. Macrophage activation and polarization: nomenclature and
  experimental guidelines. Immunity 2014;41:14–20.
  [doi:10.1016/j.immuni.2014.06.008](https://doi.org/10.1016/j.immuni.2014.06.008)
- Sanin DE et al. A common framework of monocyte-derived macrophage activation. Sci
  Immunol 2022;7:eabl7482.
  [doi:10.1126/sciimmunol.abl7482](https://doi.org/10.1126/sciimmunol.abl7482)
- Colombo G, Pessolano E, Talmon M, Genazzani AA, Kunderfranco P. Getting everyone to
  agree on gene signatures for murine macrophage polarization in vitro. PLOS ONE
  2024;19:e0297872.
  [doi:10.1371/journal.pone.0297872](https://doi.org/10.1371/journal.pone.0297872)

### Pattern recognition

- Poltorak A et al. Defective LPS signaling in C3H/HeJ and C57BL/10ScCr mice:
  mutations in Tlr4 gene. Science 1998;282:2085–2088.
  [doi:10.1126/science.282.5396.2085](https://doi.org/10.1126/science.282.5396.2085)
- Fitzgerald KA, Kagan JC. Toll-like receptors and the control of immunity. Cell
  2020;180:1044–1066.
  [doi:10.1016/j.cell.2020.02.041](https://doi.org/10.1016/j.cell.2020.02.041)
- Biswas SK, Lopez-Collazo E. Endotoxin tolerance: new mechanisms, molecules and
  clinical significance. Trends Immunol 2009;30:475–487.
  [doi:10.1016/j.it.2009.07.009](https://doi.org/10.1016/j.it.2009.07.009)

### Cells and models

- Raschke WC, Baird S, Ralph P, Nakoinz I. Functional macrophage cell lines
  transformed by Abelson leukemia virus. Cell 1978;15:261–267.
  [doi:10.1016/0092-8674(78)90101-0](https://doi.org/10.1016/0092-8674%2878%2990101-0)
- Pelegrin P, Barroso-Gutierrez C, Surprenant A. P2X7 receptor differentially couples
  to distinct release pathways for IL-1β in mouse macrophage. J Immunol
  2008;180:7147–7157.
  [doi:10.4049/jimmunol.180.11.7147](https://doi.org/10.4049/jimmunol.180.11.7147)
- Zhou X et al. Circuit design features of a stable two-cell system. Cell
  2018;172:744–757.
  [doi:10.1016/j.cell.2018.01.015](https://doi.org/10.1016/j.cell.2018.01.015) (slides)

### Peritoneal cavity

- Okabe Y, Medzhitov R. Tissue-specific signals control reversible program of
  localization and functional polarization of macrophages. Cell 2014;157:832–844.
  [doi:10.1016/j.cell.2014.04.016](https://doi.org/10.1016/j.cell.2014.04.016)
- Bain CC et al. Long-lived self-renewing bone marrow-derived macrophages displace
  embryo-derived cells to inhabit adult serous cavities. Nat Commun 2016;7:11852.
  [doi:10.1038/ncomms11852](https://doi.org/10.1038/ncomms11852)
- Zindel J et al. Primordial GATA6 macrophages function as extravascular platelets
  in sterile injury. Science 2021;371:eabe0595.
  [doi:10.1126/science.abe0595](https://doi.org/10.1126/science.abe0595) (slides)
- Zindel J et al. Intraperitoneal microbial contamination drives post-surgical
  peritoneal adhesions by mesothelial EGFR-signaling. Nat Commun 2021;12:7316.
  [doi:10.1038/s41467-021-27612-x](https://doi.org/10.1038/s41467-021-27612-x)

### Single-cell analysis and reasoning

- Hao Y et al. Integrated analysis of multimodal single-cell data. Cell
  2021;184:3573–3587.
  [doi:10.1016/j.cell.2021.04.048](https://doi.org/10.1016/j.cell.2021.04.048)
- Bergstrom CT, West JD. Calling Bullshit: The Art of Skepticism in a Data-Driven
  World. Random House, 2020.
  [Publisher page](https://www.penguinrandomhouse.com/books/563882/calling-bullshit-by-carl-t-bergstrom-and-jevin-d-west/)

### Datasets

- [GSE186658](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE186658):
  single-cell RNA-seq of mouse peritoneal injury sites 24 h after surgical button
  injury, with and without caecal ligation and puncture, two female C57BL/6 mice per
  condition (Zindel et al. 2021, Nat Commun). The in vivo dataset of the core in
  silico task.

---

# Slides: extracted text

<!-- file: background/slides/01_ImmunologyIII_TissueMacrophages.pdf -->

```text
D-BIOL

Tissue Marcophages
Immunology III HS 2025
Prof. Dr. Joel Zindel
Assistenzprofessor
01. Dezember 2025
How to read these slides

! Central concepts — exam-relevant
How we know    In Immunology III, we look at the actual experiments behind key ideas—not just textbook
summaries. These slides show where the evidence comes from. You don’t need to memorize the details
but use them to think about how scientists know what they claim and how data shapes our
understanding.

Slides with black background serve as additional illustration from our own research.

Literature (DOI) these slides are mostly based on:
• 10.1038/s41586-023-06002-x
• 10.1016/j.immuni.2016.02.024
• 10.1016/j.cell.2022.10.007
• 10.1038/nri3712

               D-BIOL, IMHS                                                                    01.12.2025   2
 Historical Concepts

• Mechnikov 1892 Discovery of phagocytes                            Ilya (Elie) Mechnikov
  − Small eaters (microphages, today PMN)                           1892, the father of
                                                                    cellular immunity
  − Large eaters (macrophages)
• Aschoff: «Reticulo Endothelial System» (RES)
• Late 1960s «Mononuclear Phagocyte System» (MPS) premise
  that all macrophages derived from monocytes.
• 1970 Steinman discovery of dendritic cell (DC) which was
  considered the third cell in the MPS
• Cells of the MPS initially thought to derive exclusively from blood
  monocytes, but with more fate-mapping tools available this
  concept is now obsolete.

                D-BIOL, IMHS                                                                01.12.2025   3
Learning Objectives

1.   Students can correctly classify/name cells of the Mononuclear Phagocyte System (MPS)
     1.   First level nomenclature by otogeny
     2.   Second level nomenclature by tissue/niche
     3.   Second level nomenclature by functional properties/programs.
2.   Students understand the Core Functions of macrophages in homeostasis
     1.   Extracellular milieu: safeguarding tissue structure
     2.   Cellular fitness: efferocytosis
     3.   Microorganisms: innate immunity
     4.   Metabolism
3.   Students illustrate the role of macrophages in specific disease mechanisms
     1.   Primary macrophage defects.
     2.   The role of macrophages in non-primary macrophage diseases.

             D-BIOL, IMHS                                                              01.12.2025   4
   A decision tree to facilitate nomenclature for mononuclear phagocytes              !

First level nomenclature by ontogeny                            DCs were already
                                                                covered in separate
                                                                lecture

                D-BIOL, IMHS           10.1038/nri3712               01.12.2025   5
                                                                   How we know
Example of a fate mapping study.

• In this paper they show first
  that Ms4a3Cre Rosa26LSL
  tdTomato is specifically and

  transiently expressed by
  Granulo-Monocyte Progenitors
  (GMP)
• Ms4a3Cre-based models fate-
  map monocytes and
  granulocytes.
• Then, they look at many bona
  fide TRMs over time (without
  inflammatory challenge).
• The contribution of monocytes
  to TRMs is largely tissue-
  dependent.                                    Green =         Red=
   https://doi.org/10.1016/j.cell.2019.08.009
                                                Kupffer cells   Monocyte
                                                                derived
                   D-BIOL, IMHS                                  01.12.2025   6
                                         How we know
    Example of a fate mapping study.

• These observations
  are under homeostatic
  non-inflammatory
  conditions.
• Importantly,
  monocytes contribute
  signifcantly more
  under inflammatory
  challenge (injury)

                 D-BIOL, IMHS          01.12.2025   7
                                                                                              How we know
Fate-mapping studies in humans?
                                                        Liver
• Mouse paradigm broadly supported in                                                     Lung
  humans, i.e. presence of long-
  lived/replicated TRMs that can be replaced                    5 years post-transplant
  by monocytes, especially under injury.
• After lung transplant, alveolar macrophages
  are largely replaced by monocyte-derived
  cells (Sex-mismatched donors). Note this is
  controversial! Some authors find no or very
  late replacement.
                                                                7 days post-transplant
• After liver transplant, Kupffer cells are long-
  live, self-replicating, but also largely replaced
  over time (HLA-mismatched, Sex-
  mismatched)
• Brain microglia stay recipient-derived after
  bone marrow transplantation (even decades
  later), but replacement possible after injury.        Signal of Y chromosome (arrow)
                                                        Anti-CD68 (Kupffer cell marker)
                 https://doi.org/10.1084/jem.20191236
                                                                                            01.12.2025   8
                 DOI 10.1007/s00428-003-0861-8
      Otogeny: Developmental Origins
• Using many different fate-mapping
  tools the different waves of otogeny
  have been established
• At E8.5 erythro-myeloid progenitors
  (EMPs) arise from the yolk sac in a
  RUNX1-dependent manner and
  colonize the fetal liver.
• EMP-derived precursor
  macrophages (preMAcs) colonize
  the entire embryo during
  organogenesis, before the
  emergence of HSCs
• Haematopoietic stem cells (HSCs)
  emerge from the intra-embryonic
  endothelium and colonize the bone
  marrow before birth.
• HSC give rise to erythroid, lymphoid,
  and myeloid cells (including
  macrophages) throughout life.

                    D-BIOL, IMHS          01.12.2025   9
Otogeny: Reduced Complexity Model                                                                                !

                  Is the cell of emrbyonic origin under homeostatic conditions?

                                    Yes                       No

            Embryonic ~                                         Bone marrow derived ~
            Yolk Sac ~                                          Monocyte Derived ~
            Fetal Liver ~                                       CCR2-dependent ~
            EMP                                                 HSC Derived ~
                                                                GMP Derived Macrophages

            Paradigm: EMP gice rise to tissue resident macrophages (TRM) that self-renew
            locally, whereas HSC-derived macrophages are short-lived and rely on circulating
            monocytes and can massively expant.

       D-BIOL, IMHS                                                                            01.12.2025   10
    A decision tree to facilitate nomenclature for mononuclear phagocytes

                                                                 DCs were already
                                                                 covered in separate
                                                                 lecture

Second level nomenclature
by tissue/niche

                D-BIOL, IMHS                                          01.12.2025   11
   Level II: Name by Niche (mostly for TRM)                                                                          !

• Second level classification according to
  niche.
• Either by historic names such as Kupffer
  cells, Langerhans cells, Microglia, ect.
• Or by adding a 2nd level prefix, e.g.
  Alveolar Macrophage, Peritoneal
  Macrophage.
• When we look more closely there are
  often several distinct niches per organ.
• The cell populations in these subtissular
  niches can be of different EMP/MSC
  origin which can make classification
  complex.

                  D-BIOL, IMHS                https://www.nature.com/articles/s41577-023-00848-y   01.12.2025   12
Is the niche shaping the macrophages or the other way arround?

• While preMacs share a core
  macrophage transcriptional
  programme (PU.1, cMAF, IRF8),
  cells start to express niche-
  specific lineage marker in their
  respective destination tissue.
• Cell-intrinsic lineage Determining
  Factors (LDFs) comprise SALL1,
  ID3, PPARy, SPI-C, GATA6.
• At the same time, the macrophages
  receive niche-specific signals that
  have been shown to induce LDFs:
  TGFb, RANKL, Retinoic Acid.
• The instructive model suggests
  that the specification process is
  driven by niche-specific signals,
  while the stochastic model
  suggest that it is driven mainly by
  cell-intrinsic signals.

                D-BIOL, IMHS                                     01.12.2025   13
   Level II: Name by Niche                                                                             !
A TRMs niche needs lifelong suvival signals to be
maintained. These signals are mostly CSF1R and CSF2R
signaling.
• CSF1-/- mice: No macrophages except Langerhans
  cells and Microglia
• IL34-/- mice: no Langerhans cells and no Microglia.
• CSF2-/- mice: no lung alveolar macrophages
• CSF2R-/- in humans: pulmonary alveolar proteinosis
  (i.e. no alveolar macrophages)
• Remember this 1234:
  − CSF1 = M-CSF
  − CSF2 = GM-CSF
  − Il34 = CSF1R ligand

                                                        10.1016/j.cell.2022.10.007

                   D-BIOL, IMHS                                                      01.12.2025   14
    A decision tree to facilitate nomenclature for mononuclear phagocytes

                                                                 DCs were already
                                                                 covered in separate
                                                                 lecture

Second level nomenclature
by function/program

                D-BIOL, IMHS                                          01.12.2025   15
    LEVEL II – Name by Functional Properties (mostly for BMDM)                                              !
•   M1/M2 are no longer considered accurate
    descriptors, historically
    − M1 «classical»
    − M2 «alternative»                                (historic) Discrete   Modular Spectrum
    − DC                                              Polarization Model    Model
•   This heuristic came mostly from in vitro
    experiments (Figure left panel).
•   It is recommended to retire this heuristic when
    describing in vivo systems and to think of mac
    activation as a modular spectrum.
•   The granularity of this spectrum has increased
    with scRNA-Seq:
    − Example: Lipid-handling (Trem2+)
      macrophage core program with disease-
      and tissue specific modifiers: Fibrosis-
      associated (FAM), Tumor-associated
      (TAM), Lipid-associated (LAM), Scar-
      associated (SAM), NASH-associated
      (NAM)

                   D-BIOL, IMHS                                                           01.12.2025   16
     Let’s look at one niche more closely (from our own research)    How we know

                          Pericardium
   Pleura

Peritoneum

                                   Coelom

                                              Mesothelium ~ Serosa ~ Peritoneum
Let’s look at one niche more closely (from our own research)   How we know

                                                        Fair Warning
   Let’s look at one niche more closely (from our own research)                            How we know

                     Peritoneum
                                  Mesothelial Monolayer
                                                              Tissue Resdident Macrophages =
                                                              Large Peritoneal Macrophages=
                                                              GATA6+ F4/80hi CD102+

                                                          Peritoneum
Masson     H&E              Anti-Podoplanin   500u
           D-BIOL, IMHS
                                              m                                          01.12.2025   19
                                                                                                         How we know
           Modulation of macrophage GATA6 expression
Tissue Resdident Macrophages =
Large Peritoneal Macrophages=
GATA6+ F4/80hi CD102+
                                                      Dietary Vitamin A intake                    Pharmacological

                                  depleted
                                 Vitamin A depleted       normal
                                                          Vitamin A normal    enhance
                                                                             Vitamin A enriched

                                                                              d
   Let’s look at one niche more closely (from our own research)                             How we know

                     Peritoneum

                             Laser-
                            induced
                          focal Injury

                                                https://doi.org/10.1126/science.abe0595
Masson     H&E                           500u
           D-BIOL, IMHS
                                         m                                                01.12.2025   21
                 Use case: Intravital Microscopy                     How we know

                              Non-alcoholic
                               beverage
                                                            Injury

                                              Macrophages
Courtesy M. Dosch, G. Beldi
           Students
                                                                    How we know

Tinevez, J. Y., et al. (2017). "TrackMate: An open and extensible
platform for single-particle tracking." Methods 115: 80-90.
                               How we know

Directed or random movement?

    Focal
    injury
                                     How we know

Canonical example neutrophils
Damage     LyzM-GFP
Collagen

                                Guys there is
                                free drinks on
                                F-floor
                                   How we know
platelet aggregation
 Tracking Macrophage recruitment
                                     Undirected migration
                                                                                               How we know

                J                                                    K

                                     0.240 s      0.260 s   0.280s

                          60

Distance to injury [um]
                          40

                          20

                          0
                               0.0       0.2          0.4    0.6
                                               time [sec]

                                                                     I really like this random bar,
                                                                     let’s have a drink here
                                                               How we know
                Macrophages act as platelets

In vivo (IVM)

                             LyzCre: Rosa26LSL-GCaMP6f

                            SHG F4/80              SHG F4/80
                                                                                                                    How we know
 Let’s look at one niche more closely (from our own research)

                                         Gata6+
                               Tissue Resident Macrophages             5
                                                                   1
                                                                                           Pro-inflammatory cytokine
                                                                                           release (used to be M1)

 Folr2+Sele nop +
Repair-associated
                           7

                      8

                                                                            Repair/Folr2                            Trem2/Spp1
                                        Intermediate                                                                (lipid/stress)
                2      6                macrophages

  Monocytes

                                                Trem2 +Spp1 +
                       3
                                4
                                               Sca r-associated                            Il-4 induced (used to be M2)
                                    lipid-handling, lysosomal, phagocytic

           DC

                    D-BIOL, IMHS                                                                                  01.12.2025   29
                                                 How we know
 Discrete Polarization in vitro
• The M1/M2 heuristic can still be
  used to describe in vitro               M2                M1
  polarization.
• You may find this useful later, so
  we’ll add the info here (but please
  don’t memorize this!)
• First, the source of macrophages
  should be described (e.g. bone
  marrow).
• Second, it is recommended to
  describe the precise macrophages
  activation e.g. M(IL-4), or M(IL-10),
  rather than just the two ends of the
  spectrum M1/M2.
• The terms «classical» and
  «alternative» macrophages are
  misleading and should not be used
  anymore.

                D-BIOL, IMHS                   01.12.2025    30
Learning Objectives

1.   Students can correctly classify/name cells of the Mononuclear Phagocyte System (MPS)
     1.   First level nomenclature by otogeny
     2.   Second level nomenclature by tissue/niche
     3.   Second level nomenclature by functional properties/programs.
2.   Students understand the Core Functions of macrophages in homeostasis
     1.   Extracellular milieu: safeguarding tissue structure
     2.   Cellular fitness: efferocytosis
     3.   Microorganisms: innate immunity
     4.   Metabolism
3.   Students illustrate the role of macrophages in specific disease mechanisms
     1.   Primary macrophage defects.
     2.   The role of macrophages in non-primary macrophage diseases.

             D-BIOL, IMHS                                                              01.12.2025   31
Core Macrophage Functions

        D-BIOL, IMHS        01.12.2025   32
Microorganisms: Innate Immunity (Repetition of Immunology I & II)                     !
• Macrophage moderate importance of direct
  bacterial clearance. Neutrophils are the best
  bacterial killers.
• Professional Antigen Presenting Cell (APC),
  especially Th1/th17, but less potent than
  Dendritic best APCs)
• The most important role of macrophages is
  detection/sensing of danger
• Therefore, all macrophages express germline-
  encoded pattern recognition receptors (PRR)
  − Toll-like receptors
  − RIG-I-like receptors
  − NOD-like receptors
  − AIM2-like receptors
  − C-type lectin receptors

             D-BIOL, IMHS                                           01.12.2025   33
                                                                                                     How we know
Surveillance

• Macrophages constantly probe environment
• Macrophages are dynamic first reponders to tissue damage.
• Small injuries can be «cloaked» and repaired without inflammation
• If injury exceeds a certain threshold, macrophages induce inflammation signified by neutrophil
  recruitment.

   https://www.cell.com/fulltext/S0092-8674(19)30211-9
                  D-BIOL, IMHS                                                                     01.12.2025   34
Extracellular Milieu: Safeguarding Tissue Structure                                               !
•   Macrophages are a key cell type in defining the set point of a tissue.
    Mechnikov called them «sensors and healers» and
•   Medzhitov uses the term «macrophage fibroblast circuits» where a
    reciprocal regulatory loop (circuit) defines tissue architecture, repair,
    and steady state.
•   Tissue provides
    − Csf1
    − Instruction for TRM programming
    − Chemokines (recruitment)
    − Metabolic cues
    − Structure
    Macrophages provide
    − Structure
    − Have many sensors and integrate signals (also danger signals)
    − Production of signals: growth factorts (PDGF, TGFb, IGF), matrix
      remodelling signals, inflammatory signals, resolution signals.
    − Production of proteases and protease inhibitors

                   D-BIOL, IMHS                                                 01.12.2025   35
Cellular Fitness: Efferocytosis                                                !

  •   Daily, billions of cells die in the tissue by
      undergoing apoptosis, yet apoptotic cells are rarely
      observed in homeostasis.
  •   This is due to a process called efferocytosis that
      efficiently clears apoptotic cells without causing
      inflammation.
  •   Efferocytosis is a well-defined molecular event
      (follow link for review). The following elements are
      worth memorizing:
      − Healthy cells express CD47, a «don’t eat me
        signal» recognized by SIRP1α on phagocytes
      − Apoptotic cells express «eat me signals» the
        most important is Phosphatidylserine (PS)
        which is recognized by TIM4 and many others
        (Figure)
  •   The process is anti-inflammatory characterized by
      the release of TGFb, IL-10, PGE2 and the
      inhibition of inflammatory cytokines such as TNF,
      IL1b, IL6

                 D-BIOL, IMHS                                01.12.2025   36
                                                                                              How we know
Csf1R-/- in rats

                                                      •   Almost as an incidental finding the authors report
                                                          significantly reduced visceral fat in this rat.
                                                      •   Because of the potential therapeutic implications
                                                          (and market!) this was taken up by others.

           https://doi.org/10.4049/jimmunol.1701783

          D-BIOL, IMHS                                                                      01.12.2025   37
                                                                                                                         How we know
    Trem2+ Lipid Associated Macropages (LAM)
A
                                                                       (A) A conserved Trem2 signature characterizes obesity-related
                                                                       macrophages in mice and humans.
                                                                       (B) Trem2-/- results in adipocyte hypertrophy
     Normal          High fat diet              Obese
                                                                       (C) Trem2-/- results in loss of systemic metabolic
                                                                       homeostasis
B                                                            C

                                     https://doi.org/10.1016/j.cell.2019.05.054
              D-BIOL, IMHS                                                                                             01.12.2025   38
Metabolism                                                                     !

• Csf1R-/- rats: loss of visceral adipose tissue!
• CCR2-dependent BMDM promote systemic inflammation
  and insulin resistance in obese animals.
• But, (other?) CCR2-dependent Trem2 Lipid
  Associated Macrophages (LAM) prevent adipocyte
  hypertrophy and help with systemic metabolic
  homeostasis.
• Macrophages as «metabolic sensors» that support
  lipid storage in white adipocytes through the production
  of PDGF-CC.
• Fat-resident macrophages can also control energy
  expenditure by promoting browning of white adipose
  tissue (produce heat from fat).
• May represent therapeutic targets!!

              D-BIOL, IMHS                                   01.12.2025   39
Learning Objectives

1.   Students can correctly classify/name cells of the Mononuclear Phagocyte System (MPS)
     1.   First level nomenclature by otogeny
     2.   Second level nomenclature by tissue/niche
     3.   Second level nomenclature by functional properties/programs.
2.   Students understand the Core Functions of macrophages in homeostasis
     1.   Extracellular milieu: safeguarding tissue structure
     2.   Cellular fitness: efferocytosis
     3.   Microorganisms: innate immunity
     4.   Metabolism
3.   Students illustrate the role of macrophages in specific disease mechanisms
     1.   Primary macrophage defects.
     2.   The role of macrophages in non-primary macrophage diseases.

             D-BIOL, IMHS                                                              01.12.2025   40
    Leukoencephalopathy and Alzheimer                                                                                      !
• Microglia, the main macrophage subset of the CNS,
  provide trophic support, may regulate neuronal activity.
• Growth factors (IGF, NGF, BDNG, neurotropin-3)
  important for development and survival of neurons and
  glial cells.
• Humans with CSF1R mutations present with a spectrum
  of neurological and skeletal phenotypes.
• Depending on rest activity of CSF1R can be adult-onset
  (Figure), but bi-allelic CSF1R loss-of-function results in
  paediatric-onset leukoencephalopathy with near
  absence of microglia and death in the first year of life
  (histology: spheroids).
• Mutations in TREM2 gene lead to neurodegenerative
  bone disease with slerosing leukoencephalopathy.
• Population-wide studies identified TREM2
  polymorphisms associated with the risk of Alzheimer’s
  disease.
                                                               https://www.nature.com/articles/ng.1027
                   D-BIOL, IMHS                                                                          01.12.2025   41
Bone osteoclasts, osteopetrosis, and osteoporosis                                                                              !
                                                                                           Selective estrogen receptor
• Osteoclasts are a highly specialized form of                                             modulators/hormone
  multinucleated macrophages reside in the bone                                            therapy: normalize
  endosteum.                                              RANKL-Antibody                   RANKL/OPG ratio
• They secrete acid and lytic enzymes such as
  cathepsin K that dissolve bone.
• Osteoclasts secrete growth factors (IGF1,
  TGFβ) for osteoblasts and vice versa (RANKL,
  CSF1).
• Loss-of-function mutations in genes that are
  required for osteoclast formation or function
  (RANKL, RANK receptor, chloride channels,…)
  cause osteopetrosis, an extremely rare inherited
                                                                https://www.nature.com/articles/s41413-018-0019-6
  disorder whereby bones become harder and
  denser.
• Osteoporosis in turn, can be treated by inhibiting   Bisphosphonates (e.g. Clodronate,
  Osteoclasts (examples in red in the figure)          Alendronate): osteoclast apoptosis

              D-BIOL, IMHS                                                                                   01.12.2025   42
                                                                                                    How we know
 From Osteoporosis to Clodronate Liposomes

• A very nerdy link: Clodronate is also a first-gen bisphosphonate which are used to treat osteoporosis.
  Except for osteoclasts which resorbe bisphosphonates while resorbing bones, bisphosphonates are
  membrane-impermeable and as such non-toxic.
• If you pack this in a liposome (which is also not toxic alone) it will be taken up by phagocytes and released
  into the cytosol by lysosomal phospholipase, reaching high concentrations.
• Clodronate -> AppCCl2p (ATP analog) -> mitochondria inhibition -> apoptosis

Osteoporosis drug            Clodronate                   Often-used tool for macrophage depletion
                             Liposomes                    studies

              D-BIOL, IMHS                                                                        01.12.2025   43
Alveolar proteinosis                                                                                          !
• Pulmonary Alveolar proteinosis (PAP) is
  a rare diseease (6-7 per Million)
• >90% autoimmune PAP: Anti-GM-CSF
  auto-Antibodies)
• 5-10% secondary PAP: due to other
  diseases
• 2% genetic with mutations in
  − GM-CSFR mutation of alpha or beta
    subunit (CSF2RA, CSF2RB).
  − Other genes involved with surfactant    Link to Otogeny: should genetic PAP patients be transplanted or
    production and clearance.               not?

                                               https://doi.org/10.1016/j.rmed.2025.108167
             D-BIOL, IMHS                                                                   01.12.2025   44
Anti-Tumor Immunity                                                                                                !
• CD47 is a «don’t eat me» signal
  overexpressed on cancer cells
• Blockade of the CD47-SIRPα signaling
  pathway leads to phagocytosis of tumor cells.
• CD47-SIRPα blockade plus standard
  treatment shows promising efficacy.
• Clinical trials are angoing
• Safety concerns also macrophage related:
  CD47 is highly expressed on red blood cells,
  when you block CD47
  − You remove «don’t eat me» signal on
    RBCs
  − Spleen macrophages sort out old RBCs
    based on CD47 loss
                                                  https://doi.org/10.1016/j.iotech.2022.100070
  − Therefore, in all phase I trials anemia was
    the most common toxicity

              D-BIOL, IMHS                                                                       01.12.2025   45
Atherosclerosis/ Cardiovascular Disease                                                                   !
• Monocyte recruitment after Endothelial
  activation (VCAM-1), monocytes enter the
  intima.
• Differentiation to macrophages. Macrophages
  take up oxidized LDL through phagocytosis,
  pinocytosis, scavenger receptors play an
  important role
• Foam cell formation. The macrophages «over-
  eat», lipid-loaded macrophages accumulate,
  formation of fatty streaks.
• Necrotic core formation. Impaired efferocytosis
  leads to cell death and plaque growth.
• Fibrous cap / instability. The lesion is «walled-
  off» which can lead to stable ischemic
  symptoms, but when the smooth muscle cap
  thins risk of rupture which can lead to sudden
  vascular occlusion
                                                      DOI: 10.1016/j.cell.2011.04.005
             D-BIOL, IMHS                                                               01.12.2025   46
Macrophages play a role in many more diseases                     !

Rule of thumb
• TRMs main players
  during homeostasis
• Mo-Macs main players
  during disease
  pathogenesis.

            D-BIOL, IMHS                        01.12.2025   47
Prof. Dr. Joel Zindel
Assistenzprofessor
joel.zindel@biol.ethz.ch

ETH Zürich
Institut für Molekulare Gesundheitswissenschaften (IMHS), D-BIOL
HPL F32.2
Otto-Stern-Weg 7
3098 Zürich
```

---

<!-- file: background/slides/02_TissueRepair_Part1.pdf -->

```text
D-BIOL

Tissue Repair Part I:
Injury
Prof. Dr. Joel Zindel
Assistant Professor (TT) for Tissue Repair
April 14th 2026
Notes for this lecture

  !   Central concepts — exam-relevant

      How we know: We look at the experimental data behind central paradigms. These slides are
      epistemologic in nature—how we know what we know—and should not be memorized for the
      exam.

      Nerd factor: Perspective or fun facts (slides with black background are from our own laboratory).
      Not to be committed to memory—although sometimes the most random facts stick best.

      Resources:
      - Zindel & Kubes 2020 Annu Rev Pathol 2020

           D-BIOL, IMHS                                                                      14.04.2026   2
Agenda – Tissue Repair
This agenda organises key concepts by when they are discussed — not as strict biological boundaries.

  LECTURE 1                                     LECTURE 2                                      LECTURE 3                                      LECTURE 4

                                                                                               Granulation
  Injury                                        Inflammation                                                                                  Remodelling
                                                                                               tissue
  seconds – minutes                             min – hours – days                             hours – days – weeks                           days – weeks – months

  • Definitions: homeostasis, injury,                                                          • Model A: Macrophage-fibroblast               • MMP/TIMP balance, collagen I/III
    regeneration, repair, and failure           • Injury detection                               circuits                                     • Myofibroblast resolution
    modes.                                      • macrophage cloaking and                      • Model B: Stem cell compartments              • Fibrosis vs. regeneration
  • The molecular basis of injury and             threshold gating                             • Fundamental repair processes
    injury detection: DAMPs, PAMPs,             • Coagulation and Complement
    and LAMPs.                                  • Thromboinflammation

                 Phases are overlapping and tissue-dependent — complement, macrophages, and adaptive immunity span multiple lectures and are discussed in context.

                                                                                                                                                                      13.04.2026   3
Learning Objectives — Lecture 1: Injury

• Students can define homeostasis, injury, repair, and regeneration, and distinguish the failure modes of
  insufficient repair (leakage/non-healing) and excessive repair (fibrosis/pathological scarring).
• Students can explain the conceptual basis of the danger/damage model — that the innate immune
  system detects molecular patterns rather than antigens, and responds to both foreign (PAMPs) and
  endogenous (DAMPs) danger signals.
• Students can describe the compartmentalisation principle underlying DAMP recognition — the “wrong
  neighbourhood principle” (localisation) and the “wrong shape principle” (conformation/modification) —
  and give one experimental example of each.
• Students can distinguish between cDAMPs and iDAMPs in terms of mechanism of release, cell state, and
  functional consequence, and explain why LAMPs do not fit the strict DAMP definition.
• Students can name representative DAMPs from major molecular categories (nucleic acids, proteins,
  lipids, metabolites) and describe their cognate receptors.

              D-BIOL, IMHS                                                                      13.04.2026   4
Definition: Tissue Homeostasis
                                                                                                       !

                                 Tissue Homeostasis The active maintenance of tissue structure
                                 and function within a defined set point.
                                 • Requires continuous energy input — not a passive
                                   equilibrium.
                                 • Defined by tissue-resident cells (tissue resident
                                   macrophages, fibroblasts, epithelium) sensing and
                                   correcting deviations.
                                 • Parameters maintained: organ function, barrier integrity,
                                   cell number, ECM composition, metabolic state.
                                 • Small deviations are corrected silently and consistently by
                                   local mechanisms (e.g. macrophage efferocytosis) and are
                                   a part of homeostasis.

         D-BIOL, IMHS                                                                 13.04.2026   5
Definition: Injury
                                                                                                           !
                         Tissue injury is a deviation from homeostatic set points that exceeds
                         the capacity of local homeostatic mechanisms to correct. — Medzhitov,
                         Nature 2008 & Cell 2010.
                         •   Causes:
                               •   Physical
                                       •   Trauma: e.g. surgery, accident
                                       •   Radiation (UV, Gamma)
                                       •   Thermal
                                       •   Sterile particulate (crystals, implants, foreign body)
                               •   Biochemical
                                       •   Exogenous toxins: drugs, venoms,
                                       •   Endogenous toxins: autoimmune efforts, enzymes, ROS,
                                           bile acids)
                                       •   Pathogen-driven cell death
                                       •   Deprivation (lack of oxygen, nutrients, growth factors)
                         •   Consequences: — Loss of structural integrity — Loss of tissue
                             function — Loss of homeostatic regulation

          D-BIOL, IMHS                                                                    13.04.2026   6
Definition: Regeneration*
                                                                                                                                              !
                                                         Regeneration is a heroic biological process that restores tissue
                                                         architecture and function in the face of day-to-day cell loss or the
                                                         aftershock of injury. Poss & Tanaka, Cell Stem Cell 2024.

                                                         Characteristics:
                                                         •   Restitutio ad integrum
                                                         •   Restores both function AND original architecture — layer by layer,
                                                             cell type by cell type
                                                         •   Involves morphogenetic programmes — positional identity, tissue
                                                             patterning, size control
                                                         •   Slow — quality prioritised over speed
                                                         •   Rare in adult mammals — default in: gut epithelium, liver (partial),
                                                             haematopoietic system, skin epidermis, mesothelium
                                                         •   Retained in lower vertebrates throughout adult life (zebrafish heart,
                                                             salamander limb)
*Teaching note—Regeneration: In clinical contexts the term regeneration is used to describe any successful healing, but in developmental biology
and regenerative medicine this strict definition is the gold standard.

                  D-BIOL, IMHS                                                                                               13.04.2026   7
Definition: Repair
                                                                                                         !
                         Tissue Repair is the restoration of tissue function and structural
                         continuity following injury, typically resulting in a functional but
                         architecturally imperfect scar. — Gurtner et al., Nature 2008
                         Characteristics:
                         •     Restores function — barrier integrity, mechanical continuity,
                               organ capacity.
                         •     Does not fully restore original architecture — collagen scar
                               replaces original ECM.
                         •     Speed prioritized over perfection — evolutionary design for acute
                               survival.
                         •     Outcome determined by injury type, tissue context, and systemic
                               factors (age, diabetes, nutrition).

          D-BIOL, IMHS                                                                  13.04.2026   8
Failure Modes of Repair
                                                                                                              !
                                   Failure modes of repair — when the repair programme encounters what
                                   it was not designed for
                                   Chronic non-healing wound — repair stalled
                                   •     Inflammatory phase cannot resolve → DAMPs not cleared
                                   •     Impaired macrophage switch
                                   •     Biofilm, ischaemia, neuropathy prevent progression
                                   Fibrosis — repair that never switches off
                                   •     Myofibroblasts persist → excess collagen deposition
                                   •     TGFβ loop not terminated → progressive ECM accumulation
Chronic   Fibrosis        Cancer   •     Macrophage-fibroblast circuit stuck in activation
Wound                              Cancer — uncontrolled proliferation
                                   •     Not strictly a failure mode of repair, but cancer hijacks repair
                                         machinery and has been likened to “wounds that do not heal" —
                                         Dvorak, NEJM 1986

           D-BIOL, IMHS                                                                      13.04.2026   9
Recap: Pattern Recognition

•Innate pattern recognition is germline-encoded — fixed, conserved, present from birth
•Recognises molecular patterns, not specific antigens — no clonal selection, no memory*
•Original paradigm: immune system detects foreignness (non-self) — Burnet & Fenner
•Revised paradigm: immune system detects danger / damage — Matzinger 1994
•PRRs respond to both PAMPs (pathogen-derived) and DAMPs (host-derived) — same machinery
•This is why sterile injury triggers inflammation — no pathogen required
*Nerd factor—Trained Immunity: We now know that innate cells (monocytes, NK cells) can undergo epigenetic reprogramming after exposure to
certain PAMPs (like β-glucan), leading to a "heightened" response to secondary infections. It isn’t "memory" in the V(D)J recombination sense, but it
functions similarly.

                   D-BIOL, IMHS                                                                                                  13.04.2026   10
Recap: Pattern Recognition Receptors (PRR)

                                                 •   Lipopolysaccharide (LPS) is a strong inducer in
                                                     gram-negative sepsis.
                                                 •   (Sultzer 1968) C3H/HeJ mice are resistant to LPS.
                                                 •   C3H/HeN controls, humans, and rats are LPS
                                                     susceptible.
                                                 •   (Beutler et al 1998) Positional cloning identified
                                                     position 712 P -> H (Pro712His) in TLR4 gene.
                                                        •   Proline: LPS-susceptible, very conserved
                                                        •   Histidine: LPS-resistant
   B. Sultzer, Nature 1968, Infect Immun. 1972
                                                 •   TLR4 = the paradigmatic PAMP receptor

 Poltorak, …, Beutler, Science 1998

                  D-BIOL, IMHS                                                                    13.04.2026   11
 Damage Associated Molecular Patterns DAMPS
 The compartmentalization principle
                                                                                                                                                      !

Localization («wrong neighborhood» principle)                                                  Conformation («wrong shape» principle)
                    Nucleus
                                         Cytosol

Mitochondria

                                                                                                                    •   Covalent modifications
                                                                                                                        (Oxidation, Acetylation,
                                                                               Hydrophobic          Polar side          Phosphorylation)
                                                                               core                 chains
                                                                                                                    •   Proteolytic cleavage

                Ubiquitous tool                                                                                     •   Crystallisation
                                                                                                                    •   Protein misfolding/
                                                                                               Hydrophobic              Aggregation
                                                                                               chains exposed

                Danger signal

                D-BIOL, IMHS   www.britannica.com, Molecular Biology of the Cell, Chapter 3.                                        13.04.2026   12
cDAMPs and iDAMPs
                                                                                                    •    (a) Injury => release of constitutively expressed DAMPS
                                                                                                         (cDAMPs)
                                                                                                    •    (b) Proposition of lifestyle associated molecular patterns
                                                                                                         (LAMPs) as alternative initiation event see teaching
                                                                                                         comment next slide
                                                                                                    •    (c) Immunostimulatory patterns are recognized by PRRs
                                                                                                         on both nonimmune cells and specialized immune
                                                                                                         sentinels. Ligation of PRRs leads to the secretion of
                                                                                                         proinflammatory cytokines (e.g., TNF-α and IL-1) as well
                                                                                                         as other inflammatory mediators.
                                                                                                    •    (d) Proinflammatory signals, such as IL-1 and TNF-α,
                                                                                                         induce programmed nonapoptotic cell death in
                                                                                                         parenchymal cells (necroptosis) as well as in leukocytes
                                                                                                         (referred to as pyroptosis, or NETosis in neutrophils).
                                                                                                         This leads to the induction and active (noncanonical)
                                                                                                         secretion of inducible DAMPs (iDAMPs).
Adapted from Zindel & Kubes 2020 Annu Rev Pathol 2020

                                                        Abbreviations: CIRBP, cold-inducible RNA binding protein; CPPD, calcium pyrophosphate dihydrate; HSP,
                                                        heat shock protein; HMGB1, high mobility group box 1; IL, interleukin; MSU, monosodium urate; mtDNA, mitochondrial DNA; NET,
                                                        neutrophil extracellular trap; PRR, pattern recognition receptor; TNF, tumor necrosis factor.
                    D-BIOL, IMHS                                                                                                                            13.04.2026     13
              Universal Building Plan

Body cavity

                                  Mesothelium ~ Serosa ~
                                  Peritoneum
                  Slippery Surface

                                     Mesothelium ~ Serosa ~
                                     Peritoneum
Anti-Podoplanin       500u
                      m
A Look Inside

                Fair Warning
                    Failure modes

                   Regeneration         Scar (Adhesion)
Leakage              «just right»           «too much
                                            repair»
«Not enough
repair»

                     Repair Spectrum

$$ Health Burden                       $$ Health Burden
Macrophage Activation

                        Injury
    Example «wrong neighborhood»: ATP as cDAMP and iDAMP (II)

cDAMP

        Wang and Kubes, Cell 2016 Figure S2
                                                    Wang and Kubes, Cell 2016 Figure 3

                                                          •   (Fig. S2 C and D) Peritoneal macrophages
                                                              (F4/80hi CD11b+ cells) are recruited to injuries.
                                                          •   (Fig 3 B) This recruitment can be inhibited with
                                                              Apyrase and ATP-receptor antagonists.
iDAMP
                                                          •   (Fig 1) Calcium signaling can be induced in
                                                              macrophages in culture using photo-uncaging of
                                                              caged IP3 (white box in A and B, red curve in C
                                                              and D). This induces a Calcium wave in the
                                                              neighboring cells (black curves in C and D) in an
                                                              ATP-dependent manner.
        Zumerle et al. Cell Reports 2019 Figure 1

                     D-BIOL, IMHS                                                              13.04.2026   19
Calcium signaling

                                                Green: GCaMP6f (Ca2+ wave)

   GCaMP: Calmodulin GFP Fusion Protein

                                                           Injur
                                                             y
                                          Red: F4/80 Macrophages, Blue: SHG Collagen

           D-BIOL, IMHS                                                                13.04.2026   20
Example «wrong shape»: Hyaluronan

                                          •   Hyaluronan (HA), a ubiquitously distributed ECM
                                              component, is broken down into lower m.w. fragments
                                              (LMW HA) upon injury.
                                          •   LMW HA activates innate immune response (MIP-1α =
                                              CCL3 = pro-inflammatory chemoattractant).
                                          •   (a and b) Peritoneal Excudate Cells (PEC) from LPS-
                                              insensitive (TLR4-/-) mice* show pro-inflammatory
                                              response to LMW HA but not to uncleaved HA.
                                          •   (c) The response in wild-type dendritic cells (from C57Bl/6
                                              mice) to LMW HA is substantial, almost as high as LPS.
                                          •   (d and e) The response does not depend on TLR4 (d) and
                                              does not depend on CD44 (e).
                                          •   In the other figures they show that LMW HA activates the
                                              innate immune response via TLR-2 in a MyD88 NF-κB-
                                              dependent pathway

                                          *role of TLR4 contested for different HA fragment sizes
     Scheibner et al., J. Immunol. 2006
            D-BIOL, IMHS                                                                 13.04.2026   21
Example: Lifestyle Associated Molecular Patterns LAMPs

Polymers                               Ceramics           Metals

                 These materials were not present during evolution
    DAMPS Overview (I)
 Molecular pattern                                Receptor                             Physiological purpose                     Role in disease / treatment
                                                                                                                                                                                                            !
 Intracellular DAMPs (cDAMPs)

  Nucleus
 Double-stranded DNA                              TLR9, AIM2, cGAS → STING             Damage surveillance                       TLR antagonists, DNases; STING inhibitors (clinical trials)

 HMGB1                                            TLR2, TLR4, TLR9, RAGE, CD24         Damage surveillance                       Neutralising antibodies, TLR4 antagonists

 Histones                                         TLR2, TLR4                           Damage surveillance                       TLR antagonists; role in sepsis-DIC

 SAP130                                           CLEC4E (Mincle)                      Damage surveillance                       —

 Self RNA (mRNA, miRNA, Z-RNA)                    MDA5, RIG-I, ZBP1, TLR7, TLR8        Shielded from immune recognition under    Aicardi-Goutières syndrome (ADAR1 deficiency); neurodegeneration;
                                                                                       homeostasis by RNA-binding proteins and   tumour progression
                                                                                       modification

  Mitochondria
 Mitochondrial DNA (mtDNA)                        TLR9, NLRP3, cGAS → STING            Damage surveillance                       TLR antagonists, DNases; STING inhibitors; monocyte tolerance in MI

 Mitochondrial N-formyl peptides                  FPR1                                 DAMP gradient, necrotaxis                 Antibodies, honokiol

 Cytochrome c                                     Unknown                              Damage signal                             Potential marker; γ-tocotrienol

 Cardiolipin                                      NLRP3                                Mitochondrial membrane integrity signal   Barth syndrome; cancer; obesity; Alzheimer's disease

  Cytosol
 ATP                                              P2 receptors (P2X7, P2Y)             Damage surveillance, DAMP gradient        P2X receptor inhibitors

 S100 calcium-binding proteins                    RAGE                                 Secondary messenger                       Antibodies

 K⁺ ions                                          K⁺ channels → NLRP3                  Secondary messenger                       Inflammasome activation

 CIRBP                                            TLR4–MD2 complex                     Stress signal                             Inflammatory response in shock and sepsis

 Thioredoxin                                      Many                                 Redox signal                              Cancer, viral diseases, aging

Adapted from Zindel & Kubes 2020 Annu Rev Pathol 2020. Abbreviations: cDAMP, constitutively expressed DAMP; iDAMP, inducible DAMP; HMGB1, high-mobility group box-1; CIRBP, cold-inducible
RNA-binding protein; cGAS, cyclic GMP-AMP synthase; STING, stimulator of interferon genes; FPR1, formyl peptide receptor 1; ECM, extracellular matrix; SHAP, serum-derived hyaluronan-associated
protein; ARDS, acute respiratory distress syndrome; FPP, farnesyl pyrophosphate; GGPP, geranylgeranyl pyrophosphate; SR-A, scavenger receptor A; TCA, tricarboxylic acid cycle; LAMP, lifestyle-
associated molecular pattern.
                                   D-BIOL, IMHS                                                                                                                                          13.04.2026    23
  DAMPS Overview (II)
                                                                                                                                                                                                   !
 Molecular pattern                          Receptor                                   Physiological purpose                   Role in disease / treatment

 Inducible DAMPs (iDAMPs) — secreted upon stress

 Heat shock proteins (hsp60, hsp70,         TLR2, TLR4, CD91, CD14, CD40, CD24         Signal amplification, DAMP gradient     Antibodies; anti-cancer immune response
 hsp90, gp96, calreticulin)

 Defensins                                  CCR6, TLR4                                 DAMP gradient                           Antagonists, antibodies

 Galectins                                  CD2                                        Signal amplification                    Cancer, fibrosis, chronic inflammation

 IL-1α                                      IL-1R                                      Feedforward amplification               Sepsis; anakinra

 Lysophosphatidylserine (LysoPS)            GPR34                                      Released by apoptotic cells —           Colitis; skin wound repair
                                                                                       promotes tissue repair
 Extracellular DAMPs — matrix-derived

 Short-fragment hyaluronan                  CD44–TLR4–MD2, TLR2                        Damage surveillance, DAMP gradient      TLR antagonists, hyaluronidase

 Biglycan                                   TLR2, TLR4                                 Damage surveillance                     —

 Versican                                   TLR2                                       Damage surveillance                     Enhances tumour metastasis

 Heparan sulfate                            TLR4                                       Damage surveillance                     Alzheimer's disease

 ECM fragments / matricryptins              CD14, TLR4, SHAP                           Damage surveillance, DAMP gradient      Autoimmune diseases; potential anti-tumour properties
 (collagen, elastin, laminin)

Adapted from Zindel & Kubes 2020 Annu Rev Pathol 2020. Abbreviations: cDAMP, constitutively expressed DAMP; iDAMP, inducible DAMP; HMGB1, high-mobility group box-1; CIRBP, cold-inducible
RNA-binding protein; cGAS, cyclic GMP-AMP synthase; STING, stimulator of interferon genes; FPR1, formyl peptide receptor 1; ECM, extracellular matrix; SHAP, serum-derived hyaluronan-associated
protein; ARDS, acute respiratory distress syndrome; FPP, farnesyl pyrophosphate; GGPP, geranylgeranyl pyrophosphate; SR-A, scavenger receptor A; TCA, tricarboxylic acid cycle; LAMP, lifestyle-
associated molecular pattern.

                             D-BIOL, IMHS                                                                                                                                    13.04.2026     24
    DAMPS Overview (III)                                                                                                                                                                                             !
Molecular pattern                               Receptor                                       Physiological purpose                       Role in disease / treatment

Inter-organ DAMPs

DAMPs from distal tissues / organs (e.g.        Same PRRs as local DAMPs (TLR9, RAGE,          Trans-organ danger broadcast —              Multi-organ failure, remote ischaemic injury, ARDS after
circulating mtDNA, HMGB1)                       TLR4)                                          physiological purpose debated               pancreatitis; therapeutic window being defined

Endogenous LAMPs — accumulate with lifestyle / metabolic disease

Cholesterol crystals                            NLRP3, CD36                                    Unclear                                     Atherosclerosis, cardiovascular disease

Uric acid / monosodium urate crystals           NLRP3                                          May physiologically act as a cDAMP          Gout; colchicine, IL-1 blockade (anakinra, canakinumab)

Calcium pyrophosphate dihydrate                 NLRP3                                          Unclear                                     Pseudogout
crystals
Oxidized lipoproteins (oxLDL)                   TLR, SR-A, CD36, active component oxPAPC       Unclear                                     Atherosclerosis; statins
                                                activates non-canonical NLRP3 via CD14
Prions / prion-like signals (e.g. β-            NLRP3, CD36, RAGE, NF-κB (extracellular)       Physiological iDAMP?                        Alzheimer's disease, Creutzfeldt-Jakob disease
amyloid)
Metabolite-derived DAMPs: FPP, GGPP             NLRP3, mTOR / HIF-1α axis                      Unclear — possibly metabolic stress         Inflammaging, trained immunity, atherosclerosis; statins (block
(mevalonate pathway); succinate,                                                               sensing; may drive trained immunity         FPP/GGPP), mTOR inhibitors, LPS-induced lung injury, airway
fumarate, citrate (TCA cycle), UPD-                                                                                                        inflammation, sepsis.
glucose
Exogenous LAMPs — environmental / iatrogenic exposures

Silica particles, asbestos particles            NLRP3                                          None (no evolutionary design)               Frustrated phagocytosis, granuloma, silicosis, asbestosis

Biomaterials / implants                         Plasma proteins → complement receptors,        None (no evolutionary design)               Foreign-body reaction, fibrous capsule; biomaterial surface
                                                TLR                                                                                        engineering

Teaching note — LAMP: The term 'LAMP' was proposed in Zindel & Kubes 2020 to distinguish molecules that accumulate due to modern lifestyle or iatrogenic exposure from classical DAMPs released by acute cell
death. The key distinction: LAMPs cannot be cleared, so they drive chronic sterile inflammation. The term has been cited in ~15–20 papers (Exp Mol Med 2025; Front Immunol 2021) but is NOT yet standard
nomenclature. Students should understand the concept — not memorise the acronym as settled fact. This is a live example of how scientific vocabulary is proposed and debated.

Teaching note — Inter-organ DAMPs: The concept that circulating DAMPs from a distal organ can drive sterile inflammation elsewhere is well-supported (Zhou et al. 2024) but the physiological purpose remains
debated. Is this an evolved systemic alarm, or pathological spillover?

                                 D-BIOL, IMHS                                                                                                                                                13.04.2026         25
Learning Objectives — Lecture 1: Injury

• Students can define homeostasis, injury, repair, and regeneration, and distinguish the failure modes of
  insufficient repair (leakage/non-healing) and excessive repair (fibrosis/pathological scarring).
• Students can explain the conceptual basis of the danger/damage model — that the innate immune
  system detects molecular patterns rather than antigens, and responds to both foreign (PAMPs) and
  endogenous (DAMPs) danger signals.
• Students can describe the compartmentalisation principle underlying DAMP recognition — the “wrong
  neighbourhood principle” (localisation) and the “wrong shape principle” (conformation/modification) —
  and give one experimental example of each.
• Students can distinguish between cDAMPs and iDAMPs in terms of mechanism of release, cell state, and
  functional consequence, and explain why LAMPs do not fit the strict DAMP definition.
• Students can name representative DAMPs from major molecular categories (nucleic acids, proteins,
  lipids, metabolites) and describe their cognate receptors.

              D-BIOL, IMHS                                                                      13.04.2026   26
Prof. Dr. Joel Zindel
Assistenzprofessor
Joel.zindel@biol.ethz.ch

ETH Zürich
Institut für Molekulare Gesundheitswissenschaften (IMHS), D-BIOL
HPL F32.2
Otto-Stern-Weg 7
8098 Zürich
```

---

<!-- file: background/slides/03_TissueRepair_Part2.pdf -->

```text
D-BIOL

Tissue Repair Part II

Prof. Dr. Joel Zindel
Assistant Professor (TT) for Tissue Repair
April 14th 2026
Notes for this lecture

  !   Central concepts — exam-relevant

      How we know: We look at the experimental data behind central paradigms. These slides are
      epistemologic in nature—how we know what we know—and should not be memorized for the
      exam.

      Nerd factor: Historical or medical perspective or fun facts (slides with black background are from
      our own laboratory). Not to be committed to memory—although sometimes the most random
      facts stick best.

           D-BIOL, IMHS                                                                       14.04.2026   2
Agenda – Tissue Repair
This agenda organises key concepts by when they are discussed — not as strict biological boundaries.

  LECTURE 1                                     LECTURE 2                                      LECTURE 3                                      LECTURE 4

                                                                                               Granulation
  Injury                                        Inflammation                                                                                  Remodelling
                                                                                               tissue
  seconds – minutes                             min – hours – days                             hours – days – weeks                           days – weeks – months

  • Definitions: homeostasis, injury,                                                          • Model A: Macrophage-fibroblast               • MMP/TIMP balance, collagen I/III
    regeneration, repair, and failure           • Injury detection                               circuits                                     • Myofibroblast resolution
    modes.                                      • macrophage cloaking and                      • Model B: Stem cell compartments              • Fibrosis vs. regeneration
  • The molecular basis of injury and             threshold gating                             • Fundamental repair processes
    injury detection: DAMPs, PAMPs,             • Coagulation and Complement
    and LAMPs.                                  • Thromboinflammation

                 Phases are overlapping and tissue-dependent — complement, macrophages, and adaptive immunity span multiple lectures and are discussed in context.

                                                                                                                                                                      13.04.2026   3
Learning Objectives — Lecture 2: Inflammation

• Students can explain why tissue-resident macrophages are the primary sensors of sterile injury DAMPs
  — and why other tissue-resident immune cells (e.g. adaptive TRICs, NK/iNKT, ILCs, mast cells) are not,
  using the concepts of PRR repertoire breadth and network architecture.
• Students can describe the concept of macrophage cloaking as an operational definition of threshold
  gating — explain the experimental evidence from intravital microscopy, and articulate why the molecular
  basis of the threshold remains incompletely defined.
• Students can explain how the coagulation and complement cascades each function as DAMP detection
  systems — identifying the specific DAMP trigger for each pathway and explaining why this qualifies as
  DAMP logic.
• Students can distinguish between immunothrombosis and thromboinflammation — define each term,
  explain how coagulation, complement and cellular innate immunity converge into one integrated
  intravascular defense, and give examples of physiological output and failure modes.
• Students can explain why resolution of inflammation is active and programmed rather than passive
  decay.

              D-BIOL, IMHS                                                                      13.04.2026   4
Recap: DAMPs                                                                                                        !
                                                        •   Sensing: Immunostimulatory patterns are
                                                            recognized by PRRs on both nonimmune cells
                                                            and specialized immune sentinels. Ligation of
                                                            PRRs leads to the secretion of proinflammatory
                                                            cytokines (e.g., TNF-α and IL-1) as well as other
                                                            inflammatory mediators.

Adapted from Zindel & Kubes 2020 Annu Rev Pathol 2020

                    D-BIOL, IMHS                                                                13.04.2026      5
  Who detects DAMPs? A systematic look at tissue resident immune cells.                                          !
                                                     No DAMP sensors by design:
                                                     • T-cell (TRM), B-cell (BRM): adaptive immunity
                                                     • NK, iNKT, tr-γδT: killers, not sensors; limited PRR
                                                       repertoire
                                                     • ILC: cytokine responders, not primary PRR-expressors
                                                     Partial DAMP sensors — context-dependent:
                                                     • MAIT: narrow DAMP PRR repertoire, can be activated
                                                       TCR-independent, important for repair downstream of
                                                       macrophages
                                                     • mast cell: narrow DAMP PRR repertoire, mostly
                                                       excellent barrier alarm, FcεRI/complement-dominant;
                                                     Best sensors: Tissue Resident Macrophages (TRM)
                                                     • Gap-less, body-wide network
                                                     • Broadest PRR repertoire (TLRs, NLRP3, cGAS-STING,
Li et al. Signal Transduction and Targeted Therapy     scavenger receptors)
                                                     • First responder in all sterile injury IVM models

                        D-BIOL, IMHS                                                            13.04.2026   6
Recap: Efferocytosis                                                                                                            !
                                                             •   Daily, billions of cells die in the tissue by undergoing
                                                                 apoptosis, yet apoptotic cells are rarely observed in
                                                                 homeostasis.
                                                             •   Efferocytosis that efficiently clears apoptotic cells
                                                                 without causing inflammation.
                                                             •   Efferocytosis is a well-defined molecular event:
                                                                 − Healthy cells express CD47, a «don’t eat me
                                                                   signal» recognized by SIRP1α on phagocytes
                                                                 − Apoptotic cells express «eat me signals» the
                                                                   most important is Phosphatidylserine (PS)
                                                                   which is recognized by TIM4 and many others
                                                                   (Figure)
                                                             •   The process is anti-inflammatory characterized by
                                                                 the release of TGFb, IL-10, PGE2 and the inhibition
                                                                 of inflammatory cytokines such as TNF, IL1b, IL6

Injury and Efferocytosis both involve cell death and macrophages — yet one is silent and the other triggers
full inflammation. What sets the threshold?

             D-BIOL, IMHS                                                                                      14.04.2026   7
  The threshold question

Uderhardt et al. Cell 2019 (Figure 3)
• Neutrophil swarming as operational readout of threshold breach — all-or-nothing
• (A) Tissue Resident Macrophages (TRMs) cloak microlesions within minutes via pseudopod extension — without moving their
  cell body. +DT = diphtheriae toxin depletion of macrophages.
• Cloaking is sequentially DAMP-driven: ATP (sensing) → RAGE ligands (convergence)
• Threshold is lesion-size and TRM-density dependent — not a fixed molecular switch
• (B) Failure of cloaking → collateral neutrophil damage → secondary monocyte containment
• molecular basis of the threshold remains incompletely defined — an open and fundamental question
                   D-BIOL, IMHS                                                                             13.04.2026   8
 The threshold question

(Movies, content in previous slide explained or check out here!

 Uderhardt et al. Cell 2019

                       D-BIOL, IMHS                               13.04.2026   9
Transendothelial leukocyte recruitment to sterile injuries                                                                               !
                                                                                      •   Cloaking failure → threshold breached
                                                                                      •   Sentinel-derived TNF/IL-1 endothelial
                                                                                          activation: E/P-selectin upregulation, ICAM-
                                                                                          1/VCAM-1 expression → chemokine
                                                                                          presentation (CXCL1/2)
                                                                                      •   Neutrophils first: transendothelial migration
                                                                                          (same cascade as classical immunology)
                                                                                      •   In the tissue: neutrophils follow the DAMP
                                                                                          gradients (P2R, TLR9, A3R, LTB4R) → reach
                                                                                          injury site
                                                                                      •   First neutrophils undergo inflammatory cell
                                                                                          death (e.g. NETosis) → iDAMP release (ATP,
       *                                                                                  granule proteins) → feedforward amplification
                                                                                          of swarming
                                                                                      •   Monocytes second wave: CCR2hi/CX3CR1lo
                                                                                          recruited via CCL2 → will convert to
                                                                                          macrophages (discussed next lecture)
                                                                                      •   This figure is simplified — additional cells
                                                 Adapted from Zindel & Kubes              (mast cell degranulation, NK, ILC) contribute
                                                 2020 Annu Rev Pathol 2020                but are not shown.

           *Nerd factor—Perivascular mast cells: degranulation/TNF to activate endothelium and provide
                                                                                                                      13.04.2026   10
           perivascular DAMP relay: bridging of tissue alarm to vascular activation.
                      Unconventional immune cell recruitment
Canonical Immune cell migration     Peritoneal Macrophages migrate like
                                    platelets

           Damage     LyzM-GFP
           Collagen
     The coagulation pathway is a DAMP detection system                                               !
                                                       • Coagulation is constitutively pre-
                                                         positioned — activates within seconds,
DAMPs: Exposed collagen, DNA,                            parallel to cellular response
polyphosphates.                                        • Extrinsic pathway trigger = DAMP by
                                                         compartmentalization — TF normally
                                                         hidden behind intact endothelium on
                                                         subendothelial fibroblasts/pericytes;
                                                       • Intrinsic/contact pathway trigger =
                                  DAMP: TF               cDAMPs directly — FXII activated by
                                  compartimentalized     exposed collagen, extracellular DNA,
                                                         polyphosphates from necrotic cells
                                                       • Downstream link to inflammation

                                                                                    13.04.2026   12
Inflammation → Coagulation                                                                                 !
                                                               •   Proinflammatory cytokines (IL-6, TNF-
                                                                   α) → TF upregulation on monocytes and
                                                                   microparticles from activated
                                                                   platelets/endothelium → TF:FVIIa →
                                                                   thrombin → fibrin (shown in mice,
                                                                   chimpanzees, and humans)
                                                               •   Simultaneously, natural anticoagulants
                                                                   are downregulated: TNF-α reduces TFPI,
                                                                   APC, antithrombin → coagulation is no
                                                                   longer counterbalanced
                                                               •   Fibrinolysis is suppressed: TNF-α/IL-
                                                                   1β → ↑PAI-1, ↓tPA production by
                                                                   endothelial cells → fibrin persists
                                                               •   Net result: massive procoagulant shift
                                                                   — more fibrin generated, less inhibited,
                                                                   less cleared

                 Choi et al, SWISS MED WKLY 2006;136:139–144
Coagulation → Inflammation                                                                                     !
                                                             •   Coagulation proteases activate protease-
                                                                 activated receptors (PAR-1 to -4) on
                                                                 mononuclear cells, endothelium, and others
                                                                 — translating coagulation signals into
                                                                 inflammatory output
                                                             •   Thrombin → PAR-1 (best described): ↑IL-6,
                                                                 IL-8, MCP-1; NF-κB-dependent upregulation
                                                                 of adhesion molecules → leukocyte adhesion
                                                             •   FXa/TF-FVIIa complex → PAR-2: pro-
                                                                 inflammatory effects in macrophages,
                                                                 neutrophil infiltration, ↑TNF-α and IL-1β
                                                             •   Fibrin(ogen) and fibrin degradation products
                                                                 activate macrophages via TLR4. Molecular
                                                                 mechanism not fully resolved (Smiley et al. J
                                                                 Immunol 2001)
               Choi et al, SWISS MED WKLY 2006;136:139–144   •   Creates a self-amplifying feedforward loop:
                                                                 inflammation drives coagulation drives
                                                                 inflammation
       The complement system: a DAMP detection and amplification system                                                            !
                                                                •   Complement is constitutively expressed in plasma,
                                                                    activates within seconds, parallel to coagulation and cellular
                                                                    response.
Apoptotic cells,         Aberrant              Necrotic cells
DNA, PS                  Glycocalyx                             •   Three pathways, all detect DAMPs — via different logic:
                                                                    •     Classical pathway: C1q is a soluble PRR — directly
                                                                          binds apoptotic cells, exposed DNA and
                                                                          phosphatidylserine (PS) on damaged cells,
                                                                          independently of antibody (Nauta et al. Eur J Immunol
                                                                          2002; Navratil et al. J Immunol 2001)
                                                                    •     Lectin pathway: MBL and ficolins recognize aberrant
                                                                          glycocalyx patterns on necrotic and apoptotic cells in
                                                                          addition to microbial surfaces (Nauta et al. Eur J
                                                                          Immunol 2003)
                                                                    •     Alternative pathway: healthy cells constitutively
                                                                          express CD55, CD59, CD46 → suppress C3 tick-over.
                                                                          Necrotic cells lose these regulators → complement
                                                                          proceeds unopposed → missing inhibitory signal =
                                                                          DAMP logic (Elward & Gasque J Biol Chem 2005)

       Trouw et al. Nature reviews rheumatology, 2017           •   All three pathways converge at C3 → link to inflammation

                           D-BIOL, IMHS                                                                          13.04.2026   15
   Thromboinflammation*: convergence of three parallel systems                                                                                  !
      Also: sterile
      injury                                                                        •   Thromboinflammation* = convergence of coagulation,
                                                                                        complement and cellular immunity into one integrated
                                                                                        process.
                                                                    Also: sterile •     Trigger-agnostic machinery — whether initiated by
                                                                    injury              PAMPs or DAMPs, the molecular pathways are identical
                                                                                    •   Monocytes → PRR activation → TF decryption → extrinsic
                                                                                        pathway (path a) + NLRP3 → IL-1β/IL-18 (path b)
                                                                                    •   Neutrophils → NETs → FXII activation (path c) → contact
                                                                                        pathway; NETs bind VWF → platelet recruitment (path d);
                                                                                        NE/MPO cleave TFPI/thrombomodulin → anticoagulant
                                                                                        brake removed (path e)
                                                                                    •   Platelets (Thrombocytes) → activated by C3a/C5a (path f)
                                                                                        → release PEVs, polyphosphates → feedforward (path g)
                                                                                    •   Physiological output fibrin-immune cell scaffold
                                                                                        •      pathogen/debris isolation and killing
                                                                                        •      Required for repair!
Bonaventura et al., Nat Rev Immunol 2021
*Terminology note: Immunothrombosis (Engelmann & Massberg 2013) = the               •   Failure modes:
physiological process — thrombosis as an active tool of innate immunity.
                                                                                        •      Disseminated intravascular coagulation, e.g. COVID-
Thromboinflammation = the pathological deviation when immunothrombosis
                                                                                               19 coagulopathy
becomes uncontrolled. This slide shows both: the physiological machinery (figure)
and its failure mode (red bullet).                                                      •      Aberrant repair

                      D-BIOL, IMHS                                                                                            13.04.2026   16
                        Thromboinflammation in the peritoneal cavity

Neutrophils (turbidity)                    Cytokines     Macrophages, Fibrin, and later more
                                                         immune cells

                  www.springermedizin.de

                                                       Vega Perez et al Immunity 2021
                             Thromboinflammation in the peritoneal cavity

                                                   Fibrin

                    Injury

                      Thromboinflammation:
                       Fibrin + Immune cells

Hellebrekers 2011
Fibrin Deposition and Scar Formation

                                  Definition Adhesion/
                                  Maladaptive fibrotic
                                  scarring: Irreversible
                                  fibrotic scar tissue that
                                  connects two surfaces of
                                  the body that are usually
                                  separate.

Hellebrekers 2011
                 Adhesions are a massive clinical problem

                                                                          #1 Cause of bowel obstruction

                                                                          #1 Cause of infertility

                                                                          3.8%      Re-Operations

                                                                                    Re-Admissions
                                                                          10%
                                                                                   More expensive than
                                                                          CHF      gastric or rectal cancer

                                                                          No cure

Zwicky 2021, Menzies 1990, Beck 2000, Barmparas 2010, Ellis 1999, Sulaiman 2001                         20
  Lipid mediator class switch: Discovery of resolvins

                                            •   What does the body actually produce during
                                                resolution? — used unbiased lipidomics of resolving
                                                exudates
                                            •   (left panel) During the resolution phase, aspirin-
                                                treated mice convert DHA (omega-3) → novel
                                                compounds: 17R-HDHA and its derivatives
                                                (dominant peak in chromatogram)
                                            •   These compounds were named resolvins —
                                                resolution phase interaction products
                                            •   (right panel) Resolvins suppress pro-inflammatory
Serhan CN et al. JEM 2002
                                                cytokine production (IL-1β) at picomolar
                                                concentrations — IC50 ~50 pM.
                                            •   Key conceptual insight: aspirin reprograms COX-2
                                                — same enzyme, same substrate (DHA), but
                                                acetylation switches the product from pro-
                                                inflammatory 13-HDHA → pro-resolving 17R-HDHA
                                            •   Resolution is therefore not passive decay — it is
                                                actively switched on by a new biosynthetic program

                            D-BIOL, IMHS                                                   13.04.2026   21
Resolution of Inflammation is active and programmed                                                                                                                                         !
                          Onset                                               Resolution                                                     Failure modes

                   Minutes → hours                                              Hours → days                                                      If unresolved

 Pro-inflammatory signals                            Lipid mediator class switch                                                  Chronic inflammation
 Cytokines, chemokines                               PGE₂/LTB₄ → lipoxins, resolvins, protectins (SPMs)                           Resolution failure

 Cell adhesion molecules                             NF-κB / TLR signalling off                                                   Fibrosis
 E/P-selectin, ICAM-1                                Pro-inflammatory mRNA destabilized (TTP, ZC3H12A)                            Excess fibrin/collagen deposition

 Neutrophil recruitment                              Neutrophil clearance                                                         Adhesions
 Swarming, NETosis                                   Apoptosis + efferocytosis by macrophages                                     Maladaptive fibrotic scar — next slides

 Anti-inflammatory brakes                            Reverse migration                                                            Thromboinflammation
 IL-10, TGF-β, cortisol                              Neutrophils re-enter circulation → lung (transient) → bone marrow →          DIC, MI, ARDS, COVID-19
                                                     apoptosis

 Immunothrombosis
 Fibrin-immune cell scaffold — required for repair   Macrophage reprogramming
                                                     Inflammatory → repair/efferocytic phenotype (→ Lecture 3)

                                                     Fibrinolysis
                                                     moC/LPM-mediated — provisional scaffold removed

                                                                                                                           Adapted from Fullerton & Gilroy, Nat Rev Drug Discov 2016

                          D-BIOL, IMHS                                                                                                                                13.04.2026       22
Learning Objectives — Lecture 2: Inflammation

• Students can explain why tissue-resident macrophages are the primary sensors of sterile injury DAMPs
  — and why other tissue-resident immune cells (e.g. adaptive TRICs, NK/iNKT, ILCs, mast cells) are not,
  using the concepts of PRR repertoire breadth and network architecture.
• Students can describe the concept of macrophage cloaking as an operational definition of threshold
  gating — explain the experimental evidence from intravital microscopy, and articulate why the molecular
  basis of the threshold remains incompletely defined.
• Students can explain how the coagulation and complement cascades each function as DAMP detection
  systems — identifying the specific DAMP trigger for each pathway and explaining why this qualifies as
  DAMP logic.
• Students can distinguish between immunothrombosis and thromboinflammation — define each term,
  explain how coagulation, complement and cellular innate immunity converge into one integrated
  intravascular defense, and give examples of physiological output and failure modes.
• Students can explain why resolution of inflammation is active and programmed rather than passive
  decay.

              D-BIOL, IMHS                                                                      13.04.2026   23
Prof. Dr. Joel Zindel
Assistenzprofessor
Joel.zindel@biol.ethz.ch

ETH Zürich
Institut für Molekulare Gesundheitswissenschaften (IMHS), D-BIOL
HPL F32.2
Otto-Stern-Weg 7
8098 Zürich
```

---

<!-- file: background/slides/04_TissueRepair_Part3_GranulationTissue.pdf -->

```text
D-BIOL

Tissue Repair Part III

Prof. Dr. Joel Zindel
Assistant Professor (TT) for Tissue Repair
April 20th 2026
Notes for this lecture

  !   Central concepts — exam-relevant

      How we know: We look at the experimental data behind central paradigms. These slides are
      epistemologic in nature—how we know what we know—and should not be memorized for the
      exam.

      Nerd factor: Historical or medical perspective or fun. Not to be committed to memory—although
      sometimes the most random facts stick best.

      Resources: Robbins Basic Pathology, Tenth Edition, Chapter TISSUE REPAIR

      Disclaimer on Generalizability: The molecular and cellular paradigms described herein (e.g., the iNKT-
      mediated macrophage switch and the CSF1-PDGF circuit) represent high-fidelity models of tissue repair.
      While these 'logic gates' appear conserved across vertebrates, much of the foundational experimental data is
      derived from specific injury models (predominantly liver and skin). Application to other organ systems should
      account for tissue-specific niche factors and varying immune cell ontogenies.

            D-BIOL, IMHS, Zindel                                                                         20.04.2026   2
Agenda – Tissue Repair
This agenda organises key concepts by when they are discussed — not as strict biological boundaries.

  LECTURE 1                                       LECTURE 2                                    LECTURE 3                                      LECTURE 4

                                                                                               Granulation
  Injury                                          Inflammation                                                                                Remodelling
                                                                                               tissue
  seconds – minutes                               min – hours – days                           hours – days – weeks                           days – weeks – months

  • Definitions: homeostasis, injury,                                                          • The macrophage switch:                       • MMP/TIMP balance, collagen I/III
    regeneration, repair, and failure             • Injury detection                             macrophages subtypes in repair               • Myofibroblast resolution
    modes.                                        • macrophage cloaking and                    • Macrophage-fibroblast circuit                • Fibrosis vs. regeneration
  • The molecular basis of injury and               threshold gating                           • Provisional Matrix
    injury detection: DAMPs, PAMPs,               • Coagulation and Complement                 • Angiogenesis
    and LAMPs.                                    • Thromboinflammation                        • Neural regulation of repair
                                                                                               • Collagen III
                                                                                               • Failure modes

                 Phases are overlapping and tissue-dependent — complement, macrophages, and adaptive immunity span multiple lectures and are discussed in context.

                           D-BIOL, IMHS, Zindel                                                                                                                       20.04.2026   3
Learning Objectives — Lecture 3: Granulation Tissue

• Students can describe the macrophage-fibroblast two-cell circuit — key signals, three stable states,
  separatrix — and explain why injury requires circuit reconstruction from scratch.
• Students can explain the monocyte-to-macrophage class switch, clarify that CX3CR1 is a maturation not
  a polarisation marker, and describe the iNKT/CD1d/IL-4 mechanism with its tissue-specific
  generalisations.
• Students can distinguish Folr2+ repair macrophages from Trem2+/Spp1+ scar-associated
  macrophages by phagocytic cargo, signature, and tissue outcome.
• Students can define the myofibroblast as a phenotype, describe αSMA stress fibre formation, name two
  precursor sources including MMT, and explain the mechanical positive feedback loop driving persistence.
• Students can compare the chemical and mechanical views of myofibroblast activation — driver,
  persistence mechanism, therapeutic target, weakness — and state the synthesis.
• Students can distinguish Model A (functional repair) from Model B (regeneration) in terms of speed,
  fidelity, and cellular requirements

              D-BIOL, IMHS, Zindel                                                              20.04.2026   4
   Recap: Phases of Repair                                              !

Lecture 1 and 2
                                         Lecture 3
                                                     Lecture 4

                  D-BIOL, IMHS, Zindel                 20.04.2026   5
    Model: Macrophage Fibroblast Circuits                                                                                  !

                                                             Teaching Note-link to Prof. Werner lecture: this is
Severe Injury   https://doi.org/10.1016/j.cell.2018.01.015
                                                             a classical double paracrine loop
                D-BIOL, IMHS, Zindel                                                                      20.04.2026   6
             Macrophage Switch: the phenomenon

             Focal liver injury

CCR2-RFP

CX3CR1-GFP

                                                   https://doi.org/10.1084/jem.20141539
                            D-BIOL, IMHS, Zindel                                          20.04.2026   7
               Macrophage Switch: iNKT cells and glycolipid self-antigens

             Focal liver injury

Cxcr6GFP/+

               https://doi.org/10.1016/j.immuni.2017.09.016

                              D-BIOL, IMHS, Zindel                          20.04.2026   8
Macrophage Switch: iNKT cells and glycolipid self-antigens

https://doi.org/10.1016/j.immuni.2017.09.016
             D-BIOL, IMHS, Zindel                            20.04.2026   9
   Macrophage Switch: Overview of signals                                                                                                                                           !
                                                      Receptor on
Signal          Source             Tissue context                           Mechanism / output                      Reference
                                                      macrophage
Common logic: tissue-resident lymphocytes

                                                                            STAT6 → CCR2→CX3CR1                     Liew et al. Immunity 2017
IL-4 / IL-13    iNKT cells         Liver              IL-4Rα / IL-13Rα1
                                                                            conversion                              doi:10.1016/j.immuni.2017.09.016

                                                                            STAT6 → repair gene
IL-4 / IL-13    ILC2s              Lung, gut, skin    IL-4Rα / IL-13Rα1                                             Bosurgi et al. Science 2017 doi:10.1126/science.aai8132
                                                                            programme

                                                                            Epithelial repair programme,
Amphiregulin Tregs                 Muscle             EGFR (?)                                                      Burzyn et al. Cell 2013 doi:10.1016/j.cell.2013.11.010
                                                                            macrophage reprogramming

IGF-1 /      γδ T cells                                                     Keratinocyte and macrophage
                                   Skin               IGF-1R / EGFR (?)                                             Jameson et al. Science 2002 doi:10.1126/science.1069639
Amphiregulin (DETCs)                                                        activation

Universal Signals independent of tissue context

                                                                            TGFβ, IL-10, PGE2 → NF-κB
PS /            Apoptotic                             TIM4, AXL,
                                   All tissues                              suppression, anti-inflammatory          Bosurgi et al. Science 2017 doi:10.1126/science.aai8132
efferocytosis   neutrophils                           MERTK
                                                                            reprogramming

                Neutrophils,                          ALX/FPR2,      Lipid mediator class switch →                  Serhan & Levy Nat Rev Immunol 2018
SPMs                               All tissues
                macrophages                           GPR32, ChemR23 resolution                                     doi:10.1038/nri.2017.103

                         D-BIOL, IMHS, Zindel        Review covering the full table: Minutti et al. Semin Cell Dev Biol 2017 doi:10.1016/j.semcdb.2016.08.006     20.04.2026   10
   Link to Immunology III: Macrophage Polarization Models                                                                     !

Class Switch                            Historic Binary Polarization Model        How you should think about it
Literature                                                                        nowadays
      CCR2hi                                                                   CX3CR1hi = mature macrophage, to know
      CX3CR1lo                                                                 what that macrophage is doing:
      (Ly6Chi)                  CSF1 (= MCSF)                  CSF1 (= MCSF)
      (CCR2hi)                  IFN-γ                          IL-4
                                                               IL-10
     CCR2lo
     CX3CR1hi
     (Ly6Clo)
     (CCR2lo)
                               M1 «classical»              M2 «alternative»
                               Patogen Killing             Tissue Remodeling

                 D-BIOL, IMHS, Zindel                                                                       20.04.2026   11
        Link to Immunology III Class Switch                                                                                                                       !
                                              Gata6+
                                    Tissue Resident Macrophages             5

                                                                                                 Pro-inflammatory cytokine
                                                                        1

                                                                                                 release (used to be M1)
        Folr2+Sele nop +
       Repair-associated
                                7

                            8

The fork in
the road                                     Intermediate                         Repair/Folr2                               Trem2/Spp1
                        2   6                macrophages                                                                     (lipid/stress)
         Monocytes

                                                     Trem2 +Spp1 +
                            3
                                     4
                                                    Sca r-associated
                                         lipid-handling, lysosomal, phagocytic
                                                                                                 Il-4 induced (used to be M2)
                   DC

  Feature                                           TREM2 SPP1+ "Fibrotic Cleaner"                        FOLR2 SELENOP+ "Repair Cleaner"
  Phagocytic Cargo                                  Necrotic debris, oxidized lipids.                     Apoptotic cells (efferocytosis).
  Core Signature                                    TREM2, GPNMB, CD9, SPP1.                              FOLR2, SELENOP, MRC1, CD163.
  Tissue Outcome                                    Scarring (Fibrosis).                                  Functional Repair.
  Vascular Effect?                                  Spp1-driven angiogenesis (tumour context)             Perivascular localisation (function unclear)
  Emerging in the field?                            Spp1/OPN signaling hub                                Antioxidant protection, survive in «hot» injury zone.

                            D-BIOL, IMHS, Zindel                                                                                                20.04.2026   12
  Overshooting Tissue Repair in the Adominal Cavity (Adhesion Formation)

1. DAMP                                                       2. Fibrin Clot
Detection,
Inflammation

3. Myofibroblast!

               D-BIOL, IMHS, Zindel                                  20.04.2026   13
Myofibroblasts in adhesions are Mesothelium-derived

                             Green =          Red = Mesothelium   Yellow = Mesothelium
                             Myofibroblasts   Derived             Derived Myofibroblasts

      D-BIOL, IMHS, Zindel                                                   20.04.2026   14
Mesothelial to mesenchymal transition (MMT)

                                              MMT

                                              ↑α-SMA
                                              ↑Proliferation
  Green =                 Red = Mesothelium   ↑ Migration via disrupted BM
  proliferating           Derived             ↑ Mobility

          D-BIOL, IMHS, Zindel                                               20.04.2026   15
                                                                !
Myofibroblasts

https://doi.org/10.1038/s41580-024-00716-0

                       D-BIOL, IMHS, Zindel   20.04.2026   16
                                                                                                      !
Myofibroblast resolution

                                                                        https://doi.org/10.103
                                                                        8/s41580-024-00716-
                                                                        0

   Physiological resolution            Pathological persistence
   TGF-β signal drops                  Persistent TGF-β / stiff ECM
   Mechanical tension reduces          Fibrotic ECM maintains tension
   Myofibroblast apoptosis             Resistance to apoptosis
   → Scar matures, cellularity drops   → Fibrosis
             D-BIOL, IMHS, Zindel                                                   20.04.2026   17
Myofibroblast Activation – chemical vs mechanical signalling view
                                                                                                                                !
                                     Chemical signalling view            Mechanical signalling view
                                     Macrophage-derived TGFβ, IL-4,      ECM stiffness sensed via
      Primary driver
                                     PDGF                                integrins
                                     Cytokine release from               Loss of ECM structural integrity /
      Key initiating event
                                     inflammatory cells                  fibrin clot mechanics
                                     Sustained macrophage activation     Self-amplifying stiffness-
      Persistence mechanism
                                     / TGFβ loop                         contraction feedback
      Key transcription factors      SMAD2/3, NF-κB                      YAP/TAZ, MRTFA
                                     Anti-TGFβ, anti-IL-4Rα,             Anti-integrins, ROCK inhibitors,
      Therapeutic target
                                     macrophage re-polarization          matrix softening
                                     In vivo macrophage depletion,       Tunable hydrogel stiffness,
      Main evidence base
                                     cytokine KO models                  atomic force microscopy
                                     Chronic inflammation →              Stiff fibrotic ECM → irreversible
      Failure mode explained
                                     persistent macrophage activation    mechanical memory
                                     Cytokine blockade rarely reverses Stiffness alone insufficient
      Weakness
                                     established fibrosis              without initial cytokine trigger

 B. Hinz: «mechanical stress and TGFβ1 are actually two sides of the myofibroblast differentiation
 coin» check this for more on mechanical signaling: https://doi.org/10.1038/s41580-024-00716-0
 .
              D-BIOL, IMHS, Zindel                                                                            20.04.2026   18
Model: Macrophage Fibroblast Circuits                                                         !

                                                      Return to stable ON

         https://doi.org/10.1016/j.cell.2018.01.015

         D-BIOL, IMHS, Zindel                                               20.04.2026   19
                                                 !
Angiogenesis

        D-BIOL, IMHS, Zindel   20.04.2026   20
Neural Regulation of Repair

                                10.1101/cshperspect.a041233
         D-BIOL, IMHS, Zindel                                 20.04.2026   21
Growth Factors in Repair (Link Lecture Prof. Werner)

         D-BIOL, IMHS, Zindel                          20.04.2026   22
Regeneration and Stem Cells (Link Lecture Prof. Gehart)

                                     Macrophage fibroblast circuit (Model A)
                                     • Rapid
                                     • Robust function
                                     • Low architectural fidelity

                                      Regeneration (Model B)
                                      • Slow, costly
                                      • High architectural fidelity
                                      • Requires stem cells

         D-BIOL, IMHS, Zindel                                             20.04.2026   23
Learning Objectives — Lecture 3: Granulation Tissue

• Students can describe the macrophage-fibroblast two-cell circuit — key signals, three stable states,
  separatrix — and explain why injury requires circuit reconstruction from scratch.
• Students can explain the monocyte-to-macrophage class switch, clarify that CX3CR1 is a maturation not
  a polarisation marker, and describe the iNKT/CD1d/IL-4 mechanism with its tissue-specific
  generalisations.
• Students can distinguish Folr2+ repair macrophages from Trem2+/Spp1+ scar-associated
  macrophages by phagocytic cargo, signature, and tissue outcome.
• Students can define the myofibroblast as a phenotype, describe αSMA stress fibre formation, name two
  precursor sources including MMT, and explain the mechanical positive feedback loop driving persistence.
• Students can compare the chemical and mechanical views of myofibroblast activation — driver,
  persistence mechanism, therapeutic target, weakness — and state the synthesis.
• Students can distinguish Model A (functional repair) from Model B (regeneration) in terms of speed,
  fidelity, and cellular requirements

              D-BIOL, IMHS, Zindel                                                              20.04.2026   24
Prof. Dr. Joel Zindel
Assistenzprofessor
Joel.zindel@biol.ethz.ch

ETH Zürich
Institut für Molekulare Gesundheitswissenschaften (IMHS), D-BIOL
HPL F32.2
Otto-Stern-Weg 7
8098 Zürich
```

---

<!-- file: background/slides/05_TissueRepair_Part4_Remodelling.pdf -->

```text
D-BIOL

Tissue Repair Part IV

Prof. Dr. Joel Zindel
Assistant Professor (TT) for Tissue Repair
April 20th 2026
Notes for this lecture

  !   Central concepts — exam-relevant

      How we know: We look at the experimental data behind central paradigms. These slides are
      epistemologic in nature—how we know what we know—and should not be memorized for the
      exam.

      Nerd factor: Historical or medical perspective or fun. Not to be committed to memory—although
      sometimes the most random facts stick best.

      Resources: Robbins Basic Pathology, Tenth Edition, Chapter TISSUE REPAIR

           D-BIOL, IMHS, Zindel                                                           20.04.2026
Agenda – Tissue Repair
This agenda organises key concepts by when they are discussed — not as strict biological boundaries.

  LECTURE 1                                       LECTURE 2                                    LECTURE 3                                      LECTURE 4

                                                                                               Granulation
  Injury                                          Inflammation                                                                                Remodelling
                                                                                               tissue
  seconds – minutes                               min – hours – days                           hours – days – weeks                           days – weeks – months

  • Definitions: homeostasis, injury,                                                          • The macrophage switch:                       •   Pre primam vs. per secundam
    regeneration, repair, and failure             • Injury detection                             macrophages subtypes in repair               •   Provisional Matrix
    modes.                                        • macrophage cloaking and                    • Macrophage-fibroblast circuit                •   Collagen III
  • The molecular basis of injury and               threshold gating                           • Provisional Matrix                           •   MMP/TIMP balance
    injury detection: DAMPs, PAMPs,               • Coagulation and Complement                 • Angiogenesis                                 •   Collagen I
    and LAMPs.                                    • Thromboinflammation                        • Neural regulation of repair                  •   Remodeling in different tissues
                                                                                               • Collagen III                                 •   Failure modes
                                                                                               • Failure modes

                 Phases are overlapping and tissue-dependent — complement, macrophages, and adaptive immunity span multiple lectures and are discussed in context.

                           D-BIOL, IMHS, Zindel                                                                                                                       20.04.2026
Learning Objectives — Lecture 4: Remodelling

• Students can distinguish between sanitatio per primam and per secundam intentionem — explaining
  how gap size, DAMP load, and mechanical stability determine the scale of scaffold formation and
  remodelling required.
• Students can describe the sequential matrix composition during remodelling — from fibrin/fibronectin
  scaffold through collagen III to mature collagen I — and explain what drives each transition.
• Students can explain how MMP/TIMP balance controls ECM degradation — including the cysteine switch
  mechanism of proMMP activation and why net ECM remodelling equals expression × activation −
  inhibition.
• Students can apply the concept of organ-specific remodelling goals — articulating why the physiological
  scar differs between bone, liver, lung, heart and skin, and predicting the failure mode when remodelling
  overshoots in each tissue.
• Students can explain why fibrosis represents a failure of myofibroblast resolution — identifying TGF-β
  and persistent DAMP signalling as the common drivers across organs, and giving organ-specific
  examples (cirrhosis, IPF, cardiac fibrosis, keloid).

              D-BIOL, IMHS, Zindel                                                               20.04.2026
   Recap: Phases of Repair                                                                  !

Lecture 1 and 2
                                         Lecture 3
                                                                             Lecture 4
                                                     Scaffold/ Provisional
                                                     Matrix

                  D-BIOL, IMHS, Zindel                                         20.04.2026
       Sanitatio per primam vs. per secundam                                                                                                       !
                   Primary intention healing                                                            Secondary intention healing
         Why: ↓DAMP, ↓ gap → ↓scaffold, ↑mech. stability                                          Why: ↑DAMP, ↑gap → ↑scaffold, ↓mech. stability

                                                                              Skin

Bone

                   D-BIOL, IMHS, Zindel                                                                                               20.04.2026
                                          https://doi.org/10.1007/978-3-319-92055-9_21, DOI:10.25259/IJMSR_43_2022
Case study bone

                                                                                                     https://doi.org/10.1007/s43465-020-00320-2

This (valid) example is no treatment
advice. The treatment chosen varies
depending on age, comorbidities, and
fracture pattern and will affect
primary vs. secondary bone repair.
             D-BIOL, IMHS, Zindel                                                                                                  20.04.2026
                                       https://www.orthobullets.com/pediatrics/4019/femoral-shaft-fractures--pediatric
Case study skin
                                                                                                            !

Take home: secondary intention healing (repair) can lead to highly functional outcomes → this is the main
role of remodelling.

             D-BIOL, IMHS, Zindel                                                              20.04.2026
Remodelling
                                                                               !
Overview

                               Schematic based on review of the
                               literature (not based on
                               experimental data)

        D-BIOL, IMHS, Zindel                                      20.04.2026
Provisional matrix
                                                                      Fibronectin the key player                                      !

  Early Provisional                              Late Provisional
       Matrix                                         Matrix                                                               Firbillogenesis
                                                                                                                           and ECM
                                                                                                                           assembly

                                                                                                                           Mechanical
                                                                                                                           integrin switch

                                                                                                                         Growth factor
              Platelets/neutrophils/monocytes                                                                            reservoir
  Adapted from:
  https://doi.org/10.1016/j.matbio.2017.04.003
Teaching note—early provisional matrix =
thromboinflammation (link to previous
lecture)

                         D-BIOL, IMHS, Zindel                       https://doi.org/10.1016/j.matbio.2016.07.011   20.04.2026
Intermediate Matrix (Collagen III) → Final Matrix (Collagen I)
                                                                                                                                              !

                                                                                                   Schematic

      Property                      Collagen III                                 Collagen I
      Gene                          COL3A1                                       COL1A1, COL1A2
      Chain composition [α1(III)]₃ homotrimer                                    [α1(I)]₂α2(I) heterotrimer
      Fibril diameter               Thin, reticulin (~15–50 nm)                  Thick (100–500 nm)
      Mechanical
                                    Flexible, compliant, disulfide-stabilized    High tensile strength, stiff, heavily cross-linked
      properties
      Normal tissue                 Blood vessels, gut, fetal skin (~27% adult
                                                                                 Bone, tendon, skin (~85% of adult skin)
      distribution                  skin)

             D-BIOL, IMHS, Zindel                                                                                                20.04.2026
                                                                 M. musculus      A. percivali
    Species specificity Collagen I and III

Mus musculus                                       Acomys Spp.

                                                                   ↑Scarring      Regeneration
https://doi.org/10.1038/nature11499                              Dense Collagen    Less Dense
                                                                  ↑ Collagen I      Collagen
                            D-BIOL, IMHS, Zindel                                            20.04.2026
  MMP/TIMP balance (I)
                                                                                                                !

Many different substrate-specific forms
Class            Members               Key substrates

Collagenases     MMP-1, -8, -13        Fibrillar collagens I, II, III (¾ + ¼ fragments)

                                       Denatured collagen (gelatin), collagen IV,
Gelatinases      MMP-2, -9
                                       fibronectin

                                       Proteoglycans, laminin, fibronectin,
Stromelysins     MMP-3, -10, -11
                                       amorphous collagen
                                       Membrane-anchored; degrade ECM at cell
                 MMP-14, -15, -16, -
MT-MMPs                                surface; MT1 (MMP-14) cleaves collagen I
                 17, -24, -25
                                       directly
                                       ECM components, cell surface molecules
Matrilysins      MMP-7, -26            (Fas-L, TNF-α, E-cadherin) — no Hpx
                                       domain
                                       Inhibit all MMPs (1:1 stoichiometry, Ki in the
Inhibitors       TIMP-1, -2, -3, -4
                                       picomolar range 10-12M)

                                         Simplified from doi: 10.1161/01.RES.0000070112.80711.3D

                D-BIOL, IMHS, Zindel                                                               20.04.2026
MMP/TIMP balance (II)
                                                                                                       !

                                                               Activation:

                                Simplified from doi: 10.1161/01.RES.0000070112.80711.3D

         D-BIOL, IMHS, Zindel                                                             20.04.2026
Are all collagenases MMPs?

Enzyme                     Class      pH optimum   Key substrate          Key cell
MMP-1                      MMP        7.4          Collagen I, II, III    Fibroblasts
MMP-8                      MMP        7.4          Collagen I, II, III    Neutrophils
MMP-13                     MMP        7.4          Collagen II > I, III   Chondrocytes
                                                                          Fibroblasts,
MMP-14                     MMP        7.4          Collagen I, II, III
                                                                          osteoclasts
                           Cysteine
Cathepsin K                           4.5-6        Collagen I, II         Osteoclasts only
                           protease
                           Cysteine                                       Macrophages,
Cathepsin L/B                         4.5-6        Broad collagen
                           protease                                       lysosomes

              D-BIOL, IMHS, Zindel                                                   20.04.2026
Bone remodelling                                         Cathepsin K — the main collagenase in                          !
                                                         osteoclasts (not an MMP), MMP-9 and MMP-
                                                         14, acid phosphatase (TRAP), Hydrochloric
                                    Haversian channels
                                                         acid

  Fracture

                                                                    https://www.nature.com/articles/s41413-018-0019-6

             D-BIOL, IMHS, Zindel                                                                    20.04.2026
Osteopetrosis – Link to Immunology III                        CSF1/CSF1R mutations,
                                                              i.e. no osteoclasts
                                                              Infantile, Severe!!
                                                                                                Osteoblast gain of function: e.g.
                                                                                                OPG gain of function mutation
                                                 Loss of function
                                                 osteoclast activation, e.g.
                                                 RANK receptor or RANKL

                                                                               https://www.nature.com/articles/s41413-018-0019-6

                                «At the Moulin
                                Rouge»               Loss of function resorption, e.g.:
                                Toulouse-
                                Lautrec              • CTSK Cathepsin K
                                                       (Pycnodysostosis, much milder!)
                                                     • CLCN7 chloride channel (severe!)
         D-BIOL, IMHS, Zindel                                                                                   20.04.2026
Osteopenia in MT1-MMP (MMP14) KO

                                                Osteopenia
                                                and
                                                Fibrosis

           D-BIOL, IMHS, Zindel    20.04.2026
Osteoporosis
                                                                                                      !
                                                                    Selective estrogen receptor
                                                                    modulators/hormone therapy:
                                                                    normalize RANKL/OPG ratio
                                           RANKL-Antibody

     Osteoporosis

                                                  https://www.nature.com/articles/s41413-018-0019-6

                                Bisphosphonates (e.g. Clodronate,
                                Alendronate): osteoclast apoptosis

         D-BIOL, IMHS, Zindel                                                      20.04.2026
Remodelling Goal
                                                                                                                                                                 !
                               Key parenchymal
                    Organ                               Critical ECM architecture                Physiological scar      Failure mode
                               function
                                                                                                                         Osteopetrosis (too little
                                                                                                 Callus → remodelled
                               Load bearing, locomotion Haversian systems, medullary cavity,                             resorption) / Osteopenia (too little
                    Bone                                                                         lamellar bone,
                               haematopoiesis           mineralized collagen I                                           organisation) — as we just saw,
                                                                                                 restored cortex
                                                                                                                         Osteoarthritis.

                                                                                                                         Cirrhosis — bridging fibrosis, loss
                               Metabolism,              Fenestrated sinusoidal endothelium,      Near zero —
                                                                                                                         of sinusoidal fenestrations,
                    Liver      detoxification,          space of Disse — minimal interstitial    regeneration
                                                                                                                         pseudonodules, portal
                               immunology               collagen                                 preferred over repair
                                                                                                                         hypertension

                                                                                                                    Pulmonary fibrosis —
                               Gas exchange (O₂/CO₂     Thin alveolar basement membrane (1- Minimal — walls must honeycombing, fibroblastic foci,
                    Lung
                               diffusion)               2 cell layers), elastic recoil      stay thin for diffusion stiff inelastic alveoli, diffusion
                                                                                                                    block

                                                                                                 Firm focal scar at      Heart failure after Myocardial
                                                        Aligned cardiomyocytes, minimal
                                                                                                 infarct site —          infarction, Diffuse interstitial
                    Heart      Pump function            interstitial ECM, intact electrical
                                                                                                 necessary, not          fibrosis — stiff ventricle, diastolic
                                                        pathways
                                                                                                 optional                dysfunction, arrhythmia

                                                                                                Thin flat pale scar,     Keloid/hypertrophic scar — thick
                               Barrier, locomotion,     Basket-weave collagen I + elastin, thin
                    Skin                                                                        partial elastin          disorganized collagen III, no
                               sensation                dermis
                                                                                                restoration              elastin, contracture

        D-BIOL, IMHS, Zindel                                                                                                                   20.04.2026
 Liver – Stellate cells                                                                          Masson Trichrome Staining             !
Sinusoids: Illustration
                                                                                                  Healthy: collagen
                                                                                                 (blue) in portal tract

                                                                                 Stage 1 Fibrosis:
                                                                                   fibrous portal
                                                                                     expansion

                                                                Stage 3-4 increasing
                                                                fibrotic bridges here

Sinusoids: H&E healthy                                           Stage 4 Fibrosis: cirrhosis,
                                                                    regenerative nodules
                                                                surrounded by fibrous bands

                                            www.aasld.org/liver-fellow-network
                     D-BIOL, IMHS, Zindel                                                                                 20.04.2026
     Lung remodelling                         Failure Mode: Idiopathic Pulmonary Fibrosis
                                                                                                                        !
                                                                                            Macrophage Fibroblast Circuit
 Alveolus: Illustration

Alveoli: H&E healthy

                       D-BIOL, IMHS, Zindel                                                              20.04.2026
Heart remodelling
                                                                                                          !

Healthy heart muscle
                                                                                   Early provisional,
                                                                                         weak!

                                                                                    Late provisional

                                                                                    Necessary scar

           https://en.wikipedia.org

               D-BIOL, IMHS, Zindel   https://doi.org/10.1038/s41598-019-53351-7             20.04.2026
Skin
                                       !

   D-BIOL, IMHS, Zindel   20.04.2026
Learning Objectives — Lecture 4: Remodelling

• Students can distinguish between sanitatio per primam and per secundam intentionem — explaining
  how gap size, DAMP load, and mechanical stability determine the scale of scaffold formation and
  remodelling required.
• Students can describe the sequential matrix composition during remodelling — from fibrin/fibronectin
  scaffold through collagen III to mature collagen I — and explain what drives each transition.
• Students can explain how MMP/TIMP balance controls ECM degradation — including the cysteine switch
  mechanism of proMMP activation and why net ECM remodelling equals expression × activation −
  inhibition.
• Students can apply the concept of organ-specific remodelling goals — articulating why the physiological
  scar differs between bone, liver, lung, heart and skin, and predicting the failure mode when remodelling
  overshoots in each tissue.
• Students can explain why fibrosis represents a failure of myofibroblast resolution — identifying TGF-β
  and persistent DAMP signalling as the common drivers across organs, and giving organ-specific
  examples (cirrhosis, IPF, cardiac fibrosis, keloid).

              D-BIOL, IMHS, Zindel                                                               20.04.2026
Prof. Dr. Joel Zindel
Assistenzprofessor
Joel.zindel@biol.ethz.ch

ETH Zürich
Institut für Molekulare Gesundheitswissenschaften (IMHS), D-BIOL
HPL F32.2
Otto-Stern-Weg 7
8098 Zürich
```

---

# Admission sheet: safety and data

<!-- file: safety/README.md -->

## Admission sheet for the Blockrophage course: safety and data

← Back to the [course script](../README.md#readme) · [Printable PDF to sign](Blockrophage_admission_sheet.pdf)

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

Read this sheet before the first day, bring it to the safety briefing on Thursday
18 March 2027, 09:00, and sign the last section after the briefing. The signed
sheet is your admission to the bench. It covers two things: the safety rules
(sections 1 and 2; together with the briefing they are your whole safety
instruction for the course) and what happens with the data you produce (section 3).

### 1. Where these rules come from

Every lab at ETH works under the ETH Zürich biosafety concept for level 1 and 2
laboratories, published by Safety, Security, Health and Environment (SSHE,
[Biosafety concept](https://ethz.ch/content/dam/ethz/associates/services/Service/sicherheit-gesundheit-umwelt/files/biosicherheit_neu/en/Biosafety_concept.pdf)).
The regulations require that every new person is instructed by the group leader or
a delegate and that the instruction is recorded in writing. This sheet is that
instruction, condensed to what applies to you, but if you have never read the
ETH-wide regulation by the SSHE, please read it.

### 2. Specifically for this course you need to know

**Where and when.** HPL, F floor. Course hours 08:00 to 17:00, Tuesdays from
13:00; lab work outside these hours needs to be approved by the course coordinator,
overnight presence is prohibited; overnight steps run in the incubator without you.
The briefing walks you through the escape routes and the assembly point in front of
the HPL building, the eyewash and emergency shower, the first-aid kit, the spill kit
and the fire extinguisher of the floor. Doors and windows stay shut while you work;
bags, jackets and phones stay at the desk, not on the bench.

**Biosafety level.** The core programme is level 1 work: J774A.1 is a mouse
macrophage line classified as biosafety level 1 (ATCC TIB-67), not a genetically
modified organism, and the stimuli are purified. Optional extensions that use surplus
primary mouse material, bone marrow-derived macrophages included, are level 1 work as
well. The one exception is the RAW 264.7 extension: RAW 264.7 releases infectious
murine leukaemia virus ([Hartley et al., 2008](https://doi.org/10.1186/1742-4690-5-1))
and is level 2 work. It runs in the lab's level 2 laboratory for at most two groups,
after a separate level 2 instruction, and nothing leaves that laboratory
uninactivated. Please let us know in confidence about pregnancies, morbidities, or
allergies (e.g. nitrile or latex); if necessary, the work is adapted without anyone
else knowing.

**Protection and conduct.** Lab coat closed, nitrile gloves at the cabinet and with
every chemical below, safety glasses at the bench whenever a chemical is open (not
needed inside the cabinet), closed shoes, long hair tied. Coat and gloves stay in
the lab: not in the seminar room, the office, the toilet or the corridor. Gloves
come off before you touch a door handle, a phone, a keyboard or the microscope,
and are changed at once when contaminated. No food, no drink; no pipetting by
mouth; no touching of mouth or eyes while working; hands are washed when you leave.
Work so that nothing splashes and no aerosol forms: tubes closed when not in use,
centrifuge only closed tubes in a balanced rotor with the lid on, and open the lid
after the rotor has stopped.

**The biosafety cabinet.** It protects you from aerosols and the samples from contamination, not from contact and not
from chemical vapours. Switch it on and let it run before you start; work only
when the green light is on and the sash is at its mark; keep the front grille
free; wipe the surface with 70% ethanol before and after, wiping, not spraying;
no open flame; slow movements; everything you need goes in before you begin, so
that your hands stay inside and never go to your face. At the end, waste out,
surface wiped, cabinet to stand-by or UV as the lab does it. When the alarm
sounds, finish the step in a controlled way and call your supervisor (IMHS 6.2.2;
ETH annex 6).

**Chemicals of this course**, with the one rule each that matters. The safety data
sheets are in the lab's SDS folder. Anything that gives off
vapour, PFA, DAB and the MTT solubiliser, is handled in the fume hood, never in
the biosafety cabinet.

| Reagent | Where | Hazard | Rule |
|---|---|---|---|
| DMSO (freezing medium) | S01 | carries whatever is dissolved in it through skin | gloves; change them at once on contact |
| MTT | X05 | suspected mutagen, light sensitive | weigh in the fume hood, gloves, solid and liquid waste as chemical waste |
| Acid isopropanol (0.04 M HCl) | X05 | flammable, mildly corrosive | pour in the fume hood, closed bottle, no flame, chemical waste |
| Trypan blue | C1 | suspected carcinogen | gloves; chemical waste, not the sink |
| Liquid nitrogen | S01 | cold burns; vials can burst on thawing | cryo gloves and face shield when a vial leaves the tank |
| Griess reagent (sulfanilamide, NED, phosphoric acid) | X04 | irritant, acidic | gloves, safety glasses, chemical waste |
| ELISA stop solution (acid) | C5 | corrosive | gloves, safety glasses, multichannel pipette, chemical waste |
| LPS and PRR ligands | C2, C4 | endotoxin; no hazard at the microgram amounts used | do not aerosolise; gloves |
| 70% ethanol | everywhere | flammable | wipe, do not spray; away from flames and hot plates |
| PFA 4% | X03 | toxic fixative | fume hood only, PFA waste container, staff handle it |
| DAB | X03 | suspected carcinogen | staff handle it; DAB waste container |

**Sharps.** The core programme uses no needles and no blades. Scalpels appear only in
the histology extension, in the hands of staff. Anything sharp, including broken
glass, goes into the solid sharps container, never into a bag.

**Spills.** Cells or medium spilled on the bench or in the cabinet: cover with paper
towels, soak them with the lab's disinfectant, wait the contact time, wipe up into the biological waste, wipe once more,
tell your supervisor. Do not spray ethanol onto a spill. A chemical from the table
spilled: step back, tell your supervisor; PFA and DAB spills are cleared by staff.

**Waste.** Four streams, following the IMHS disposal plan (section 6.5).
(1) Liquid culture waste: every used medium and supernatant goes into the liquid
biological waste container at the cabinet. The medium contains penicillin and
streptomycin, which may not go down the drain untreated; the staff autoclave the
container before it goes to the sewer (IMHS 6.5.1.3.4.4). (2) Solid waste that
touched cells, tips, pipettes, tubes, plates, gloves, into the biological waste
bag: never pressed down, closed and handed over at two thirds full. (3) Plates and
liquids that contain a chemical from the table, MTT, acid isopropanol, Griess
reagent, stop solution, trypan blue, PFA, DAB, into the labelled chemical waste
container; they are not autoclaved (IMHS 6.5.1.3.4.6). (4) Everything else is
municipal waste. Nothing goes down the sink except water and buffers without
cells, antibiotics or chemicals. When you are not sure, ask.

**Incidents.** A cut or a stab: rinse, let it bleed, disinfect, cover. A splash in
the eye: fifteen minutes at the eyewash. On skin: soap and water, then
disinfectant. Then tell your supervisor immediately, even for a minor injury; the
supervisor informs the course lead and the biosafety officer, and the incident is
written up on the IMHS report sheet the same day (IMHS 4.3). Fire alarm: leave by
the escape route to the assembly point, no lifts; the course lead counts heads.
Emergency numbers from a lab phone: **888** for the ETH Emergency Desk (fire,
first aid, chemicals), **0-144** for the ambulance, **0-118** for the fire brigade;
from a mobile the Emergency Desk is **044 342 11 88**. Alarm first, then the
supervisor, then the course lead.

### 3. Your data

`[TODO: wording to be checked by the ETH Legal Office before the first run]`

**What this covers.** Everything you produce in the course: raw instrument files
(FCS files, plate reader exports), counts, images, plate maps, analysis code and
results, your notebook and the poster.

**Who it belongs to.** The experiments run on the lab's cells, reagents and
instruments, under the lab's supervision. The data belong to the Zindel lab at ETH
Zürich, also after you leave the course. Where you hold rights in what you produce,
for example copyright in a text, a figure or code, you transfer them to ETH Zürich
as far as the law allows.

**Open access.** The lab may publish the data, in full or in part, open access under
the CC BY 4.0 licence: in the course repository and in the Zenodo record of your
course year. The lab may also use them in teaching, in later runs of the course and
in scientific publications.

**Your name.** You are listed as a contributor in the Zenodo record of your year,
unless you tick the box in section 4. Your commits in the public repository show
your GitHub username in any case.

**What you keep.** You may use your own results for your poster, the exam, your CV
and a later thesis, citing the record of your year.

**What does not go in.** No personal data: notebooks and files contain nothing about
your health or anyone else's, and nothing you told the course lead in confidence.

### 4. Confirmation

I confirm that I have read this sheet, that I attended the safety briefing of the
Blockrophage course on the date below, that my questions were answered, and that I
will follow these rules and ask my supervisor whenever I am not sure. I agree to the
data terms of section 3.

- [ ] Please do not list my name as a contributor in the Zenodo record.

| Name | Date | Signature |
|---|---|---|
| | | |

Course lead: Prof. Joel Zindel (group leader). Briefing and deputy biosafety
officer of the lab: Tea Kocijan. The signed sheets are kept in the lab's biosafety
file with the staff confirmations.

---

# Poster guide

<!-- file: poster/README.md -->

## Poster

← Back to the [course script](../README.md#readme)

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

One poster per group, in the ETH corporate design, printed for the poster session on
the last Friday and assessed as a document (Section 6 of the script).

### Template

The poster is made with the **ETH scientific poster template**, provided by ETH
Zürich Corporate Communications:
<https://ethz.ch/staffnet/en/service/communication/corporate-design/templates.html#Plakat>

The download is a ZIP with the template for PowerPoint (`.potx`, portrait and
landscape), for Illustrator (`.ai` and `.ait`) and for LaTeX (`a0poster` class, four
variants: portrait or landscape, white or coloured background, with a README inside).
The template is laid out in A3 and scaled to A0 for printing; keep every figure
vector or at 300 dpi for A0, not for A3.

The template and the ETH logo are ETH's and are intended solely for communication on
behalf of ETH Zürich. They are not part of this repository and not covered by its
CC BY licence; every student downloads the template from the ETH page with their
ETH login, as a member of ETH `[TODO: confirm with Corporate Communications whether
the course may redistribute the template in this public repository]`.

### What the course expects

- Format: A0, portrait or landscape, one poster per group `[TODO: confirm with the
  printer]`.
- Content, in this order: title and group, question, design with controls, results
  (figures with legends stating n), interpretation of the dish-versus-tissue
  comparison, limits, extensions if any, methods with protocol IDs and the commit
  hash of the group branch.
- Deadline: Friday 16 April 2027 at 12:00, the poster PDF committed and pushed to the
  group branch. That is all you hand in: the staff print the posters during the lunch
  break and the written exam, in time for the poster session at 14:00.
- The writing lecture in week 4 covers how to build the argument from the data, figure
  design, what a good legend does, and how to state limits honestly.

---

# Code overview

<!-- file: code/README.md -->

## Code: the in silico arm

← Back to the [course script](../README.md#readme)

> **Under construction.** This course runs for the first time in spring 2027 and is being built in the open. Interested students are welcome to apply and to give input ([contact](https://zindellab.ch/contact.html), [issues](https://github.com/TizzuLab/Blockrophage/issues)). **Please do not use these protocols in the lab yet.** Values are unverified until this notice is gone.

This course emphasizes reproducible data analysis using a scripted approach in R. 
Most of us use RStudio and we will show you how to clone a project and get started; 
Since the paths are all relative (using the `here()` package) you can in principle
source (or "run") the scripts directly in your local repo.

### The idea: from a tidy CSV to a paper figure

The ELISA analysis is the example. It starts from a tidy CSV, one row per well as
it comes off the plate reader, and ends with a figure as it would go into a paper:
the standard curve, the concentrations, the plot by condition. Everything in
between is code, nothing is done by hand, so the analysis is 100% reproducible:
anyone with the same data and the same code gets the same figure. That is not
always the case in science.

Everyone does the ELISA analysis in the course, on their own plate, and we look at
this code in depth together. For your other assays, qPCR, Griess, or even flow
cytometry, you are encouraged to do the same in R, and we support you. AI tools are
perfect to get started; but you will need to read the code and explain what it
does, and for that the AI tools are a great help too. We provide templates for the
ELISA and for the single-cell analysis of Experiment 2 only; the rest is yours.

### Step 0: the packages

Remember from class: base R comes with many functions, but we often need more.
More comes in packages, written by others and shared through CRAN. This lab works
in the tidyverse dialect of R: `ggplot2` for figures, `dplyr` for tables, `readr`
for reading files. A package is installed once and loaded in every session that
uses it:

```r
install.packages(c("ggplot2", "dplyr", "readr"))   # once: downloads them to your computer
library(ggplot2)                                   # every session: makes its functions available
packageVersion("ggplot2")                          # which version you have
```

That is how you will add any package your own analysis needs later. But packages
come in versions, and versions can differ in what a function does. So that we all
work with the same packages, we install the course packages with a setup script
instead, from a dated snapshot.

Before any script, including the ELISA: once, on the first Friday, we will open
[`00_setup.R`](00_setup.R) in RStudio and press
Source (or `source("code/00_setup.R")` in the console). It installs Seurat,
ggplot2, dplyr, readr, patchwork, here and readxl from a dated package
snapshot: the same versions for everyone. If you already have R projects whose package versions you want to keep: talk to us and we set you up with renv, which keeps the course packages separate. If you
work on Linux: Seurat needs one system library, `sudo apt install libglpk40`. And if your laptop has less than 8 GB of memory, tell us before the course: the
single-cell part needs about 4 GB, and the lab has a few spare machines.

### The templates

We provide templates but expect the students to look at the code, not at the AI tool's
description of the object, and we'll discuss what the code does. And who knows, maybe we 
introduced a couple bugs for teaching purposes.

| Folder | Purpose | Input | Output |
|---|---|---|---|
| [`elisa/`](elisa/README.md) | Four-parameter logistic standard curve, concentration table, plots by condition (C5). Runs on the lab's IL-6 example data | tidy CSV (one row per well) | `elisa_results.csv`, `elisa_summary.csv`, figure |
| [`growth/`](growth/doubling_time.R) | Doubling time and lag of J774A.1 from the 6-well counts of C1 experimental, E1 (E2) | `growth/data/C1exp_E1_counts.csv` (one row per well) | per-well and summary tables, doubling time, figure in `growth/output/` |
| [`flow/`](flow/panel_spectra.R) | Emission spectra of the flow panels by laser with the detector filters, and a theoretical spillover matrix (C3, X02) | public spectra from FPbase, downloaded by the script | four figures in `protocols/figures/`, matrices as CSV in `flow/output/` |
| [`scrnaseq/`](scrnaseq/README.md) | Experiment 2 (optional computational extension, week 4), three parts (below), five scripts; run from GEO in about 3 min | GEO matrices and a published signature table, downloaded by the scripts | figures, Seurat objects, scores |

### Single-cell RNA-seq (Experiment 2), `scrnaseq/`

One dataset, one standard single-cell workflow; nobody starts from raw reads:
`GSE186658`, single-cell RNA-seq of mouse peritoneal injury sites, sterile or
contaminated (CLP), two mice each (Zindel et al. 2021, Nat Commun). The scripts
download the filtered count matrices from GEO and run everything on a laptop, in
about three minutes ([`scrnaseq/`](scrnaseq/README.md)); the macrophage
subclusters are **not** annotated.

Three parts, for the groups that choose the computational extension in week 4:

1. **Load and look**. Download and load the data, make the QC figure
   (cells per sample before and after filtering), cluster, and find the macrophages
   by `Adgre1`, `Cd68`, `Csf1r`, `Fcgr1` and `Mertk` (`01_load_and_qc.R`,
   `02_cluster.R`).
2. **M1 or M2?** Find the markers of the macrophage clusters and decide,
   before any score, which cluster is M1 and which M2 (`03_markers.R`). Then score
   every cell with the classic M1/M2 markers and with the in vitro consensus
   signatures of Colombo et al. 2024 for IFNγ and IL-4 (`04_m1_m2_score.R`). The
   point: the dichotomy is not wrong, it is a description made for one setting and
   one depth of readout; in tissue it fades.
3. **Your own signature** (for the poster). Pick a macrophage state from the
   single-cell literature (lipid-associated, scar-associated, resident subsets,
   cavity macrophages, ...) or build one from your markers, score it, and put it on
   the poster (`05_own_signature.R`).

Where to go from here, for groups that want more: see
[potential extensions](scrnaseq/README.md#potential-extensions).

The answer key lives in a separate private repository and is released after the
course.

---

# Code: R scripts

<!-- file: code/00_setup.R -->

```r
# Step 0: install the R packages for the course.
#
# First time with R: just run it. Already have R projects whose package versions
# you want to keep: talk to us first, we set you up with renv instead.
#
# Packages come from a dated snapshot of the Posit Package Manager, so everyone
# gets the same versions, as ready-built binaries for Windows, macOS and Linux
# Change the date only between course years.

snapshot <- "2026-10-01"

repo <- paste0("https://packagemanager.posit.co/cran/", snapshot)
if (Sys.info()[["sysname"]] == "Linux") {
  codename <- system("lsb_release -cs", intern = TRUE)  # e.g. noble
  repo <- paste0("https://packagemanager.posit.co/cran/__linux__/", codename, "/", snapshot)
  # Linux binaries are only served when R names its version and platform.
  options(HTTPUserAgent = sprintf("R/%s R (%s)", getRversion(),
    paste(getRversion(), R.version$platform, R.version$arch, R.version$os)))
}
options(repos = c(CRAN = repo))

packages <- c(
  "Seurat",     # single-cell analysis (Experiment 2)
  "ggplot2",    # figures
  "dplyr",      # tables
  "readr",      # reading CSV files
  "patchwork",  # putting figures side by side
  "here",       # file paths from the repository folder, on every computer
  "readxl"      # reading Excel tables (published signatures)
)

install.packages(packages)

# Check: every package loads, and print the versions for your notebook.
for (p in packages) library(p, character.only = TRUE)
cat("\nAll packages loaded. R", R.version$major, ".", R.version$minor, "\n", sep = "")
print(sapply(packages, function(p) as.character(packageVersion(p))))
```

---

<!-- file: code/elisa/elisa_standard_curve.R -->

```r
# ELISA: standard curve and back-calculation of the samples.
#
#
# Input: one row per well with the columns
#   well, type ("standard" or "sample"), condition, standard_pg_ml (standards only),
#   replicate, od450, dilution_factor
# The 0 pg/mL standard is the blank.
#
# Output in code/elisa/output/: elisa_results.csv (per well),
# elisa_summary.csv (per condition), elisa_figure.png

## load packages
library(ggplot2)
library(dplyr)
library(patchwork)
library(here)

# input
# replace csv file name with your data (path)
input <- here("code", "elisa", "example_data", "il6_lps_raw264_2026-09.csv")

# output
outdir <- here("code", "elisa", "output")
dir.create(outdir, showWarnings = FALSE)

plate <- read.csv(input)

# 1. Blank: mean OD of the 0 pg/mL standard wells is subtracted from every well.
# change if you have other/additional blanks

blank <- mean(plate$od450[plate$type == "standard" & plate$standard_pg_ml == 0])
plate$od_corr <- plate$od450 - blank
std <- plate[plate$type == "standard", ]
blank

# 2. Standard curve: four-parameter logistic (4PL)
#   OD = d + (a - d) / (1 + (conc / c)^b)
#   a = OD without IL-6 (lower plateau), d = OD with unlimited IL-6 (upper plateau),
#   c = concentration halfway between the plateaus, b = steepness.
# nls finds a, b, c, d by trial and improvement and needs a first guess:
# a = lowest OD, d = a bit above the highest OD, c = top standard, b = 1.
model <- nls(od_corr ~ d + (a - d) / (1 + (standard_pg_ml / c)^b),
             data = std,
             start = list(a = min(std$od_corr), d = max(std$od_corr) * 1.2,
                          c = max(std$standard_pg_ml), b = 1))
p <- coef(model)
p

# The same formula solved for the concentration: OD in, pg/mL out.
od_to_conc <- function(od) {
  p["c"] * ((p["a"] - p["d"]) / (od - p["d"]) - 1)^(1 / p["b"])
}

# Questions:
# - How do you check that the curve fits the standards well?
# - How would you compare two models to decide which one fits better?
# - Can you think of another approach than a 4PL model? (Hint: log-log.)

# 3. Samples: concentration from the curve, times the dilution.
# Only wells between the lowest and the top standard are trusted (in_range).
lowest_std <- min(std$standard_pg_ml[std$standard_pg_ml > 0])
top_std <- max(std$standard_pg_ml)
samp <- plate[plate$type == "sample", ]
samp$conc_pg_ml <- od_to_conc(samp$od_corr) * samp$dilution_factor
samp$conc_pg_ml[samp$od_corr <= p["a"]] <- 0   # at or below the blank: no IL-6 detected
samp$in_range <- samp$od_corr >= min(std$od_corr[std$standard_pg_ml == lowest_std]) &
                 samp$od_corr <= max(std$od_corr[std$standard_pg_ml == top_std])
samp$condition <- factor(samp$condition, levels = unique(samp$condition))
write.csv(samp, file.path(outdir, "elisa_results.csv"), row.names = FALSE)



# Do you know what this sign does: |> (ceci n'est vraiment plus une pipe).
# in older code and many tutorials you will see %>% from magrittr, which does the same here

summ <- samp |>
  group_by(condition) |>
  summarise(mean_pg_ml = mean(conc_pg_ml), sd_pg_ml = sd(conc_pg_ml),
            n = n(), out_of_range = sum(!in_range))
write.csv(summ, file.path(outdir, "elisa_summary.csv"), row.names = FALSE)
summ

# 4. Figure.
# Left: the curve drawn far beyond the standards so the whole S-shape is visible.
# The standards (shaded) usually cover only the lower, nearly straight part.
curve <- data.frame(standard_pg_ml = 10^seq(-1, 6, length.out = 400))
curve$od_corr <- predict(model, newdata = curve)

p1 <- ggplot() +
  annotate("rect", xmin = lowest_std, xmax = top_std, ymin = -Inf, ymax = Inf,
           fill = "lightblue", alpha = 0.3) +
  geom_hline(yintercept = c(p["a"], p["d"]), linetype = "dashed", colour = "grey50") +
  geom_vline(xintercept = p["c"], linetype = "dashed", colour = "grey50") +
  geom_line(data = curve, aes(standard_pg_ml, od_corr)) +
  geom_point(data = std[std$standard_pg_ml > 0, ], aes(standard_pg_ml, od_corr), shape = 21, fill = "white") +
  geom_point(data = samp[samp$conc_pg_ml > 0, ], aes(conc_pg_ml, od_corr), colour = "steelblue") +
  scale_x_log10() +
  labs(x = "IL-6 (pg/mL, log scale)", y = "OD 450 nm, blank-subtracted",
       title = "Standard curve, 4PL",
       subtitle = "Shaded: standards. Dashed: plateaus a, d and midpoint c.\nOpen circles: standards. Blue: samples.") +
  theme_classic()

# Right: concentration per condition, mean ± SD and the single wells.
p2 <- ggplot(summ, aes(condition, mean_pg_ml)) +
  geom_col(fill = NA, colour = "steelblue", width = 0.6) +
  geom_errorbar(aes(ymin = mean_pg_ml - sd_pg_ml, ymax = mean_pg_ml + sd_pg_ml), width = 0.2) +
  geom_jitter(data = samp, aes(condition, conc_pg_ml), width = 0.08, height = 0, colour = "steelblue") +
  labs(x = NULL, y = "IL-6 (pg/mL)", title = "IL-6 per condition",
       subtitle = "Bar: mean ± SD of triplicate wells. Points: wells.") +
  theme_classic() +
  theme(axis.text.x = element_text(angle = 20, hjust = 1))

p1 + p2
ggsave(file.path(outdir, "elisa_figure.png"), p1 + p2, width = 10, height = 4.25)
```

---

<!-- file: code/flow/panel_spectra.R -->

```r
# Flow panels: emission spectra of every dye, one row per laser.
#
# Why: two dyes excited by the same laser and emitting close together spill into
# each other's detectors. Seeing the curves on top of each other shows where
# compensation will matter (C3 minimal panel, X02 full panel).
#
# Data: public spectra from FPbase (https://www.fpbase.org; Lambert, Nat Methods
# 2019), downloaded when you run the script, so you need internet. Nothing is
# stored in the repository.
#
# Output: protocols/figures/C3_minimal_panel_spectra.png and
#         protocols/figures/X02_full_panel_spectra.png (spectra), and
#         protocols/figures/C3_minimal_panel_spillover.png and
#         protocols/figures/X02_full_panel_spillover.png (theoretical spillover
#         matrix), with the matrices as CSV in code/flow/output/.

## load packages
library(ggplot2)
library(dplyr)
library(here)

# 1. The panels. One row per dye: the laser that excites it, the target, and the
#    FPbase spectrum ids of its emission and excitation spectra (look ids up on fpbase.org,
#    "Spectra viewer", or ask us). Keep this in step with the panel tables in
#    protocols/C3_flow_cytometry.md and protocols/X02_peritoneal_cells_flow.md.
#    BV786 (BD) is plotted with the spectrum of BV785 (BioLegend), the same dye.
#
#    Detector and bandpass filter (centre/width in nm) for each dye. Taken from a
#    published FACSymphony A5 SE configuration (Cornell BRC Flow Cytometry Core),
#    because BD configures every A5 SE to order: [TODO: replace with the ETH
#    facility's configuration sheet]. Not every detector name on the lab's panel
#    sheet exists in it, so three are the nearest match: BV605 in V615 (sheet:
#    V585), BV650 in V660 (sheet: V655), PE-Dazzle 594 in YG602 (sheet: PE-Texas Red).

panel <- tribble(
  ~dye,             ~target,      ~laser,          ~fpbase_em, ~fpbase_ex, ~minimal, ~detector, ~bp_centre, ~bp_width,
  "BUV395",         "F4/80",      "UV 355 nm",      4727,      4726,  FALSE,    "UV379",   379,        34,
  "BUV496",         "CD45",       "UV 355 nm",      4729,      4728,  FALSE,    "UV515",   515,        60,
  "BUV563",         "CD11c",      "UV 355 nm",      4731,      4730,  FALSE,    "UV585",   585,        30,
  "BV421",          "CD86",       "Violet 405 nm",  4739,      4738,  TRUE,     "V450",    450,        40,
  "eFluor 506",     "live/dead",  "Violet 405 nm",  4205,      4204,  TRUE,     "V510",    510,        40,
  "BV605",          "CD3",        "Violet 405 nm",  4745,      4744,  FALSE,    "V615",    615,        25,
  "BV650",          "CD206",      "Violet 405 nm",  4747,      4746,  TRUE,     "V660",    660,        30,
  "BV786",          "CD117",      "Violet 405 nm",  4753,      4752,  FALSE,    "V785",    785,        50,
  "AF488",          "Ly-6G",      "Blue 488 nm",    205,       204,   FALSE,    "B510",    510,        20,
  "Spark Blue 550", "CD19",       "Blue 488 nm",    6632,      6631,  FALSE,    "B537",    537,        32,
  "PerCP-Cy5.5",    "Ly-6C",      "Blue 488 nm",    4545,      4544,  FALSE,    "B710",    710,        50,
  "PE-Dazzle 594",  "Siglec-F",   "YG 561 nm",      4799,      4798,  FALSE,    "YG602",   602,        40,
  "PE-Cy7",         "Arg1",       "YG 561 nm",      4336,      4335,  TRUE,     "YG780",   780,        60,
  "AF700",          "MHCII",      "Red 637 nm",     197,       196,   TRUE,     "R730",    730,        50,
  "APC-Cy7",        "CD11b",      "Red 637 nm",     4715,      4714,  FALSE,    "R780",    780,        60
)

lasers <- c("UV 355 nm" = 355, "Violet 405 nm" = 405, "Blue 488 nm" = 488,
            "YG 561 nm" = 561, "Red 637 nm" = 637)

# 2. Download the spectra: one CSV, a wavelength column plus one column per dye.
url <- paste0("https://www.fpbase.org/spectra_csv/?q=",
              paste(panel$fpbase_em, collapse = ","))
wide <- read.csv(url, check.names = FALSE)

# The columns are named after FPbase's dye names plus " em", in no fixed order;
# this lookup maps them back to the names we use in the panel.
fpbase_names <- c(
  "BD Horizon BUV395" = "BUV395", "BD Horizon BUV496" = "BUV496",
  "BD Horizon BUV563" = "BUV563", "Brilliant Violet 421" = "BV421",
  "Fixable Viability Dye eFluor 506" = "eFluor 506",
  "Brilliant Violet 605" = "BV605", "Brilliant Violet 650" = "BV650",
  "Brilliant Violet 785" = "BV786", "Alexa Fluor 488" = "AF488",
  "Spark Blue 550" = "Spark Blue 550", "PerCP-Cy5.5" = "PerCP-Cy5.5",
  "PE/Dazzle 594" = "PE-Dazzle 594", "PE-Cy7" = "PE-Cy7",
  "Alexa Fluor 700" = "AF700", "APC/Cy7" = "APC-Cy7")

# 3. Long format: one row per dye and wavelength, emission scaled to a peak of 1.
spectra <- bind_rows(lapply(names(wide)[-1], function(col) {
  data.frame(dye = fpbase_names[[sub(" em$", "", col)]],
             wavelength = wide$wavelength,
             emission = wide[[col]])
})) |>
  filter(!is.na(emission), wavelength <= 850) |>
  group_by(dye) |>
  mutate(emission = emission / max(emission)) |>
  ungroup() |>
  left_join(panel, by = "dye") |>
  mutate(laser = factor(laser, levels = names(lasers)),
         label = paste0(dye, "\n", target))

# 4. Colour every dye by the colour of light at its emission peak (what the eye
#    would see), dark red for the far red and infrared it cannot see.
wavelength_colour <- function(nm) {
  r <- g <- b <- 0
  if (nm < 440)      { r <- (440 - nm) / 60; b <- 1 }
  else if (nm < 490) { g <- (nm - 440) / 50; b <- 1 }
  else if (nm < 510) { g <- 1; b <- (510 - nm) / 20 }
  else if (nm < 580) { r <- (nm - 510) / 70; g <- 1 }
  else if (nm < 645) { r <- 1; g <- (645 - nm) / 65 }
  else               { r <- 1 }
  dim <- if (nm < 420) 0.4 + 0.6 * (nm - 380) / 40 else if (nm > 700) max(0.35, 1 - (nm - 700) / 150) else 1
  rgb(max(r, 0) * dim, max(g, 0) * dim, max(b, 0) * dim)
}

peaks <- spectra |>
  group_by(dye, label, laser, minimal, detector, bp_centre, bp_width) |>
  slice_max(emission, n = 1, with_ties = FALSE) |>
  ungroup()

# Labels sit above the peak; when two peaks of one laser are closer than 40 nm,
# the second label goes one step higher so they do not overlap.
stagger <- function(pk) {
  pk |>
    arrange(laser, wavelength) |>
    group_by(laser) |>
    mutate(label_y = ifelse(c(Inf, diff(wavelength)) < 40, 1.45, 1.03)) |>
    ungroup()
}
dye_colours <- setNames(sapply(pmax(peaks$wavelength, 380), wavelength_colour), peaks$dye)

# 5. The figure: one row per laser, the laser line dashed, each dye labelled at
#    its peak, and the bandpass filter of its detector as a shaded band with the
#    detector name underneath. Where a curve runs into the band of another dye on
#    the same laser, that dye spills into the other detector.
filters <- function(pk) distinct(pk, dye, laser, detector, bp_centre, bp_width)

plot_panel <- function(spec, pk, title) {
  laser_lines <- data.frame(laser = factor(names(lasers), levels = names(lasers)),
                            nm = lasers) |>
    filter(laser %in% spec$laser)
  ggplot(spec, aes(wavelength, emission, fill = dye, colour = dye)) +
    geom_vline(data = laser_lines, aes(xintercept = nm), linetype = "dashed",
               colour = "grey40", inherit.aes = FALSE) +
    geom_rect(data = filters(pk), aes(xmin = bp_centre - bp_width / 2,
                                      xmax = bp_centre + bp_width / 2,
                                      ymin = -Inf, ymax = 1.15, fill = dye),
              alpha = 0.12, colour = NA, inherit.aes = FALSE) +
    geom_text(data = filters(pk), aes(x = bp_centre, y = -0.12, label = detector,
                                      colour = dye),
              size = 2.3, fontface = "bold", inherit.aes = FALSE) +
    geom_area(alpha = 0.35, position = "identity", linewidth = 0.6) +
    geom_text(data = stagger(pk), aes(y = label_y, label = label), vjust = 0, size = 2.8,
              lineheight = 0.9, show.legend = FALSE) +
    facet_wrap(~ laser, ncol = 1, drop = TRUE) +
    scale_fill_manual(values = dye_colours, guide = "none") +
    scale_colour_manual(values = dye_colours, guide = "none") +
    scale_x_continuous(breaks = seq(350, 850, 50)) +
    scale_y_continuous(breaks = c(0, 0.5, 1)) +
    coord_cartesian(xlim = c(340, 850), ylim = c(-0.2, 1.8)) +
    labs(title = title, x = "Wavelength (nm)", y = "Emission (normalized)",
         caption = paste("Spectra: FPbase.org. Dashed line: excitation laser. Shaded bands: detector bandpass\n",
                       "filters of a published A5 SE configuration, not yet the ETH instrument's.")) +
    theme_minimal(base_size = 10) +
    theme(panel.grid.minor = element_blank(),
          strip.text = element_text(face = "bold", hjust = 0))
}

figdir <- here("protocols", "figures")

minimal <- plot_panel(filter(spectra, minimal), filter(peaks, minimal),
                      "C3 minimal panel: emission spectra by laser")
ggsave(file.path(figdir, "C3_minimal_panel_spectra.png"), minimal,
       width = 7, height = 4, dpi = 200, bg = "white")

full <- plot_panel(spectra, peaks, "X02 full panel: emission spectra by laser")
ggsave(file.path(figdir, "X02_full_panel_spectra.png"), full,
       width = 7, height = 8, dpi = 200, bg = "white")

# 6. Theoretical spillover matrix, the table FlowJo shows when you compensate.
#    Row: the dye on a single-stained sample. Column: a detector. Value: the
#    signal in that detector as % of the signal in the dye's own detector (100%).
#    Signal = how well the detector's laser excites the dye (excitation spectrum
#    at the laser line) x how much of the dye's emission passes the detector's
#    bandpass filter. This includes cross-laser excitation, e.g. PE-Cy7 on the
#    blue laser.
#    What it leaves out: laser power, detector voltages, brightness of the
#    antibody, and the filter sets of the ETH instrument. So it predicts where
#    the problems are, not the numbers: the real matrix comes from the single
#    stains on the day, recorded with the same settings as the samples.

ex_url <- paste0("https://www.fpbase.org/spectra_csv/?q=",
                 paste(panel$fpbase_ex, collapse = ","))
ex_wide <- read.csv(ex_url, check.names = FALSE)
excitation <- bind_rows(lapply(names(ex_wide)[-1], function(col) {
  data.frame(dye = fpbase_names[[sub(" (ex|ab)$", "", col)]],
             wavelength = ex_wide$wavelength,
             excitation = ex_wide[[col]])
})) |>
  filter(!is.na(excitation)) |>
  group_by(dye) |>
  mutate(excitation = excitation / max(excitation)) |>
  ungroup()

# excitation of a dye at a laser line; 0 where FPbase has no data (far outside
# the dye's absorption)
excite_at <- function(d, nm) {
  e <- excitation$excitation[excitation$dye == d & excitation$wavelength == nm]
  if (length(e) == 0) 0 else e
}
in_band <- function(d, centre, width) {
  sum(spectra$emission[spectra$dye == d & abs(spectra$wavelength - centre) <= width / 2])
}
signal <- function(d, det) {
  row <- panel[panel$detector == det, ]
  excite_at(d, lasers[[row$laser]]) * in_band(d, row$bp_centre, row$bp_width)
}

spillover <- function(p) {
  m <- sapply(p$detector, function(det) sapply(p$dye, signal, det = det))
  m <- 100 * m / diag(m)          # every row divided by its own detector
  dimnames(m) <- list(p$dye, p$detector)
  m
}

plot_spillover <- function(m, title) {
  long <- data.frame(dye = rep(rownames(m), ncol(m)),
                     detector = rep(colnames(m), each = nrow(m)),
                     percent = as.vector(m))
  long$dye <- factor(long$dye, levels = rev(rownames(m)))
  long$detector <- factor(long$detector, levels = colnames(m))
  ggplot(long, aes(detector, dye, fill = pmin(percent, 100))) +
    geom_tile(colour = "white") +
    geom_text(aes(label = ifelse(percent >= 0.5, round(percent), "")),
              size = 2.8, colour = ifelse(long$percent > 60, "white", "grey20")) +
    scale_fill_gradientn(colours = c("white", "#FDD49E", "#EF6548", "#7F0000"),
                         values = c(0, 0.05, 0.3, 1), limits = c(0, 100),
                         name = "% of own\ndetector") +
    labs(title = title, x = "Detector", y = "Single-stained dye",
         caption = paste("Theoretical: FPbase spectra x bandpass filters of a published A5 SE",
                         "configuration;\nno laser power or voltages. The real matrix comes",
                         "from the single stains.")) +
    theme_minimal(base_size = 10) +
    theme(axis.text.x = element_text(angle = 45, hjust = 1),
          panel.grid = element_blank(),
          plot.caption.position = "plot", plot.title.position = "plot")
}

outdir <- here("code", "flow", "output")
dir.create(outdir, showWarnings = FALSE)

m_min <- spillover(filter(panel, minimal))
m_full <- spillover(panel)
write.csv(round(m_min, 1), file.path(outdir, "C3_minimal_panel_spillover.csv"))
write.csv(round(m_full, 1), file.path(outdir, "X02_full_panel_spillover.csv"))

ggsave(file.path(figdir, "C3_minimal_panel_spillover.png"),
       plot_spillover(m_min, "C3 minimal panel: theoretical spillover (%)"),
       width = 6, height = 3.8, dpi = 200, bg = "white")
ggsave(file.path(figdir, "X02_full_panel_spillover.png"),
       plot_spillover(m_full, "X02 full panel: theoretical spillover (%)"),
       width = 8, height = 6.5, dpi = 200, bg = "white")

round(m_full)   # print the full matrix
```

---

<!-- file: code/growth/doubling_time.R -->

```r
# Doubling time of J774A.1 from the 6-well counts of C1 experimental, E1 (E2).
#
# Input: code/growth/data/C1exp_E1_counts.csv, one row per counted well:
#   plate, well, time_h (24 or 48), density (low, mid, high), cells_seeded,
#   volume_ml (medium the well was scraped into, 2 mL),
#   live_per_ml_1, live_per_ml_2, dead_per_ml_1, dead_per_ml_2 (the two trypan
#   blue counts, in cells per mL of the scraped suspension, dilution already
#   taken into account), confluence_pct (your estimate from the photograph).
# The plate map and the seeded numbers are filled in; you add the counts and the
# confluence. Leave a cell empty if you have only one count.
#
# Output in code/growth/output/: doubling_time_wells.csv (per well),
# doubling_time_summary.csv (per time point and density), doubling_time_result.csv
# (the doubling time and lag), doubling_time_figure.png

## load packages
library(ggplot2)
library(dplyr)
library(here)

# input
input <- here("code", "growth", "data", "C1exp_E1_counts.csv")

# output
outdir <- here("code", "growth", "output")
dir.create(outdir, showWarnings = FALSE)

# settings
lag_h <- 6            # lag after seeding, used for the per-well doubling time (C1 experimental, formula)
max_confluence <- 90  # wells at or above this confluence (%) are left out of the fit:
                      # near confluence the cells slow down, the doubling time reads too long

counts <- read.csv(input)
if (all(is.na(counts$live_per_ml_1))) {
  stop("No counts yet: enter the E1 counts in ", input)
}

# 1. Per well: live cells, viability, fold change since seeding.
# Mean of the two counts; counts_differ flags wells where they differ by more
# than 20% (C1: recount).
wells <- counts |>
  filter(!is.na(live_per_ml_1)) |>
  mutate(
    density = factor(density, levels = c("low", "mid", "high")),
    live_per_ml = rowMeans(cbind(live_per_ml_1, live_per_ml_2), na.rm = TRUE),
    dead_per_ml = rowMeans(cbind(dead_per_ml_1, dead_per_ml_2), na.rm = TRUE),
    counts_differ = abs(live_per_ml_1 - live_per_ml_2) / live_per_ml > 0.2,
    live_per_well = live_per_ml * volume_ml,
    viability_pct = 100 * live_per_ml / (live_per_ml + dead_per_ml),
    fold = live_per_well / cells_seeded,
    doublings = log2(fold),
    in_fit = is.na(confluence_pct) | confluence_pct < max_confluence
  )

# 2. Doubling time per well, with the lag from the settings:
#   Td = (t - L) * ln 2 / ln(N / N0)  =  (t - L) / log2(N / N0)
# Wells that did not grow (N <= N0) get no value.
wells$td_well_h <- ifelse(wells$doublings > 0,
                          (wells$time_h - lag_h) / wells$doublings, NA)
write.csv(wells, file.path(outdir, "doubling_time_wells.csv"), row.names = FALSE)

# 3. Doubling time over all wells, lag included.
# The 24 h and 48 h plates were seeded at different densities, so the counts
# cannot be compared directly; the fold change since seeding can. If the cells
# wait L hours and then double every Td hours:
#   log2(N / N0) = (t - L) / Td  =  -L / Td  +  t / Td
# a straight line in t with slope 1 / Td and intercept -L / Td. With wells at
# 24 h and 48 h, lm() finds both: Td = 1 / slope, L = -intercept / slope.
fitdata <- filter(wells, in_fit)
if (length(unique(fitdata$time_h)) >= 2) {
  fit <- lm(doublings ~ time_h, data = fitdata)
  slope <- coef(fit)[["time_h"]]
  td_fit <- 1 / slope
  lag_fit <- -coef(fit)[["(Intercept)"]] / slope
  td_ci <- sort(1 / confint(fit)["time_h", ])   # 95% interval of Td
} else {
  fit <- NULL
  td_fit <- NA
  lag_fit <- NA
  td_ci <- c(NA, NA)
  message("Wells below ", max_confluence, "% confluence at only one time point: ",
          "no fit, per-well doubling times only.")
}

# A negative lag means the cells grew faster on day 1 than on day 2: usually
# growth slowing towards confluence. Lower max_confluence and look again.
# A 95% interval with a negative bound means the slope is not clearly above 0:
# too few wells, or too much scatter.

result <- data.frame(
  td_h = td_fit,
  td_ci_low_h = td_ci[1],
  td_ci_high_h = td_ci[2],
  lag_h = lag_fit,
  wells_in_fit = nrow(fitdata),
  wells_left_out = sum(!wells$in_fit),
  td_per_well_mean_h = mean(fitdata$td_well_h, na.rm = TRUE),
  td_per_well_sd_h = sd(fitdata$td_well_h, na.rm = TRUE),
  lag_assumed_h = lag_h
)
write.csv(result, file.path(outdir, "doubling_time_result.csv"), row.names = FALSE)

# 4. Per time point and density: the numbers for the notebook and for N_conf.
# live_per_cm2 of the just-confluent wells (90-100%) is N_conf of the formula.
summ <- wells |>
  group_by(time_h, density) |>
  summarise(cells_seeded = first(cells_seeded),
            live_mean = mean(live_per_well), live_sd = sd(live_per_well),
            live_per_cm2 = mean(live_per_well) / 9.5,   # 6-well growth area, cm2
            viability_pct = mean(viability_pct),
            confluence_pct = mean(confluence_pct),
            td_well_h = mean(td_well_h, na.rm = TRUE),
            n = n(), counts_differ = sum(counts_differ, na.rm = TRUE),
            .groups = "drop")
write.csv(summ, file.path(outdir, "doubling_time_summary.csv"), row.names = FALSE)

print(summ)
cat(sprintf("\nDoubling time (fit): %.1f h, 95%% interval %.1f to %.1f h\n",
            td_fit, td_ci[1], td_ci[2]))
cat(sprintf("Lag (fit): %.1f h\n", lag_fit))
cat(sprintf("Per-well doubling time with a lag of %g h: %.1f ± %.1f h\n",
            lag_h, result$td_per_well_mean_h, result$td_per_well_sd_h))
cat(sprintf("Wells in the fit: %d, left out (>= %g%% confluent): %d\n",
            result$wells_in_fit, max_confluence, result$wells_left_out))

# 5. Figure: doublings since seeding against time, the fitted line through them.
fig <- ggplot(wells, aes(time_h, doublings, colour = density, shape = in_fit)) +
  geom_hline(yintercept = 0, colour = "grey80") +
  geom_point(size = 3) +
  scale_colour_manual(values = c(low = "#9ecae1", mid = "#3182bd", high = "#08306b")) +
  scale_shape_manual(values = c(`TRUE` = 16, `FALSE` = 1),
                     labels = c(`TRUE` = "in the fit",
                                `FALSE` = paste0(">= ", max_confluence, "% confluent, left out")),
                     name = NULL) +
  scale_x_continuous(limits = c(0, 50), breaks = c(0, 24, 48)) +
  labs(x = "hours after seeding", y = "doublings since seeding, log2(live / seeded)",
       title = if (is.null(fit)) "No fit" else
         sprintf("J774A.1: doubling time %.1f h, lag %.1f h", td_fit, lag_fit)) +
  theme_bw()
if (!is.null(fit)) {
  fig <- fig + geom_abline(intercept = coef(fit)[[1]], slope = coef(fit)[[2]],
                           colour = "grey40", linetype = "dashed")
}
ggsave(file.path(outdir, "doubling_time_figure.png"), fig, width = 6.5, height = 4.5, dpi = 300)
fig
```

---

<!-- file: code/scrnaseq/01_load_and_qc.R -->

```r
#!/usr/bin/env Rscript
# Part 1a: download, load and quality-control the single-cell data.
#
# Usage: open in RStudio and press Source. Paths are built with here() from the
# repository folder.
#
# The steps follow the Seurat tutorial, read it alongside:
#   https://satijalab.org/seurat/articles/pbmc3k_tutorial
#   Hao et al. 2024, Nat Biotechnol, https://doi.org/10.1038/s41587-023-01767-y
#
# Data: GSE186658 (Zindel et al. 2021, Nat Commun), mouse peritoneal injury sites
# ("buttons") 24 h after surgery, sterile (B24h) or with microbial contamination by
# cecal ligation and puncture (BCLP24h), two mice each, 10x Genomics. GEO holds the
# filtered count matrices, 110 MB; they are downloaded once into code/scrnaseq/data/.
#
# Output in code/scrnaseq/output/: qc_violins.png, qc_cells_per_sample.csv,
#         after_qc.rds (the filtered object for 02_cluster.R)

library(Seurat)
library(ggplot2)
library(here)

data_dir <- here("code", "scrnaseq", "data")
out_dir <- here("code", "scrnaseq", "output")
dir.create(data_dir, showWarnings = FALSE)
dir.create(out_dir, showWarnings = FALSE)

# 1. Download once (110 MB) and unpack.
tar_file <- file.path(data_dir, "GSE186658_RAW.tar")
url <- "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE186nnn/GSE186658/suppl/GSE186658_RAW.tar"
if (!file.exists(tar_file)) {
  options(timeout = 600)   # the default of 60 s is too short for 110 MB
  download.file(url, tar_file, mode = "wb")
  untar(tar_file, exdir = data_dir, tar = "internal")
}

# 2. One Seurat object per sample, then merged into one.
samples <- c("GSM5658643_B24h1", "GSM5658644_B24h2",
             "GSM5658645_BCLP24h1", "GSM5658646_BCLP24h2")
objects <- lapply(samples, function(s) {
  counts <- ReadMtx(mtx      = file.path(data_dir, paste0(s, "_matrix.mtx.gz")),
                    cells    = file.path(data_dir, paste0(s, "_barcodes.tsv.gz")),
                    features = file.path(data_dir, paste0(s, "_features.tsv.gz")))
  CreateSeuratObject(counts, project = sub("^GSM[0-9]+_", "", s), min.cells = 3)
})
cells <- merge(objects[[1]], objects[-1], add.cell.ids = sub("^GSM[0-9]+_", "", samples))
cells <- JoinLayers(cells)
cells$sample <- cells$orig.ident
cells$condition <- ifelse(grepl("CLP", cells$sample), "contaminated (CLP)", "sterile")

# 3. Quality metrics: genes and molecules per cell, and the share of mitochondrial
# reads (high in dying cells).
cells[["percent_mt"]] <- PercentageFeatureSet(cells, pattern = "^mt-")

p <- VlnPlot(cells, features = c("nFeature_RNA", "nCount_RNA", "percent_mt"),
             group.by = "sample", pt.size = 0, ncol = 3)
ggsave(file.path(out_dir, "qc_violins.png"), p, width = 12, height = 4.5)

# 4. Filter. Look at qc_violins.png first: these thresholds are a starting point,
# and the choice goes into your notebook with the reason.
min_genes <- 200
max_genes <- 6000
max_mt <- 10
before <- table(cells$sample)
cells <- subset(cells, nFeature_RNA > min_genes & nFeature_RNA < max_genes & percent_mt < max_mt)
after <- table(cells$sample)

qc <- data.frame(sample = names(before), before = as.vector(before), after = as.vector(after[names(before)]))
write.csv(qc, file.path(out_dir, "qc_cells_per_sample.csv"), row.names = FALSE)
print(qc)

saveRDS(cells, file.path(out_dir, "after_qc.rds"))
cat("Kept", ncol(cells), "cells. Next: 02_cluster.R\n")
```

---

<!-- file: code/scrnaseq/02_cluster.R -->

```r
#!/usr/bin/env Rscript
# Part 1b: normalise, cluster, and find the macrophages.
#
# Usage: open in RStudio and press Source.
# The steps follow the Seurat tutorial, read it alongside:
#   https://satijalab.org/seurat/articles/pbmc3k_tutorial
# Input:  after_qc.rds from 01_load_and_qc.R, in code/scrnaseq/output/
# Output in code/scrnaseq/output/: umap_clusters.png, umap_condition.png,
#         macrophage_markers.png, clustered.rds

library(Seurat)
library(ggplot2)
library(patchwork)
library(here)

out_dir <- here("code", "scrnaseq", "output")

cells <- readRDS(file.path(out_dir, "after_qc.rds"))

# 1. The standard Seurat steps. Each one is a choice; the defaults are stated.
cells <- NormalizeData(cells)                          # counts per cell scaled to 10,000, log
cells <- FindVariableFeatures(cells, nfeatures = 2000) # the 2,000 most variable genes
cells <- ScaleData(cells)                              # each gene centred and scaled
cells <- RunPCA(cells, npcs = 30)
dims <- 1:20                                           # check ElbowPlot(cells) and say why
cells <- FindNeighbors(cells, dims = dims)
cells <- FindClusters(cells, resolution = 0.5)        # higher resolution, more clusters
cells <- RunUMAP(cells, dims = dims)

# To discuss once you compare with the other groups: same data, same script, but
# your clusters or UMAP may not look exactly like your neighbour's. PCA, clustering
# and UMAP all start from random numbers. Seurat fixes them by default (the
# seed.use and random.seed arguments), yet package versions and computers still
# differ. What does set.seed() do, where would you put it, and what does it mean
# if a cluster only exists with one seed?

ggsave(file.path(out_dir, "umap_clusters.png"),
       DimPlot(cells, label = TRUE) + NoLegend(), width = 6, height = 5.5)
ggsave(file.path(out_dir, "umap_condition.png"),
       DimPlot(cells, group.by = "condition"), width = 7, height = 5.5)

# 2. Where are the macrophages? Five markers that together mark them in the mouse.
markers <- c("Adgre1", "Cd68", "Csf1r", "Fcgr1", "Mertk")
p <- FeaturePlot(cells, features = markers, ncol = 3) /
  DotPlot(cells, features = markers) + RotatedAxis()
ggsave(file.path(out_dir, "macrophage_markers.png"), p, width = 12, height = 12)

# Calling a cluster "macrophage" from five markers is manual annotation: quick and
# transparent, but it depends on which markers you pick and on what you expect to
# see (interpreter bias). Question: how would automated annotation compare? A
# reference-based tool (e.g. SingleR with the ImmGen reference from celldex) labels
# each cell by similarity to sorted, known cell types. Where do the two agree, and
# where would you trust which?

saveRDS(cells, file.path(out_dir, "clustered.rds"))
cat("Clusters:", nlevels(cells$seurat_clusters),
    ". Decide which clusters are macrophages from macrophage_markers.png.\n")
```

---

<!-- file: code/scrnaseq/03_markers.R -->

```r
#!/usr/bin/env Rscript
# Part 3: what makes each macrophage cluster different?
#
# Usage: open in RStudio and press Source. Run 02_cluster.R first.
# The step follows the Seurat tutorial, "Finding differentially expressed features
# (cluster biomarkers)":
#   https://satijalab.org/seurat/articles/pbmc3k_tutorial
#
# Input:  clustered.rds from 02_cluster.R, in code/scrnaseq/output/
# Output in code/scrnaseq/output/: macrophage_markers.csv, macrophage_top_markers.png

library(Seurat)
library(ggplot2)
library(dplyr)
library(here)

out_dir <- here("code", "scrnaseq", "output")

cells <- readRDS(file.path(out_dir, "clustered.rds"))

# Your decision from 02_cluster.R: which clusters are macrophages.
macrophage_clusters <- c(1, 2, 5, 6)
macs <- subset(cells, idents = macrophage_clusters)

# Markers: genes higher in one macrophage cluster than in the other macrophage
# clusters, expressed in at least a quarter of its cells.
markers <- FindAllMarkers(macs, only.pos = TRUE, min.pct = 0.25, logfc.threshold = 0.5)
write.csv(markers, file.path(out_dir, "macrophage_markers.csv"), row.names = FALSE)

top <- markers |>
  group_by(cluster) |>
  slice_max(avg_log2FC, n = 10)
top

ggsave(file.path(out_dir, "macrophage_top_markers.png"),
       DotPlot(macs, features = unique(top$gene)) + RotatedAxis(),
       width = 14, height = 4)

# Before you run 04: which of your macrophage clusters is M1 and which is M2?
# Write it into your notebook, with the genes that made you decide.

# Questions:
# - Look up the top genes of each cluster. What do they tell you about where the
#   cells come from (resident or recruited from the blood) and what they do?
# - Did you have to choose an M1 and an M2 cluster? How sure are you?
```

---

<!-- file: code/scrnaseq/04_m1_m2_score.R -->

```r
#!/usr/bin/env Rscript
# Part 4: score every cell against M1 and M2 signatures.
#
# Usage: open in RStudio and press Source. Run 02_cluster.R first.
#
# Two kinds of signature:
# - the classic markers, from before sequencing (see Murray et al. 2014, Immunity,
#   https://doi.org/10.1016/j.immuni.2014.06.008),
# - a consensus ranking across the public RNA-seq experiments of mouse macrophages
#   stimulated in vitro (Colombo et al. 2024, PLOS ONE, https://doi.org/10.1371/journal.pone.0297872),
#   downloaded from the paper's supplementary table S1. We take the 30 top-ranked
#   genes for IFNγ (as in your M(IFNγ) wells) and for IL-4 (as in your M(IL-4) wells).
#
# A module score is the mean expression of the signature genes in a cell minus that
# of random control genes of similar expression (Tirosh et al. 2016, Science,
# https://doi.org/10.1126/science.aad0501; Seurat: https://satijalab.org/seurat/reference/addmodulescore).
#
# Input:  clustered.rds from 02_cluster.R, in code/scrnaseq/output/
# Output in code/scrnaseq/output/: scores_violin.png, scores_umap.png

library(Seurat)
library(ggplot2)
library(readxl)
library(here)

data_dir <- here("code", "scrnaseq", "data")
out_dir <- here("code", "scrnaseq", "output")

cells <- readRDS(file.path(out_dir, "clustered.rds"))

# 1. The classic markers.
classic_m1 <- c("Nos2", "Tnf", "Il1b", "Il6", "Il12b", "Cxcl9", "Cxcl10", "Cd86")
classic_m2 <- c("Arg1", "Mrc1", "Chil3", "Retnla", "Ccl17", "Ccl24", "Mgl2")

# 2. The consensus signatures, downloaded once.
colombo_file <- file.path(data_dir, "Colombo2024_S1.xlsx")
url <- "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0297872.s001"
if (!file.exists(colombo_file)) download.file(url, colombo_file, mode = "wb")
ifng <- head(read_excel(colombo_file, sheet = "IFN UP")$Name, 30)
il4 <- head(read_excel(colombo_file, sheet = "IL4 UP")$Name, 30)
ifng
il4

# 3. Score every cell, not only the macrophages: the other cells are your control.
cells <- AddModuleScore(cells, features = list(classic_m1, classic_m2, ifng, il4), name = "score")
cells$M1_classic <- cells$score1
cells$M2_classic <- cells$score2
cells$IFNg_consensus <- cells$score3
cells$IL4_consensus <- cells$score4
scores <- c("M1_classic", "M2_classic", "IFNg_consensus", "IL4_consensus")

ggsave(file.path(out_dir, "scores_violin.png"),
       VlnPlot(cells, features = scores, pt.size = 0, ncol = 2),
       width = 12, height = 8)
ggsave(file.path(out_dir, "scores_umap.png"),
       FeaturePlot(cells, features = scores, ncol = 2, order = TRUE),
       width = 10, height = 9)

# Median score per cluster.
aggregate(cells@meta.data[scores], list(cluster = cells$seurat_clusters), median)

# Questions:
# - Compare with your notebook: are your M1 and M2 clusters from 03 the ones that
#   score highest here?
# - With the classic markers, which cluster is the most "M1"? Is it a macrophage
#   cluster at all (look back at 02)? Which genes of the classic list make that happen?
# - Classic markers versus consensus: why does the picture change? What does a list
#   of 7 genes measure that a list of 30 does not, and the other way round?
# - At the bench your J774A.1 cells were polarized with IFNγ or IL-4. Do the
#   tissue macrophages look like either of them? Where would they need to be?
# - You split subpopulations into two poles. Does that fit what you found in 03?
```

---

<!-- file: code/scrnaseq/05_own_signature.R -->

```r
#!/usr/bin/env Rscript
# Part 5: your own signature, for the poster.
#
# Usage: open in RStudio, fill in your signature below, and press Source.
# Run 02_cluster.R first.
#
# M1 and M2 were defined in a dish. Since single-cell RNA-seq, macrophages are also
# described by the states found in tissues. Starting points (find the gene lists in
# the papers and their supplementary tables, or build your own from 03):
# - lipid-associated macrophages: Jaitin et al. 2019, Cell,
#   https://doi.org/10.1016/j.cell.2019.05.054
# - scar-associated macrophages: Ramachandran et al. 2019, Nature,
#   https://doi.org/10.1038/s41586-019-1631-3
# - three resident subsets across organs: Dick et al. 2022, Sci Immunol,
#   https://doi.org/10.1126/sciimmunol.abf7777
# - cavity macrophages and Gata6: Rosas et al. 2014, Science,
#   https://doi.org/10.1126/science.1251414
# - the injured peritoneum of this dataset: Zindel et al. 2021, Nat Commun,
#   https://doi.org/10.1038/s41467-021-27612-x
#
# Output in code/scrnaseq/output/: own_signature.png

library(Seurat)
library(ggplot2)
library(patchwork)
library(here)

out_dir <- here("code", "scrnaseq", "output")

cells <- readRDS(file.path(out_dir, "clustered.rds"))

# Your signature: mouse gene names, and where they come from.
my_signature <- c()      # e.g. c("Gene1", "Gene2", "Gene3")
signature_name <- ""     # e.g. "lipid-associated, Jaitin 2019"

table(my_signature %in% rownames(cells))

cells <- AddModuleScore(cells, features = list(my_signature), name = "own")

p <- FeaturePlot(cells, features = "own1", order = TRUE) + ggtitle(signature_name) |
  VlnPlot(cells, features = "own1", pt.size = 0) + NoLegend() + ggtitle(signature_name)
ggsave(file.path(out_dir, "own_signature.png"), p, width = 12, height = 5)

aggregate(cells$own1, list(cluster = cells$seurat_clusters), median)

# Questions:
# - Which clusters carry your signature? Does it differ between sterile and
#   contaminated (CLP) sites, per mouse?
# - Your signature came from another tissue, another disease, maybe another
#   species. What does it mean if it fits here, and what if it does not?
# - Compared with M1 and M2 in 04: which description of these macrophages would
#   you put on your poster, and why?
```

---

# Code: folder notes

<!-- file: code/elisa/README.md -->

## ELISA: standard curve and concentrations

← Back to the [course script](../../README.md#readme)

Template for C5. One script, one example dataset, runs end to end:

Open the script in RStudio and press Source: it runs on the example data and writes
to `code/elisa/output/`. For your own plate, put your CSV into `example_data/` (or
any folder in the repository) and change the file name in the `input` line.

Needs `ggplot2`, `dplyr`, `patchwork` and `here` from [`00_setup.R`](../00_setup.R).

### Input

A tidy CSV with one row per well. Columns: `well`, `type` (`standard` or
`sample`), `condition`, `standard_pg_ml` (standards; the 0 pg/mL rows are the
blank), `lps_ng_ml` (optional), `replicate`, `od450`, `dilution_factor`.

`example_data/il6_lps_raw264_2026-09.csv`: RAW 264.7 (the line the course was first planned with), 2 × 10^4 cells per 96-well,
LPS 0, 0.1, 1, 10, 100 ng/mL for 16 h in triplicate, mouse IL-6 ELISA (Invitrogen
uncoated kit), standard 500 to 7.8 pg/mL in duplicate, read at 450 nm without
reference filter on a Promega GloMax Discover, Zindel lab, September 2026. The
plate also carried an osteopontin co-stimulation arm, which is not included.

### What the script does

1. Blank: mean OD of the 0 pg/mL standards, subtracted from every well.
2. Standard curve: four-parameter logistic fit (`nls`). The console prints the four
   parameters; how to judge the fit is left as a question in the script.
3. Samples: back-calculated from the curve, multiplied by `dilution_factor`; wells
   at or below the blank are set to 0; `in_range` says whether the OD lies between
   the lowest and the top standard.
4. Output in `output/`: `elisa_results.csv` (per well), `elisa_summary.csv` (mean,
   SD, n and wells out of range per condition), `elisa_figure.png` (standard curve
   with samples overlaid; concentration per condition).

If `nls` stops with an error on your plate, look at the standards first and ask us:
that is the moment to understand the curve, not to work around it.

---

<!-- file: code/scrnaseq/README.md -->

## Single-cell RNA-seq (Experiment 2)

← Back to the [course script](../../README.md#readme)

One standard single-cell workflow, from the count matrices to your own signature.
Every script follows the published Seurat tutorial; read it alongside the script:
it is the conventional way, written by the people who built the method. Use your AI
tool to explain a step or an error, then check what it says against the tutorial
and against the object in front of you.

| Script | Follows |
|---|---|
| `01` to `03` | Seurat, [guided clustering tutorial](https://satijalab.org/seurat/articles/pbmc3k_tutorial) (Hao et al. 2024, [Nat Biotechnol](https://doi.org/10.1038/s41587-023-01767-y)) |
| `04`, `05` | Seurat, [`AddModuleScore`](https://satijalab.org/seurat/reference/addmodulescore) and the [cell-cycle vignette](https://satijalab.org/seurat/articles/cell_cycle_vignette), same idea (Tirosh et al. 2016, [Science](https://doi.org/10.1126/science.aad0501)) |

Open each script in RStudio and press Source, in order. Paths come from `here()`,
so it does not matter which folder RStudio is in, as long as it is the course
project.

```
01_load_and_qc.R    # download from GEO, load, QC, filter   (~35 s)
02_cluster.R        # normalise, PCA, clusters, UMAP: which cells are macrophages   (~50 s)
03_markers.R        # markers of the macrophage clusters: which is M1, which M2?   (~25 s)
04_m1_m2_score.R    # score: classic M1/M2 markers and the in vitro consensus   (~15 s)
05_own_signature.R  # your own signature from the single-cell literature, for the poster
```

Needs the packages from [`00_setup.R`](../00_setup.R). Times and memory
(peak about 3.5 GB) measured on a laptop-class machine.

### Data

GSE186658 (Zindel et al. 2021, Nat Commun): mouse peritoneal injury sites
("buttons") 24 h after surgery, sterile (`B24h1`, `B24h2`) or with microbial
contamination by cecal ligation and puncture (`BCLP24h1`, `BCLP24h2`), female
C57BL/6, 10x Genomics. GEO holds the filtered count matrices (110 MB, 13,657 cells);
`01_load_and_qc.R` downloads them once into `data/`.

The consensus signatures in `04` come from Colombo et al. 2024
([PLOS ONE](https://doi.org/10.1371/journal.pone.0297872)), who ranked the genes
induced by IFNγ, LPS, IFNγ + LPS and IL-4 across the public RNA-seq experiments of
mouse macrophages in vitro. `04` downloads their supplementary table S1 and takes
the 30 top-ranked genes for IFNγ and for IL-4, the two polarizers of your bench
work.

`data/` and `output/` are not tracked by git.

### What you decide, and write into your notebook

- QC thresholds (`01`): look at `output/qc_violins.png` first. The defaults
  (200 to 6,000 genes, less than 10% mitochondrial reads) keep 11,730 cells.
- Number of principal components and the clustering resolution (`02`): check
  `ElbowPlot(cells)`; the defaults (20 PCs, resolution 0.5) give 14 clusters.
- Which clusters are macrophages (`02`): from `output/macrophage_markers.png`,
  with the reason.
- Which macrophage cluster is M1 and which is M2 (`03`), from their markers,
  **before** you run `04`.
- Your own signature (`05`): which paper, which genes, and why.

### To discuss in the group

- Why your UMAP may differ from your neighbour's, and what `set.seed()` does.
- Manual annotation from a few markers versus automated, reference-based
  annotation (e.g. SingleR with the ImmGen reference): bias, agreement, trust.
- Your M1 and M2 clusters from `03` against the scores in `04`. Why do the
  neutrophils come out most "M1" with the classic markers, and why does the picture
  fade with the 30-gene consensus?
- M1/M2 was defined in a dish, with a few markers. Is it wrong, or a description
  that fits one setting and one depth of readout? Compare with your J774A.1
  cells at the bench.
- What a module score is relative to (random control genes of similar
  expression), and whether the sterile versus CLP difference holds per mouse.

### Potential extensions

No ready-made scripts here: you start from a paper, the way analyses start in a
lab, and adapt the pipeline yourself. The snippets show the core pieces, not the
whole way. Talk to your supervisor first.

#### Macrophages are everywhere: take the workflow to your field

Every organ has its macrophages: microglia in the brain, Kupffer cells in the
liver, alveolar macrophages in the lung, Langerhans cells in the skin, osteoclasts
in bone, and many more in tumours, infection, fibrosis and atherosclerosis. Pick an
organ or a disease that interests you, find a published single-cell study, and run
`01` to `05` on its data.

- Where to look: the paper's "Data availability" section, then
  [GEO](https://www.ncbi.nlm.nih.gov/gds) or
  [CELLxGENE](https://cellxgene.cziscience.com/datasets). Prefer count matrices
  (`matrix.mtx`, `barcodes.tsv`, `features.tsv`, or a 10x `.h5` file): Seurat reads
  them directly. Check the size first: 8 GB of memory holds about 20,000 cells.

  ```r
  counts <- Read10X_h5(here("code", "scrnaseq", "data", "my_sample.h5"))
  cells <- CreateSeuratObject(counts, min.cells = 3)
  cells <- cells[, sample(colnames(cells), 15000)]   # too many cells? subsample
  ```

- What changes: the QC thresholds (another lab, another tissue), the markers that
  find the macrophages (which hold in your organ?), and, in a human dataset, the
  gene names.

  ```r
  cells[["percent_mt"]] <- PercentageFeatureSet(cells, pattern = "^MT-")   # human genes are upper case
  ```

- Then go further with the tools of the field (installed from GitHub, not from
  CRAN: ask us for help):
  - who talks to whom: [CellChat](https://github.com/jinworks/CellChat) (Jin et al.
    2021, [Nat Commun](https://doi.org/10.1038/s41467-021-21246-9)), ligands and
    receptors between your macrophages and their neighbours;
  - which signal drives a state: [NicheNet](https://github.com/saeyslab/nichenetr)
    (Browaeys et al. 2020, [Nat Methods](https://doi.org/10.1038/s41592-019-0667-5)),
    the ligands that best explain the genes up in your macrophages;
  - from monocyte to macrophage: [monocle3](https://cole-trapnell-lab.github.io/monocle3/docs/trajectories/)
    (Cao et al. 2019, [Nature](https://doi.org/10.1038/s41586-019-0969-x)), cells
    ordered along a path in pseudotime.

  ```r
  cds <- SeuratWrappers::as.cell_data_set(macs)   # monocle3 starts from your Seurat object
  cds <- cluster_cells(cds) |> learn_graph()
  cds <- order_cells(cds)                         # you choose where the path starts, and why
  ```

- Questions: are the M1/M2 scores of `04` any more convincing in your organ? Which
  signature from your field describes the macrophages better (`05`)? If your
  dataset is human: what would it take to compare it with mouse, and what could go
  wrong?

#### More

- **Annotation by a reference instead of by eye.** SingleR with the ImmGen
  reference ([SingleR book](https://bioconductor.org/books/release/SingleRBook/);
  Aran et al. 2019, [Nat Immunol](https://doi.org/10.1038/s41590-018-0276-y)): does
  it agree with your clusters from `02` and `03`?
- **Activation in vivo.** Compare your macrophages with the monocyte-derived
  activation paths that Sanin et al. 2022 found across tissues and diseases
  ([Sci Immunol](https://doi.org/10.1126/sciimmunol.abl7482)).

---
