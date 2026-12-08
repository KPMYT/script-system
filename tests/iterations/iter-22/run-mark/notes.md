TEST (iter-22): writer notes, Mark Silverbridge

## What I read
Only files in the skills22 folder and the brief: script-writer `SKILL.md` and `core/workflow.md` (section 1 only, then handed to the pack), plumbing-scripts `SKILL.md`, `references/cheat-sheets.md` (all eight, then Sheet 06 in full), one model (`R16-silver-cymbal-string-trimmer-hacks.md`), `check.py` (to run it), mark-silverbridge-persona `SKILL.md`, and a grep of `references/price-guide.md` to confirm the brief's prices (all the prices I used were already in the brief). The book was not opened (the pack says never read for a script).

## Inputs
Title and brief pasted; `REFERENCE: none`, so the brief is required and present. No sheet override given. Gate passed; no question asked.

## The sheet: 06 Limescale and Hard Water
- Two sheets could fit: 06 (limescale, hard water, toilet bowl rings, showerheads) and 04 Remedy Chart (comparisons of household cleaners, including citric acid, baking soda and borax, and "pour X into Y" videos not about one fixture).
- The pack's tie-break order puts a specific fixture problem (limescale, 06) ahead of the cleaner comparison (04), so I took 06. The title's lead problem (the toilet ring) and fixes one and two (faucet and showerhead crust) are limescale.
- The CTA sits right after fix two, where the limescale half of the video ends. Beat 3 is the hard-water test and "the number to look for". The sheet has the test strips or the utility report, and above about 7 grains per gallon. The video never covers it.
- Checked by eye: the script doesn't contradict the sheet's safety lines (no acid with bleach, keep acid off natural stone, pumice only wet on wet porcelain, water lowered before treating the ring). One tension is under "Unclear" below.

## Model: R16 (Silver Cymbal, string trimmer hacks)
- No row fits "3 powders, each with its own job" exactly. It's a list, so I used the list model (R16, which the table gives for "N things about one product", never-do and mistakes lists). R15 (single product) was the other option.
- What I took, flow only: each item opens on a moment the viewer has lived (the ring back by Thursday, the sideways shower jets, the gray tub line, the black grout). Then the cause, then the fix, then the result. The cheap swap against the dear one. The safety line inside the item it belongs to. Short spoken links between items.
- Not taken: any of his words, his linked-video lines, the subscribe or thumbs-up ask, the brand claim. check.py found no 8-word run and no signature phrase.

## check.py runs
Command: `python3 check.py <file> --channel mark --title "These 3 Powders Will Save You HOURS of Scrubbing Toilets, Tubs and Sinks" --brief brief-mark.txt`

1. **Run 1: RESULT: FAIL (2).**
   - FAIL long sentence, 38 words ("There are four fixes I am going to give you with these three powders, because ..."). Split into two sentences.
   - FAIL long sentence, 36 words ("Acid etches stone and leaves a dull patch, ... lay a dry towel ..."). Split into two sentences.
   - An INFO line showed the opening at 196 words (about 65 seconds) against the page's "first real tip by about 45 seconds", so I also cut the opening. I merged the three-problem lines into one sentence, dropped the second half of the villain line, and joined the want/fear lines.
2. **Run 2: RESULT: PASS.** 3,048 words, opening 150 words (about 50 seconds). I cut the opening once more: "The faucet crust, the tub line and the grout behind the sink go the same way. So you buy another spray, and you give up another Saturday on your knees."
3. **Run 3: RESULT: PASS.** 3,039 words, about 16.8 minutes. Opening 141 words (about 47 seconds). The CTA runs from 63% to 64%, 46 words, about 15 seconds (an INFO line: just over 15, under the 17-second fail). Subscribe line at 52%. The last numbered tip starts at 82%. The outro starts at 98% (47 words).
4. **Final runs** on the saved `script.txt` and on the full `output.md`: both RESULT: PASS (same figures).

VO copy check (my own script): stripping the 33 tags gives the script word for word. That's about one tag per 92 words, with no two tagged sentences in a row and no sentence with two tags.

## Plain-sense additions (not in the brief, no dose, price or statistic)
- Citric acid is what makes a lemon sour.
- Not a screwdriver or scraper on the shelf.
- Wring the cloth so it's wet but not dripping.
- Tie the bag with a rubber band or twist tie.
- Don't force a showerhead that won't turn by hand; use the bag.
- A dry towel round the faucet base on a stone vanity.
- A few drops of water if the paste is too stiff.
- One section at a time so the paste doesn't dry.
- The borax box not under the sink.
- From Sheet 06's "Before you start": read the maker's care guide for a dark or brushed finish.

## Unclear or contradictory in the skills
1. **Citric-acid dose against the sheet.** The brief says 2 tablespoons per cup of hot tap water. Sheet 06 says "About 2 tbsp in 2 cups warm water", so the brief's mix is twice as strong. The pack says the script never contradicts the sheet and to stop with NOT READY if the inputs would make it. The persona says the brief wins on facts.
   - I took this as a difference in strength, not a contradicted claim. I used the brief's figure and didn't stop.
   - A viewer who downloads the sheet will see a different ratio. Someone should decide whether dose differences count as contradictions, and the brief or the sheet may need to change.
2. **The sheet choice.** The tie-break order gives 06, but 06 covers only fixes one and two. 04 covers all three powders and literally fits "not about one specific fixture". The order settles it, but 04 arguably "goes further beyond" for this title (the never-mix rules).
3. **The count.** The title says three powders, but the brief has four numbered jobs (citric acid twice). I counted "four fixes ... with these three powders" and numbered one to four. check.py's count INFO picked up "three cheap powders" as the count.
4. **"The last tip, with one small thing to do tonight."** The brief's tonight action (fingernail on the toilet ring) belongs to fix one, not the last tip (borax). I put it after the last tip as the outro's first line, where check.py looks for "tonight".
5. **"Open the next loop at once after the reveal"** is written for one-product videos. In a list I applied it once, after citric acid was named, because that powder does two of the four jobs.
6. **"Start the first real tip by about 45 seconds."** The opening is 47 seconds. It holds all the opening beats the page asks for (point, scene and mistake, villain, want and fear, count, one reason to stay), so it's hard to go much shorter.
7. **VO copy and the CTA.** The core says "before the mid-video CTA" for a pause, but also "CTA sections ... at most one [warm] at the start of each, nothing else inside". I put a single [short pause] at the CTA's first sentence and nothing else inside it. Whether that counts as inside the CTA is unclear.
8. **Length target.** The persona says a full brief lands at 18 to 25 minutes and a thin one at 14 to 16. This brief is detailed but has four items. I stopped when the brief was spent, at about 17 minutes, rather than stretching to 18.
