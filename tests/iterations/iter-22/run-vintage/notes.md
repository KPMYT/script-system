TEST (iter-22): writer notes, The Vintage Pipefitter

## What I read
- script-writer/SKILL.md; core/workflow.md section 1 (the channel question), and section 6 (the VO copy, which the plumbing pack's Step 6 points to). Printing section 1 also showed me sections 2 and 3, which I didn't follow because the pack replaces them. core/channels.md, to confirm the channel is ready.
- plumbing-scripts/SKILL.md, check.py, references/cheat-sheets.md (all eight, then Sheet 02 in full), references/price-guide.md, and one model: references/models/R16-silver-cymbal-string-trimmer-hacks.md.
- vintage-pipefitter-persona/SKILL.md.
- The brief: tests/iterations/iter-22/brief-vintage.txt (first line ignored). REFERENCE: none, so the brief is the fact source and a model gives the flow.

## The sheet: 02 The Never-Clog Routine
- Sheet 02's "Use for videos about" line covers "what not to pour or flush". The pack's own example uses Sheet 02 for "5 Things You Should NEVER Pour Down Your Drain".
- In the tie-break order, the only rivals were 01 (fixing a clog; this video is about prevention) and 04 (cleaner comparison; only item 8 touches that). Neither beats 02.
- Beat 3 is the routine, daily to yearly, down to cleaning the sink stoppers. That's on the sheet: the routine table and "Every 3 months: pull out and clean the bathroom sink stoppers". The video only gives a monthly enzyme or washing-soda habit, so the routine isn't covered.
- Contradiction check against Sheet 02:
  - Fat into a can after wiping the pan, and "even with hot water": matches the sheet.
  - Paint and solvents to a hazardous-waste drop-off: matches.
  - Wipes "including flushable": matches.
  - Enzyme monthly and septic-safe: matches.
  - The brief's "washing soda (not baking soda)" sits next to the sheet's monthly baking soda and vinegar. To avoid suggesting baking soda is wrong, I wrote "a different box from baking soda". The script never says not to use baking soda.

## Video type and model
- Type: never-do list. The table points to R16 (Silver Cymbal, string trimmer hacks), read for flow only.
- What I took from it:
  - each item opens on a moment the viewer has lived (the pan after breakfast, the rinsed coffee pot, the brushes at the laundry sink, the kettle)
  - then the cause, the fix and the result
  - the cheap or free swap as the fix
  - the safety line inside the item it belongs to
  - short spoken links between items ("Remember the grease from number one?")
- What I didn't take: his wording, signature phrases, the linked-video lines or the like/subscribe ask. The check found no 8-word run copied from any model.

## Layout (word share from check.py)
- The opening is 141 words (about 45 seconds), before "Number one". It:
  - opens on the point
  - sets the scene without naming any item (the title names none, so I held every reveal; "something left in the pan" hints without naming)
  - names the villain (the shelf's bottle beside the trade's $150 to $400 kitchen-line price)
  - names the fear (finding out they built the clog themselves)
  - gives the count ("eight things I'm going to give you that should never go down your drains")
  - promises one thing: "the eighth one protects a good deal more than your pipes", paid in item 8 by the toxic-gas line ("That's not your pipes at risk anymore. That's you.").
- The cheat-sheet CTA is at 31 to 33%, after item 2. That's where the routine replaces the jug, and the beat-1 line "That jug can stay on the shelf." closes it out. It runs 47 words, about 15 seconds.
- The subscribe line is at 56%, after item 4, with items 3 and 4 between it and the CTA.
- Item 8 starts at 88% and runs to 98%. Then come tonight's one thing (scrape the bacon fat into a can), the comment ask and "I read every one."
- Calls:
  - The only call to a plumber is in item 7, for two or more drains backing up (the main line), after "stop running water".
  - The chemical-cleaner safety line (don't plunge, don't snake, nothing added) comes before the first snake mention.
  - "One cleaner at a time" is said.
- Tenure ("Forty-five years in the trade") is said once, backing the boiling-water verdict.
- Each aside is used once: "between you and me", "now here's the thing", "I'll tell you", "here's the part people skip".

## check.py runs
Command each time: `python3 check.py FILE --channel vintage --title "8 Things You Should NEVER Pour Down Your Drains" --brief brief-vintage.txt`

1. **First draft: RESULT: PASS** (2,966 words, 15.6 minutes; no FAILs). There were two INFO lines worth acting on:
   - The CTA ran about 16 seconds (over 15, under the 17-second limit).
   - The opening ran 146 words (about 46 seconds).

   Changes:
   - I trimmed the CTA's beats 2 and 3 and an opening sentence ("it feels like it happened all at once. It didn't." became "it feels sudden. It isn't.").
   - The brief is fairly full and the persona says a full brief lands at 18 to 25 minutes, so I built out points with real how-to rather than padding: gloves and lifting the stopper before snaking (item 2); the trap clean-out for a kitchen drain already slow from grounds (item 3); a paper-towel check of the joints under the sink after boiling water, and how a weeping joint gets fixed (item 6); what to do if cleaners have already met (item 8).
   - I also fixed the pinned comment, which was two sentences; the check would have failed it as "one sentence".
2. **Second draft: RESULT: PASS** (3,200 words, 16.8 minutes; no FAILs). An INFO line still showed the CTA at about 15 seconds (48 words), just over 15. Read-aloud fixes:
   - I cut "bathroom" from beat 3, bringing the CTA to 47 words.
   - I varied four "Here's..." openings that repeated through the script.
   - I fixed an awkward line ("That's friendly bacteria that feed on the soap and food film clogs get their start on").
   - I made the PVC repair line concrete.
3. **Third run: RESULT: PASS** (3,203 words, 16.9 minutes). One more read-aloud fix: "Leave it open" became "Leave the bucket open" (it was ambiguous).
4. **Final runs on the saved files** (output.md and script.txt): **RESULT: PASS**, 3,204 words, about 16.9 minutes. The CTA runs 47 words, about 15 seconds, from 31% to 33%. The subscribe line is at 56% and the outro is 2%.

There were no FAIL lines in any run.

The VO copy has 33 tags (about one per 97 words). I checked it by script: with the tags stripped it matches the script word for word; no two tagged sentences sit next to each other, and no sentence has more than one tag.

## Unclear or contradictory in the skills
1. **Calls: the brief against the persona.** The brief lists "a jug of chemical cleaner in a drain that won't clear" as a reason to call. The persona allows a call only for gas, live wiring or the main line ("everything else is theirs"). I followed the persona: "if you end up having somebody out to look at it, tell them exactly what's down there". No instruction to call.
2. **Poison Control.** In item 8 I added "If anybody feels unwell after breathing it, call Poison Control" from plain sense; Sheet 04 has that line, but Sheet 04 isn't our sheet. The persona's list of real dangers (gas, wiring, main line) doesn't name poisoning. Being gassed is plainly real danger, and check.py doesn't count it as a call. Flag it if the operator wants the list to be exact.
3. **One price per item.** The price guide says "at most one price per item". The brief gives three for item 2 (the snake, the enzyme and a room or two of pipe), and the persona's arc wants the swap set against the trade's price. I used two (the pipe repair and the snake) and gave the enzyme in words. Item 6 also gives a price from the guide (a soaked cabinet floor, $150 to $200), which the brief didn't give.
4. **Where the CTA goes in a list.** The rule is "right after the tip the sheet goes furthest beyond". For a never-list, Sheet 02 goes beyond almost every item. Item 7 (wipes against the sheet's full never-flush list) is arguably the furthest, but it would end near or past the 85% limit. I chose item 2 because its routine replaces the jug. The subscribe line's 40 to 60% window, with a tip between it and the CTA, also narrowed the choice.
5. **Length target.** The persona says a thin brief gives 14 to 16 minutes and a full one 18 to 25. This brief is mid-size: eight items with detail but few build-out facts. I stopped at 16.9 minutes rather than pad. It's a judgement call: the rule names no middle case.
6. **The core files.** The pack says "None of the other core files are read", but its Step 6 says the VO copy "follows core/workflow.md section 6 exactly", so I read that section. The script-writer's "read whatever the pack names" covers it, but the two sentences pull against each other.
7. **The CHECK line.** "CHECK: [the program's last line]" comes out as "CHECK: RESULT: PASS | words ...". The double label reads oddly but follows the template literally.
8. **The paint sludge.** The brief's latex method (wash in a bucket, let it settle, dry the sludge, trash it) sits a little against Sheet 02's "Paint ... take them to a hazardous-waste drop-off". I kept the brief's method for the rinse water and sent the leftover paint cans and all solvents to the drop-off, so nothing contradicts the sheet outright.
9. **Holding the reveal against the brief's opening scene.** The brief's problem paragraph names bacon grease, coffee grounds and bleach, but the persona says a list names nothing before its number. I followed the persona and kept the opening vague ("something left in the pan", "something rinsed out of the pot", "a splash of something").
