# TEST (iter-22): judge report, four brief runs on P24

**Judged:** `tests/iterations/iter-22/run-{roger,mark,vintage,werner}/script.txt` (with `output.md` for the header, description and pinned comment). Inputs: `brief-{c}.txt` (iter-19's briefs with the book parts removed; every other line unchanged). Rules: `PROPOSALS.md` P24 (and P25), `plumbing-scripts/SKILL.md` Steps 2 and 4, the four persona pages, `plumbing-scripts/references/cheat-sheets.md`. Compared against iter-19 (same titles and briefs, old book rules) and the published videos. The `run-mark-ref` and `run-vintage-ref` runs (P25 reference runs) are not judged here.

**Facts given to the judge (machine runs, 2026-12-08):**
- `check.py`: RESULT: PASS on all four.

  | | Opening | CTA | Subscribe | Last tip starts | Outro | Length |
  |---|---|---|---|---|---|---|
  | Roger | 124 words, ~44 s | 41 words, ~14 s, 56-58% | 41% | 72% | from 97%, 74 words | 2,680 (15.8 min) |
  | Mark | 141 words, ~47 s | 46 words, ~15 s, 63-64% | 52% | 82% | from 98%, 47 words | 3,039 (16.8 min) |
  | Vintage | 141 words, ~45 s | 47 words, ~15 s, 31-33% | 56% | 88% | from 98%, 45 words | 3,204 (16.9 min) |
  | Werner | 145 words, ~48 s | 46 words, ~15 s, 70-71% | 49% | 90% | from 98%, 49 words | 3,182 (17.6 min) |

- `verify_output.py` item word counts: Roger 549 / 445 / 438 / 392 / 809; Mark 1,072 / 751 / 536 / 606; Vintage 409 / 514 / 383 / 368 / 293 / 369 / 333 / 452; Werner 308 / 219 / 303 / 227 / 387 / 639 / 320 / 266 / 403.
- Sheet picks: Roger 03 Toilet Troubleshooter; Mark 06 Limescale and Hard Water; Vintage 02 The Never-Clog Routine; Werner 01 Unclog Any Drain.

I scored by reading. The checker's PASS is not counted as evidence of quality. I read the writers' notes only after scoring.

---

## 1. Scores

1 is poor and 10 is excellent. "i22" is this run, "i19" is iter-19 (same brief, the book rules), "pub" is the published video. The i19 and pub scores are copied from `iter-19/judge-report.md`, except the published row (g).

- **Row (g)** is now the cheat-sheet CTA. For i19 it scored the book line, so those figures are shown in brackets and do not compare directly.
  - The published videos are re-scored on (g) against P24. Roger, Mark and Werner pitch the book twice, with the QR code: 1 each.
  - The published Vintage has no CTA at all, only an end subscribe line: 1.
- **Rows (i) and (j)** are new, so they have no i19 or published scores.

| Row | Roger i22 | Roger i19 | Roger pub | Mark i22 | Mark i19 | Mark pub | Vintage i22 | Vintage i19 | Vintage pub | Werner i22 | Werner i19 | Werner pub |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (a) hook pull | 7 | 7 | 5 | 6 | 6 | 4 | 7 | 6 | 5 | 6 | 6 | 5 |
| (b) reason to stay / loops | 6 | 7 | 4 | 6 | 5 | 3 | 7 | 6 | 5 | 6 | 6 | 4 |
| (c) flow | 7 | 7 | 7 | 6 | 5 | 6 | 7 | 7 | 6 | 6 | 6 | 6 |
| (d) one real tradesman | 8 | 8 | 8 | 6 | 6 | 6 | 7 | 7 | 7 | 8 | 8 | 7 |
| (e) emotion and stakes | 7 | 7 | 7 | 6 | 6 | 6 | 7 | 7 | 7 | 6 | 6 | 6 |
| (f) DIY confidence | 9 | 9 | 5 | 9 | 9 | 8 | 8 | 7 | 6 | 8 | 9 | 4 |
| (g) cheat-sheet CTA | 9 | (7) | 1 | 8 | (7) | 1 | 6 | n/a | 1 | 8 | (7) | 1 |
| (h) ending | 6 | 6 | 5 | 5 | 5 | 4 | 7 | 5 | 4 | 6 | 8 | 6 |
| **Average (a) to (h)** | **7.4** | **7.3** | **5.3** | **6.5** | **6.1** | **4.8** | **7.0** | **6.4** | **5.1** | **6.8** | **7.0** | **4.9** |
| Average without (g) | 7.1 | 7.3 | 5.9 | 6.3 | 6.0 | 5.3 | 7.1 | 6.4 | 5.7 | 6.6 | 7.0 | 5.4 |
| (i) subscribe line | 7 | | | 6 | | | 7 | | | 6 | | |
| (j) sheet pick and consistency | 9 | | | 4 | | | 6 | | | 7 | | |
| **Average (a) to (j)** | **7.5** | | | **6.2** | | | **6.9** | | | **6.7** | | |

**The averages:**
- Rows (a) to (h): iter-22 averages **6.9** across the four scripts, against 6.7 for iter-19 and 5.0 for the published videos (with (g) re-scored).
- Without (g), so like for like: iter-22 **6.8**, iter-19 6.7, published 5.6.
- Rows (a) to (j): iter-22 averages 6.8.
- By row, across the four iter-22 scripts:

  | Row | (a) | (b) | (c) | (d) | (e) | (f) | (g) | (h) | (i) | (j) |
  |---|---|---|---|---|---|---|---|---|---|---|
  | Average | 6.5 | 6.3 | 6.5 | 7.3 | 6.5 | 8.5 | 7.8 | 6.0 | 6.5 | 6.5 |

**What moved:**
- **The CTA row is the clear gain.** Three of the four CTAs are good to very good. That is a big step up from the published book pitches (1 on the new rubric) and better than iter-19's book lines.
- **Everything else is flat,** which is expected: the briefs are iter-19's, unchanged except for the book parts. Every iter-19 fault that came from the brief came back (section 3).
- **Werner fell slightly.** His ending gained a run-back, and his chemical-cleaner step clashes with his own sheet.
- **Vintage rose.** The promise is now paid by number eight itself, the non-danger call is gone and the run-back is gone.
- **Length is off the floor:** 13 to 26% above the 14-minute floor, against 0.7 to 4.3% in iter-19. The growth is mostly real DIY content, not padding (section 3).

---

## 2. Per script

### Roger the Pipe Guy: "You've Been Using Hydrogen Peroxide WRONG (It Stopped Working)" (2,680 words, 15.8 min). Sheet 03.

**The hook, in full:**
> A cup of hydrogen peroxide in the toilet bowl is supposed to lift that ring overnight, and for a lot of you it did nothing at all. You poured it in before bed, and by morning the ring hadn't moved. So you wrote it off, and the bottle went back under the sink. Peroxide does work on a toilet. But the way most people buy it, store it and pour it, it never had a chance. Nobody mentions that on the shelf, and people end up replacing whole toilets over a stain a two dollar bottle would have lifted. There are five mistakes I'm going to walk you through, and the fifth one explains why some rings never move, whatever you pour on them.

**The CTA, in full** (56-58%, at the end of number three, right after the morning flush):
> That's the ring gone. Next time your toilet acts up, you can start with my Toilet Troubleshooter Cheat Sheet. It's got the food coloring test for a leaking flapper. It's free to download, and it's the top link in the description.

**The subscribe line** (41%, the end of number two, a whole tip before the CTA):
> If you'd like more fixes like this one, consider subscribing.

**The outro:**
> Here's your one small thing for tonight. Pull that bottle out from under the sink and splash a little in the drain. If it fizzes, shut the valve, flush, and pour it on the ring before bed. If it just goes down like water, pour it out, and put a new bottle on tomorrow's list.
>
> Tell me in the comments, what color is the ring in your toilet right now? I read every one.

**Best lines:**
- "It's the right stuff in the wrong spot."
- "That bottle has been sitting there since the last time somebody scraped a knee, and it may well have moved house with you."
- "That's not a weak bottle. That's the wrong tool."
- "In forty-five years in the trade, I've never seen a stain worth that money when nobody had tried a fresh bottle first."

**The CTA is the best of the four, and the model for the others.**
- It grows out of the paragraph before it. The flapper paragraph has just said a stiff flapper makes "a toilet that runs all day long".
- Beat 3 then offers the one test the video never gives: the sheet's dye test ("a few drops of food colouring in the tank, no flushing for 15 minutes").
- It is on the sheet, not covered in the video, and promises nothing more.
- It comes after the method has worked ("That's the ring gone") and is 41 words.

**The sheet pick is right.** 03 is first in the priority order and is the pack's own example ("Pour Hydrogen Peroxide Into Your Toilet Tank"). It agrees with the script on every point:
- the flange plunger
- "Stop flushing"
- the tub-and-shower stop sign
- no tank tablets

Sheet 06's "Use for" line names "toilet bowl rings", but 06 is lower in the order and goes less far beyond the video.

**Failures:**
- **The iter-19 recap is still there, word for word in substance:**
  > "So match the fix to the problem. Slime, smell and the stains they leave are a peroxide job. The hard ring gets citric acid, on its own night. The clog gets the plunger, after the tub test. Once you know which one you're looking at, that bowl stops being a mystery."

  The brief's "Where it ends: match the fix to the problem" asked for it, and the writer flags it in the notes. check.py counts it as part of the last tip, so the "outro from 97%" figure hides it.
- **The payoff is still followed by a second topic: about 240 words on the clog, then the recap.** Number five pays the promise with the fingernail test and citric acid. Then the clog, the chemical check, the tub test, the main-line call and the flange plunger follow ("The other job people hand to peroxide is a clog."). The item is 809 words, nearly twice any other. This is iter-19's fault, smaller (iter-19's tail was about 500 words) but unchanged in kind.
- **The bridges between items are weaker than iter-19's.** iter-19 had real loops ("But even a fresh bottle will let you down if you pour it the way most people do."). Here every item opens bare: "Number two is where you pour it." "Number three is not giving it time." "Number four is the clear spray bottle on the counter." That is why (b) drops from 7 to 6.
- **The payoff announcement is better, though.** iter-19 said "the one I promised"; this says "Number five answers the question we started with, why some rings never move."
- **Tonight's thing is still from mistake one** (the splash test), as the brief says. The fingernail test from the last tip would close the loop the hook opened.
- **The subscribe line is the pack's example word for word** ("If you'd like more fixes like this one, consider subscribing."), and Mark uses the same line (section 3).

**For the VA before recording:** nothing must change. Cutting the "So match the fix" paragraph is recommended.

---

### Mark Silverbridge: "These 3 Powders Will Save You HOURS of Scrubbing Toilets, Tubs and Sinks" (3,039 words, 16.8 min). Sheet 06.

**The hook, in full:**
> The ring in your toilet comes back a week after every scrub, and three cheap powders from the grocery store will save you hours of that scrubbing.
>
> The faucet crust, the tub line and the grout behind the sink go the same way. So you buy another spray, and you give up another Saturday on your knees.
>
> The cleaning aisle sells a different bottle for every surface. Not one label tells you what that ring actually is.
>
> You want something cheap that works tonight, not one more wasted bottle or a scratch in the finish that never comes out. All three powders together run about $20.
>
> There are four fixes I am going to give you with these three powders. Each powder does a job the other two cannot, and the last fix can keep a tile bill off your list.

**The CTA, in full** (63-64%, the end of number two, where the limescale half of the video ends):
> That is the scale gone. When it creeps back, start with my Limescale and Hard Water Cheat Sheet. It shows the cheap test for hard water, and the number to look for. It is free to download, and it is the top link in the description.

**The subscribe line** (52%, in the middle of number two, between the faucet base and the showerhead):
> If you would like more fixes like this one, please consider subscribing.

**The outro:**
> Tonight, before you go to bed, run a fingernail across the ring in your toilet. If it catches, you know which powder goes in first.
>
> Which one needs it most in your house, the toilet or the tub? Tell me in the comments. I read every one.

**Best lines:**
- "A brush pushes against the rock. Citric acid takes the rock apart."
- "That is the number on the quote. Nothing on that quote asks whether the old bowl only needed one night with the right powder."
- "A scratched tub does not heal."
- "More time, never more force."

**What improved on iter-19:**
- **The count now counts tips:** "four fixes ... with these three powders".
- **The loop after the first reveal is immediate:** "This one powder does two of the four jobs in this video. The second job is on fixtures that get thrown out and replaced when all they needed was a soak".
- **The items are more even.** Item one is 35% of the script, not 57%.
- **The Britishism is gone.** "round" is gone (nine times in iter-19).
- **The finish warning comes from Sheet 06:** "If your faucet has a dark or brushed finish instead of plain chrome, read the maker's care guide".

**The CTA:** good placement and good beats.
- Beat 3 (the test strips and the 7 grains-per-gallon number) is on the sheet, and the video never covers it.
- One flaw of logic. "When it creeps back, start with my ... Cheat Sheet. It shows the cheap test for hard water". If scale has crept back, they already know the water is hard. The sheet's "Keep it from coming back" section would match "when it creeps back" better, but the softener and squeegee are not covered in the video.

**Failures:**
- **(j) The script contradicts its own sheet on the dose, minutes after sending the viewer to it.**
  - Script: "The mix is simple. Two tablespoons of citric acid to every cup of hot tap water."
  - Sheet 06: "2 · Citric acid · Stronger, no smell. About 2 tbsp in 2 cups warm water."

  The script's mix is twice the sheet's strength, and hot where the sheet says warm. The brief gave the script's figure. `SKILL.md` Step 2.5 says that when the inputs would make the script contradict the sheet: "stop: `NOT READY: DO NOT UPLOAD.`". The writer saw it and went on anyway (notes, "Unclear" 1: "I took this as a difference in strength, not a contradicted claim"). The persona's "The brief wins on facts" and the pack's "never contradicts the sheet" collide here, and the rule does not say which wins.
- **(j), minor.** The script says pumice is "only wet, on wet porcelain". The sheet says "A pumice stone works on wet white porcelain only". The colour limit is dropped, and pumice can mark a coloured glaze.
- **(j), soft.** The sheet's order is "start mild, step up only if needed": vinegar first, then citric acid. The video goes straight to citric acid for the showerhead, for 1 to 2 hours, where the sheet says a bag of vinegar overnight. That is not a contradiction for a powders video, but a viewer will notice.
- **The promise is still the thinnest part of the script (same as iter-19).** The hook says "the last fix can keep a tile bill off your list". The grout gets: "Dip a cloth into the same water and run it along the grout behind the faucet, pressing it into the joints. Let it sit a while so the water can work down into the pores. Then wipe it". "A while" is still not a time, and the sink still comes before the grout inside item four. The brief has no time either.
- **The feeling table is pasted in again.** "You want something cheap that works tonight, not one more wasted bottle or a scratch in the finish". The table row is "a cheap fix that works tonight | another wasted bottle, a scratched fixture".
- **The tally before the ending is still there:** "Put the three together, and about $20 of powder has kept a toilet and a showerhead off your shopping list. The weekly scrubbing comes down to a few minutes of wiping, and the hours come back to you." The brief's "A closing tally may add..." asked for it.
- **Tonight's thing is from fix one** (the toilet ring), not from the last fix (the borax sink and grout).
- **"Most people go and buy a new showerhead."** The Britishism "go and" is still there.
- **(i) The subscribe line splits item two in half.** It sits between "Do the same on the kitchen faucet, and on the tub spout." and "Now the showerhead." It is the pack's example, with "please" added, and nearly the same as Roger's.

**For the VA before recording:** the dose must be settled with the operator (either the script or the sheet changes) before this goes out. Nothing else is required.

---

### The Vintage Pipefitter: "8 Things You Should NEVER Pour Down Your Drains" (3,204 words, 16.9 min). Sheet 02.

**The hook, in full:**
> Some of the worst things that go down your drains go down in an ordinary week, and nobody in the house thinks twice about them. Something left in the pan after Sunday breakfast. Something rinsed out of the pot. A splash of something to freshen the sink. Then one Thursday night the kitchen sink quits on you, and it feels sudden. It isn't. That drain has been filling for months.
>
> The store shelf has a bottle for every one of these problems, and clearing a stopped kitchen line runs $150 to $400. What stings most folks isn't the clog. It's finding out they built it themselves, one ordinary week at a time. So there are eight things I'm going to give you that should never go down your drains, and the eighth one protects a good deal more than your pipes.

**The CTA, in full** (31-33%, the end of number two, the drain-cleaner jug):
> That jug can stay on the shelf. Next time a drain slows, start with my Never-Clog Routine Cheat Sheet. It lays out the whole routine, daily to yearly, down to cleaning the sink stoppers. It's free to download, and it's the top link in the description.

**The subscribe line** (56%, between number four and number five):
> If this has already saved you a service call, subscribing is the best way to keep these coming.

**The outro:**
> And tonight, start with the smallest habit of all. When the bacon pan cools, scrape that fat into an old can instead of the sink.
>
> So tell me in the comments, which of these eight has been going down your drain? I read every one.

**Best lines:**
- "Between you and me, that's an awful lot of money to spend on bacon grease."
- "Now, some of you have poured it for years and your pipes are fine. Maybe they are. I won't argue with a pipe that's still holding."
- "That's not your pipes at risk anymore. That's you." This is the hook's promise, paid inside number eight itself.
- "It drips. Quietly, at the back of the cabinet, behind the trash can and the cleaning bottles, for weeks before anybody notices."

**What improved on iter-19:**
- **The reveal is held cleanly** ("Something left in the pan..."), and the promise is paid by the last numbered item, not an add-on.
- **The non-danger call is gone.** "if you end up having somebody out to look at it, tell them exactly what's down there" is a fact, not a call.
- **The disposal gets the hex-key reset** (iter-19 fix), and the slow sink gets a trap clean-out.
- **There is no kit-list run-back.** This is the cleanest ending of the four.

**Failures:**
- **(g) Beat 2 frames a prevention sheet as a clog fix.** "Next time a drain slows, start with my Never-Clog Routine Cheat Sheet."
  - When a drain slows, the sheet for it is 01 (Unclog Any Drain: "Try these in order").
  - Sheet 02's own stop line says the reverse: "Stop and call a pro if: a drain slows down again within weeks of clearing it".
  - The wording is the persona page's example for Sheet 01 ("Next time a drain slows on you, you can start with my Unclog Any Drain Cheat Sheet."), with the sheet name swapped.
  - A prevention sheet needs a prevention frame ("To keep every drain in the house from getting there...").
- **(g) The placement is early, and it follows the item that matches the other sheet.**
  - At 31%, six of the eight items are still to come.
  - Number two is the jug against the snake. That is exactly where Sheet 01 picks up (stopper, hot water, plunge, stick, trap, snake), not Sheet 02.
  - Beat 3 ("the whole routine, daily to yearly") is true to the sheet but broad: a summary, not one specific thing.
  - The writer explains the squeeze in the notes: the item the sheet goes furthest beyond (number seven, wipes) ends past the 85% limit.
- **(j) The video's monthly routine is not the sheet's.**
  - Script, number eight: "Now, there is something that does belong down a drain, and it's cheap. Washing soda. It's a different box from baking soda ... Once a month, dissolve half a cup of it in a pitcher of the hottest tap water".
  - Script, number two: "pour an enzyme drain treatment down once a month."
  - Sheet 02, Monthly: "Pour 1/2 cup baking soda, then 1 cup white vinegar, into each slow drain. Wait 15 to 30 minutes; flush with hot tap water. Or use an enzyme drain cleaner overnight".
  - The viewer gets two monthly treatments from the video and a third, different one from the sheet. "It's a different box from baking soda" reads as a correction of the very step the sheet gives. Washing soda is on Sheet 04 ("Grease and soap film"), but not as drain upkeep on any sheet.
  - The brief gave washing soda. The writer softened it and flagged it.
- **(j), minor.** "put it back on hand-tight" (the trap). Sheet 01 says "refit hand-tight plus a quarter turn".
- **(a) There is still no failed try in the hook.** The page's "what people pour, buy or try first" would be the jug or the kettle, and neither is in the opening (iter-19's fix 2).
- **(d) Four signature asides again** ("Between you and me", "And now here's the thing", "I'll tell you", "here's the part people skip"), plus "To my mind". This is the same list-ticking as iter-19.
- **Tonight's thing is from number one** (the bacon fat), not the last item. It is at least said as tonight now.
- **The count sentence is awkward:** "there are eight things I'm going to give you that should never go down your drains". He is giving you things that should never go down. This is the operator's example shape ("there are 9 ... i am going to show you"), forced onto a never-list.

**For the VA before recording:** reword CTA beat 2 to a prevention frame. The washing-soda routine against the sheet's baking-soda step needs an operator decision.

---

### Werner Finkbeiner: "Why Your Sink Stopper Gets Stuck: The $5 Grease Every German Plumber Carries" (3,182 words, 17.6 min). Sheet 01.

**The hook, in full:**
> The stopper in your bathroom sink is not stuck because it is old. It is stuck because of what is on its stem, a few inches below where anyone ever looks.
>
> You push the rod behind the faucet, and the stopper stays down. You pull it, and it stays up. You clean around the top, it behaves for a month, and then it sticks again. And the visit to look at it costs more, just to walk in the door, than every part in that drain put together.
>
> There are nine things I am going to give you, the causes and then the cure. The ninth is the one that keeps this stopper from ever catching you out again. Grease will not mend a stem that has cracked through, or a pivot ball worn flat. Those need a new part, and the part is cheap.

**The CTA, in full** (70-71%, after number six, the lift-rod repair, in markers):
```
===START CTA(Cheat Sheet)===
That is the stopper free.
Next time a sink drains slow anyway, start with my Unclog Any Drain Cheat Sheet.
It lists what to try, in order, right down to the trap.
It is free to download, and it is the top link in the description.
===END CTA===
```

**The subscribe line** (49%, the end of number five, straight after the loop line):
> If this has already saved you one visit, subscribing is the best way to keep these coming.

**The outro:**
> So here is one small thing for tonight. Before bed, lift the stopper out of your bathroom sink and look at the stem. That is all. Just look.
>
> Tell me in the comments, when you pulled yours out, was it hair or the white crust? I read every one.

**Best lines:**
- "The pipe is fine. The pipe was never the problem."
- "All from a nut that wanted two fingers and got a wrench."
- "Same stopper, same water, same physics. One house waits for the problem. The other spends five dollars and rarely meets it."
- "The house always complains first, in a drag, a soft click or a damp nut, and the check catches it while it is still only a complaint."

**The CTA is right in form:**
- The markers are correct and hold all four beats and nothing else.
- Beat 3 is on the sheet ("Try these in order", step 5 the P-trap), and the video covers only steps 1 and 4.
- "Next time a sink drains slow anyway" is a natural bridge from the hair item.

**The sheet pick is defensible.** Sheet 01, step 1: "Clean the stopper or strainer ... Hair wrapped around the stopper is the most common bathroom cause." By the priority order, 01 beats 06 and 02. No sheet names stoppers in its "Use for" line, though, so it is a judgement call (section 4).

**Failures:**
- **(j) and safety: the repair opens a drain the chosen sheet says not to open.**
  - Script, number six: "Has anyone in the house poured a chemical drain cleaner down this sink this week? If so, the water sitting in that pipe is not just water. Gloves on and goggles on before the nut comes off, and nothing else goes down that drain after it".
  - Sheet 01, "Before you start": "Already poured in a chemical drain cleaner? Don't plunge, snake or open the trap: it can splash into your eyes and onto your skin. Tell the plumber what you used."
  - The pivot nut is on the tailpiece, and the script itself says "a little water comes out when that nut comes off". Taking it off with cleaner standing in the pipe is opening the drain.
  - The brief's safety line said this. The writer's notes say Sheet 01's warning "fits the brief's safety line". It does not.
- **(a) The hook's limit line survives (iter-19 fix 1).** The writer cut "One honest word first" but kept: "Grease will not mend a stem that has cracked through, or a pivot ball worn flat. Those need a new part, and the part is cheap."
  - It still sits straight after the promise and deflates it.
  - Number eight says it all again.
  - Its source is the brief's "Honest limit, early".
- **(a) The count still counts causes.** "There are nine things I am going to give you, the causes and then the cure." Four of the nine are causes. This is better than "nine numbered things", but it is still the table of contents the operator objected to. The first hands-on step is now earlier: number one has the lift-and-look check at about 1.5 minutes, an improvement.
- **(b) The loop after the reveal is still late (iter-19 fix 2).** The grease is named at "Silicone plumber's grease. A small tube". The loop ("There are four more things I am going to show you with that tube in your hand.") comes about 310 words later, after the store-shelf trap, the German habit and the tenure line.
- **(h) The ending regressed: a run-back.** iter-19's Werner ending was the one clean one. This one adds:
  > "Think about where this started. A stopper that would not move, a visit at the door, and a bill for somebody to pull out a rope of hair. Now it is a tube in the drawer, a towel on the cabinet floor, and five minutes once a year. The tube will sit in that drawer for years. The visit never needed to happen."

  It is the brief's "payoff" ("the visit he didn't need; the tube in the drawer") written out as a recap.
- **(i) The subscribe line claims a saving before any has been made.** "If this has already saved you one visit" comes at 49%, after four causes and the product name, but before either repair (number six at 50%, number seven at 73%). It is also almost word for word Vintage's line.
- **(i) and (b) The subscribe line is stacked on the loop.** The loop "The last of them turns this from a repair into something you never have to think about again." is followed at once by the subscribe ask, which takes the momentum out of the loop.
- **(c) The CTA splits the two repairs, the same place iter-19's book block did,** between number six (lift rod) and number seven (push button). Here it is justified, since six is the main fix working, but the pair still reads as broken.
- **(j), soft.** "Once a year, lift each stopper out. Wipe the stem." Sheet 02 says "Every 3 months: Pull out and clean the bathroom sink stoppers." It is not this video's sheet, but a viewer with both sheets gets two intervals. The writer noticed and gave it as one reason not to pick 02.
- **The citric-acid soak** has "Use as much as the bag says for descaling." That correctly avoids an invented dose, but Sheet 06 has one ("About 2 tbsp in 2 cups warm water") that the library could let the writer use.

**For the VA before recording:**
- Fix the chemical-cleaner step: if cleaner went in this week, leave the nut alone.
- Change "already saved you one visit" (or move the line after number six).

---

## 3. Across all four

### What P24 changed
- **The CTA is now one clean, 15-second beat in the right part of every script, and the book is gone from all four.**
  - The published videos pitched the book twice with a QR code: Roger's cost 37% of viewers still watching (iter-19).
  - Here every CTA is 41 to 47 words, said once, with no teaser, reminder, website, email list or QR code.
  - Every closing line is word for word, with "It is ... it is" on Mark and Werner.
  - In two scripts (Roger, Werner) the CTA grows from the paragraph before it. Roger's flapper paragraph to the dye test is the pattern to copy.
- **Beat 3 is on the sheet and new in all four.** No CTA promises anything the sheet does not hold:
  - Roger: the food-colouring test
  - Mark: the test strips and the 7 grains-per-gallon number
  - Vintage: the daily-to-yearly routine
  - Werner: the order down to the trap
- **The sheet picks follow the priority rule in all four,** and two are the pack's own examples (Roger 03, Vintage 02).
- **The subscribe line is once, in the 40-60% window, never next to the CTA, in all four,** and each is one sentence. None asks for a bell, like or share.
- **The outro is short in all four** (45 to 74 words, 2 to 3%), always tonight's thing, the comment ask and "I read every one."
- **Length came off the floor.**

  | | Floor | i19 | i22 | i22 above floor |
  |---|---|---|---|---|
  | Roger | 2,380 | 2,483 | 2,680 | +12.6% |
  | Mark | 2,534 | 2,552 | 3,039 | +19.9% |
  | Vintage | 2,660 | 2,678 | 3,204 | +20.5% |
  | Werner | 2,534 | 2,642 | 3,182 | +25.6% |

  The added words are mostly real DIY content: Vintage's trap clean-out, hex-key reset and joint check, Mark's finish and stone cautions, Roger's hissing flapper. They are not filler. None reaches 18 minutes, and that is right for these briefs.

### The new failure mode: consistency between the script and the sheets
P24 adds a second fact source (the sheet) next to the brief, and in three of the four scripts the two disagree:

| Script | The script says | The sheet says |
|---|---|---|
| Mark (own sheet, 06) | "Two tablespoons of citric acid to every cup of hot tap water." | "About 2 tbsp in 2 cups warm water." |
| Vintage (own sheet, 02) | "Washing soda. It's a different box from baking soda ... Once a month, dissolve half a cup" | "Monthly: Pour 1/2 cup baking soda, then 1 cup white vinegar ... Or use an enzyme drain cleaner" |
| Werner (own sheet, 01) | "Gloves on and goggles on before the nut comes off" (chemical cleaner in the drain) | "Don't plunge, snake or open the trap" |
| Werner (Sheet 02) | "Once a year, lift each stopper out." | "Every 3 months: Pull out and clean the bathroom sink stoppers." |

**All four come from the briefs,** which were written before the sheets existed. The writers saw three of the four and resolved them by "the brief wins on facts". Werner's own sheet conflict went unseen ("fits the brief's safety line"). No writer used the NOT READY stop that Step 2.5 prescribes. Roger is the only script with no sheet conflict.

### What is turning into a template
- **CTA beat 1 copies the pack's example.** The pack's example is "That's the clog gone." Three of four follow it:
  - "That's the ring gone."
  - "That is the scale gone."
  - "That is the stopper free."

  Only Vintage varies ("That jug can stay on the shelf.").
- **CTA beat 2 copies it too.** The pack's example is "you can start with my Unclog Any Drain Cheat Sheet". All four use "start with my [X] Cheat Sheet", three after "Next time". Vintage carried the example's frame onto a sheet it does not fit.
- **Beat 3 on Werner echoes the pack's example** ("It's got the exact order I try things in" becomes "It lists what to try, in order").
- **The subscribe lines are the pack's list, in two pairs.**
  - Roger: "If you'd like more fixes like this one, consider subscribing." Mark: "If you would like more fixes like this one, please consider subscribing." This is list line 3 on both.
  - Vintage: "If this has already saved you a service call, subscribing is the best way to keep these coming." Werner: "If this has already saved you one visit, subscribing is the best way to keep these coming." This is list lines 4 and 2 spliced, the same splice on both.

  A viewer who watches two of these channels will hear the same line. The pack says "Use one of these, or a close variation", and the writers took the first half literally.
- **The count sentence is the operator's example, word for word, on all four:**
  - "There are five mistakes I'm going to walk you through, and the fifth one..."
  - "There are four fixes I am going to give you..."
  - "So there are eight things I'm going to give you..."
  - "There are nine things I am going to give you..."

  The pages quote the operator ("there are 9 fixes/methods/xyz i am going to show you today and the ninth"). The writers are reproducing the quote rather than its intent.
- **The comment ask opens on "Tell me in the comments" in all four** (Vintage "So tell me...").
- **Tonight's thing comes from item one in all four** (Roger the splash test, Mark the fingernail, Vintage the bacon fat, Werner the lift-and-look). Each is the brief's own line. None comes out of the last tip.
- **A recap or tally sits just before the outro in three of four** (Roger "So match the fix", Mark "Put the three together", Werner "Think about where this started"). check.py counts it as part of the last tip, so the outro reads as 2 to 3%.

### Rules the writers misread, or that read two ways
1. **"The brief wins on facts" against "The script never contradicts the sheet."** The pages say the first and the pack says the second, with NOT READY as the remedy. Mark read a dose difference as "not a contradiction". Vintage softened the clash in wording. Werner missed it. The rule never says that a dose, ratio, frequency or method that differs counts as a contradiction.
2. **CTA beat 2's "next time" read as a fixed frame.** It works for fix sheets (01, 03, 07). For a prevention or routine sheet (02), "Next time a drain slows" points the viewer at the wrong job.
3. **"After the main value" in a list whose sheet covers the whole list.** For a never-list with Sheet 02, "right after the tip the sheet goes furthest beyond" pointed Vintage to number seven, past 85%. The writer fell back to number two (31%), which matches Sheet 01 better than 02.
4. **The subscribe examples read as lines to use, not shapes.** "If this has already saved you..." was used before anything had been saved (Werner).
5. **"Tonight's one thing ... the last tip" against the brief's tonight line.** All four took the brief's tonight line (item one). The pages say "the last tip, with one small thing to do tonight", but the briefs win on "facts", and the writers counted the tonight line as one.

---

## 4. Library fixes suggested, with evidence

These are for the main session or the operator. Anything that touches a locked decision or the operator's sheet file goes to `PROPOSALS.md`. None is made here.

### `plumbing-scripts/SKILL.md` and the four persona pages
1. **Define "contradicts the sheet" and say who wins.** Suggested wording for Step 2.5: "A contradiction is any dose, ratio, time, frequency, method or safety step that differs from the sheet's for the same job. Where the sheet gives a figure, use the sheet's figure. Where the brief gives a different one, write `NOT READY` naming both, or use the sheet's and say so in the notes." Add to each page's rule 7: "The brief wins on facts, except where the chosen sheet states the same fact: then the sheet wins." Evidence: Mark's citric-acid dose; Vintage's monthly washing soda; Werner's chemical-cleaner nut.
2. **Beat 2 by sheet type.** Fix sheets (00, 01, 03, 07): "Next time [the problem] happens...". Routine and prevention sheets (02, 06's prevention half): "To keep [it] from coming back..." or "To keep every drain running clear...". The comparison sheet (04): "Before you reach for the next bottle...". Give one example for each type, and say the example's words are never used. Evidence: Vintage's "Next time a drain slows, start with my Never-Clog Routine Cheat Sheet."
3. **Vary the CTA examples and ban their words.** Give two or three beat-1 and beat-2 examples, and add "never these words". Evidence: "That's the ring gone", "That is the scale gone", "That is the stopper free" against the example "That's the clog gone"; and "start with my" in all four.
4. **Turn the subscribe list into shapes, not lines.** Say: "Write it fresh in the channel's voice; never a list line word for word; 'already saved you' only after a fix has been delivered." Evidence: two pairs of near-identical lines across four channels, and Werner's "already saved you one visit" before either repair.
5. **The count: give the operator's intent, not his sentence.** Suggested wording: "Name how many tips and what they are, in your own words. Never 'There are N things I am going to give you'." Evidence: all four count sentences follow the quote word for word. Vintage's reads wrong ("eight things I'm going to give you that should never go down").
6. **Chemical cleaner in the drain: nothing added and nothing opened.** The page's safety line is "a drain with chemical cleaner in it gets nothing added, plunging included". Add: "and nothing opened (no trap, slip nut or pivot nut)", to match Sheet 01. Evidence: Werner's number six.
7. **CTA placement in a list whose sheet covers the whole list:** "after the item the sheet goes furthest beyond, within 25% to 85%; if that item is past 85%, the last item before 85% that the sheet goes beyond". Evidence: Vintage at 31%, after the jug item that matches Sheet 01.
8. **Repeat iter-19's page fixes, which these briefs undid** (iter-19 section 4, items 1, 3, 4, 5, 6, 8, 9):
   - "the brief wins on facts, never on the opening, order, calls, CTA or ending"
   - tonight's thing grows out of the last tip
   - the loop after a reveal comes in the next sentence
   - the count counts actions
   - the feeling table is never said aloud
   - Mark: American English ("go buy", not "go and buy")

   Evidence: every one recurs here (Werner's limit line and late loop, Mark's table line and "go and", tonight's thing from item one in all four).

### The sheet priority and `cheat-sheets.md` (the operator's file: proposals only)
9. **The priority rule worked in all four.** Two edge cases should go to the operator:
   - **Mark: 06 against 04.** 06 covers two of the four fixes. 04 covers all three powders and the never-mix rules, and its "Use for" line fits "comparisons of household cleaners ... not about one specific fixture". The order gives 06. Ask whether a multi-product title should take 04.
   - **Werner: stoppers are in no "Use for" line.** 01 says "the fix, not prevention", and 02's routine names the stoppers. Ask whether to add "stuck or slow sink stoppers" to 01's "Use for" line.
10. **Ask the operator to align the sheets and briefs on two figures:**
    - the citric-acid ratio (Sheet 06: 2 tbsp in 2 cups; Mark's brief: 2 tbsp per cup)
    - stopper cleaning (Sheet 02: every 3 months; Werner's brief: grease once a year)

    Whichever is right, the brief and sheet should say the same thing.

### `check.py`
11. **Flag a recap or tally before the outro** (still open from iter-19, check.py fix 3). Today's recap pattern catches only "to recap", "to sum up" and "in summary". Flag these phrases in the last two paragraphs before tonight's line: "match the fix", "put the three together", "think about where this started", "together come to", "every one of these". All three recaps here passed.
12. **Report a subscribe line that copies a pack example** as INFO (over 80% of its words from one list line, or two list lines spliced). Warn on "already saved you" before the first repair or fix item. Evidence: Roger and Mark; Vintage and Werner.
13. **Compare figures against the chosen sheet.** For each product the sheet doses (citric acid, baking soda, vinegar, flange-plunger strokes, 120°F, intervals like "every 3 months"), list the script's figure next to the sheet's as INFO, and WARN when they differ. Evidence: Mark's dose passed.
14. **Flag a chemical-cleaner line followed by an opening step.** If "chemical (drain) cleaner" appears within about 80 words of "nut comes off", "take the trap off" or "slip nut", WARN, citing Sheet 01's "Don't plunge, snake or open the trap". Evidence: Werner.
15. **Fix the count detector.** It reported Mark's count as "three cheap powders"; the count is "four fixes". Prefer the "There are N [noun] I am going to" sentence. (iter-19 had the same bug on Vintage.)
16. **Warn on "go and [verb]" for the American channels** (iter-19 fix 8, still open). Evidence: Mark's "go and buy".
17. **CTA beat 2 and the sheet type:** INFO when beat 2 says "Next time [a drain slows / it clogs]" and the sheet is 02 or 04. Evidence: Vintage.

### The briefs
18. **Refresh all four briefs for P22 and P24 before the next run.** They are iter-19's with only the book removed, so every brief-driven iter-19 fault came back:

    | Brief line | What it became |
    |---|---|
    | Werner: "Honest limit, early" | the hook's limit line |
    | Werner: "The payoff: the visit he didn't need; the tube in the drawer" | the "Think about where this started" run-back |
    | Roger: "Where it ends: match the fix to the problem" | the "So match the fix" recap |
    | Mark: "A closing tally may add..." | "Put the three together" |
    | Mark: borax grout "let it sit a while" (no time) | the thin payoff, again |
    | all four: "One small thing tonight" from item one | tonight's thing from item one, in all four |

    Also:
    - Check each brief against the sheet that will likely be picked, before it goes to a writer (Mark's ratio, Vintage's washing soda, Werner's chemical-cleaner line and yearly interval).
    - Give Mark's grout soak a real time, or drop the tile-bill promise.

### `tools/verify_output.py`
19. **Still open from iter-19:** time at the channel's speed (it still says "item one at word 162, about 65 seconds at 150"). Also, count only the script, not the header, description and pinned comment (its word counts are 95 to 123 words over check.py's).
