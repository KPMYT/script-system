# iter-21: P24 cheat-sheet pick, blind test (2026-12-08)

TEST. The operator's ten titles for the cheat-sheet pick (P24, Requirement 1). One writer subagent read only
`plumbing-scripts/SKILL.md` (Step 2) and `plumbing-scripts/references/cheat-sheets.md`, and picked a sheet for each title.
It did not see the expected answers, the rubric or any other file. The main session compared its picks with the operator's.

**Result: 10 of 10 match.** The main session agrees with all ten, including 7 (S-traps: traps and code are on no sheet's
"Use for" line, so 00) and 8 (frozen pipes are named on 00's "Use for" line).

| # | Operator's expected | Writer's pick | |
|---|---|---|---|
| 1 | 02 | 02 | match |
| 2 | 03 | 03 | match |
| 3 | 05 | 05 | match |
| 4 | 04 | 04 | match |
| 5 | 07 | 07 | match |
| 6 | 06 | 06 | match |
| 7 | 00 | 00 | match |
| 8 | 00 | 00 | match |
| 9 | 00 | 00 | match |
| 10 | 03 | 03 | match |

The contradiction notes (Step 2, point 5) are the ones a script would have to respect: #1 the $2 habit is the sheet's monthly
step, never peroxide dissolving clogs; #2 no boiling water, no regular snake, never "a plunger is never needed"; #6 a mild acid,
with the stone and finish warning; #8 a hair dryer, never a flame.

The prompt and the writer's reply follow, word for word.

## Prompt

You are the script writer for a plumbing YouTube channel. Before writing any script you must pick the free cheat sheet that goes with the video. Read these two files and nothing else in the repository:

1. /home/user/script-system/plumbing-scripts/SKILL.md — read "Step 2. Pick the cheat sheet" carefully (it gives the rules, the priority order and examples).
2. /home/user/script-system/plumbing-scripts/references/cheat-sheets.md — the eight sheets, each with a "Use for videos about" line and its full contents.

Do not open any other file (no tests, no HANDOFF, no PROPOSALS, no CHANGELOG, no chat logs).

For each title below, pick exactly one sheet following Step 2, and also check whether the title on its face would push the script to contradict the chosen sheet (Step 2, point 5). Titles:
1. Why Plumbers' Own Drains Never Clog — The $2 Monthly Habit
2. How to Unclog ANY Toilet Without a Plunger
3. SharkBite vs ProPress vs Solder
4. Borax vs Baking Soda vs Washing Soda
5. 10 Water Heater Mistakes That Are Costing You THOUSANDS
6. Half a Cup of This Dissolves Years of Limescale Overnight
7. The REAL Reason S-Traps Are No Longer ALLOWED
8. Why German Pipes Never Freeze
9. How Germans Keep Mold Out of the House FOREVER
10. Weak Toilet Flush After Plunging?

Reply with exactly one line per title in this form, and nothing else:
N. "Title" -> CHEAT SHEET: NN Name, because [one line] | contradiction risk: none / [one short line]

## Writer's reply

1. "Why Plumbers' Own Drains Never Clog — The $2 Monthly Habit" -> CHEAT SHEET: 02 Never-Clog Routine, because it is a drain-prevention habit video and the sheet's routine table has the monthly step | contradiction risk: none on its face, as long as the "$2 habit" is the sheet's monthly baking soda and vinegar (or enzyme) step, not boiling water or peroxide "dissolving" clogs
2. "How to Unclog ANY Toilet Without a Plunger" -> CHEAT SHEET: 03 Toilet Troubleshooter, because it is a toilet clog, and toilets come first in the priority order | contradiction risk: low. The sheet's non-plunger options are dish soap with hot (not boiling) water and a closet auger, so the script must not use boiling water, a regular drain snake, or say a plunger is never needed
3. "SharkBite vs ProPress vs Solder" -> CHEAT SHEET: 05 Fitting Chooser, because all three joining methods are named on its "Use for" line and in its methods table | contradiction risk: none
4. "Borax vs Baking Soda vs Washing Soda" -> CHEAT SHEET: 04 Remedy Chart, because it compares household cleaners that are all in the chart and it is not about one fixture | contradiction risk: none
5. "10 Water Heater Mistakes That Are Costing You THOUSANDS" -> CHEAT SHEET: 07 Water Heater Yearly Care, because water heaters are a specific fixture problem that comes first in the priority order | contradiction risk: none
6. "Half a Cup of This Dissolves Years of Limescale Overnight" -> CHEAT SHEET: 06 Limescale and Hard Water, because limescale is a specific problem that comes first in the priority order and outranks 04's general "pour X" videos | contradiction risk: the "this" must be a mild acid such as vinegar or citric acid (the sheet says start mild; muriatic acid is pros-only), and the script must keep the warning about stone and specialty finishes
7. "The REAL Reason S-Traps Are No Longer ALLOWED" -> CHEAT SHEET: 00 Home Plumbing Survival Sheet, because drain traps and code bans are on no sheet's "Use for" line (05 covers joining methods, and 01 covers fixing clogs), so the fallback applies | contradiction risk: none
8. "Why German Pipes Never Freeze" -> CHEAT SHEET: 00 Home Plumbing Survival Sheet, because frozen pipes are named on 00's "Use for" line and 05 only covers joining methods | contradiction risk: none (any thawing advice must keep the sheet's rule: a hair dryer, never a flame)
9. "How Germans Keep Mold Out of the House FOREVER" -> CHEAT SHEET: 00 Home Plumbing Survival Sheet, because preventing mold fits no specific sheet (04 is for comparing cleaners), so the fallback applies | contradiction risk: none
10. "Weak Toilet Flush After Plunging?" -> CHEAT SHEET: 03 Toilet Troubleshooter, because a weak flush is a row on the toilet sheet and toilets outrank limescale (06) in the priority order | contradiction risk: none
