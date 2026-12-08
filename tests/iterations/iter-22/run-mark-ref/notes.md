TEST (iter-22): writer notes, Mark Silverbridge, reference run

## Route taken
- START, the channel question, VA answered "Mark Silverbridge" (row 4, ready). script-writer hands plumbing to the plumbing-scripts pack (P21), which replaces workflow sections 2 to 6.
- Inputs: the title and `REFERENCE: TOPIC (process)` with its transcript; no brief. Pack Step 1: "With a TOPIC reference, the brief is optional." No ADD or CHANGE was given, so no twist was invented. Nothing was missing, so no question to the VA; straight to the run.
- Files read: script-writer SKILL.md, core/workflow.md (section 1, then section 6 for the VO copy layout), core/channels.md, plumbing-scripts SKILL.md, references/cheat-sheets.md, references/price-guide.md (water-heater rows and facts), check.py, mark-silverbridge-persona SKILL.md. I also opened the header of `references/models/R13-roger-wakefield-flush-water-heater.md` before realising the reference replaces the model; it is the same Roger Wakefield video as the reference, so it changed nothing, but strictly the pack says to read one transcript only. The book was not opened.

## The sheet
Sheet 07, Water Heater Yearly Care. Its "Use for videos about" line names water heaters and flushing; on the priority order a specific fixture problem (water heater, 07) comes first. Read in full. Beat 3 is the relief valve (T&P) test: written on the sheet, and the video never covers it.

## How the reference was used
Followed, in its order (written fresh, Mark's voice, no contractions):
1. Why it matters (sediment, lower efficiency, more cost, less hot water; builds on electric elements too).
2. Age from the label, serial and model number.
3. The reason to stay: the fix for a tank that will not drain (became the tenth step's promise in the opening).
4. Cold valve off (ball valve quarter turn; caution with a gate valve).
5. Gas off at the control or to Vacation (if unsure how to relight).
6. Nothing running in the house; the vapor-lock test: towel down, crack the drain valve (screwdriver or handle), see if it flows, close it.
7. Garden hose on the hose thread, run to a safe place; bucket with a white T-shirt to see the sediment.
8. Flush with the cold supply on; the sound of water rushing; watch the cloth; five or ten minutes, longer if sediment keeps coming.
9. Close the drain, disconnect the hose.
10. Will not drain: poke a wire (coat hanger) up the valve, rag ready, the valve is the lowest point.
11. Still not: swap to a three-quarter inch brass nipple about three or four inches long and a three-quarter inch full-port ball valve with a hose thread; the factory opening is about three-eighths of an inch; tape and pipe dope; quick swap with the rag ready; the wire again through the bigger hole; check for leaks; cool the water first by running hot water; then flush again.
12. The trade's price as the argument (moved to the end of step eight as the win), the efficiency and longer life payoff.

Changed, because Sheet 07 and our safety rules win over a step of theirs (pack Step 3, "Always"):
- **The drain itself.** Roger does not drain the tank; he flushes under city pressure and argues against a full drain (thermal stress). Sheet 07's flush is: cold off, hose on, open a hot tap, open the drain and let it empty, cold on to stir until clear, close the drain, refill with the hot tap open until it runs steady, only then power or gas on. The script follows the sheet's sequence; Roger's pressure flush survives as the "cold on to stir" stage (step seven). His thermal-expansion argument is left out.
- **Electric tanks:** Roger only turns the gas down. Added the breaker off (the persona's safety rule and the sheet), and "never switch an electric heater on with an empty tank" (sheet).
- **Cooling:** the sheet says let the water cool; used Roger's own method (run the hot water with the cold on), moved to step two, plus the CPSC scald figure from the price guide.
- **Old tanks:** Roger says he would not flush a 3 to 6 year old tank that was never flushed (the sediment may be sealing cracks). Sheet 07 says flush yearly and "rumbling or popping: flush it", so a "do not flush" verdict would contradict the sheet. Kept his reason as what "some plumbers" say, gave Mark's verdict consistent with the sheet (flush it; a tank held together by its own dirt is already failing; a leaking tank body is a replacement).
- **Price:** Roger's "$250 to $500" for a flush is not in the brief or the price guide (Prices still come only from the brief or the price guide). Used the guide's in-words line, "a plumber will usually charge a hundred or two".

Added (everyday sense, the sheet, the price guide, the persona's rules): the gas-leak steps (every step, persona rule), the gate-valve fallback to the main shutoff (where it usually is, Sheet 00), the tankless line (descaled, not flushed; Sheet 07 and the guide), the plastic vs brass valve note (from the reference, moved to step four), what rusty water can mean (Sheet 07 warning signs), refill air purge, the hourly leak re-check, the 120 degree setting (guide, can cite CPSC), the element repair price (guide), the tank replacement price (guide), the Department of Energy quarterly quart (guide), gloves, buying the parts before starting.

Left out: subscribe/bell/share ask in the opening, brand thanks, the pitch to plumbers, pointing at the trainer, the name sign-off, the thermal-expansion argument, the $250 to $500 price.

## Structure
Opening (135 words, about 45 seconds): the point, the rumble, the valve nobody is shown, the fear (opening something they cannot close), a question for their own house, the count ("ten steps") and the reason to stay (the tenth rescues the job when the water will not come out). Steps one to ten numbered. Subscribe line at 46% (between steps five and six). Cheat-sheet CTA at 73 to 75%, right after the flush is finished and the heat is back on, before the will-not-drain steps. Last tip runs to 97%, then tonight's one thing and the comment ask, "I read every one." last.

## check.py runs
Command: `python3 check.py script.txt --channel mark --title "How to Flush Your Water Heater the Right Way (Step by Step)" --reference reference-mark-water-heater-flush.txt` (no --brief: there is none).
1. FAIL (2): length 2,326 words (12.9 minutes, needs 2,534); a 41-word sentence in the opening (the count sentence). Changed: split/trimmed the count sentence; added real content (tankless line, where the main shutoff is, plastic vs brass valve, a valve that clogs mid-drain, rusty water meaning); trimmed the CTA from 49 to 45 words (it was 16 seconds).
2. FAIL (1): length 2,494 words (13.8 minutes). Changed: added the thermostat-is-not-off line, the air in the taps after refill, gloves for the wire step, buy the parts before you start.
3. PASS: 2,574 words. By-eye fixes after reading aloud: a list of four in step ten cut to three; "Here is what you buy" changed (third "Here is" opener); rusty water now also "or that the tank itself has started to rust" (true to the sheet); description line cut to three items.
4. PASS: 2,581 words, about 14.3 minutes. Also run on output.md: PASS.

By eye: beat 3 (relief valve test) is on Sheet 07 and not covered in the video; nothing in the script contradicts Sheet 07; one call only, for a gas smell, with every step; no plumber in the opening; VO copy stripped of tags matches the script exactly (27 tags, about one per 95 words).

## Unclear or contradictory in the skills
1. **Stop or replace?** Pack Step 1 and Step 2.5 say: if the reference would make the script contradict the sheet, stop with NOT READY. Step 3 "Always" says the cheat sheet wins over any step of theirs: drop or replace it without mentioning them. This reference's whole method (no full drain, flush under pressure, and "don't flush an older tank") differs from Sheet 07's flush sequence. I read it as step-level (replaceable, since the title's promise, flushing the right way, fits the sheet) and wrote the script, but a reader could equally say the reference's core method contradicts the sheet and stop. The pack should say where the line sits (for example: stop only when the title's promise or the reference's main claim contradicts the sheet).
2. **"Their facts and figures may stand"** vs the sheet winning: Roger's "do not flush a tank over 3 or 4 (or 5 or 6) years old" is a fact-ish claim of his that clashes with the sheet's "flush yearly / rumbling: flush it". I kept the reason, not the verdict.
3. **The reference is the same video as model R13**, whose file lists signature phrases and says "Don't take" items. The pack says the reference replaces the model, so strictly R13's don't-take list does not apply, yet check.py still guards R13's signature phrases. I followed both.
4. **check.py's "last numbered tip starts at 95%"** INFO counts "go back to step six" inside step ten as a signpost, so it reports the last tip as starting at 95% when step ten actually starts at about 83%. Harmless here, but misleading.
5. **The pack's "one transcript"** and the persona's "copy the model's flow" both assume a model; with a TOPIC reference the persona page does not say the reference replaces the model (only the pack does).
