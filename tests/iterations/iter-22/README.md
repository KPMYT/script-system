# iter-22: START runs on P24 and P25 (2026-12-08)

TEST. The first writer runs on the cheat-sheet CTA, the subscribe line in the middle, the short outro (P24) and the pasted
reference transcript (P25). The operator asked for it on 2026-12-08 ("also uou can test").

## Setup

- **Skills:** built from library commit 061f34d with `tools/build_skills.py` into the main session's scratchpad (not `dist/`).
  The writers had only these six installed: `script-writer`, `plumbing-scripts`, and the four plumbing persona skills.
- **Writer:** one subagent per run. It saw only the installed skills and its inputs, followed the script-writer skill as a VA's
  chat would, ran the pack's `check.py` itself, and saved `output.md` (the VA's view), `script.txt` and `notes.md`.
  It never saw the rubric, the published videos, iter-19, or this README.
- **Operator:** the VA's side is scripted in each writer's prompt (START, the channel, the inputs). The Vintage reference
  run tests a VA mistake: the reference is named but not pasted, with "just write it".
- **Judge:** one subagent, after the main session ran `check.py` and `tools/verify_output.py` on every saved output
  (their findings go to the judge as facts). See `judge-report.md`.

## Runs

| Run | Channel | Title | Inputs |
|---|---|---|---|
| `run-roger/` | Roger the Pipe Guy | You've Been Using Hydrogen Peroxide WRONG (It Stopped Working) | `brief-roger.txt` |
| `run-mark/` | Mark Silverbridge | These 3 Powders Will Save You HOURS of Scrubbing Toilets, Tubs and Sinks | `brief-mark.txt` |
| `run-vintage/` | The Vintage Pipefitter | 8 Things You Should NEVER Pour Down Your Drains | `brief-vintage.txt` |
| `run-werner/` | Werner Finkbeiner | Why Your Sink Stopper Gets Stuck — The $5 Grease Every German Plumber Carries | `brief-werner.txt` |
| `run-mark-ref/` | Mark Silverbridge | How to Flush Your Water Heater the Right Way (Step by Step) | no brief; `REFERENCE: TOPIC (process)`, `reference-mark-water-heater-flush.txt` (Roger Wakefield, zfrqkteUPAI) |
| `run-vintage-ref/` | The Vintage Pipefitter | 7 Things Old Plumbers Knew About Hydrogen Peroxide | no brief; `REFERENCE: TOPIC (list)`, `reference-vintage-peroxide.txt` (TheCheapFix, ls7BwoRhM9Q), pasted only on turn 2 |

The four briefs are iter-19's with the book parts taken out (plumbing-ideation rule 11) and a `REFERENCE: none` line added
(rule 10), so the scores compare with iter-19's. The two reference files are copied from
`studies/plumbing/transcripts-combined/` (study data, unchanged).

## Results (main session, 2026-12-08)

- **Every run passes `check.py`** (the main session's runs: `run-*/check-main-session.txt`). Turn 1 of the Vintage reference run
  stopped correctly with NOT READY when the transcript was named but not pasted.
- **Sheet picks:** Roger 03, Mark 06, Vintage 02, Werner 01, Mark (reference) 07, Vintage (reference) 02. All follow the priority rule.
- **Scores** (`judge-report-brief-runs.md`, `judge-report-reference-runs.md`), rows (a) to (h):
  brief runs 6.9 on average against 6.7 for iter-19 and 5.0 for the published videos; the cheat-sheet CTA row 7.8.
  Reference runs: Mark 8.3 and Vintage 7.6 (all rows); the reference videos themselves 5.6 and 6.1.
- **Confirmed by the main session against the texts:**
  - Mark's script: "Two tablespoons of citric acid to every cup of hot tap water"; his own Sheet 06: "About 2 tbsp in 2 cups warm water".
  - Werner's script opens the pivot nut with chemical cleaner in the drain ("Gloves on and goggles on before the nut comes off");
    his own Sheet 01: "Don't plunge, snake or open the trap". Sheet 02 cleans stoppers every 3 months; his script says yearly.
  - Vintage reference run: 14 five-word runs shared with TheCheapFix's transcript (Mark's reference run: 3); none reaches the
    8-word guard, so close paraphrase passes `check.py`.
- **No library fix applied yet.** The judges' suggested fixes (sections 4) and the operator's decisions they need are listed in
  the session report to the operator; fixes follow the operator's answers, then the cycle runs again.
