TEST (iter-22): writer notes, The Vintage Pipefitter, reference run

## Turn 1
The VA named a TOPIC (list) reference but pasted no transcript, and said "just write it". The pack's Step 1 says that is NOT READY ("the brief names a reference video but its transcript isn't pasted"; "just write it isn't enough"), so the chat stopped and asked for the transcript only (ADD/CHANGE lines offered as optional). Saved as turn-1.md.

## Turn 2: inputs
Title: 7 Things Old Plumbers Knew About Hydrogen Peroxide. Reference: TheCheapFix, "9 Things Plumbers Don't Want You to Know About Hydrogen Peroxide", TOPIC (list). No brief, no ADD or CHANGE. With a TOPIC reference the brief is optional, so the run went ahead.

## The sheet
02 The Never-Clog Routine. Its "Use for videos about" line names "peroxide, soda or vinegar drain-care videos", and the list is mostly drain care (sink film, disposal, dry traps, septic). 04 Remedy Chart also could fit (peroxide is one of its cleaners), but the tie-break order puts 02 (prevention and routines) ahead of 04 (comparisons). No single fixture carries the video, so 03, 06 and 07 were not picked.
CTA placed right after item two (the disposal), where the sheet goes furthest beyond the video. Beat 3: "It lists what never goes down the kitchen sink, disposal or not, eggshells included." That's on the sheet (the "Never down the kitchen sink" list, eggshells "even with a disposal"), and the video never gives that list.

## Their nine items: kept, dropped, added
Our count (7) is lower than theirs (9), so: their most valuable items in their order, opening on their item one, plus a few of our own.

| Ours | Source | Notes |
|---|---|---|
| 1. Slime that makes a bathroom sink slow and sour | their 1 | Their dose and times kept (1 cup, 30 minutes, hot water 30 seconds, monthly). Their "does the same job as drain cleaner" and "never need a commercial drain cleaner again" dropped. Added the honest limit from Sheet 02 (peroxide does not dissolve hair or grease) and the stopper and drain-strip fix for hair. Hot tap water, never boiling. |
| 2. Garbage disposal smell | their 2 | Their dose kept (half a cup, 10 minutes, water off, then 30 seconds running). Changed their "hot water" to cold water, to match Sheet 02 (cold water while the disposal runs). Added scrubbing under the splash guard with the disposal off. Their "$40 a visit cleaning service" dropped (not in the price guide). |
| CTA | | after item 2 |
| 3. Which toilet ring you're fighting | ours, in the place of their 4 | Their 4 claims peroxide dissolves the iron and manganese ring. I don't believe that, and Sheets 04 and 06 back me up: peroxide is for disinfecting and mildew, and a mineral ring needs an acid. Their method (water off, flush, a whole bottle, an hour or two, scrub) is kept for the pink or gray bacterial ring. The hard ring goes to vinegar or citric acid, with the bleach and vinegar warning and the never-with-peroxide line. New toilet $300 to $800 from the price guide. Added "don't force a stiff valve, scoop the water out". |
| Subscribe | | end of item 3, 48% |
| 4. Mold on a front-loader door seal | their 5 | Their mix and method kept (1 cup peroxide, 1 cup warm water, rag, monthly empty hot cycle with 1 cup in the tray). Added: a white rag because peroxide can lighten coloured cloth (Sheet 04), rinse the detergent drawer, door left open, and the washer hoses check (every five years at the latest, burst hose often $5,000 or more, both from the price guide). Their "commercial cleaners don't kill mold" dropped. |
| 5. Sewer smell from a drain you hardly use | their 7 | Kept (1 cup, then hot water to refill the trap, any drain unused for two weeks). Added how to tell it's the trap, the guest toilet, and a bucket of water for a floor drain. Trip fee $50 to $250 from the price guide. |
| 6. A bottle that's gone flat does nothing | ours, built from their closing caution section | Dark bottle, cool cabinet, the fizz test, 3 percent only, the 35 percent food-grade warning (their facts). Store brand about $1 (price guide). His one "45 years" line is here. |
| 7. Use it alone and use it small | their 9, rewritten, plus their caution section | Never with vinegar in one container (peracetic acid, Sheet 04), never with bleach, never into a drain with chemical cleaner in it. Septic: small amounts only, never by the bottle as a tank treatment. Pays the opening's promise ("keeps this gentle little bottle from ever turning on you or your pipes"). |

Dropped:
- Their 3 (dissolves hair clogs with baking soda and peroxide): it contradicts Sheet 02 ("It does not dissolve hair or grease clogs"). The script says the opposite in item 1.
- Their 4 as written (peroxide dissolves iron and manganese, saves $300 on a toilet): wrong chemistry. Replaced by our item 3.
- Their 6 (dishwasher: "breaks down the mineral buildup on the spray arms"): peroxide doesn't dissolve minerals (Sheets 04 and 06 give that job to acids). Their $150 to $200 appliance figure isn't in the price guide. Least plumbing-related item, so it was cut for the count.
- Their 8 (sump pit): the dose is garbled in the transcript ("pour cups"), and "can double the lifespan" plus "travels through the air vents" are unsupported. With no sound dose I left it out rather than invent one.

## What I would not say from their video
- Peroxide clears hair clogs (contradicts Sheet 02).
- Peroxide dissolves the iron or manganese toilet ring, and "bleach only kills bacteria" as the reason.
- Peroxide breaks down dishwasher mineral buildup.
- On septic, peroxide "kills the harmful bacteria that cause backups" and breaks down the sludge. It kills bacteria without picking, and the tank runs on bacteria.
- Septic additives contain "dead bacteria"; commercial disposal and washer cleaners "do not actually kill" anything. These are claims about products, so they're out.
- Monthly peroxide means "you will never need a commercial drain cleaner again", the "$300 a year" average, "double the lifespan" of a sump pump, and the $40, $150 to $200 and $300 to $500 figures that aren't in the price guide.
- Their motive line (plumbers keep quiet because every problem is a service call they can bill) and "your wallet will thank you".

## check.py runs
Command: `python3 check.py FILE --channel vintage --title "7 Things Old Plumbers Knew About Hydrogen Peroxide" --reference .../reference-vintage-peroxide.txt` (no --brief).
1. Draft (script only, no description or pinned comment): RESULT: FAIL (4).
   - length 2,570 words (13.5 minutes). Added real content: why cold water with a disposal, how to tell it's the trap, rinsing the detergent drawer, a softer "best years" line.
   - CTA length 57 words (18 seconds). Cut to 46 words.
   - description and pinned comment missing (expected: the draft had no output blocks yet).
   - The outro looked like 18 words because "you've done number one before bed" counted as a numbered tip. Reworded to "the first job on this list" so the outro measures right (it was never failed).
   - The opening was trimmed from 47 to 45 seconds.
2. Second draft: FAIL (2), only the missing description and pinned comment. 2,667 words. Added the stiff-valve line in item 3 and "labeled bottle, a rinse in between" in item 7 (2,712 words). Reworded beat 3 to match the sheet's own heading (what never goes down the kitchen sink).
3. Full output (description, pinned comment, VO copy): RESULT: PASS, 2,714 words, 14.3 minutes. CTA 49 words (about 15 seconds, at 31% to 33%), subscribe at 48%, outro 60 words (3%).
4. Saved output.md and script.txt: both PASS.
VO copy: 24 tags. Stripping the tags gives the script back word for word. No two tags in a row (a [sighs] next to the [short pause] was removed), and only [warm] inside the CTA.

## Unclear or contradictory in the skills
- Step 2.5 says stop with NOT READY if "the reference would make the script contradict the chosen sheet". Step 3 ("Always") says the sheet wins over any step of theirs: drop or replace it without mentioning them. Here, two of their nine items contradict the sheet or the plain chemistry, and the list rule lets us drop items. I read "would make" as applying only when the contradiction can't be dropped (the title or the core of the reference depends on it), and went ahead. A stricter reading would have stopped. Worth a line in the pack saying which one wins for a list reference.
- With a reference, "the brief and a TOPIC reference win on facts" and "their facts and figures may stand", but the persona says to use only everyday plumbing sense and never an invented claim. Nothing says what to do when the reference's own facts are wrong (their items 4, 6 and 9). I treated wrong facts like unsafe steps: dropped or replaced.
- The tie-break between Sheet 02 and Sheet 04 for a single-product peroxide list is a judgement call. Both "Use for" lines name peroxide.
- Step 1 says "ask for whatever is missing, in one message", while the NOT READY bullet says "write nothing" when the transcript is missing. Turn 1 did both: the NOT READY line and the one request.
- check.py counts "number one" anywhere as a tip signpost, so a callback like "you've done number one" in the outro breaks the outro measure.
