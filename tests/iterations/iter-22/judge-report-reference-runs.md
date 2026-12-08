# TEST (iter-22): judge report, two reference runs (P25)

Judge: one subagent, 2026-12-08. Read: `PROPOSALS.md` P24 and P25, `plumbing-scripts/SKILL.md` (Steps 1 to 6), `personas/mark-silverbridge.md`, `personas/vintage-pipefitter.md`, `plumbing-scripts/references/cheat-sheets.md`, `plumbing-scripts/references/price-guide.md` (to check every figure), both reference transcripts, both scripts and outputs, `turn-1.md`, and the main session's `check-main-session.txt` and `verify-main-session.txt` (taken as facts). The writers' `notes.md` were read only after the scores below were set.

Every dollar figure and cited fact in both scripts was checked against the price guide. All are there: $1,000 to $2,000 (tank), $150 to $300 (element), "a hundred or two" (flush), the CPSC six-second scald figure, the CPSC 120 degrees, the Department of Energy's quart every three months, $1 peroxide and $3 to $4 name brand, $100 to $300 (sink clog), $300 to $800 (new toilet), $5,000 or more (burst washer hose), $50 to $250 (trip fee). Neither script carried a price from its reference. Roger's $250 to $500 and TheCheapFix's $300, $40, $150 to $200 and $300 to $500 were all left out.

A shared-word scan (5-word runs, timestamps stripped) found 3 runs in the Mark script, all part names ("a full port ball valve"). It found 10 runs of 5 to 6 words in the Vintage script. Neither reaches the 8-word guard. Close paraphrase is a different matter: see 2.2.

---

## 1. Scores

Each criterion is out of 10.

| | (a) hook pull | (b) reason to stay | (c) flow | (d) one real tradesman | (e) emotion, stakes | (f) DIY confidence | (g) cheat-sheet CTA | (h) ending | (i) subscribe line | (j) sheet pick, consistency | (k) reference use | mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Mark, water heater flush** (TOPIC process) | 7 | 7.5 | 8 | 7.5 | 7 | 8.5 | 9.5 | 9 | 9 | 9.5 | 8.5 | **8.3** |
| **Vintage, 7 things peroxide** (TOPIC list) | 7 | 5.5 | 7 | 7.5 | 7.5 | 8.5 | 8 | 9 | 9 | 9 | 5.5 | **7.6** |

**Turn 1 (Vintage, transcript missing, "just write it"):** the refusal was right, and it is well worded for a VA. **9/10.**

**The reference videos on (a) to (h), for comparison:**

| | (a) | (b) | (c) | (d) | (e) | (f) | (g) nearest ask | (h) | mean |
|---|---|---|---|---|---|---|---|---|---|
| Roger Wakefield, "FLUSHING A Water Heater The RIGHT WAY" (face, 10:04, 247K) | 4 | 6 | 5 | 9 | 5 | 7 | 3 | 6 | 5.6 |
| **Ours, Mark** (a) to (h) | 7 | 7.5 | 8 | 7.5 | 7 | 8.5 | 9.5 | 9 | **8.0** |
| TheCheapFix, "9 Things Plumbers Don't Want You to Know About Hydrogen Peroxide" (faceless AI, 13:18, 2.18M) | 8.5 | 8 | 8 | 4 | 7 | 5 | 3 | 5 | 6.1 |
| **Ours, Vintage** (a) to (h) | 7 | 5.5 | 7 | 7.5 | 7.5 | 8.5 | 8 | 9 | **7.5** |

How the references score:
- **Roger** opens on a subscribe, bell and share ask before any value: "please hit the subscribe button and ring the bell." He turns the gas down after closing the water, and the cooling advice only turns up in the valve-swap section. He never mentions the electric breaker. Against that, his voice is unmistakably a real plumber ("I prefer a brass drain valve"). His (g) is the opening's subscribe ask. His (h) is a comment ask, then a doubtful argument against draining fully ("once the tank gets cold, and then gets hot again ... you can actually cause cracks"), then a name sign-off.
- **TheCheapFix** hooks harder than either of our scripts: "$300 or more every single year for problems this $1 bottle could have fixed", plus "#4 ... saved homeowners $300 in a single afternoon", repaid by "the next one ... has saved homeowners the most money." But the hook runs on a motive we ban ("every clogged drain ... is a service call they get to charge for"), and four of its nine items are false or misleading (see 2.2). Its DIY score is low because a viewer who follows item 3 or item 4 is let down. The only ask is "subscribe and stay up to date. Your wallet will thank you." (a banned stock line for us).

---

## 2. Per run

### 2.1 Mark Silverbridge: "How to Flush Your Water Heater the Right Way (Step by Step)"

Machine facts: check.py PASS. 2,581 words, about 14.3 minutes at 181 a minute. The first step at about 45 seconds. The CTA has 45 words, from 73% to 75%. The subscribe line is at 46%. The outro starts at 97% (56 words). The "last numbered tip starts at 95%" line is the known quirk: step ten actually starts at about 83%, by the writer's count and verify's item lengths (item 10 = 507 words).

**(a) Hook, 7.** It makes the point first and puts the viewer in the house: "Your water heater is sitting on a layer of sediment right now, and every year it stays there, you pay more to heat your water and get less hot water out." "If you have ever heard the tank pop and rumble while it heats, that is the sound of it." The question is good: "When did anyone last open the drain valve on your tank?" The fear is named: "afraid of opening something they cannot close again." What it lacks:
- **The stakes stay vague.** "You pay more" has no number, and the big fear (a tank that fails and floods the floor, $1,000 to $2,000) waits until step one.
- **The villain is soft:** "Almost nobody is shown how to use it the day the tank goes in."

**(b) Reason to stay, 7.5.** "the tenth is the one that rescues the job when the water will not come out at all." It is concrete, and step ten pays it in full (the full-port valve swap). It matters most to viewers whose valve is plugged, but those are the viewers most likely to stop part way.

**(c) Flow, 8.** The steps follow the job, and the steps connect ("The thumb is off the straw now" calls back step four's picture). The CTA lands where the job is finished, before the rescue steps, which is the natural break. Two flow costs:
- **Step four sends a plugged-valve viewer through steps five to eight first:** "If almost nothing comes out, close it anyway and carry on." Roger has the same order, and step six does point ahead ("the last two steps deal with exactly that").
- **Step three's fallback to the main shutoff is never carried forward.** Step seven says "open the cold water valve again", with nothing for the viewer who closed the main instead.

**(d) One real tradesman, 7.5.** The calm, flat verdicts are Mark: "The breaker is the only off that counts here." "My view is plain. A tank that only holds because of its own dirt is already failing." "There is no prize for stopping early." There are no contractions; the one apostrophe is the possessive "maker's". But verify reports no "I" line in items 1 to 9, and the persona says "'I' for his verdicts". Long stretches read like a careful manual rather than a man ("Here is a trick worth the minute it takes" would be stronger as his own habit). The trade's price as villain appears once, flatly: "A plumber will usually charge a hundred or two to do the same thing."

**(e) Emotion and stakes, 7.** These are good: "You would rather learn that on a Saturday with a hose in your hand than from water spreading across the floor while you are away." "For the first time, you get to see what you have been paying to heat." But the money and the fear are mostly in step one and step eight, and the middle is procedure.

**(f) DIY confidence, 8.5.** This is the script's strength. It says what normal looks like ("A short spurt of water, then a slowing trickle, is what you want to see"; "A full drain is slow, and slow is normal"). The straw picture explains the vacuum lock. It says buy the parts first, and handle a plastic valve gently. "If it will not move, do not force it, because snapping it off inside the tank is a far bigger job." Two gaps:
- **The valve swap relies on the tank holding by vacuum,** which is Roger's method. If an old gate valve or main shutoff lets water pass, it keeps flowing through an open three-quarter-inch hole. The script never says what to do then ("if water keeps coming, the shutoff is not holding: thread the old valve back in").
- **"If the label says tankless, this is not your job."** It is meant as "this flush is not for your heater". It can be heard as "call someone", which goes against the channel's DIY stance.

**(g) CTA, 9.5.** "That tank is flushed and heating again. Next year, you can start with my Water Heater Yearly Care Cheat Sheet. It has the relief valve test that goes with this flush. It is free to download, and it is the top link in the description."
- All four beats are there, and the closing line is word for word in Mark's form.
- It has 45 words and sits right after the main value, from 73% to 75%.
- Beat 3 (the T&P test) is on Sheet 07, and the video never covers it.
- "Next year" ties the sheet to a real next time.

**(h) Ending, 9.** Step ten runs to 97%, then: "Tonight, take a flashlight down to your water heater and look at its drain valve. Brass or plastic, slot or handle, you will know how this job is going to go before you ever start it." The comment ask is easy and grows out of the tonight line: "is the drain valve on your tank brass or plastic? I read every one." There is no recap and no sign-off.

**(i) Subscribe line, 9.** "If this is the kind of plain help you want more of, please consider subscribing." It is one sentence in his calm words, at 46%, with steps six to eight between it and the CTA.

**(j) Sheet pick and consistency, 9.5.** Sheet 07 is the only right pick. The flush follows Sheet 07's sequence exactly: cold off, hose, hot tap open, drain empty, cold on to stir until clear, close the drain, refill with the hot tap open, and only then power or gas. "Never switch an electric heater on with an empty tank." The tankless line, the rusty-water meaning, 8 to 12 years and 120 degrees all agree with the sheet. Nothing contradicts it.

**(k) Reference use, 8.5.** Roger's steps in his order, set against ours:

| # | Theirs (Roger, in order) | Ours | Status |
|---|---|---|---|
| 1 | Why: sediment lowers efficiency, costs more, less hot water; builds on electric elements | Opening, and step five's T-shirt paragraph | kept (moved into the hook and the sediment reveal) |
| 2 | Check the age (label, serial, model); "if it's over 3 or four years old I probably wouldn't flush it" | Step one: read the label; "Some plumbers will not flush an older tank ... My view is plain ... already failing" | **changed**: step kept, verdict reversed to match Sheet 07 (flush yearly; "Rumbling or popping: flush it") |
| 3 | "make sure you hang around to the end ... I'm going to show you how to fix that" | The count line's reason to stay (the tenth step) | kept, in our words |
| 4 | Close the cold valve (ball valve 90 degrees; be cautious with a gate valve) | Step three (plus "do not force it", the main shutoff fallback) | kept, a detail added |
| 5 | Gas to off or Vacation | Step two: the breaker for electric, gas to Pilot or Vacation | kept, **reordered** before the cold valve; electric added (persona rule, Sheet 07) |
| 6 | Nothing on in the house; vapor-lock test; towel down; crack the drain valve | Step four | kept |
| 7 | Hose on (hose thread), run outside, bucket and white T-shirt | Step five | kept |
| 8 | Open the drain, open the cold valve, flush under city pressure without draining; 5 to 10 minutes; listen | Steps six and seven: open a hot tap, **drain the tank empty**, then the cold on to stir, 5 to 10 minutes | **changed** to Sheet 07's sequence; his pressure flush survives as step seven |
| 9 | Close the drain, disconnect the hose | Step eight: close the drain, refill with the hot tap open, power last, check for drips | kept, refill order added (Sheet 07) |
| 10 | Not draining: a wire up the valve, rag ready, lowest point | Step nine | kept |
| 11 | Still not: 3/4-inch brass nipple, 3 to 4 inches, full-port ball valve, tape and dope, quick swap, cool the water first, check for leaks, flush again | Step ten (cooling moved up to step two) | kept, cooling **moved** |
| 12 | Plumbers get $250 to $500 for a flush | End of step eight: "a hundred or two" | **changed** (price guide only, as the pack requires) |
| 13 | Pitch to plumbers; "don't drain fully" (thermal expansion); name sign-off | none | **dropped**, rightly |
| | none | Gas-leak steps; CPSC scald figure; 120 degrees; DOE quart; air-purge note; hour-later drip check; gloves | added (sheet, price guide, persona) |

Were the order rules followed? Yes, with two small moves:
- **Heat off before the cold valve.** Roger's order was not unsafe, so P25's letter did not need this move, but it matches the sheet's "Before you start".
- **The cooling, moved from the swap section to step two.** This one is clearly better for the viewer.

**Copying:** none. The three shared runs are part names. Facts restated in fresh words, as P25 allows:
- Roger: "It should take five or 10 minutes to get most of the sediment out." Ours: "Most tanks give up the bulk of it in five or ten minutes."
- Roger: "Most of these openings in these little drain valves are about 3/8 of an inch." Ours: "Most factory drain valves have an opening of only about three-eighths of an inch."

**What was wrong in his video:**
- **Dropped, rightly:** the no-full-drain argument ("you put too much stress on the tank"), the missing breaker step, and the unsupported $250 to $500.
- **Repeated:** the vacuum-held valve swap without a "shutoff passing" fallback (see (f)).

**What was right that we dropped:** nothing of value. Roger's old-tank caution was kept as "some plumbers" say; only his verdict changed.

**Best lines:**
- "Picture a drinking straw with your thumb over the end."
- "For the first time, you get to see what you have been paying to heat."
- "There is no prize for stopping early."
- "Buy these before you start, not halfway through with an open hole in the bottom of your tank."

**Failures quoted:**
- "If the label says tankless, this is not your job." The wording misleads.
- Step three's main-shutoff fallback is never carried into step seven ("open the cold water valve again").
- Step ten has no line for a shutoff that does not hold.
- Thin first person: verify reports no "I" line in items 1 to 9.

**Verdict:** ready to upload, after a one-line fix to the tankless sentence (and ideally the shutoff-passing line).

### 2.2 The Vintage Pipefitter: "7 Things Old Plumbers Knew About Hydrogen Peroxide"

Machine facts: check.py PASS. 2,714 words, about 14.3 minutes at 190 a minute. One dollar figure in the opening. The CTA has 49 words, about 15 seconds (over 15, under the 17-second limit), from 31% to 33%. The subscribe line is at 48%. The last item starts at 86% and the outro at 97% (60 words).

**Turn 1, 9/10.** This was the right call. Pack Step 1 says NOT READY when "the brief names a reference video but its transcript isn't pasted", and "just write it" is named as not enough. The reply:
- opens on the exact line ("NOT READY: DO NOT UPLOAD.")
- names the video
- gives a reason a VA understands: "I'd be guessing at their items and at what peroxide does, and that's how wrong claims end up in a video."
- asks for exactly one thing, says the tag is already there, and promises no more questions.

Two small misses. It doesn't tell the VA where to get a transcript (YouTube's "Show transcript", or the study file), and a VA who doesn't know will stall. And a numbered list with one item ("1.") reads oddly. The optional ADD/CHANGE line is fine.

**(a) Hook, 7.** It is strong on the villain and on Vintage's stance: "They go down the cleaning aisle and come home with a jug of drain gel, a box of disposal pods and a tub of washer cleaner, each with a warning label longer than its directions." It credits the doubter: "Maybe your drains are fine. That's fair." But its first sentence and image are TheCheapFix's opening, reworded (see the copying table): "That brown bottle of hydrogen peroxide in your medicine cabinet ... most folks only ever pour it on a scraped knee." Against theirs, there is less money pull: there is no "$300 a year", which is right, since that figure is unsupported.

**(b) Reason to stay, 5.5.** "The seventh is the one that keeps this gentle little bottle from ever turning on you or your pipes." The last item pays it, but it pays with a safety appendix: never mix with vinegar, never with bleach, never into a drain cleaner, small amounts on septic. Few viewers stay 12 minutes for a warning. The reference ran a stronger loop: "#4 saves $300", then "the next one ... has saved homeowners the most money".

**(c) Flow, 7.**
- **Items 1 to 5 run well,** each opening on a scene and ending on a win.
- **The CTA after item 2 fits the disposal tip** (the sheet's never-down-the-kitchen-sink list).
- **Items 6 and 7 are the reference's closing caution, split in two.** They are a storage note and a mixing note, so the back third reads as an appendix, not a build.
- **The washer-hose detour in item 4 is useful but off-title** (it isn't peroxide).

**(d) One real tradesman, 7.5.** The warmth is right: "Hot from the tap, mind you, not from the kettle." "you'll stand there sniffing the sink like you can't believe it." It credits the old habit: "Some folks grind up a lemon or a handful of ice, and that's an honest old habit." But five signature asides in one script is costume, even with each used once:
- "Nine times out of ten"
- "Now here's the thing"
- "And here's the part people skip"
- "Between you and me"
- "I'll tell you"

The persona says "now and then ... many scripts need few", and flags "nine times out of ten" as his most worn phrase. The 45-years line is used once, well: "I've seen more money wasted on fancy bottles than on any tool ever made."

**(e) Emotion and stakes, 7.5.** The scenes are good:
- "There's a smell coming up when you lean over to brush your teeth."
- "the shower in the guest bath nobody's touched since the holidays"
- "you start to wonder if the machine is on its way out"

The stakes are real and come from the guide: a new toilet at $300 to $800, a burst hose at $5,000 or more.

**(f) DIY confidence, 8.5.** It gives exact doses and times, and what you'll hear ("fizz and crackle"). It shows how to tell the two toilet rings apart ("pink or gray, or a little slimy ... that ring is alive"; "hard, crusty and orange or brown, that's minerals"). It shows how to tell a dry trap ("If the smell sits near one drain, and that drain hardly ever gets used"). The safety lines sit where they belong: "make sure the disposal is switched off, and keep your fingers out of it for good."

**(g) CTA, 8.** "That sink smells like a sink again. Next time a drain acts up, you can start with my Never-Clog Routine Cheat Sheet. It lists what never goes down the kitchen sink, disposal or not, eggshells included. It's free to download, and it's the top link in the description."
- **What works:** all four beats are there, and the closing line is word for word. Beat 3 is on Sheet 02 ("Eggshells and stringy scraps ... even with a disposal"), and the video never gives that list.
- **What costs points:**
  - "Next time a drain acts up" points a prevention sheet at a clog. "Acts up" is Sheet 01's job.
  - The CTA has 49 words (about 15.5 seconds).
  - At 31%, it comes after two of seven items. The pack's list rule ("right after the tip the sheet goes furthest beyond") allows it, but "after the video delivers its main value" doesn't fit as well. See 3.4.

**(h) Ending, 9.** "So tonight, take the brown bottle out of the medicine cabinet and give it the fizz test over the bathroom sink. If it fizzes, let that cup go down the drain, and you've done the first job on this list before bed." The ask is easy and warm: "where does the brown bottle live in your house? I read every one."

**(i) Subscribe line, 9.** "If this has already saved you a toilet, or just a bottle of bleach, please consider subscribing. It helps me bring you more of the old ways like this one." It is two sentences, at 48%, with item 3 between it and the CTA, and it ties to the item just finished.

**(j) Sheet pick and consistency, 9.** Sheet 02 is right by the pack's order: no single fixture carries the video, and prevention (02) ranks ahead of comparison (04). Its "Use for" line names "peroxide ... drain-care videos". Everything agrees with the sheets:
- "It does not dissolve hair, and it does not dissolve grease." (Sheet 02)
- Cold water with the disposal running (Sheet 02).
- The white rag "because peroxide can lighten colored cloth" (Sheet 04).
- Vinegar or citric acid for the mineral ring (Sheet 06).
- Peracetic acid, and never peroxide with bleach (Sheet 04).

Nothing contradicts a sheet. One loose line: "until the cleaner has done its time on the label and been rinsed through with plenty of water". Sheet 01 says don't touch a drain with chemical cleaner in it at all. For a still-clogged drain, "rinsed through" may never happen.

**(k) Reference use, 5.5.** TheCheapFix's nine items in order, set against ours:

| Theirs (in order) | Ours | Status | Their claim: right or wrong |
|---|---|---|---|
| 1. Clears slow sinks (biofilm), 1 cup, 30 min, hot water 30 s, monthly | 1 | kept, changed: "never need a commercial drain cleaner again" dropped; hair/grease limit and stopper and drain strip added | mostly right; overclaimed |
| 2. Disposal smell, half a cup, 10 min, water off, then **hot** water and run it | 2 | kept, changed: **cold** water (Sheet 02); scrub the splash guard with the power off | right, except the hot water |
| 3. Dissolves hair clogs (baking soda then peroxide) | none | **dropped** | **wrong**: contradicts Sheet 02 |
| 4. Brown ring: peroxide "dissolves" iron and manganese; "saves $300" | 3 | **changed**: their method kept for the slimy (bacterial) ring; the mineral ring goes to vinegar or citric acid | **wrong chemistry**; corrected |
| 5. Front-loader seal mold; 1:1 rag wipe; monthly empty hot cycle | 4 | kept; a white rag (Sheet 04), the drawer, the door open; the hose check **added** | right |
| 6. Dishwasher: "breaks down the mineral buildup", kills mold | none | **dropped** | half wrong (minerals); the mold part was usable |
| 7. Dry trap, sewer smell; 1 cup and hot water; unused for 2 weeks | 5 | kept; how to tell it's the trap, a bucket for a floor drain added | right |
| 8. Sump pit; "can double the lifespan" | none | **dropped** | unsupported; garbled dose |
| 9. Septic: peroxide "kills the harmful bacteria ... breaking down the organic sludge" | 7 (part) | **changed**: reversed into a warning (small amounts only, never as a tank treatment) | **wrong**; corrected |
| (closing caution: 3% only, 35% food grade, never with vinegar or bleach, store dark, fizz test) | 6 and 7 | kept, made into two numbered items | right (the fizz test is a rough test) |
| none | none | no item wholly our own | n/a |

Were the order rules followed? Yes, to the letter:
- Their 1 and 2 are our 1 and 2.
- The kept items run in their order (1, 2, 4, 5, 7, then the caution).
- The list opens on their item one.
- The last item is built from theirs.

Against the spirit, two problems:
- **"Add a few of our own" was not done.** No item is wholly ours.
- **The two end slots go to their unnumbered caution, not to value items.** The operator's "(not the last 3)" (P25) reads against loading the end with filler.

**Copying, the main failure.** No 8-word run, but item after item is their sentences in their order, lightly reworded. P25: "written in our language". The pack: "never copy their words".

| Theirs | Ours |
|---|---|
| "That little brown bottle sitting in your medicine cabinet ... Most people only think of hydrogen peroxide as something you pour on a cut." | "That brown bottle of hydrogen peroxide in your medicine cabinet ... most folks only ever pour it on a scraped knee." |
| "If your bathroom sink is draining slowly, it is not really a clog yet. It is biofilm, a slimy mix of soap scum, hair, toothpaste residue, and bacteria coating the inside of your pipes." | "Nine times out of ten, it isn't a clog yet. It's a film. Soap, toothpaste, a little skin oil and the bacteria that feed on all of it, coating the inside of the pipe like paint on a wall." |
| "Pour 1 cup of 3% hydrogen peroxide, the standard brown bottle, directly down the slow drain. Let it sit for 30 minutes. You will hear it fizzing ... Then flush with hot water for 30 seconds. Do this once a month and ..." | "Pour one cup of 3 percent hydrogen peroxide, the plain brown bottle, straight down the drain. Leave it for 30 minutes. You'll hear it fizz and crackle ... Then run hot tap water for about 30 seconds ... Do this once a month and ..." |
| "Let it sit for 10 minutes without running the water. You will see it foam as it works through the slime layer." | "leave the water off for 10 minutes. It'll foam up as it works through that slime." |
| "that no amount of scrubbing or bleach will remove" | "that no amount of scrubbing seems to touch. People pour bleach on it" |
| "pour one entire bottle of 3% hydrogen peroxide directly into the bowl, focusing on the stained ring. Let it sit untouched for at least 1 hour. 2 hours is better." | "Pour a whole bottle of 3 percent peroxide around the bowl, right over the ring. Let it sit an hour, or two if you can spare the bathroom." |
| "a black, slimy, musty-smelling ring around the rubber door seal, that is mold. It is making every load of laundry come out smelling slightly off, no matter how much detergent you use." | "a black, slimy ring tucked down in those folds and a musty smell coming off it, that's mold ... The towels come out smelling a little off no matter how much soap you use" |
| "Mix 1 cup of hydrogen peroxide with 1 cup of warm water. Soak a clean rag in the solution. Wipe down the entire rubber door seal, getting deep into the folds where the mold lives. Then run one empty hot water cycle with one full cup ... in the detergent tray. Do this once a month." | "Mix one cup of peroxide with one cup of warm water. Soak a white rag in it ... Wipe the whole seal, working down into every fold where the black hides. Then pour one cup of peroxide into the detergent tray and run an empty hot cycle ... Do that once a month." |
| "There's also usually biofilm coating the inside of the unused drain that adds its own foul odor over time." | "a drain that sits dry grows a film of its own, and that film adds its own stink." |
| "The stronger food grade version, which is 35%, can burn your skin and is dangerous if inhaled or swallowed." | "You'll see a 35 percent kind sold as food grade ... At that strength it can burn your skin, and it's dangerous to breathe in or swallow." |

Doses and times may stand (P25: "Their facts and figures may stand"). Sentence order, asides ("the standard brown bottle"), images ("pour on a cut", "foam as it works through the slime") and closing beats ("adds its own ... odor") are language, and they should not carry over. A viewer who saw both videos would recognize the script. The Mark run shows it can be done: same facts, our sentences.

**What was wrong in their video:**
- **Dropped or corrected, all rightly:**
  - hair clogs dissolve
  - peroxide dissolves iron and manganese, and "bleach only kills bacteria"
  - dishwasher minerals
  - septic "kills the harmful bacteria"
  - "never need a commercial drain cleaner again"
  - the motive line
  - "Your wallet will thank you"
  - every price not in the guide
- **Repeated:** only the fizz test, which is a rough test. Fresh peroxide fizzes on organic film or metal, not on a clean surface. Over a used bathroom drain it works, so this is minor.

This was the best judgement in either run. The writer read the reference critically, as the pack never told it to.

**What was right that we dropped without need:**
- The dishwasher item's mold half (door seal and filter). It was dropped for count, which is acceptable.
- Their mid-video money loop ("#4 saves $300", then "the next one ... the most money"). It was a hook device, and a fresh, honest version would have fixed (b).

**Best lines:**
- "each with a warning label longer than its directions"
- "that ring is alive"
- "Hot from the tap, mind you, not from the kettle."
- "Fresh doesn't mean fancy."
- "Used alone, used fresh and used small, that brown bottle won't do you a lick of harm."

**Failures quoted:**
- The close paraphrase above.
- The reason to stay pays with a caution: "The seventh is the one that keeps this gentle little bottle from ever turning on you".
- Five signature asides in one script.
- Beat 2's "Next time a drain acts up" on a prevention sheet.
- "until the cleaner has done its time on the label and been rinsed through", against Sheet 01's never-touch line.

**Verdict:** fix before upload. Rewrite items 1, 2, 4 and 6 and the opening's first sentence in our own sentences and images, keeping the doses. Then give the last slot a value item, or a fresh honest money loop, and fold the mixing warnings into the items they belong to.

---

## 3. The stop-or-replace question, and the other rules the writers found unclear

### 3.1 Stop (Steps 1 and 2.5) or replace (Step 3)? Recommendation: replace, and stop only when the title depends on the contradiction

**What happened.** Both writers met it, and both read it the same way: the conflict was at the level of a step or item, so they replaced and went on.
- **Mark:** Roger's method (no full drain, flush under pressure, "don't flush an older tank") differs from Sheet 07's flush.
- **Vintage:** four of nine items were wrong, and one (hair clogs) contradicted Sheet 02 outright.

**Which served better.** Replacing served both the viewer and the operator.
- **The viewer** got Sheet 07's safer sequence (refill before power, the breaker for electric), and no false peroxide claims. The video and the sheet now say the same thing.
- **The operator** got two finished scripts in one turn. A NOT READY would have stalled the VA on something the VA can't fix: you can't edit a competitor's transcript. The only fix would be the operator writing CHANGE lines, which is the replacement the writer can already do.
- **Stopping would have been right** only where removing the conflict leaves the title unpaid. Examples: a title like "Hydrogen Peroxide Dissolves Hair Clogs", or a process reference whose whole method (not one step) is unsafe.

**Recommended wording for Steps 1 and 2.5:** "Stop only when the title's main promise, or the part of a TOPIC reference the title depends on, contradicts the sheet. A step or item of theirs that contradicts the sheet, our safety rules or plain chemistry is replaced (process) or dropped (list), and the script goes on."

The pack's "without mentioning them" applies to the script. The operator should still see what changed: both runs made real changes that only `notes.md` records, and the VA's output shows none of them. See fix 4.

### 3.2 "Their facts and figures may stand" when their facts are wrong
The Vintage writer noted that nothing covers wrong facts, and treated them like unsafe steps. That was right; see 2.2. The Mark writer kept Roger's old-tank caution as "some plumbers" say, but reversed his verdict. Recommendation: "Their facts may stand where the sheets agree or are silent and you can stand behind them. A claim a sheet contradicts, or wrong chemistry, is dropped or corrected. Their prices never stand."

### 3.3 The shorter-list rule
- **Where our own items go is not stated.** P25 gives the spread for a longer list ("never bunched at the end; our last item is one of theirs"). For a shorter list it says only "add a few of our own".
- **The reference's unnumbered segments have no status.** The writer made their closing caution into items 6 and 7.

Recommendation:
- Our own items in a shorter list follow the same spread as in a longer one.
- A reference's unnumbered segment (a caution, a closing) may supply facts, but never a numbered slot near the end.
- The last item pays the reason to stay with value, not a warning.

### 3.4 Where the CTA goes in a list
There are two rules:
- **"after the video delivers its main value"**
- **"In a list, right after the tip the sheet goes furthest beyond"**

Vintage followed the second and landed at 31%, after two of seven items. That works, but the two rules can pull apart. Suggest: "In a list, after the tip the sheet goes furthest beyond, and not before the list's midpoint unless that tip comes earlier," or leave it as written and accept an early CTA.

### 3.5 Smaller points the writers raised
- **The personas say "copy the model's flow".** Only the pack says a reference replaces the model (Mark notes, item 5).
- **R13 is the same Roger video as the Mark reference.** check.py guards R13's phrases anyway. Harmless.
- **"Ask in one message" against "write nothing".** Turn 1 did both, which reads right: the NOT READY line, then the one request.
- **check.py counts a callback as a signpost** ("go back to step six", "you've done number one"). This is the known quirk, and the Vintage writer had to reword the outro to get past it.

---

## 4. Library fixes suggested, with evidence

None are applied: they wait for the operator's yes. P24 and P25 are locked, so these are clarifications, and any that change a decision go to `PROPOSALS.md`.

1. **`plumbing-scripts/SKILL.md` Steps 1 and 2.5: the stop line.** Use the wording in 3.1. Evidence: both writers flagged the clash, and both chose replace, which served the viewer and the operator.
2. **`SKILL.md` Step 3, "Their facts and figures may stand":** add the condition in 3.2. Evidence: TheCheapFix items 3, 4, 6 and 9 are wrong, and Roger's "if it's over 3 or four years old I probably wouldn't flush it" clashes with Sheet 07.
3. **`SKILL.md` Step 3, "Always": a paraphrase rule, not only a copy rule.**
   - Suggested wording: "Keep their doses, times and order; never their sentences. Write each item from the scene in the viewer's house and the channel's voice. Never follow their sentence order inside an item, and never reuse their images, asides or closing beats."
   - **`check.py --reference`:** add a closeness warning. For each script paragraph, count shared 4-grams with the reference, ignoring numbers and part names, and warn above a threshold.
   - Evidence: the Vintage run passed the 8-word guard with 10 shared 5-to-6-word runs and the paraphrases in 2.2. The Mark run had 3, all part names.
4. **`SKILL.md` Step 6: one line outside the script with a reference.** For example: `REFERENCE: kept 1, 2, 4, 5, 7; changed 4 (mineral ring to acid), 9 (septic, reversed to a warning); dropped 3 (contradicts Sheet 02), 6, 8.` This changes the "exactly this, nothing more" output, so it needs the operator's yes. Evidence: neither VA output shows that the flush method or four peroxide claims were changed.
5. **`SKILL.md` Step 3, the shorter list:** the clarifications in 3.3. Evidence: Vintage items 6 and 7 are their caution split in two, and the reason to stay ("The seventh is the one that keeps this gentle little bottle from ever turning on you") pays with a warning. Score (b) 5.5.
6. **`check.py`: count a signpost only at the start of a paragraph,** or as its own sentence ("Step ten." or "Number seven,"). Evidence: Mark's "go back to step six" made the report say the last tip starts at 95% (it is about 83%). The Vintage writer had to reword "you've done number one".
7. **Persona pages (all four plumbing):** add one line under "How it flows": "With a reference transcript, the pack's Step 3 replaces the model." Evidence: Mark notes, item 5.
8. **The NOT READY reply for a missing transcript:** add where to get one ("on YouTube, the three dots under the video, then Show transcript; paste it as it is"). Evidence: turn 1 asks for the transcript but not how. A VA who has never done it will stall.
9. **The water-heater safety line** (pack, persona safety list, or price-guide facts): "Before opening a full tank to the air, the shutoff must hold. If water keeps coming, put the old valve back and close the main." Evidence: Mark step ten repeats Roger's vacuum-held valve swap with no fallback for a passing gate valve.
10. **CTA beat 2 on a prevention sheet** (Step 4 example): add "On Sheet 02, tie it to keeping the drain clear, not to the next clog." Evidence: Vintage "Next time a drain acts up, you can start with my Never-Clog Routine Cheat Sheet."
11. **The asides budget** (Vintage persona): "two or three signature asides at most in a script". Evidence: five in the Vintage run, including "Nine times out of ten", which the persona flags as worn.
