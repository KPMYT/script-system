# p24-plumbing (TEST)

TEST data, never library content. The four plumbing example scripts for P24 (the cheat-sheet CTA, the subscribe line in the
middle, the short outro; operator, 2026-12-08). Each is the saved iter-19 script for its channel (`tests/iterations/iter-19/`,
left untouched) converted by the main session: the book line taken out (for the Vintage Pipefitter, his end subscribe line;
for Werner, his book block), one cheat-sheet CTA put in before a later numbered tip, and one subscribe line put in near the
middle. Every other word is iter-19's. They are not writer runs and say nothing about how a writer does.

| File | Channel | Sheet | CTA before |
|---|---|---|---|
| `roger.txt` | Roger the Pipe Guy | 03 Toilet Troubleshooter | Number three |
| `mark.txt` | Mark Silverbridge | 04 The Remedy Chart | Number three |
| `vintage.txt` | The Vintage Pipefitter | 02 The Never-Clog Routine | Number three |
| `werner.txt` | Werner Finkbeiner | 02 The Never-Clog Routine (in `===START CTA(Cheat Sheet)===` markers) | Number four |

`make_fixtures.py` rebuilds all four from iter-19 (run it from the repository root). `tests/run_checks.py` uses them as the
plumbing samples (checks 22 to 25, 35, 45, 65, 70, 94 and the P24 checks 99 to 106): each passes `plumbing-scripts/check.py`
with its iter-19 brief, and the planted failures are made by changing one thing in a copy.
