TEST (iter-22): writer notes, Werner Finkbeiner

## What I read
Only files in the skills22 folder plus the brief: script-writer `SKILL.md` and `core/workflow.md` sections 1 and 6 (START/channel question; VO copy rules), plumbing-scripts `SKILL.md`, `references/cheat-sheets.md` (all eight, to pick; Sheet 01 read in full), `references/models/R06-silver-cymbal-led-bulbs-enclosed-fixtures.md`, `references/price-guide.md`, `check.py`, and werner-finkbeiner-persona `SKILL.md`. I did not open the book (the pack says never read for a script).

## Sheet
**01 Unclog Any Drain.** The title is about a stuck stopper. Three sheets could fit: 01 (its step 1 is "Clean the stopper ... Hair wrapped around the stopper is the most common bathroom cause"), 06 Limescale (scale on the stem and the push-button spring) and 02 Never-Clog Routine (its yearly table says "Every 3 months: pull out and clean the bathroom sink stoppers"). The pack's tie-break order says a specific fixture problem comes first, and lists 01 before 06, with 02 (prevention) after both. 01 also goes furthest past the video: it continues from the stopper (what the video covers) to the order for a sink that still drains slow (hot water, plunge, drain stick, P-trap, hand snake), which the video does not teach. 02 would also have clashed a little with the brief: it says clean stoppers every 3 months, and the brief says grease them once a year.
- Beat 3 ("It lists what to try, in order, right down to the trap.") is on the sheet ("Try these in order", step 5 the P-trap) and is not covered in the video.
- No contradiction with Sheet 01 that I could find. Its chemical-cleaner warning ("Don't plunge, snake or open the trap") fits the brief's safety line. I also had the drain strip skipped when a cleaner went down that week ("nothing else goes down that drain after it, not even the plastic strip").
- The CTA sits right after number six (the lift-rod repair works, the main value) at 70 to 71%. The subscribe line is at 49%, at the end of number five, with number six between them.

## Model
No reference (the brief says `REFERENCE: none`). The title "Why Your Sink Stopper Gets Stuck" is a **Hidden cause** title ("Why Your X Keeps Y"), so I used **R06 (Silver Cymbal, LED bulbs in enclosed fixtures)** for flow only. What I took from it:
- The thing the viewer trusts and blames (the pipe, the old house), then what is really going on.
- The hidden cause in one line at the very start: "It is stuck because of what is on its stem".
- The viewer checking their own sink cause by cause.
- The honest exception early (grease will not mend a cracked stem or a worn ball).
- What to look for instead (the word "silicone" on the tube, not petroleum jelly or WD-40).

I used none of its words, phrases or its money-motive reason.

## check.py runs
Command: `python3 check.py script.txt --channel werner --title "Why Your Sink Stopper Gets Stuck — The $5 Grease Every German Plumber Carries" --brief brief-werner.txt`

1. **RESULT: FAIL (2)**
   - FAIL long sentence, 36 words: "There are nine things about this stopper I am going to give you today, the causes first and then the cure, and the ninth..." I split it into two sentences.
   - FAIL long sentence, 40 words: the loop after the reveal ("There are four more things ... and the last of them is the one that turns this..."). I split it into two sentences.
   - Also changed: the INFO line showed the opening at 161 words (about 53 seconds, past "about 45"). I trimmed the second paragraph of the opening.
2. **RESULT: PASS.** The opening was 151 words (about 50 seconds) and the CTA about 16 seconds. To tighten by eye, I cut "One honest word first." and "about this stopper" from the opening, and "The" from CTA beat 2. I also replaced "That will hold." in item seven, because it is the persona page's own example verdict.
3. **RESULT: PASS.** The opening is now 145 words (about 48 seconds), the CTA 46 words (about 15 seconds), the subscribe line at 49%, and the outro 49 words starting at 98%. Final length is 3,182 words, about 17.6 minutes.
4. Final files: script.txt and output.md each re-run, **RESULT: PASS** for both.

The VO copy was checked by script: with every tag removed it matches the script word for word, and the marker lines are untouched. It has 33 tags (about one per 97 words), no two in adjacent sentences, and only one [warm] at the start of the CTA block.

## Unclear or contradictory in the skills
1. **The brief's "that one is a call" against the P22 call rule.** Brief item 8 says a rusted-through drain body "means the whole drain comes out with the P-trap: that one is a call." The persona and pack say a call is only for gas, live wiring or the main line ("Everything else is theirs ... show them how"), and check.py fails any `that is a call` without danger words nearby. But persona hard rule 4 also says "the brief wins where it says otherwise" on safety. I kept the brief's boundary without a call phrase: "That is a bigger job than anything else here. Take your time with it, or have it done." It is worth deciding which one wins.
2. **Which sheet fits a stuck stopper is a judgement call.** 01 is "the fix, not prevention", and this title is half fix, half prevention (the grease). 06 also fits causes two and four. The tie-break order settled it, but a stopper or fixture line in a sheet's "Use for videos about" would make it obvious.
3. **The opening limit, "by about 45 seconds".** The opening has a lot to fit: the point, the scene and mistake, the villain, the count with the reason to stay, and the brief's "honest limit, early". That made 45 seconds tight. It landed at about 48 seconds; check.py only reports this as INFO.
4. **The count's wording.** This video's nine items are four causes, the product, two repairs, the part-is-finished case and the yearly check, so "fixes" or "mistakes" didn't fit. I said "nine things ... the causes and then the cure". The persona's examples of what to call the count cover lists of one kind only.
5. **No citric-acid amount.** The brief gives no dose for citric acid. Sheet 06 has one, but it is not this video's sheet, and the rule says never an invented dose. I wrote "Use as much as the bag says for descaling."
6. **Length.** The persona says a full brief lands at 18 to 25 minutes. The brief is fairly full, but once every point was built out it came to 17.6 minutes. I stopped there rather than pad, as the rules say.
