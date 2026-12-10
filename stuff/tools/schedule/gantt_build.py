#!/usr/bin/env python3
"""Build the Gantt workbook (Blockcourse_Gantt_FS2027.xlsx) from the spec below.

The workbook is the single source of the schedule; tools/schedule/gantt2readme.py
draws it into the README and the companion. This script writes the Overview sheet
and the four week sheets from the SPEC and keeps the Legend sheet (colours, texts)
of the existing file, updating only its text cells listed in LEGEND_TEXT.

Layout of a week sheet (calendar): one column per day, one row per hour, 08:00 to
16:00 (a Tuesday has 13:00 to 16:00; its morning is the students' other lectures;
every full day opens with a self-study hour).
All four groups follow the same plan, each at its own hood. Below the hour grid: a
Staff row and a Resources row, one cell per day.

Hand edits in Excel are fine, but a rebuild overwrites the Overview and the week
sheets, so put lasting changes into the SPEC.

Course window (since 2026-10-28): Tuesday 13:00 to Friday 17:00.

Usage: python3 tools/schedule/gantt_build.py && python3 tools/schedule/gantt2readme.py
"""
from __future__ import annotations

import datetime as dt
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HERE = Path(__file__).resolve().parent
XLSX = HERE / "Blockcourse_Gantt_FS2027.xlsx"

# ---------------------------------------------------------------- styles
FILL = {  # written into the Legend sheet, column A, by main()
    "PLENARY": "1F4E5F", "FACILITY": "8B1E3F", "WET": "BDD7EE", "DRY": "FFE699", "BUFFER": "EDEDED",
    "CHOICE": ("BDD7EE", "FFE699"),  # blue/yellow stripes: the group chooses wet or computational
    "FLOWCHOICE": ("8B1E3F", "FFE699"),  # red/blue/yellow: the renderer adds the blue stripe (MIDDLE_STRIPE)
}
# Since 2026-12-10 two colours for the students' own work: every wet-lab unit is blue (all led
# by Franziska Ampenberger), every dry-lab and desk unit is yellow (poster work included).
# Flow cytometry is red (Florian Mair): facility lecture, the staining day Wed 24 Mar, acquisition, FlowJo.
LEGEND = [  # (row, kind, text); the README label is the text before the first ":" or " ("
    (5, "PLENARY", "Plenary, lecture, debrief (fixed; daily debrief 16:30)"),
    (6, "FACILITY", "Flow cytometry (Florian Mair; facility lecture, staining day, cytometer, FlowJo)"),
    (7, "WET", "Wet lab (Franziska Ampenberger; incl. wet-lab nerd factor)"),
    (8, "DRY", "Dry lab and desk work, poster"),
    (9, "BUFFER", "Buffer / free"),
    (10, "CHOICE", "Your choice (blue/yellow stripes): wet lab repeat or extension, or computational extension"),
    (11, "FLOWCHOICE", "Flow or your choice (red/blue/yellow stripes): cytometer slot for the groups that need it, otherwise wet lab or computational"),
]
LEGEND_CLEAR = [12]  # rows of the old seven-colour legend
FONT_RGB = {"PLENARY": "FFFFFF", "FACILITY": "FFFFFF", "BUFFER": "5A5A5A"}
BOLD = {"PLENARY", "FACILITY"}
HEADER_FILL, META_FILL = "F2F2F2", "FAFAFA"
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
HOURS = [8, 9, 10, 11, 12, 13, 14, 15, 16]
HEADER_ROWS = 3          # title, subtitle, day header
FIRST_HOUR_ROW = HEADER_ROWS + 1

SUBTITLE = ("Dark cells in bold are plenary and mandatory. Everything else is the default plan for "
            "all four groups; each group has its own hood all day, so bench work may shift with your "
            "supervisors' agreement. Blue: wet lab (Franziska Ampenberger). Red: flow cytometry and the staining day (Florian Mair). Yellow: dry lab. Every day closes "
            "with a debrief at 16:30. Lectures and dry lab: conference room HPL F22. Bench: HPL F27.2.")

LUNCH = (12, 1, "Lunch", "BUFFER")
OTHER = (8, 4, "Your other lectures (not course time)", "BUFFER")
SELF_STUDY = (8, 1, "Self-study: reading for the day, notebook, group branch", "BUFFER")
DEBRIEF = (16, 1, "16:00-16:30: finish and tidy up. 16:30-17:00: daily debrief: results of the day, problems, plan for tomorrow", "PLENARY")
HOODS = "4 hoods HPL F27.2, one per group, available at all times."
F22 = "Conference room HPL F22 for lectures and dry lab."

# ---------------------------------------------------------------- spec
# days: (header, tuesday?, blocks, staff, resources); blocks: (start hour, span, text, kind).
SPEC = [
 dict(n=1, title="Week 1: orientation (Thu 18 - Fri 19 March 2027)", days=[
  ("Thu 18 Mar", False, [(9,2,"Welcome address and introductory lecture: macrophages, why they matter, why we do what we do (Joel Zindel), 09:00-10:15","PLENARY"),
   (11,1,"Working in the lab and biosafety (Tea Kocijan), 10:30-12:00: Q&A, then the admission sheet (safety and data) is signed","PLENARY"),LUNCH,
   (13,1,"Introduction of the supervisors (what they do and why) and group formation","PLENARY"),
   (14,2,"Experiment planning with your supervisors: hand-draw the pathway you will test (ligand, receptor, output, how an inhibitor proves it, where the polarizer acts), pick your polarizer, stimulus and cytokine (C2, C4, C5) and your extension. Read C1 and C3 for Friday and Tuesday.","DRY"),DEBRIEF],
   "Rooms, safety officer. Signed admission sheets collected at 12:00. Supervisors sit with their group from 14:00.", F22),
  ("Fri 19 Mar", False, [(9,3,"Hands-on cell culture with the staff culture: hood and sterile technique, microscope, C1 scrape, count, split and seed, cell counter. Then C1: thaw and seed your group's stock flask (course passage 0). Lab tour.","WET"),LUNCH,
   (13,3,"Working with git and RStudio, step by step with the supervisors: GitHub account, install R, RStudio and Git if you did not at home, token, clone the course repository from RStudio, switch to your group's branch, open the ELISA script and run it. Then the first commit: a new text file in notebooks/ with your first notes, saved under a name you like, committed as \"hello world\" and pushed to your branch. Then the rest of the environment with your AI tool. Group plan (the drawing and your menu choices) committed to the group branch by 16:30.","DRY"),DEBRIEF],
   "One low-passage vial per group. Supervisors carry the stock flasks over the weekend and the break: split every 2 to 3 days, course passage counted from this thaw. Afternoon: one supervisor per two laptops; the 08:00 slot is the installation help desk for latecomers. Collect the plans at 16:30.",
   HOODS+" Cell counter. "+F22+" Own laptops, Wi-Fi.")]),
 dict(n=2, title="Week 2: polarize and characterize (Tue 23 - Thu 25 March 2027)", days=[
  ("Tue 23 Mar", True, [OTHER,LUNCH,(13,3,"C1 and C2: plate cells from your stock with the polarizer already in the seeding suspension. Vehicle control, M(pol) and LPS control on the flow plate (6- or 12-well). Plate-and-polarize in one step, about 19 h. Wet-lab goal: plate at a defined density with a stimulus.","WET"),DEBRIEF],
   "Stock flasks counted per group at 12:30. Polarizers, vehicle and LPS at working concentration; plate maps checked before anyone pipettes.", HOODS+" Cell counter."),
  ("Wed 24 Mar", False, [(9,1,"Facility lecture: flow cytometry and FlowJo (Florian Mair): 45 min theory, 15 min introduction to the experiment","FACILITY"),(10,2,"C3 Harvest the adherent cells, count, viability dye, Fc block, surface stain","FACILITY"),(12,1,"Lunch (flexible during incubation)","BUFFER"),
   (13,3,"C3 continued: fix and perm, intracellular CD206 and Arg1, store at 4 °C until acquisition; the time until 16:00 is buffer. Wet-lab goal: harvest, staining, fixation. Staining plan and FMOs in the notebook.","FACILITY"),(16,1,"Introduction to data analysis and plan for tomorrow (Florian Mair), including how to request your FlowJo trial licence: install it on your laptop tonight","FACILITY")],
   "Additional person for the flow staining: Agnes. Antibody panel, viability dye, fix/perm buffers, compensation beads. Nothing in the incubator but the stock flasks.", HOODS+" Cooled centrifuge. Fridge. "+F22),
  ("Thu 25 Mar", False, [(9,3,"C3 Acquisition at the facility, two batches of 1.5 h, two groups each","FACILITY"),LUNCH,(13,3,"FlowJo session on your own laptop with your FlowJo trial licence: gating, FMOs, export statistics; the first figure. Wet-lab goal: acquisition and gating.","FACILITY"),
   (16,1,"16:00-16:30: journal club 1. 16:30-17:00: debrief: did the polarizer do what the menu says on this readout? Stick or pivot; decision in the group branch","PLENARY")],
   "Additional person for the acquisition (spectral flow cytometry): Agnes. Escort the groups to the facility. Stock flasks: split, two or three backup vials to -80 per group, carried over the break by the staff. Easter: no course.", "Cytometer: 2 slots of 1.5 h, reserved. "+F22+" FlowJo trial licence on every student laptop.")]),
 dict(n=3, title="Week 3: polarize and challenge (Tue 6 - Fri 9 April 2027)", days=[
  ("Tue 6 Apr", True, [OTHER,LUNCH,(13,3,"C1 and C2: plate from your stock (carried over the break) with the chosen polarizer, own approach or the standard that worked. 96-well for supernatants, extra wells for lysates. Passage the stock.","WET"),DEBRIEF],
   "Stock flasks counted at 12:30. Polarizers, stimuli, inhibitors, LPS at working concentration. Plate maps checked.", HOODS+" Plate centrifuge."),
  ("Wed 7 Apr", False, [(9,3,"C4 Challenge: your stimulus, optional inhibitor (TAK-242 1 h before, polymyxin B premixed), LPS on M(-) as everyone's control. Default: overnight, IL-6. Alternative: 6 h, TNF, harvest 15:00. Wet-lab goal: stimulate with inhibitor logic.","WET"),LUNCH,
   (13,1,"Lecture: biostatistics and experimental design (speaker tbd)","PLENARY"),(14,1,"Dry lab during the challenge: flow analysis of week 2 with good statistics: replicates, the right test, plots in R.","DRY"),(15,1,"15:00: TNF groups harvest, supernatants and lysates to the freezer. 15:30: all groups coat the ELISA plates with capture antibody, overnight at 4 \u00b0C (C5), 30 min at the bench; then flow analysis until the debrief.","WET"),DEBRIEF],
   "Ligands, inhibitors and vehicle ready; -20 space and labelled tubes. Lysis buffers for RNA and protein.", HOODS+" "+F22),
  ("Thu 8 Apr", False, [(9,1,"C4 Harvest (overnight groups): supernatants in aliquots, cells as RNA or protein lysate to the freezer","WET"),(10,2,"C5 ELISA: blocking, standards, samples; dry lab in the incubations","WET"),LUNCH,
   (13,2,"Dry lab during the ELISA incubations: the assay waits for 3.5 h in total; finish the flow statistics and set up the ELISA analysis (standard curve, statistics plan). The split of wet and dry lab may shift a little.","DRY"),(15,1,"C5 ELISA: detection and read-out by 16:30 [TODO: check the timing with Franziska Ampenberger]; first look at the numbers. Passage the stock. Wet-lab goal: an ELISA from coating to concentration.","WET"),DEBRIEF],
   "ELISA reagents, plate reader booked. Flow on challenged cells only if a group found a slot in the regular booking.", "Plate reader (450 nm). "+HOODS+" "+F22),
  ("Fri 9 Apr", False, [(9,3,"ELISA analysis with good statistics: standard curve, concentrations, replicates and the right test, in R. Flow and ELISA figures for the poster.","DRY"),LUNCH,(13,3,"Poster: what the story has and what it is missing; week 4 choice agreed with your supervisor: wet lab (repeat or extension) or computational extension (e.g. scRNA-seq)","DRY"),(16,1,"16:00-16:30: finish and tidy up. 16:30-17:00: debrief: Exp 3 results and week 4 decisions","PLENARY")],
   "Stock flasks: keep or freeze according to each group's week 4 plan.", F22+" "+HOODS)]),
 dict(n=4, title="Week 4: close the story (Tue 13 - Fri 16 April 2027)", days=[
  ("Tue 13 Apr", True, [OTHER,LUNCH,(13,3,"Your choice, as agreed on 9 April. Wet lab: repeat the polarization or the challenge, or a wet extension. Or computational extension, e.g. scRNA-seq: in vitro versus in vivo polarization. Never at the cost of wrapping up.","CHOICE"),DEBRIEF],
   "Reagents for the agreed repeats or extensions. Stock flasks for the groups that plate.", HOODS+" Extension-specific instruments as agreed. "+F22),
  ("Wed 14 Apr", False, [(9,3,"Your choice, continued. Wet lab: harvest, ELISA, or staining for the Thursday cytometer slot. Computational extension otherwise.","CHOICE"),LUNCH,(13,3,"Your choice, continued: wet lab or computational extension; results into the poster as they come in.","CHOICE"),(16,1,"Publish or perish with Joel Zindel: a critical discussion on scientific integrity and output metrics, 16:00-17:00; it doubles as the day's debrief","PLENARY")],
   "One additional person needed for flow staining, if groups stain for the Thursday slot [TODO: who]. Poster template distributed. Plate reader for the groups that ran an ELISA.", HOODS+" "+F22),
  ("Thu 15 Apr", False, [(9,3,"Extra cytometer slot at the flow facility, reserved: acquisition for the groups that repeated or extended the flow experiment. Everyone else: wet lab or computational extension, or wrap up.","FLOWCHOICE"),LUNCH,(13,3,"Wrap up: code, figures and poster, with your supervisor. Poster PDF due Friday 12:00 on the group branch. Stock flask frozen or discarded.","DRY"),DEBRIEF],
   "One additional person needed for the acquisition, someone who knows spectral flow cytometry: Brooke or Agnes (in future possibly Franziska Ampenberger) [TODO: who]. Poster boards ready. Exam papers printed. Course evaluation goes out as a written survey. Escort the flow groups to the facility.", "Cytometer at the flow facility, morning, reserved. "+F22+" Poster boards."),
  ("Fri 16 Apr", False, [(9,1,"Lab cleaning","WET"),(10,2,"Finish the group branch. 12:00: poster PDF committed and pushed; the staff print it during the lunch break and the exam","DRY"),LUNCH,(13,1,"Written exam, individual, 30 min, 13:00-13:30 [TODO: room]. Then posters up","PLENARY"),
   (14,2,"Poster session: presentations and discussion; prize","PLENARY"),(16,1,"Open 360° feedback round with Joel Zindel, the last debrief: closes the poster session and opens the apéro","PLENARY")],
   "Exam papers, jury, prize, clean-up checklist. Apéro ordered [TODO: catering]; evaluation survey sent after the course.", F22+" Apéro room [TODO: catering].")]),
]

OVERVIEW = {
    "title": "Overview: the four weeks at a glance (default plan)",
    "rows": [  # (label, [(Mon..Fri text, kind or None)])
        ("Week 1", [None, None, None, ("Welcome and introductory lecture; lab and biosafety; supervisors and groups; the pathway drawing and the menu choices", "PLENARY"),
                    ("Hands-on cell culture; thaw and seed the group's stock flask; git and RStudio from scratch; plan committed", "WET")]),
        ("Week 2", [("Other lectures", "BUFFER"), ("Morning: other lectures. 13:00 plate with the polarizer", "WET"),
                    ("Facility lecture; harvest, stain, fix", "FACILITY"),
                    ("Flow acquisition; FlowJo session; journal club and debrief: stick or pivot", "FACILITY"), ("Good Friday", "BUFFER")]),
        ("Easter", [("Break 26 Mar - 4 Apr; staff carry the stock flasks", "BUFFER"), None, None, None, None]),
        ("Week 3", [("Other lectures", "BUFFER"),
                    ("Morning: other lectures. 13:00 plate with the chosen polarizer; passage the stock", "WET"),
                    ("Challenge (overnight IL-6 default, 6 h TNF alternative); lecture; coat ELISA plates", "WET"),
                    ("Harvest; ELISA with dry lab in the incubations", "WET"),
                    ("ELISA and flow analysis with statistics; poster: what is missing; week 4 choice; debrief", "DRY")]),
        ("Week 4", [("Other lectures", "BUFFER"),
                    ("Morning: other lectures. 13:00 your choice: wet lab or computational extension", "CHOICE"),
                    ("Your choice: wet lab or computational extension; publish or perish", "CHOICE"),
                    ("Extra cytometer slot or your choice (morning); wrap up: code, figures, poster", "DRY"),
                    ("Lab cleaning; poster PDF by 12:00; written exam 13:00 (30 min); poster session; 360° feedback; Apéro", "PLENARY")]),
    ],
    "foot": ["Course days run 08:00 to 17:00, Tuesdays from 13:00; Monday and Tuesday morning are the students' other "
             "lectures. Every full day opens with a self-study hour. All four groups follow the same plan, each at its "
             "own hood; see the week sheets.",
             "Lectures and dry lab in conference room HPL F22, bench in HPL F27.2. Every course day closes with a "
             "debrief, 16:30-17:00. Blue: wet lab, all units led by Franziska Ampenberger. Red: flow cytometry, the staining day included, led by Florian Mair. Yellow: dry lab."],
}

LEGEND_TEXT = {
    "A2": "Built by tools/schedule/gantt_build.py on {today}. Hand edits are fine, but a rebuild overwrites the "
          "Overview and the week sheets; lasting changes go into the script. After editing, run "
          "stuff/tools/schedule/gantt2readme.py.",
    "B14": "One sheet per week: one column per day, one row per hour, 08:00 to 17:00 (Tuesdays from 13:00; Monday and Tuesday morning are the students' other lectures). Every full day opens with a self-study hour. Below the hour grid: a staff row and a resources row, one cell per day.",
    "B15": "Lecture slots, the facility lecture, cytometer slots and the FlowJo session, journal club, the daily debrief (16:30-17:00), the publish-or-perish discussion, exam, poster session. Drawn by the teaching staff, dark cells, thick border, locked. Everything else is flexible.",
    "B16": "Plenary sessions (dark cells, bold) are mandatory. All four groups follow the same plan. Each group "
           "has its own laminar flow hood in HPL F27.2, reserved all day every day, so bench work may shift with "
           "the supervisors' agreement. Lectures and dry lab in conference room HPL F22. Nobody submits a "
           "timetable.",
    "B17": "No checkerboard: with four hoods, all four groups do the same thing at the same time, which keeps "
           "supervision simple. Where the cytometer forces a split (week 3 Thursday), two groups acquire while "
           "the other two run the ELISA, then swap.",
    "B18": "Exp 1 (week 2): polarize and characterize. Plate from the group's stock with the polarizer in the seeding suspension, vehicle and LPS controls beside it; harvest, stain, acquire; FlowJo; decide to stick or pivot before the break. Exp 2 (optional computational extension, week 4): scRNA-seq comparison of in vitro versus in vivo polarization, see the Dry lab row. Exp 3 (week 3): polarize and challenge. Plate with the polarizer on Tuesday, challenge on Wednesday with the group's stimulus and optional inhibitor (LPS on M(-) shared by all), overnight with an IL-6 readout by default or 6 h with TNF; ELISA on Thursday. Week 4: the group chooses wet lab (repeat or extension) or a computational extension, then wraps up. Menus in C2 and C4. Protocol IDs (C1...) refer to protocols/ in the course repository.",
    "B19": "Week 1: environment and templates. Week 2: FlowJo on the own data. Week 3: flow and ELISA analysis with good statistics (replicates, the right test, figures in R) during the challenge and the ELISA incubations and on Friday. Week 4: the scRNA-seq comparison of in vitro versus in vivo polarization is an optional computational extension (striped blocks), then wrap up of code, figures and poster.",
    "B20": "Week 4, Tuesday 13:00 to Wednesday 16:00, is the group's choice (striped blue/yellow): repeat a failed polarization or challenge, a wet extension, or a computational extension, as agreed with the supervisor on Friday 9 April. Extra cytometer slot Thursday 15 April morning. Never at the cost of wrapping up.",
    "B24": "FlowJo: every student requests a trial licence and installs it on the own laptop; Florian Mair explains how on Wed 24 March 16:00. Cytometer: two slots of 1.5 h on Thu 25 March 09:00-12:00 (two groups each), settled with Florian Mair 2026-12-10. Week 3 and 4 slots only through the regular booking calendar.",
    "B31": "[TODO] Poster printing: printer (the staff print). Deadline Fri 16 Apr 12:00: poster PDF committed and pushed to the group branch; printed during the lunch break and the written exam.",
    "B26": "[TODO] Florian Mair's lecture slides (flow cytometry and FlowJo, Wed 24 March) to be added to the course repository.",
    "B25": "Facility lecture: Wed 24 March 09:00-10:00, settled with Florian Mair 2026-12-10.",
    "B21": "Fri 26 March to Sun 4 April. No course. The staff carry the groups' stock flasks over the break (split every 2 to 3 days, backup vials frozen on Thu 25 March).",
    "B27": "Hoods: four in HPL F27.2, one per group, reserved all day every day (settled 2026-10-28). Conference "
           "room HPL F22 reserved for lectures and dry lab.",
}


# ---------------------------------------------------------------- helpers
def style(cell, kind=None, bold=False, fill=None, color=None, wrap=True, valign="top", halign=None):
    f = fill or (FILL[kind] if kind else None)
    if isinstance(f, tuple):
        cell.fill = PatternFill("darkUp", fgColor=f[0], bgColor=f[1])
    elif f:
        cell.fill = PatternFill("solid", fgColor=f)
    c = color or (FONT_RGB.get(kind, "1A1A1A") if kind else None)
    cell.font = Font(bold=bold or (kind in BOLD), color=c)
    cell.alignment = Alignment(wrap_text=wrap, vertical=valign, horizontal=halign)
    cell.border = BORDER


def put(ws, r1, c, text, kind=None, r2=None, c2=None, **kw):
    """Write text at (r1, c), merge down to r2 and across to c2 when given."""
    r2 = r2 or r1
    c2 = c2 or c
    cell = ws.cell(row=r1, column=c, value=text)
    style(cell, kind, **kw)
    for r in range(r1, r2 + 1):
        for cc in range(c, c2 + 1):
            if (r, cc) != (r1, c):
                style(ws.cell(row=r, column=cc), kind, **kw)
    if (r2, c2) != (r1, c):
        ws.merge_cells(start_row=r1, start_column=c, end_row=r2, end_column=c2)
    return cell


def build_week(wb, spec):
    ws = wb.create_sheet(f"Week {spec['n']}")
    ndays = len(spec["days"])
    ncols = 1 + ndays
    ws.column_dimensions["A"].width = 9
    for cc in range(2, ncols + 1):
        ws.column_dimensions[get_column_letter(cc)].width = 46
    row_of = {h: FIRST_HOUR_ROW + i for i, h in enumerate(HOURS)}
    staff_row = FIRST_HOUR_ROW + len(HOURS)
    res_row = staff_row + 1

    put(ws, 1, 1, spec["title"], c2=ncols, bold=True, color="1F4E5F", wrap=False, valign="center")
    put(ws, 2, 1, SUBTITLE, c2=ncols, color="5A5A5A", wrap=True, valign="center")
    ws.row_dimensions[2].height = 32
    put(ws, 3, 1, "Time", bold=True, fill=HEADER_FILL, valign="center")
    for h in HOURS:
        put(ws, row_of[h], 1, f"{h:02d}:00", bold=True, fill=HEADER_FILL, valign="center")
        ws.row_dimensions[row_of[h]].height = 64
    put(ws, staff_row, 1, "Staff", bold=True, fill=HEADER_FILL, valign="center")
    put(ws, res_row, 1, "Resources", bold=True, fill=HEADER_FILL, valign="center")
    ws.row_dimensions[staff_row].height = 90
    ws.row_dimensions[res_row].height = 64

    for d, (hdr, tuesday, blocks, staff, resources) in enumerate(spec["days"]):
        c = 2 + d
        put(ws, 3, c, hdr, bold=True, fill=HEADER_FILL, valign="center")
        if not tuesday:
            blocks = [SELF_STUDY] + list(blocks)
        for h, span, text, kind in blocks:
            put(ws, row_of[h], c, text, kind, r2=row_of[h] + span - 1)
        put(ws, staff_row, c, staff, fill=META_FILL)
        put(ws, res_row, c, resources, fill=META_FILL)
    ws.freeze_panes = "B4"
    return ws


def build_overview(wb):
    ws = wb.create_sheet("Overview", 1)
    ws.column_dimensions["A"].width = 12
    for c in "BCDEF":
        ws.column_dimensions[c].width = 34
    ws["A1"] = OVERVIEW["title"]
    ws["A1"].font = Font(bold=True, color="1F4E5F")
    for i, day in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri"]):
        put(ws, 3, 2 + i, day, bold=True, fill=HEADER_FILL, valign="center")
    put(ws, 3, 1, "", fill=HEADER_FILL)
    for r, (label, cells) in enumerate(OVERVIEW["rows"], start=4):
        put(ws, r, 1, label, bold=True, fill=HEADER_FILL, valign="center")
        ws.row_dimensions[r].height = 48
        for i, cell in enumerate(cells):
            if cell is None:
                put(ws, r, 2 + i, None)
            else:
                put(ws, r, 2 + i, cell[0], cell[1])
    r = 4 + len(OVERVIEW["rows"]) + 1
    for txt in OVERVIEW["foot"]:
        ws.cell(row=r, column=1, value=txt)
        r += 1
    return ws


def main():
    wb = load_workbook(XLSX)
    for name in list(wb.sheetnames):
        if name != "Legend":
            del wb[name]
    legend = wb["Legend"]
    today = dt.date.today().isoformat()
    for r, kind, txt in LEGEND:
        style(legend.cell(row=r, column=1, value=kind), fill=FILL[kind], color=FONT_RGB.get(kind, "1A1A1A"))
        legend.cell(row=r, column=2, value=txt)
    for r in LEGEND_CLEAR:
        for c in (1, 2):
            cell = legend.cell(row=r, column=c, value=None)
            cell.fill = PatternFill(fill_type=None)
    for ref, txt in LEGEND_TEXT.items():
        legend[ref] = txt.format(today=today)
    build_overview(wb)
    for spec in SPEC:
        build_week(wb, spec)
    wb.save(XLSX)
    print(f"wrote {XLSX} ({len(SPEC)} week sheets)")


if __name__ == "__main__":
    main()
