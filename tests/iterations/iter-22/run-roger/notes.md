TEST (iter-22): writer notes, Roger the Pipe Guy

## What I read
script-writer SKILL.md, core/workflow.md sections 1 and 6 (section 6 for the VO copy, as the pack says), plumbing-scripts SKILL.md, check.py, references/cheat-sheets.md (all eight, then 03 in full), one model (R16), the price guide (only for the flange plunger price and to confirm the brief's prices), roger-the-pipe-guy-persona SKILL.md. Not the book (the pack says never read for a script).

## Inputs
Channel: Roger the Pipe Guy. Title and brief pasted. REFERENCE: none, so the brief is required and present (a full talking-points brief). No CHEAT SHEET override from the VA. Nothing in the inputs contradicts the chosen sheet, so no NOT READY.

## The sheet: 03 Toilet Troubleshooter
Three sheets could fit: 03 Toilet Troubleshooter (any toilet problem), 06 Limescale and Hard Water (its "Use for" line names toilet bowl rings) and 04 Remedy Chart (peroxide, citric acid, the never-mix rules). The pack's tie-break order puts a specific fixture problem first, toilet (03) ahead of limescale (06), and the cleaner comparison (04) fourth. The pack's own example, "Pour Hydrogen Peroxide Into Your Toilet Tank", is also 03. 03 also goes furthest past the video: the video only covers stains, the tank soak and the clog, and the sheet covers every other toilet fault.
- Checked against 03: the flange plunger, stop flushing, and the tub or shower water rising as the stop sign all agree with the sheet. "Skip drop-in bleach tablets: they wear out rubber tank parts" agrees with the brief's flapper warning. Nothing contradicts it.
- Beat 3: "It's got the food coloring test for a leaking flapper." This is the sheet's dye test (a few drops of food colouring in the tank, 15 minutes). The video only says a stiff flapper lets the toilet run. It never says how to test for that, so the sheet gives them something new.
- Placement: right after the main value (the method works: the morning flush and "That's the ring gone"). It comes straight after the flapper paragraph, so the sheet takes up exactly where the video stops. That is 56% to 58% of the words.

## The model: R16 (Silver Cymbal, string trimmer hacks)
The title is a mistakes list ("You've Been Using X WRONG", "Five mistakes kill it"). The table gives "R16, then R14" for that type, and "Where two are listed, take the first", so I used R16 only. From it I took the flow only. Each item opens on a moment they've lived (pouring it before bed, the spray bottle by the window), then the cause, the fix and the result. The safety line sits inside the item it belongs to (the valve that can snap, gloves, never mix). The links between items are short and spoken. I took none of its words, phrases or facts. I also left out its subscribe or like ask and its linked-video lines.

## Shape
- Opening, 124 words, about 44 seconds. It starts with the point, then the failed attempt and the villain (the shelf's silence, and whole toilets replaced over a stain a two dollar bottle would have lifted, which is the brief's own line). The count is "five mistakes". One reason to stay: "the fifth one explains why some rings never move, whatever you pour on them". Number five pays it with the living-versus-mineral split and the fingernail test.
- The subscribe line sits at 41%, at the end of number two. Number three sits between it and the cheat-sheet CTA.
- Number five carries the clog in the persona's required order: the chemical check first ("don't plunge it"), then the tub test (two drains at once means the main line: stop running water and call), then the flange plunger.
- The outro starts at 97%: tonight's one thing (the splash test), then the comment ask and "I read every one."
- Prices come from the brief ($1 to $3, $300 to $800, $100 to $275, $10 to $15 a pound). One comes from the price guide: the flange plunger at $5 to $15. The tenure (45 years) is said once.
- Added from everyday sense: put the paper towels in the trash, never down the toilet (Sheet 02 also says never flush paper towels). Don't flush again before the tub test (Sheet 03 says "Stop flushing"). Color won't tell living stains from mineral (gray and brown are in the brief as both). The slime comes back because it comes in on the air (brief: bacteria that float in the air).

## check.py runs
Command: `python3 check.py FILE --channel roger --title "You've Been Using Hydrogen Peroxide WRONG (It Stopped Working)" --brief brief-roger.txt`
1. Draft, run with only the CHEAT SHEET and SCRIPT TYPE header and no description or pinned comment yet: RESULT: FAIL (2).
   - FAIL description: no block yet.
   - FAIL pinned comment: no line yet.
   - Both were expected, because those parts weren't written yet.
   - INFO: the opening ran 137 words (about 48 seconds), and the count it found was "one more trick", not "five mistakes". I cut "one more trick that doesn't work", so the count is now found as "five mistakes".
   - The script was 2,622 words. I added real content, not padding: the hissing at night from a stiff flapper; the waterline that is just porcelain again; why the color can't tell you the ring type; why the slime keeps coming back.
2. RESULT: FAIL (2), the same two. The opening was now 130 words (46 seconds). I trimmed it to "by morning the ring hadn't moved" and replaced the line "That matters more than anything else in this video", which claimed too much.
3. RESULT: FAIL (2), the same two. The opening was now 124 words (44 seconds). Then I wrote the description and the pinned comment.
4. Full output (header, script, CHECK, description, pinned comment): RESULT: PASS. 2,680 words, 15.8 minutes. CTA 41 words, about 14 seconds.
5. Saved script.txt: RESULT: PASS. Saved output.md: RESULT: PASS.

By eye: beat 3 is on the sheet and not covered in the video. Nothing contradicts Sheet 03. Nothing the title holds back is named early (the title names peroxide itself). No plumber in the opening. The only call is for the main line. No other sheet, the book, a website or the email list is mentioned.

VO copy: 25 tags in 2,680 words (about 1 per 107). I checked it by stripping the tags back out, and it matches the script word for word. No two tags are next to each other. The CTA has only one [warm], at its start.

## Unclear or contradictory in the skills
1. **Length for a "full" brief.** The persona says a full brief runs 18 to 25 minutes and a thin one 14 to 16, but also "stop when the brief is spent" and "never pad". This brief is detailed but only covers one narrow job. Built out step by step, it was spent at about 16 minutes, so I stopped there. I can't tell whether the operator counts this brief as "full".
2. **Model table: "R16, then R14" for mistakes lists.** "Then" could mean read both, which clashes with "Read one, not all", or it could mean a fallback. I read R16 only, by the "take the first" rule.
3. **Sheet tie-break vs. "Use for" lines.** Sheet 06's "Use for" line names "toilet bowl rings" word for word. The tie-break order still puts 03 first, so 03 wins, even though 06 is closer to the exact subject (the ring). The order decided it, but a VA could reasonably expect 06.
4. **Chemical cleaner already in a clogged bowl.** The brief and the persona say don't plunge, but neither says what to do next. Sheet 01 says "tell the plumber what you used", while the persona allows a call only for gas, wiring or the main line. I left it at "don't plunge it" plus the reason, with no next step.
5. **The brief's "Where it ends" summary vs. "no recaps".** The brief asks for a match-the-fix-to-the-problem line. The persona and the check ban recaps. I kept it as a four-sentence sorting rule at the end of number five (peroxide, citric acid, plunger). It is not a run-back through the five mistakes. A judge could still read it as a recap.
6. **The subscribe line at 41%.** It is inside the 40 to 60% window, but only just. It sits at the boundary between tips two and three. Moving it later would put it inside a tip. The page doesn't say whether a tip boundary is preferred.
7. **workflow.md section 6** says the VO copy comes "straight after the audit evidence". The plumbing pack has no audit, so I followed the pack's output layout and put the VO copy last, after the pinned comment.
