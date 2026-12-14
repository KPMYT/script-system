# Handoff: how this system was built, and why

Context carried over from the claude.ai conversation that designed this library (October 2026). Read with `README.md` (what each file is) and `PINNED.md` (open items).

---

## 1. What this is

A script-writing system for a portfolio of faceless and AI-avatar YouTube channels aimed at viewers over 50 (practical education, some channels selling e-books). It replaced a bought product, FacelessOS, which was built for entertainment documentaries and full of material that didn't fit. FacelessOS was rebuilt as our own library. The original files are kept in `archive/facelessos-original/` for comparison only.

## 2. Architecture and precedence

- **Core (`core/`):** base rules for every channel.
- **Niche packs** (e.g. `woodworking-scripts/`) override core base rules wherever they say so explicitly. Where they're silent, core applies.
- **Persona profiles** (`personas/`): per-channel settings (voice, CTA, offers, script type). They can override niche and core where explicit.
- **`core/claims-policy.md` and `core/offer-rules.md` sit above everything.** Packs and profiles can tighten them, never loosen them.
- **Every script starts with START** (`core/workflow.md`): pick the channel, the input gate (refuses to write until every input is valid), then an uninterrupted run to the final output.

## 3. Decisions, and why (locked unless the operator changes them)

### From the woodworking-for-profit study

The data: BeardedViking and WhosTheVoss winners against Dale and Hank's own videos. Hank's old faceless videos were deliberately excluded.

- **No persona or channel intro.** The winners never introduce themselves.
- **Get to the first material fast:** within about 15 seconds. BeardedViking does it in 5-15 seconds.
- **No retention teases** ("stick around," "bonus at the end"), no problem essays, at most one sentence of context.
- **Length comes from the content, never word budgets.** Each unit (material, step, tip, cost line) takes what it needs. Trivial items are batched, repeated steps collapse, and the plan comes before the prose. *(Changed 2026-10-20: every script now has an 8-minute minimum; see "Operator decisions, 2026-10-20".)*
- **The money block is a bookend:** promised in line one, proven at the end with listings, price, cost, fees and what's left.
- **Proof is always researched online listings,** worded honestly: "listed at" for asking prices, "sold for" only with sales evidence.
- **Where to buy,** with "prices subject to change" said once.
- **Tool alternatives are shown, and safety is one line inside the step.**
- **Voice:** "you" for steps, "I" for opinions. Honest candor yes, jokes no (AI humor is hard to prompt).
- **Adversaries:** the doubter (the default), big box markup, scammers, overpriced materials. Categories only. Never clickbait YouTube or the algorithm. The old "hardwood crowd" is retired.
- **Swearing:** mild words, 1-3 per video, aimed at targets, never in CTAs, titles or thumbnails.
- **Visuals are AI-generated from the script.** Every step names a visible object and action, and the script never points at something it doesn't name.
- **Steps are instructions to the viewer,** never "I'm cutting." The persona never claims sales, customers or history.
- **Single builds only for now.** Listicles come later, written fresh from research packs, never re-cut from finished videos.
- **CTA test:** Hank gets a short CTA right after the first payoff; Dale stays as he is. Compare each channel before and after.
- **Ideation must stop producing titles the script can't deliver.** Exaggeration in degree is allowed.
- **No hourly-wage framing** (the operator dropped it).

### From the FacelessOS rebuild

- **Kept and rewritten:** humanizer, voice anchoring, scanner, retention mechanics, variety rotation, CTA mechanics, research rules, fallback structures, audit.
- **Cut:** the master file, quick start, title formulas, celebrity, true crime, hero's journey, visual scripting, the hook swipe files, retention coaching, the "Four Pillars" header, word-count tables, editor notation.
- **Vidrush voiceover prose is the only format;** Talking Head markers or Classic.
- **Humanizer:**
  - H1-H23 (H20 "Most people…" allowed once; H23 filler phrases at most once each)
  - hard bans include the retention teases and "let's get into it"
  - a niche pack or persona profile can lift a ban only by naming it
- **Voice samples:** 2-3 verbatim clips of human narration from niche winners, stored in the niche pack. Never AI-written uploads.
- **Rehooks:** short-range bridges between segments are allowed and encouraged. Long-range promises are banned.
- **CTAs:**
  - content, length and style come from the persona profile
  - every CTA promises real added value
  - mid-CTA after the first payoff
  - the ending is the CTA or nothing, then exactly one closing line
  - never name a future video (the script has no idea what comes next)
- **Research stage rules:**
  - facts are always verified
  - framing (stakes, villain tone, title degree) may be exaggerated, but not to an extreme
  - freshness windows are set per niche
  - a mandatory verification pass
  - titles that can't be supported get flagged back to ideation
- **Audit:**
  - groups A-F, with a short visible evidence block (scripts are uploaded without anyone reading them)
  - at most three rounds
  - NOT READY prints no script
  - only PASS scripts are uploaded
- **Rotation log:** the VA pastes the last five lines. Scripts are made in bulk on different PCs, so there's no shared file.
- **Greetings:** off by default; a niche or persona can allow one.

### Operator decisions, 2026-10-20 (Hank and Dale profiles)

These change or extend earlier decisions above, by the operator's choice.
- **Persona profiles come from Notion** (Channel List, TEAM ACCESS), checked and changed with the operator, then saved in `personas/`.
- **The enemy for both channels is big business and the corporations.** It's a category, never a named company, and it replaces the pack's default doubter.
- **Dale may name one fixed family detail:** he learned at his grandfather's bench, and his grandfather made him promise to write it all down. This is the one exception to "the persona never claims history", added to `core/claims-policy.md` (see `PROPOSALS.md`, P2).
- **The CTA test is now Hank against Dale:**
  - Hank keeps two short CTAs (mid and end) pointing to the QR code.
  - Dale uses the Bertha's Clean Home style: one ~35-word pitch pointing to the description link, five one-line book mentions as narration, no end CTA, no subscribe ask, and an ending of a comments request plus "Now go make some sawdust."
  - This replaces "Dale stays as he is".
- **Each channel's full book text is in the library** (`personas/books/`). CTAs cite real pages that cover the video's topic (the book match), and otherwise give the book's general value.
- **Hank has no opening lead-in** ("All righty" was dropped). His sign-off is one sentence: "Keep all ten fingers and I'll see you at the bench."
- **Dale's main pitch keeps Bertha's shape, with fresh words every video.**
- **Every script is at least 8 minutes long,** counted at the channel's words per minute (150 if unset, so 1,200 words). Value-driven only: longer is fine, padding never is. A topic that can't reach 8 minutes goes back for more research. Niche packs may add guidance.
- **"Right here" and "look at this" are banned everywhere,** including at listing screenshots.
- **A persona's fixed last line is exempt from H13** (upbeat closers).
- **Left as they are, by choice:** the rotation log gets no end-CTA field (the operator is fine if an end CTA's wording repeats), and an edit after PASS keeps the PASS.

### Operator decisions, 2026-10-20 (ideation and packaging)

- **Ideation runs in Cowork,** where Claude can browse Etsy in a real browser. **Etsy is the main source;** eBay and Facebook Marketplace are optional spot-checks. Products are found by hand-checking, with no paid tool and no API for now.
- **The woodworking ideation pipeline** goes: product scan (30 products) → title and thumbnail-text options (format bank plus new creative ones) → the operator's picks → briefs → optional research pack. The fallback is invented products, marked as invented, with no sales figures.
- **Briefs** are a bank of facts only, never structure or language direction, about 500-800 words, one spreadsheet cell with " | " between fact groups.
- **Titles and thumbnail text may exaggerate freely,** including tenure and income claims. Ideation doesn't hard-code claim bans. The script delivers such titles through the numbers, and the narration still never claims sales or history. *(For tenure, superseded on 2026-10-21 by "title numbers win": a years figure in the locked title may be said in the script, on every channel.)*
- **Active woodworking channels:** Hank and Dale, both on camera (Talking Head), both single builds. Kenji is stopped. Sam relaunches later as woodworking for profit.
- **Packaging:** one skill per layer, at the operator's request: `script-writer` (the core, START), `woodworking-scripts` (the niche pack), one persona skill per channel (profile plus book), and alongside them `woodworking-ideation` and `ideation-core`. Everything is built from the repo by `tools/build_skills.py`; the operator stores the files in Drive and installs them on each account.

### Operator decisions, 2026-10-20 (plumbing, after the study)

Recorded from the operator's reply to the plumbing comparison (`studies/plumbing/comparison/`). They are applied when the plumbing niche pack and the plumbing persona profiles are written.
- **The Vintage Pipefitter:** no CTAs at all for now (mid-video and end both dropped). An email-collecting CTA will be discussed later. (This replaces the earlier two-line free-e-book plan.)
- **Roger the Pipe Guy and Mark Silverbridge:** the mid-video CTA and the outro CTA go back to the old, much shorter structure their hits used (`studies/plumbing/comparison/01-own-channels.md` and `07-body-craft.md` §10 quote it).
- **No name or channel intros on any channel.** The core already bans them by default (`retention-mechanics.md`), and both woodworking profiles say "Greeting: none"; the plumbing profiles follow.
- **Fixed tenures, formalised 2026-10-20 ("lets formalize from now"): Roger the Pipe Guy 45 years, Mark Silverbridge 40 years, The Vintage Pipefitter 50 years.** *(Vintage changed to 45 on 2026-10-21, P6, to match the ideation skill.)* Each goes in the persona profile's `tenure:` line, and the scanner fails any other figure. (Earlier the same day Mark was set at 45; the operator replaced it with 40.)
- **Concrete forward promises are allowed in the plumbing pack (P3, approved):** a promise block after the first answer may name two or three later items with their stake, provided each is paid inside the video; vague teases stay banned everywhere. *(Changed 2026-10-25, P10: no promise block in the opening; named promises stay in the body only. See "Operator decisions, 2026-10-25".)* This is the plumbing pack's override of the locked "long-range promises are banned" rule, which stays as it is for every other niche.
- **Hooks rotate.** The opening jobs are fixed, the order and shape rotate, and an opening may be modelled on a reference winner script's shape (never its wording).
- **Get to the point faster, and very quickly give the viewer more reasons to stay by promising more value,** modelled on how the competitors and our own hits do it.
- **Openers are modelled aggressively on our winners and the competitors' winners,** by video type: what each opener triggers and what it asks. (Analysis: `studies/plumbing/comparison/10-opener-teardowns.md`, `11-reasons-to-stay.md`.)
- **The villain on every plumbing channel is the trade:** plumbers, the plumbing industry and the people who profit from service calls (never a named company, per the claims policy).
- **Footage that doesn't match the narration is the editor's fault,** not a script problem. The script rule about naming what the footage should show stays as it is; nothing more is added for it.
- **Contradictions between videos are acceptable; unsafe advice never is.** The fact bank and the safety block exist for safety, not for cross-video consistency.
- **No recaps** at the end of plumbing videos.
- **Words per point depend on the point;** no fixed length per item.
- **"Nine times out of 10" is fine;** it doesn't go on a banned list.
- **Sources and store names are not required** in plumbing scripts.
- **TheCheapFix is the closest format match, but not the main source of scripting ideas.**
- **The plumbing scripts skill carries compiled transcripts of the real-life (human) competitor channels** as reference material, under the copy guard like the woodworking references: Silver Cymbal, Roger Wakefield, Got2Learn and Arrow Pest Service (confirmed by the operator). Not TheCheapFix and not the operator's own three channels.
- **No first-person claims of tests, demonstrations or on-camera actions, unless the title or brief specifically calls for one.** Every number is sourced or given as a typical range.
- **Years in the trade may be said in the video (P4, 2026-10-21):** "the years of experience can be from the title. we can mention in the video but not personally tested." `core/claims-policy.md` now allows the profile's fixed `tenure:` figure, the same way every time, with no dates, employers, towns or credentials. "Personally tested" stays banned in the claims policy.
- **Tests and results, never "I tested" (2026-10-21):** "we dont in the video say I tested. but we say tests and results." Replaces the earlier "unless the title or brief calls for one": no first-person test or demo claim in any plumbing script; tests and results from the brief or research pack are said without "I".
- **Title numbers win (2026-10-21), on every channel including woodworking:** when a locked title states a years-in-the-trade figure, the script may use the title's figure. Applied: `core/claims-policy.md`, the scanner's `--title` option, `workflow.md`, the audit (D3), the profile template, test 19.
- **No scanner checks for boiling water or dry washing soda (2026-10-21):** "dont even flag them". The brief wins on safety. This replaces the plan to put them in the plumbing scanner block.
- **Safety: the brief always wins (2026-10-21).** No separate fact bank; the plumbing pack's safe methods (hot tap water, washing soda dissolved first, one cleaner at a time, nothing after a chemical cleaner, gas and wiring are a call) are defaults only where the brief is silent.
- **No edit notes in scripts, and no "writing for the footage" section in the plumbing pack (2026-10-21):** "i dont want any edit notes in scripts. nothing." Scripts are clean narration only (already the core rule: Vidrush prose, production notes read aloud are fix-on-sight). The core rule that the narration names what it talks about is unchanged.
- **Plumbing inputs are the title and the brief only (2026-10-21):** "inputs also will be only title and brief". No research pack; the brief is the fact source. The rotation log stays as it is. Whether a niche uses a research pack is now set per niche pack (`not used` in its `inputs` block), applied to `core/workflow.md`, `greenlight-audit.md`, `humanizer.md` and `research-and-sourcing.md`; woodworking keeps its pack. The order of the plan to deployment (finish the rules, references, persona profiles, into the library, test, deploy) is confirmed.
- **Vintage Pipefitter CTA (2026-10-21):** no mid-video CTA; a one-line subscribe ask at the end, "for now". Replaces "no CTAs at all for now"; an email CTA is still to be discussed.
- **Every plumbing channel ends like Bertha's (2026-10-21):** "ALWAYS these channels should have the ending lines like berthas where were trying to get a comment." The end CTA is a one-line reminder on every plumbing channel; the comment line (a specific question, "I read every one") is the video's last line, with no fixed last line or sign-off after it. The plumbing pack overrides `cta-and-endings.md` §4 for this (P5).
- **Plumbing length (2026-10-21):** at least 12 minutes, 12-20 the sweet spot, value-based: "it really should be based on the value there can be in the script." Raises the core 8-minute minimum for plumbing only.
- **Once-per-script phrases (2026-10-21):** the scanner reads `once:` and `once-regex:` lines from a niche pack or profile; a second use is fix-on-sight.
- **Plumbing references: the real channels, plus our own hits and TheCheapFix for structure only (2026-10-21).** Voice samples and the archive come only from Silver Cymbal, Roger Wakefield, Got2Learn and Arrow. The excerpts and full labelled scripts may also use our own hits and TheCheapFix's hits, marked "structure only" (how a script is built, never voice or wording), all under the copy guard. This extends the earlier "not TheCheapFix and not the operator's own three channels", which still holds for the archive and voice samples.
- **More models, and never a copy (2026-10-21):** the plumbing pack gets a model library of about 38 winning videos (3 or more per video type), each one file with a beat map AND the full labelled script ("the full scripts should be attached"). Five no-copy rules: the plan names its models and at least three differences; no model twice in the channel's last five scripts (a `model:` field in the rotation log); blending encouraged; models read at planning only; the audit checks it. Collecting more winners with NexLev: "maybe but not now".
- **Plumbing persona profiles approved (2026-10-21):** Roger, Mark and Vintage, from the Notion pages, kept close to them ("for the most part these can stay pretty much the same"). Every Roger and Mark CTA names both the description link and the QR code; Roger's one personal detail is his first-Saturday drain check with his coffee; Mark keeps no contractions (scanner ban in his profile); Vintage has no personal name and no named mentor (no Uncle Ray) and only a one-line subscribe ask. Mark's book says "35-Year Master Plumber"; the operator: "change nothing" (the channel stays 40, the book stays as it is, and scripts never cite the book's figure).
- **No NexLev mini-study for more models (2026-10-21):** "no we dont need to do this." The model library's sample was accepted: "we will see based on outputs now."
- **The scanner checks matter a great deal to the operator** (spoken production notes, wrong channel or book names, numbers said twice, tenure numbers that differ from the profile, "boiling" near drain or toilet, "pour it dry"). The operator approved the core ones (2026-10-20), now built: production notes read aloud, the same sentence twice, persona facts from the profile (name, book, tenure) and the tease phrasings the scanner missed, plus a judged flag for the script talking about its own thumbnail or title. "Boiling" near drain or toilet, "pour it dry" and first-person test claims go in the plumbing pack's scanner block.

### Operator decisions, 2026-10-20 (first script test review, iter-01)

From the review of Hank's first script (the lazy Susan). Full record in `tests/iterations/iter-01/`.
- **The hook plays on emotion, on every channel:** besides the promise, the opening touches the viewer's pain point or wish and points at the solution. One sentence of it, within the first-material and no-teases rules above. The quality bar (core unless the pack overrides, tailored to the audience's emotions, real value, a strong pain-point hook, solution-driven, easy to follow) is now written into `core/workflow.md`.
- **Fewer numbers, easy to follow, on every channel:** exact figures only where the viewer needs them, the rest rounded the way people talk, one price per item, no fee schedules or lists of listings read aloud.
- **Personality stays in:** an extra sentence of opinion, reaction or honest aside here or there is allowed and isn't padding.
- **Words per minute** are set from each channel's real voiceovers: Hank 185, Dale 170.
- **Hank's CTAs point to both the QR code and the top link in the description,** every time. This changes "pointing to the QR code" above. Hank's longer CTAs are fine as they are. Dale stays as he is ("link below").
- **The offer is always "the book",** never "e-book", on every channel.
- **No shop or seller names** in narration. The editor blurs them on screenshots.
- **Titles may claim the persona's selling and tenure** on Hank too, in his own words ("40 years" stays Dale's). Research doesn't flag these; the narration still never claims them. *(For tenure, superseded on 2026-10-21 by "title numbers win" above: a years figure in the locked title may be said in the script, on every channel.)*
- **When START comes without a research pack,** the script chat builds and verifies one, then checks it at the gate. Writing without a pack is still refused.
- **Swears aimed at the viewer** include orders to the viewer ("So do the damn math" fails).
- **Food items** have their factory glue checked as well as the finish.
- **Steps that must follow the finish** (final assembly, hardware) come after it.
- **Hank's QR code exists** (confirmed by the operator).

### Operator decisions, 2026-10-20/21 (second and third script tests, iter-02 and iter-03)

From the Dale lazy Susan tests. Records in `tests/iterations/iter-02/` and `iter-03/`.
- **Saying the narrator reads every comment is allowed.**
- **Prices are always rounded** in the narration, never cents.
- **The hook** does three jobs in one to three sentences: a transformation the viewer can picture, their pain or wish, and one spark of curiosity the video answers (never a tease). Copy the winners' moves, never their words, and rotate the opening move.
- **Every section change is signposted,** and the move into the materials is announced, straight to the first item and its price or the list announced.
- **No recaps anywhere,** including a run-down of the build before the money.
- **Builds follow the maker's instructions for every part,** even when that costs a cut; the hook never promises what the maker's way breaks.
- **Dale's pitch carries one fixed line, word for word:** "My grandfather taught me everything I know about woodworking and made me promise to write it all down, so I did, every technique and fix in one place." This widens his family detail to "taught me everything I know."
- **The writer's audit notes show the hook's three jobs and every signpost.**
- **The value line:** on about one video in three, one sentence after the hook names what the video delivers (the build, where to sell it, the numbers), all of it in the script, never a tease and never the opening line.
- **Packaging:** each skill is a `.skill` file, `script-writer` also comes as a zip, and the full bundle is a zip. Skills go on the account, not in a project.
- **Rotation log:** the operator isn't tracking it for now.

### Operator decisions, 2026-10-21 (merging the two chats)

The operator's reply to the merge proposal: "Please do this and ensure there are no issues, no cross contamination no contradictions." Read as yes to the merge and to the three suggestions put with it (marked here so they're easy to revisit):
- **The two chats' work is merged** (`claude/pensive-gates-4c5yrt` into this chat's branch), both sides kept.
- **Plumbing's opening is the hook:** it's checked as the hook's three jobs (the fix named = the transformation; the failed attempt, the bill or the symptom = the pain; the opening question or the promise block = the curiosity). *(Read from "do this".)*
- **The promise block replaces the value line in plumbing.** *(Read from "do this".)* *(The promise block was removed on 2026-10-25; the value line stays unused in plumbing.)*
- **Two plumbing money devices are exceptions to "never cents, one price per item":** the cost per use in cents ("call it 50 cents a pop") and three prices side by side. Everything else is rounded. *(Read from "do this".)*
- **Applying earlier decisions where the files still disagreed** (post-merge audit): "title numbers win" written into the claims policy for `tenure: none` and into Hank's and Dale's profiles; "right here" and "look at this" made core hard bans ("banned everywhere"); the end CTA not logged in the rotation log (2026-10-20); Dale's approved family detail excepted in the offer rules (P2); the plumbing rotation log line carries the money device, the promise devices and the comment question, which its approved rules already check.

### Operator decisions, 2026-10-21 (after the post-merge audit)

- **Plumbing never needs sources, and the audit doesn't count them:** "for plumbing we do not need sources." The originality score (audit E1) drops the named-sources signal for plumbing, counts the brief's less-used facts for signal 1, and passes at 4 of 6.
- **The Vintage Pipefitter's tenure is 45, not 50 (P6):** "stick with what the ideation skill says. all 45. mark 40." Roger 45, Mark 40, Vintage 45, so the titles the ideation skill writes and the scripts agree.
- **The three merge calls confirmed:** "all three are ok" (plumbing's opening counts as the hook; the promise block replaces the value line; the two cents devices).
- **Hank's and Dale's title-numbers line confirmed:** "yes agree for 5" (a years figure in the title is said as years at the bench, never as years of selling).
- **Where the plumbing brief is silent, the script fills in (P7):** "where the brief doesnt suppliment. the script should fill in here"; "the cost should always be estimated tho. never to the cents amount." Prices come from the brief, then the researched price guide in the plumbing pack (two or more sources per figure, re-checked by a second researcher), always said as estimates; everyday settings and intervals from general knowledge; doses only from the brief or the safe defaults; fewer numbers (at most one price per item). This replaces "a missing fact stops the run" for plumbing.
- **Better briefs:** the plumbing ideation skill is in the library now, and its briefs give each item its cost and the right way.
- **The rotation log comes from the same chat:** "rotation log will always be in the same session so its fine. we have that." A channel's scripts are written in one chat, so the gate takes the ROTATION LOG ENTRY lines from the earlier scripts in it; pasting is only needed in a fresh chat. This replaces "the operator isn't tracking it for now" and "open a new chat for each script".

### Operator decisions, 2026-10-21 (plumbing test run 02: emotion)

From the judge's report and three comparisons of test run 02 (`tests/iterations/iter-04/test-run-02/`). The operator: "your analaysis was strong and correct. this script was not bad but NOT UP TO SCRATCH." To apply in the next chat (`drafts/plumbing-emotion-and-cta-DRAFT.md`):
- **Simpler and stronger on emotion, all the way through:** "it doesnt necessarily mean giving the worst case scenario. it means using strong words and targetting the exact pain points of this audience like reference scripts do."
- **The villain comes back sporadically throughout,** not once.
- **Disgust at a big price, as an opinion:** "that is absolutely criminal they charge that much" (aimed at the price, never a named company or a motive).
- **Much more "but",** inside items and from item to item.
- **Reaffirm the title's and concept's emotions throughout.**
- **Questions to the viewer:** yes.
- **Roger is Classic** (no CTA markers): "YOU ARE RIGHT. ROGER IS CLASSIC I AM WRONG."
- **The hook:** an earlier ask for "more exagerations" was refined to the above; worst-case stakes are not the point.
- **Parts 3-5 of the draft, yes to each (session 6, 2026-10-21, asked once):** the list item shape (scene, what's happening, cost once, the turn, the fix, the win; about 100-130 words an item in lists of 10 or more; never more than two items without a bridge); Roger's and Mark's mid-video CTA in the shape their hits used (after item 2 or 3, about 60-80 words: aside, tied to the help, the book has the rest with pages, one benefit, link and QR code, return), which implements the locked "structure their hits used" above and replaces the pack's "20-60 words after the first payoff"; and all six of the judge's fixes (the number cap: one figure per item, figures on about half the items, one in the opening; straight quotes and a real scanner line, in the core; the plumbing pack's own SKILL.md under the copy guard; every gas-leak step; the trade-terms list; a myth flag names its belief). All applied to `plumbing-scripts/`, the two profiles and the core the same day.
- **After test run 03 (2026-10-21), the operator's answers to the judge's findings:**
  - Curly quotes: "ignore". Reading: no rule change and no new fix; judges don't hold them against a script. (The straight-quotes line from Part 5 stays in the core; ask before removing it.)
  - Item length: "his ones is fine if it runs a bit longer. as long as its not fluff." 100-130 words stays the guide; a bit longer is fine; no enforcement added.
  - Long sentences: no rule; "sentences can and should be joined SOMETIMES with But to keep a narrative flowing."
  - The opening's length, and the pack's example lines being echoed in short phrases: fine as they are.
  - The title's word and feeling: referred to more, "in one way or another", "not every item", never robotic or repetitive.
  - The mid-video CTA: "push it out a bit later": about a third of the way in, never before the end of item 3 (after item 4 or 5 in a list of 15).
  - The ending: "the outro call to action didnt actually say to comment. it was too abrupt." The comment ask now turns to the viewer, asks outright for a comment, then the question and "I read every one" (two or three sentences).
  - A named source keeps its exact figure, "only if the script names the source in it which shouldnt happen often".
- **Reading recorded:** where the item length and the 12-minute minimum collide (a list of 10 or 11 items), the minimum wins: items run a little longer with real value, never padding. The operator's "absolutely criminal" is limited to once per script so the outrage line is reworded each time.

### Operator decisions, 2026-10-22 (Frederick Barnes and Werner)

- **Werner Finkbeiner is stopped:** "werner is killed. dead channel now." His lines in the plumbing ideation skill (the German-way re-makes and his HVAC, energy, mold, pest and home-DIY probe lane) and in the thumbnails skill are not cleaned up yet; that waits for the operator's yes.
- **Frederick Barnes moves to broad home DIY,** no longer framed as a firefighter: "I guess we could turn frederick into a broad DIY guy"; "we wouldnt even really frame it to be like a firefighter anymore". Overlap with the plumbing channels is fine: "i dont care for overlaps."
- **His emotional targets are plumbing's,** on the Silver Cymbal model (asked for confirmation; the evidence is in `studies/plumbing/comparison/02-competitors.md` §2.1 and `05-emotions.md`). Not yet decided: his authority line now the firefighter framing is gone, the offer (the current book, *Prevent The Burning*, is fire-only), length, and the pack (a home-DIY pack modelled on the plumbing pack, after a competitor study).
- **Baseline saved:** his 23 pre-library scripts, views and an analysis are in `studies/home-diy/frederick-baseline-2026-10/`.

### Operator decisions, 2026-10-23 (two new channels)

- **Two new channels.** Both packs are built from the plumbing pack, and the work happens in two new chats running side by side:
  - **Roger the HVAC Guy:** "the only Roger-branded channel that we're going to be doing", picked for the closest audience fit. A new channel; "roger the pipe guy obviously carries on". The persona and niche rules stay "very similar to what Roger is right now", hitting the same triggers. A short competitor study comes first.
  - **Frederick Barnes, a new brand:** he moves from Just Stop Fire to electrical DIY, "how to be safe doing electric, avoid electricity mistakes, and fire prevention as well". This **replaces** the 2026-10-22 "broad home DIY" direction. The audience is shared with plumbing and HVAC, but "the emotions we trigger are different, and we're going to really focus on emotions".
- **Frederick's background is open:** "frederick background is up for debate". **His book changes** from *Prevent The Burning*; the new one isn't chosen.
- **Before the two chats start:** "deep and wide research on YouTube for channels in this niche", run with many helpers.
- **Repositories:** "keep niche reserach and scripting in seperate repos". The niche research (which niches, competitors, audience size, framing) lives in `KPMYT/niche-research`. The 2026-10-22 research was recovered there (`findings/2026-10-22-hvac-and-electrical.md`). The operator's plan: "we can setup 2 research chats under niche research, then we take findinds conclude them and move to working on the scripting in the other repo. (the niche research can also include building the ideation skills and the base ideation + thumb plans)". Whether a pack also needs a script transcript study here (`studies/<niche>/`) is for the scripting chats to ask.
- **Skills:** "never change skills without me knowing. or approving. you always default to me" (the standing rule, restated).

### Operator decisions, 2026-10-23 (Sawdust Sam relaunch)

- **Sawdust Sam relaunches as woodworking for profit, the old-world way:** "the same topics angles and spins as the normal woodworking for profit, but take an ancient approach to it... the core structure of the videos should be the same", with Sam's fascination with foreign and historic approaches and designs as a core part of his personality, "still very direct and very tutorial based". The draft is `drafts/sawdust-sam-DRAFT.md`; two parts of the ask wait on proposals P8 (history without sources) and P9 (proof from the plain product).
- **The keys:** "we will do a lot of japanese, forgotton, amish, asian - we will be testing more but those are the bulk."
- **The book stays as it is:** *The Old Ways* ("the book can remain as is"). Its author story (named mentors, trips, years) still never goes in a script; CTAs use only its contents. The library holds its text to printed page 80 only (Drive's extraction stops there and the 17 MB PDF is over the connector's download limit); CTAs cite nothing past page 80 until the rest is added.
- **P8 and P9 approved** ("p8 - yes", "p9 - yes"): heritage history may be general and hedged without a source, never invented specifics; a heritage build's money is proven by the plain product's listings. Applied in the woodworking pack ("Heritage builds"), the research pack template and a pointer in `core/research-and-sourcing.md`.
- **Talking Head** ("this is talking head now"), **the 8-minute floor** with length from the content ("4, - yes"), **swearing as the pack** ("we can hve it").
- **CTA: Hank's structure** ("same cta as hank we r gna hve as structure. there will be qr code"): two short CTAs, mid and end, each naming the QR code on screen and the top link in the description.
- **Overlap is fine:** "we are allowed overlap. this is never an issue." Hank and Dale may still run heritage titles; the pack's heritage rules apply to them too.
- **Ready (2026-10-24):** "is sawdust sam good to go": the profile is complete, so Sam is `ready` for the operator's test scripts; the tests decide any changes. Personal details: the operator kept "his coffee going cold while he reads about some old carving" and asked for more like it (five added, all about his pull toward the old ways). Ideation: simple builds only, single builds first, the operator's title formats, longer briefs (`ideation/woodworking-ideation/references/sam-old-world.md`). The operator built a separate `sawdustsamthumbnails` skill that names the channel "Sawdust Sam's Workshop"; the profile keeps "Sawdust Sam" (the YouTube name) until the operator says which.
- **Built 2026-10-23:** `personas/sawdust-sam.md` (status pending until the operator picks his personal details and a test run passes), `personas/books/sawdust-sam-book.md`, row 6 in `core/channels.md`, the ideation steering and thumbnail blocks, checks 40-42, the `sawdust-sam-persona` skill.

### Operator decisions, 2026-10-25 (the recent uploads review)

From the review of the seven newest uploads and two VA chats (`studies/recent-uploads-2026-10-25/`, `drafts/tts-hook-and-length-DRAFT.md`).
- **Every word is written the way the voice should say it, on every channel** ("agree with fix part 1"): lumber sizes in words ("two by four"), units and fractions in words, never two numbers side by side, no abbreviations or codes a person wouldn't say, no symbols, no laugh words, words with two pronunciations reworded. Whole-dollar prices stay digits (every recent voiceover read them correctly). Applied to `core/workflow.md` §4, the library's own examples, and a fix-on-sight `[SPOKEN]` family in the scanner (test 44). Sam's bench video had misread every lumber size the script wrote as "2x4" or "2x12".
- **No promise block in the plumbing hook (P10):** "in the hook of plumbing instead of saying 1 and 2 it owuld be better to say something like today i am going to show you the eight things you must check (if it doesnt already)". The opening's job 5 is now the count line: one sentence naming the whole list and what it does for the viewer, never what a single item holds, skipped when the opening already gave the count. *Reading recorded:* the operator's example began "today I am going to", which the plumbing scanner bans in openings; the rule's example drops "today" ("I'm going to show you the eight things you need to check..."), and the ban stands. Named promises stay allowed in the body (P3's forward lines). Applied to `plumbing-scripts/SKILL.md` and its unit plan template (test 45).
- **Plumbing words per minute: not changed yet** ("do not change 3 yet"; *replaced 2026-10-29:* every plumbing profile now sets its real speed, see that day's block). The profiles stay unset, so the 12-minute minimum is still counted at 150 words a minute while the voices run about 167 to 190.
- **VAs don't ask for a length** ("tell VAS NOT to ask for length"). Length comes from the content, with the niche minimum; a script that passes is uploaded as it is. Sam's bench chat had passed at about 9.7 minutes before the VA asked for "14-16 MINS".
- **The voiceover copy's tags stay as they are** ("the VO copy tags sound fine for now. leave as is").
- **Sawdust Sam goes into `main`** (the 2026-10-23/24 branch `claude/determined-darwin-3u43bh`, already on the account).

### Operator decisions, 2026-10-27 (Roger the HVAC Guy: the diagnosis questions)

From the operator's answers to the 11 questions in `drafts/hvac-pack-diagnosis-DRAFT.md` §9 (the HVAC chat, branch `claude/hvac-research-czb2hy`).
- **Same man, same voice:** "roger is same voie same man." Roger the HVAC Guy is the same Roger as Roger the Pipe Guy (45 years), with the same ElevenLabs voice. *Reading recorded:* his profile copies the Pipe Guy's persona; only the trade, the villains' targets and the safety rules change.
- **No book for now:** "no book for now." Read as option (a): no mid-video CTA, a one-line subscribe ask at the end, then the comment ask (the Vintage Pipefitter's pattern).
- **His personal detail:** "3 yes": he checks his own furnace filter on the first of the month, with his coffee (at most one per script).
- **The test voiceover** (how the voice says HVAC, MERV and AFUE; words per minute): "we will do this later."
- **Where DIY stops:** "depends the title." *Reading recorded:* no fixed DIY line in the profile (the Pipe Guy's "never gas, electrical" hard no doesn't carry as it is); each title and brief sets what the viewer does, and the HVAC safety defaults still apply where the brief is silent (the brief wins, as in plumbing).
- **The two channels never mention each other:** "6 never." Each profile gets a ban on the other channel's name, short forms included; this changes Roger the Pipe Guy's profile too, applied when the HVAC profile is built.
- **No dated-facts rule:** "no need."
- **The HVAC script and comment study first:** "yes please very imp."
- **Everything marked KEEP** in the diagnosis is copied from the plumbing pack as it is (the opening, emotion, villain rules, ending, length, money, banned list, the escalation line): "11 yes."
- **Asked back by the operator:** what the brand-verdict rules are (question 8) and what the seven scanner gaps are (question 10); explained in chat, waiting.
- **The HVAC study's 12 suggestions** (`studies/hvac/comparison/README.md` §2), the operator's answers: 1 "potentially not always" (opening on the breakdown moment or the quote is an option, not every script); 2-9 "agree" (the villain rule with "you need a whole new unit" as the upsell's signature and the honest tech as the out; the four HVAC feelings; the same part priced by the clock and the quote against the part as money devices; **HVAC list items may run about 150-250 words**, a guide with no fluff; safety inside every hands-on item, including confirming the power is off with a tester; the comment question about the viewer's own numbers or house; Ray Dutton's catchphrases banned; both sides on split topics); 10 "agree but not always needed" (*reading recorded:* the HVAC model library is built from the picks, and a script uses a model where one fits, not on every script); 11 "we will decide this ourselves later" (the voice samples); 12 "agree" (the 12-minute minimum stays). Still open: whether "I read every one" (also Ray's line) stays in the ending.

### Operator decisions, 2026-10-27 (building the HVAC pack)

- **Build everything:** "please doe everything you can still do. get it ready. make the persona profile, the reference files, the price guide and so on. i want everything from your end done." *Reading recorded:* this covers the seven scanner gaps found in the diagnosis (core changes, each with a test), and "I read every one" stays in the ending as the plumbing pack has it (the KEEP list) until the operator says otherwise.
- **Roger the HVAC Guy's profile:** "adapt the persona profile of roger just so its the same but only diff is it appleis to hvac now." Built from Roger the Pipe Guy's profile with only the trade, the no-book CTA, the filter-check detail, the "depends the title" DIY line and the name bans changed.
- **No AI or faceless references:** "we dont want any ai or faceless for reference." No model, excerpt or voice sample in the HVAC pack comes from a faceless or AI-voiced video: not Ray Dutton's Garage, HVAC Exposed, Vent Exposed, Lost Survival Knowledge, grayfurnaceman (off camera), Got2Learn (a faceless voice-over), the operator's own channels or TheCheapFix. The pack keeps ten plumbing models from real people on camera (Silver Cymbal, Roger Wakefield, Arrow Pest Service, Nailed it).
- **More Silver Cymbal:** "why is there no silver cymbal also?" His AC-not-cooling video (`_b6p0fkWhCY`, 4.3M) was added as model R44 (with the techs' corrections from its comments labelled), and his AC drain video is a voice sample.
- **The reference list** (titles and channels) was shown to the operator for confirmation, as asked ("confirm with me which scripts u use as reference also").

### Operator decisions, 2026-10-27 (after the HVAC tests, `tests/iterations/iter-06/`)

- **The villain example line:** "up to you". Reworded in the HVAC and plumbing packs as two facts side by side, never joined with "so", "since" or "because" (the joined form read as a motive in HVAC test run 03).
- **Scanner checks:** "ok yes". Built: `require-if` (a carbon monoxide alarm or a gas smell brings every step from the price guide; HVAC pack) and the reframe split across two sentences, with "don't" instructions no longer counted (core, every channel; checks 71-72). The sentence cap (over 35 words, fix on sight on every channel) came with the electrical chat's P13, merged into `main` the same day; it isn't built twice.
- **A brief price that disagrees with the price guide:** "brief always wins". No gate flag; the price research corrects the briefs at the source instead.
- **Titles:** "title always wins also". Batch 1 #3 ("The $5 Filter ... Than the $30 One") and #14 ("$300") stay as they are; the scripts pay them honestly (say "under $10", "up to about $300").
- **The voice:** "same as plumbing voice", meaning the ElevenLabs voice (operator, the same day: "i meant voice as in the elevnlabs voice of the channel"): the same voice as Roger the Pipe Guy, as the profile already says. The voice samples stay provisional until the operator listens, and words per minute stays unset until the first voiceover.

### Operator decisions, 2026-10-27 (the electrical pack and Frederick Barnes)

- **Frederick Barnes is the electrical channel** ("we will do frederick for this"); Jack Redfield stays pinned as a possible second lane (niche-research `studies/electrical/`). **35 years** in the trade. **No book for now:** "CTA will literally just be a very short subscribe one". **Talking Head** script type.
- **Build the pack like plumbing, with electrical's own formats, emotions and reference scripts;** "core structures can be taken from plumbing as long as the necessary changes are made"; every variable reviewed in detail by checker subagents; "all our problems we faced in our plumbing and woodowrking script iteration sessions of scripting. account for them from now" (`studies/electrical/lessons-for-the-pack-2026-10-27.md`).
- **Model scripts:** "from the winners in recent months/years from the real channels that have over 1m views" (`studies/electrical/model-picks-2026-10-27.csv`).
- **Length:** "even 15-22 is sweet spot" (read as: the minimum stays 12 minutes, as plumbing; 15 to 22 is where to aim).
- **Villain:** "villain does not need to be necessary": used only where it fits.
- **Agreed as proposed (2026-10-27):** the brief can add safety but never remove power-off, verify-dead or the call-an-electrician line; named panel brands only with what CPSC or inspectors actually say; no "after all the houses I've worked in" lines, the tenure at most once; no swearing.
- **P11, the opening may carry one value promise** (an escalation, or "by the end of this video you'll know X and Y", never the first items in order): see `PROPOSALS.md` P11. Electrical only.
- **Confirmed later the same day:** the 12-minute minimum with 15 to 22 the aim ("ok to 1"); the ending, a one-line subscribe ask then the comment ask last, as plumbing's P5 ("ok to 2, anad we say we read every comment": the comment line says he reads every comment). Default kept, not asked: the research pack is not used (the brief and the facts guide are the fact source).

### Operator decisions, 2026-10-27, the electrical scripting chat (session 10): answers to E1-E6 and P12

Asked as multiple choice; the operator picked:
- **E1, P13's core checker fixes: "Yes, apply all".** The tenure bug (words and electrician phrasing), number words in the fact check, letter sets and two-way words judged once with a count ("live" added), the "3-in-1" false positive, voice tags in the script are fix-on-sight, `--final` fails a script under the length minimum, the scanner's ITEMS and SENTENCES report, `tools/verify_output.py` (run by the main session on every saved test output before the judge), the core evidence block's quoted lines (Items, Sentences, I-verdicts, Turns, Title word; every quote copied from the script), and **no sentence over 35 words on every channel** (fix-on-sight).
- **E2, numbers in words: "Yes, words".** Electrical writes volts, amps, watts, wire and cable sizes and plug codes in words; years stay digits (overrides row in the electrical pack).
- **E3, titles with another years figure: "No, title wins".** P13 item 7 is rejected: the locked "title numbers win" rule stands for Frederick too (a "30 years" title means 30 in that script).
- **E4, named companies: "Yes to both".** Offer rules §5's named-company ban covers CTAs, pitches, descriptions and pinned comments; in the body, named companies follow the claims policy. Federal Pacific's independent test results may be said with the source named (facts guide 9.15).
- **E5, Frederick's voice: ElevenLabs** (voice name and ID not given yet). **"Mark ready, check later"**, as Sam on 2026-10-24: Frederick is `ready`; the voice-check paragraph is in his profile for the operator to generate and report back.
- **E6, the electrical ideation skill's "after all the houses I've worked in": "No, leave it".** The script pack's scanner still bans the line.
- **P12, "doesn't X. It Y." as the one reframe: "No".** H21 stays as it is.
- **The eight library fixes from electrical test run 01** (`tests/iterations/iter-05/test-run-01/judge-report.md` L1-L8): the operator, "answer the questions yourself based on what you think is best". Claude said yes to all eight: the prove-dead order at a device (every tester checked live before and after; the plug-in tester seen lit before the breaker goes off; two-slot outlets; plate off, reachable terminals, device eased out, then every wire in view); look inside before the shopping step in any swap; the pack's plug and outlet example lines moved to other topics, with a 5-word guard on the pack's quoted example sentences (`example-guard: 5`); at least one sentence of six words or fewer per item and 12% across the script (the punctuated models' middle); "I" lines with the box open only as the stop-sign verdict or after the test; the first-item mark at 45 seconds for fix and how-to (lists still aim at 30); no "first, second, third" inside a numbered step; "lives" as a two-way word (core). Revisit any of these on the operator's word.
- **The electrical model library (2026-10-27):** the operator confirmed the models as structure only ("as long as they are structure only thats fine"; "good" to the unsafe on-camera parts being labelled banned) and removed six: those before 2022 ("remove the ones older than 2022": E08, E12, E17, E23, E38) and the science hobbyist ("remove the science one": E20). 31 models remain, all 2022 on; the six are kept in `studies/electrical/models-removed-2026-10-27/`. A14 (the LED glow) has no topic model now: the closest explainer is used.
- **Run 02's library fixes N1-N5** (`tests/iterations/iter-05/test-run-02/judge-report.md`), decided by Claude under the same instruction: yes to N1 (each half of the plug-in tester lit then dark; a two-slot outlet read live then dead; the two-probe tester's own live check), N2 (any later re-check repeats the order), N3 (rule 9: the open-box "I" line after the test that ends the step), N4 (a two-prong outlet's check after the power comes back) and N5 (a fix rung opens on a sense or a scene line); no to N6 ("close" as a two-way word: it would flag almost every script for a word that nearly always reads right).
- **Run 03's library fixes N7-N10**, decided the same way: yes to all four. The two-slot / won't-seat fallback is required in any outlet script; "open ground" is always explained (and caused by the missing wire, never the GFCI; facts guide 14.50); the checklist asks the buying step to answer every rule it raises and a GFCI's incoming power to go on the line screws; the evidence block's I-verdicts line names any "I" line said with the box open. The run 03 judge: ready to deploy once N7 and N8 are in, with no fourth full run needed (check the prove-dead step on the next real script).

### Operator decisions, 2026-10-27 (Werner relaunch)

- **Werner Finkbeiner is relaunched:** "we are relaunching werner. this means we have to get it into the current scripting format and give it a personality profile." This replaces "Werner Finkbeiner is stopped" (2026-10-22). His lines in the plumbing ideation skill and the thumbnails skill stay; the cleanup that waited for a yes is no longer needed.
- **Built the same day, pending:** `personas/werner-finkbeiner.md` on the plumbing pack, from his Notion page with the locked plumbing rules applied (no intro, no teases in the opening, no recaps, the comment line last, prices as P7); row 8 in `core/channels.md`; check 53. The questions that decide the open lines (W1-W12) and proposals P14 (his German background against the claims policy), P15 (the "Feierabend" sign-off) and P16 (the scanner's "German plumber" tenure gap) are in `drafts/werner-relaunch-DRAFT.md` and `PROPOSALS.md`. Baseline: `studies/plumbing/werner-baseline-2026-10/`.

- **The operator's answers to the relaunch questions (2026-10-27,** `drafts/werner-relaunch-DRAFT.md`**):** P14 approved ("allow it": the claims policy's "One approved heritage line"); 30 years ("good"); a trained plumber "but he doesnt need to mention it"; two soft details ("yes why not": the spring check, the screw tin); no sign-off, P15 (a) ("we just want a comment line"); "CTA to his book, no subscribe ask. we just want a basic quick CTA of what his german father old mentor taught him before passing" (a fixed father line, his one family detail, in a mid-video CTA of about 40-55 words); no topic limit ("its not relevant really"); no ideation edits ("we just need scripts here"). *Readings recorded:* "german father old mentor" read as his father, who taught him; "contractions can be allowed like BUT" read as joining words like "but" (already wanted), contractions staying off; both asked to confirm. The book PDF is shared but unreadable here (no text layer from Drive, over the download limit). P16 unanswered.
- **Second round, same day:** "not father, just old mentor. trade mentor it should be" (the CTA's fixed line is an unnamed trade mentor; the claims policy and offer rules now let an approved trade mentor stand in place of the one family detail); "ah maybe better to stay off contractions"; the book's full text pasted into the chat (indexed in `personas/books/werner-finkbeiner-book.md`). **Werner is ready.** The book's own first-person stories (a mother named Bertha, a neighbour Marcus, a Texas childhood home) don't fit his German background; they never go in a script, and the operator was told. P16 still unanswered.

### Operator decisions, 2026-10-27 (the drywall video)

- **R21, a drywall repair video, is a plumbing model, marked not plumbing** ("add as reference script in skills of plumbing with the caveat its not plumbing but we can take inspo from it"). It holds only the two opening moves the operator likes, with no script and no beat map ("i dont wnat these").
- **The escalation line (P17; P11 on its own branch), an option, not a rule:** "i simply like the way he clearly introduces the problem and explains the escalation of the video very clear and simple"; "yes its good as long as its not a hard rule and it can vary based on topic and format and there is still rotation in the hooks". Where a video runs from a small case to a big one, the opening can introduce the problem in one plain sentence and say in one more where the video starts and where it ends up. It names the two ends, never what an item holds, so P10 stands; it stands in for or carries the count line, and rotates like any opening shape. No name intro ("the hook just the hook not the naming himself"). Applied to `plumbing-scripts/SKILL.md` (test 46).

### Operator decisions, 2026-10-28 (the style niche study: Scarlet Sterling and Diane de Chambray)

From the operator's answers to the six questions in `drafts/style-study-plan-DRAFT.md` §4.
- **The plan is approved** ("yes good").
- **The repository question is still open:** the operator asked what it meant ("is this not main?"). Explained in chat; the discovery is collected in `studies/style/` here for now and moves to `KPMYT/niche-research` if the operator says so.
- **Faceless and AI channels:** "both we just study for now then we can come to conclusions after." Real and faceless channels are both collected and labelled; which ones may serve as models is decided after the study.
- **Our own channels:** "scrape then". The baseline comes from public data (uploads, views, transcripts, comments); no NexLev channel connection or old scripts.
- **English-language channels only.**
- **Floors as electrical:** videos from 2022 on; models from 1M+ views on real channels, 300K+ on faceless.
- **Two packs later:** hair and fashion as one pack; makeup and skincare as their own pack later ("that would make most sense"). Makeup and skincare channels are scanned in this study, labelled `adjacent`.

- **The script and comment study's mix is approved** (2026-10-28, "yes thats good for us to study"): about 40 videos by video type (style mistakes, hair mistakes and haircuts, thin hair, gray hair, body shape, single items, look expensive, the French angle, makeovers), real and faceless or AI both, plus **three copycat pairs** (the same title, one copy that broke out and one that didn't).
- **Purely style:** "so here were looking purley style. no makeup right?" The study and the coming pack cover hair and fashion (accessories and colors included); makeup and skincare videos are left out of the study. Both channels already publish some makeup titles; those wait for the makeup pack.

### Operator decisions, 2026-10-28 (the style study's findings and suggestions)

From the operator's reply to `studies/style/comparison/README.md`.
- **Three niche packs, not two:** "we will split channels across the 3 with some potentially being crossovers, hair makeup fashion. hair and fashion i believe will have more crossovers." *Reading recorded (to confirm):* hair, fashion and makeup are three packs; a channel can draw on more than one; this study feeds hair and fashion.
- **Real women are the source:** "they are who we really learn from they are the source material for script techniques and language used, how they target emotions. how viewers resonate with their message." **Model scripts come only from real women, from outliers of the last 12 months, 20-30 of them, and the operator verifies each one before it is added.**
- **The copycat notes are kept for later** ("ill ask for them later when we finish with the scripts"); not used for the scripts now.
- **The audience:** "we will be definitely leaning into the over 70 crowd. some titles will be written as over 50 and over 60." The operator asks whether the emotions differ by age, and suggests up to four brackets the script reads from the title (over 50, over 60, over 70, and no age = broad), "if there is a strong difference", since "they will still be all VERY similair".
- **The emotions drive it:** "we need to understand the driving emotions. they feel unheard, they feel frumpy, they feel like they are losing their spark as they age and we are giving them practical solutions to solve emotional problems … we turn their emotional problem and pain into a heard and easy to solve solution with our pracitcal tricks." The emotion rules are built from this niche's winners and comments, **not copied from plumbing** (suggestion 3).
- **Our scripts:** "yes this is ass. we need to do better here." Real hooks that engage and give reasons to watch, pay the title off quickly and hit clear emotional pain points; close the emotional gap; a more varied vocabulary.
- **Suggestions answered:** 1 not understood (explained in chat); 2 yes (the title's promise early, with a scanner check); 3 the emotion rules come from this niche's analysis; 4 yes (a first-person voice and one soft credential, no invented trade claims); 5 yes (ban the house vocabulary); 6 yes, but it depends on the title ("if the price mentions budget or cheap things"); 7 yes (comment questions about her); 8 per channel, set in the persona profiles; 9 yes (never shame; "old lady" or "granny" only as the feared look, flagged, at most once); 10 yes (no age slogans); 11 yes, "most of the time but we will touch on 50+ also sometimes"; 12 "potentially but maybe this comes from brief"; 13 real women only (above); 14 production noted.
- **Names:** the channel's name is **Scarlet Starling** ("the name is that though so scarlet starling"). "Vivienne Morgan" is a competitor AI channel. *Open:* our scripts and descriptions say "Scarlet Sterling", and the ideation skill "Scarlett Sterling".

- **Model sources widened (2026-10-28, same day):** "we can include him for sure. hes really good to understand what they like, understand hes a hair stylist himself" (Justin Hickox, a male hairdresser for women over 50); "for our study we can broaden to 24 months and even more for a few big outliers." *Reading recorded:* real people presenting to women over 50, men included, from the last 24 months, plus a few big older outliers. Voice samples stay with real women (a man's voice doesn't carry to a woman persona). Each model is still verified by the operator.

### Operator decisions, 2026-10-29 (the Werner and Frederick upload review)

From the review of the first library-made upload on each relaunched channel (`studies/recent-uploads-2026-10-29/`). The operator answered the review's points one by one.

**Werner (and every plumbing channel):**
- **Length, counted at the voice's real speed** ("lets push the length of all the plumbing scripts as a minimum please. they are all coming short"; asked whether to raise the minimum too: "Real speed, keep 12"). Every plumbing profile now sets its words per minute, measured from its three newest voiceovers on 2026-10-28: Roger 170, Mark 181, the Vintage Pipefitter 190, Werner 181. The minimum stays 12 minutes, now about 2,040 to 2,280 words. This replaces "Plumbing words per minute: not changed yet" (2026-10-25). Werner's toilet video (2,010 words) played in 11:06; the Vintage Pipefitter's five newest ran 11 to 12 minutes.
- **The trade's silence line in simpler words** ("its not necessarily bad but we can explain it in simpler words", on "Nobody in the trade will tell you about the flapper, because a man who knows the flapper does not call"). *Reading recorded:* the no-motive rule stands (two facts side by side, never joined by "because"); the pack gains a plain-words bullet with this line as the before. No scanner check for it.
- **One opening promise at most, and only one paid at the end of the video** ("we dont want that opening promise the you will know in 2 minutes for sure. the only way it can be accepted if its a single promise that is paid off END OF VIDEO"): P18. A promise with a time on it and "today you learn" fail in the scanner's opening (the first minute); two promises fail; one is judged.
- **A shorter hook built on a reference, and the kit named once** ("this is very bad. shorter hook more to the point. make sure we are using references. same with the tool kit being listed twice"): the plan names the model whose opening beats it follows; the first real tip, step or item by about 45 seconds at the profile's speed (the plumbing scanner now marks item one past 45 seconds, and "Level one" counts as a signpost); no tool list in the opening and each tool named once.
- **One small thing at the end, never a homework list, on every channel** ("agree with 5. audit our skills to account for this"): core `retention-mechanics.md` §14 and audit B9, the plumbing, electrical and HVAC packs and their plan templates; "tonight's homework" and its cousins are a core hard ban.
- **The scope line never says no plumber is needed when a step ends in a call** ("agree we can just remove the earlier promise"): pack text and a judged scanner flag.

**Frederick:**
- **Long steps are fine unless they hold two jobs** ("thats fine to be honest as long as its not waffling. but yes if within that step there are 2 steps in it, it can be split"): "One step, one job" in the step shape.
- **The three accuracy points** ("ok this is important to understand"): facts guide 1.17a (kitchen and bathroom circuits said by room), 4.30 (GFCI goes by where the new outlet sits), 6.19a (an AFCI receptacle covers an extension only at the first outlet of the existing circuit; the 2023 code text read).
- **The buying step adapts to what the viewer found** ("make sure the script is adaptive for this"): facts guide 1.18 (12-gauge on a 15-amp breaker is fine; 14 on 20 is the call) and the "look before you shop" rule.
- **Words per minute 162** ("ok, adjust this"), from his first electrical upload (3,223 words in 19:52); the 12-minute minimum is now about 1,950 words.
- **The lines that didn't survive the voice:** the operator asked for more detail ("elaborate on this"); explained in chat, no rule yet.

**Second round, same day:**
- **Pfusch stays** on Werner's German words for now ("leave for now"), though the voice said it "Fush" and "Whoosh".
- **Repeated topics on a channel are not the script library's job** ("not your problem"): no sibling check against the channel's own titles.
- **HVAC takes the plumbing opening rules, always modelled on winners** ("hvac - yes but always model off winners"): P18, the short hook by about 45 seconds, no tool list and the kit named once, no "no tech needed" scope line, the scanner keys; and every HVAC script now names at least one winning model, with the opening on a winner's beats (replaces "agree but not always needed", 2026-10-27). HVAC words per minute stays unset (still 150) until the operator says.
- **Talking-point briefs are enough for plumbing** ("thinner briefs are fine as long as they are talking points for now"): each talking point is built out with P7's fill-ins; NOT READY only when even that can't reach 12 minutes.

### Operator decisions, 2026-10-28, session 14 (the style models and the pack split)

From the operator's reply to S1-S5 and Q0 (`SESSION-HANDOVER.md`, session 12): "ok good, your call on the rest … We can also have a feceless section in this on 5-10 faceless outliers on other topics … hair fashion makeup seperate packs but for now hair and fashion will be one pack. the emotions are the same right? compare scripts … s3 - we dont mention the name anyway in the scripts … s4 - yes thats fine … s5 - ignore all for now, not your problem".
- **The model floors (Q0, P19):** "your call" read as a yes. Real-presenter style models are outliers (about 2.5x normal or more), 5:00+, about 70K+ views, last 24 months plus a few big older outliers, nothing before 2022. This replaces "1M+ views" for real style models; faceless keeps 300K+.
- **The picks (S1):** left to Claude. 28 real-presenter models (12 hair, 15 fashion, 1 French angle), `studies/style/models/approved-models.csv` (M01-M28); Rami Jabali and MAKEOVERGUY out; a targeted search for real jewelry, glasses and earring videos run (S1b).
- **A faceless section (new):** 5-10 faceless outliers on topics the real models don't cover (glasses, earrings, shoes, colors, the national lens, hacks, blouses), 300K+; F01-F08 in the same file. *Reading recorded:* structure only, never voice or wording, like plumbing's structure-only models; the real presenters stay the source for voice and emotion.
- **Packs (S2):** hair, fashion and makeup are separate packs in the end, but **for now hair and fashion are one pack** (as the study plan first had it). The operator asks whether the emotions are the same for hair and fashion: answered by comparing the scripts before the pack is drafted.
- **The name (S3):** the scripts never say the channel's name, so no spelling is needed in them.
- **Age brackets (S4):** one shared emotion set with a light over-70 lean (comfort, mobility, the older client), as `studies/style/comparison/07` suggests.
- **Production (S5):** "ignore all for now, not your problem". The accents, the disclosure line's "He" and the website link are not this library's work.

### Operator decisions, 2026-10-29, session 14 (the style pack diagnosis)

From the operator's reply to section 9 of `drafts/style-pack-diagnosis-DRAFT.md` ("1 yes 2 yes … 18 yes make it tts friendly").
- **The pack:** one hair-and-fashion pack, `style-scripts` (makeup later as its own pack). Both channels are **Talking Head**.
- **Scarlet Starling's credential:** one fixed, numberless line (for example "a lifetime of dressing well"); no age, no years, no career.
- **Diane de Chambray's origin:** one approved heritage line, fixed, "the way I was raised in Paris" (P14's shape, as Werner's German background); nothing checkable (no arrondissement, date, family, address).
- **Neither persona says her age, ever, nor speaks as "one of us"** ("so many of us", "women our age").
- **No sign-offs** ("no sign offs"): the script ends on the comment ask, as plumbing (P5). The old lines ("stay polished and stay sterling", "À bientôt") are banned.
- **The comment ask is about her** (her age and where she's watching from, a piece she has kept twenty years, the rule she was handed at 50), rotated; no "I read every one".
- **The book:** once mid-video after the first real payoff (60-90 words) and one line at the end. **No subscribe CTA** ("no sub cta. just ebook"). The operator is to paste both books' contents; *The French Way*'s "101" is unconfirmed until then.
- **Length:** at least 12 minutes, aim 12-16. **"I"** for opinions only, a guide of about 10 per 1,000 words, reported, never a fail. **Prices** only on budget titles; other brief prices are background.
- **Safety:** six defaults (dye patch test, heat, thinning hair, falls, no diet plan, glasses), "unless brief says otherwise": *reading recorded:* the brief wins over the defaults, as plumbing's brief does.
- **Brands:** "we can have opinions against brands". *Reading recorded:* an opinion said as hers ("I'd skip…") is allowed; a false or unsupported fact about a brand is still not (claims policy).
- **No special dated-facts rule** for trend titles. **Plumbing's named forward promises (P3) don't carry to style.**
- **The core scanner changes (P20) are approved:** the title-word check, style item signposts, style tenure words, the channel-intro ban in the core list, and the build script's unclosed code block.
- **French words:** "make it tts friendly": no accents; one or two widely known words a script, spelled for the voice.
- **The salon is never the enemy** ("salon is not the enemy", question 21): no stylist or salon as a villain, even in tone. *Reading recorded:* when a title names salons ("Cuts Hairdressers Won't Suggest"), the title's promise is paid as practical advice (what to ask for, what to check), never as blame. The other optional villains (the advice she was handed, the shop's default, the trend cycle) stand.
- **No ideation work yet** ("we dont need ideation yet", question 22): no list of Notion or ideation-skill lines to change for now.
- **The name is "Scarlett Starling"** ("scarlett it is written as", 2026-10-29): two t's. The profile is `personas/scarlett-starling.md`; earlier blocks and the study files say "Scarlet Starling" or "Scarlet Sterling" and are left as written. The name is never spoken in a script (S3).
- **Hooks get extra care** ("the hooks should be very much format carried from our reference and just applied. not long, clear to the point and triggering the right emotions"): each script's opening takes one real model's hook shape and applies it to the title, short and plain, aimed at the title's feeling (the pack's "The opening" and `references/hooks.md`).
- **Personal details:** "ignore the personal details. you can develop a few that would fit the content and be maleable enough": Claude drafts two or three per profile, soft, uncheckable and flexible.
- **The books:** the operator shared both PDFs (Drive folders, 2026-10-29); they are image-only, so their text is read by OCR for the book match.
- **After the first style tests (`tests/iterations/iter-07/`, 117, 121 and 116 of 140 against 65-68 for our old scripts):** the operator's answers to the fixes (asked in plain words after "your 1 - 8 are worded confusing"): 1 yes (the book's spoken title allowed in the copy guard; its numbers count as a fact source); 2 yes (the channel gate confirms a reply that clearly means one channel, "[exact name], right?", and gives a reason when it sends the list again: core `workflow.md` §1, every channel); 3 "yes but dont overdo it" ("age" and "weight" added to the title words; a title that clears the viewer is paid as plain permission; never a refrain); 4 yes (item length by count: 300-450 words in lists of five or fewer); 5 **"not necessarilly, we model off winning hooks for now still"** (no added feeling move: hooks stay a winning model's format, applied); 6 yes (Diane's "most" only for broad habits; "plenty of" for a specific piece; "women I know in Paris" banned); 7 yes (checks given plainly, item endings varied, no pronunciation guides in the script, one short face paragraph allowed in whole-look titles). The two tool fixes (verify_output.py's model quotes, CTA blocks out of the item counts) were Claude's own. Scarlett's voice provider is still to come.

### Operator decisions, 2026-11-06, session 16 (the P21 style rebuild)

- **The style hook** (drafts `drafts/p21-style/`, both pages): six beats in order, the first sentence rewording the title almost always ("harder push, stronger opener rewording title pretty much always"); certainty, no "may", "might" or "perhaps" in the hook; every hook sentence adds feeling ("we need to create more emotion in hook"); the competitor Paris Never Ages as the hooks' reference, beats only ("reference script of the french channel (not diane - the compatitor)"). The operator's chosen opener for the granny cut title: "If you've worn the same short and rounded set for years, it is aging you right now, and one of these seven cuts gives those years back at your very next appointment." ("i prefer this its very good").
- **No apology around a harsh title word** ("i would remove this - It's a harsh name, I know"): this replaces the 2026-10-31 rule that "granny" or "old lady" is flagged as harsh.
- **Lists of three at most** ("we dont want to ever read long lists like this ... max is rule of 3 for hook"): never more than three in a list in the hook; read every list by ear in the body.
- **Hold the reveal, in every hook, every niche** ("if our title is saying these 3 powders, we say powders ,we dont name them yet so we keep building curiosity until the actual reveal ... the same goes for the roger hvac guy hook ... keep this in mind always throughout all hooks"): when the title holds something back ("these 3 powders", "1 cup of this", "this $15 build", "the 8 things"), the opening says it the way the title does and names none of it, not even one of a list; each is named at its own reveal in the body. What the title itself names can be said. On every channel page (drafts `drafts/p21-*`).
- **Only these channels are active for scripts** ("the channels with no scrtip skill are NOT active"): the ones with script skills (woodworking, plumbing, electrical, HVAC, style). Home security, air travel, animals and philosophy are not active, so no script packs are built for them now.
- **The other niches take the simplification only** ("apply the style lessons yes but not the 6 beat hook just the case of simplification of skills"): plumbing, HVAC and woodworking are rebuilt the simple way (one page per channel, real models for flow, a short hard-rules check, optional things worded as optional); each keeps its own hook rules, not style's six beats. Reading: style's other hook rules (the title reworded, no softeners) stay style-only too.

### Operator decisions, 2026-11-06, session 16 (P21 applied: style, plumbing, HVAC, woodworking)

- **P21 applied** for style, plumbing, HVAC and woodworking ("yes use defaults"): the four packs and the nine channel pages are now the simple versions from `drafts/p21-style/`, `drafts/p21-plumbing/`, `drafts/p21-hvac/` and `drafts/p21-woodworking/` (one page per channel, real model transcripts read for flow, the title's brief, a short hard-rules `check.py`; for these channels the pack replaces `core/workflow.md` sections 2 to 6 and the other core files). The decisions each draft's README lists as "dropped" (counts and templates only) no longer apply to these channels; everything listed there as "carried" stands. The old packs and profiles are in `archive/pre-p21-2026-11-06/` (read-only). **Electrical stays as it is** (`electrical-scripts/`, `personas/frederick-barnes.md`), and so do `core/` and `script-writer` (apart from Sam's row in `core/channels.md`).
- **Sawdust Sam is dropped** ("sawdust sam is dropped"): channel row 6 is marked dropped, not ready, and kept for history; his profile and book are archived; his skill is no longer built.
- **The four defaults** (the operator accepted the recommended answers to the drafts' doubts):
  1. Dale keeps **exactly five** book mentions (the locked rule of 2026-10-20 stands; not "up to five").
  2. Roger the HVAC Guy's words per minute **stays unset**, counted at 150 for the 12-minute minimum.
  3. Woodworking **keeps the research-pack rule** (a research pack is a required input; "none" means the chat builds one).
  4. Plumbing **keeps its current seven models** (R04, R06, R13, R14, R15, R16, R18).

### Operator decisions, 2026-11-15, session 17 (P22: the Roger review, plumbing)

After the Roger review (`studies/recent-uploads-2026-11-15/`: stage 1 script read, stage 2 retention graphs, the winners check), for the **four plumbing channels** (Roger, Mark, Vintage, Werner; other niches unchanged). P22 in `PROPOSALS.md`; the draft with the exact wording is `drafts/p22-plumbing-hook-book-length-DRAFT.md`.
- **A DIY-for-cheap channel: rarely a plumber** ("WE RARELY want to suggest the viewer calls a plumber - We are a DIY channel. a diy for cheap channel"). No plumber in the opening (the "where the job stops being theirs" line and Werner's "honest limit" are gone). A call only for real danger: a gas leak (every step), live wiring, sewage backing up (the main line). Default (a), (b): the operator skipped the scope and the call-list questions; Claude took "all four plumbing channels" and "only real danger". The trade's price as the villain stays.
- **A reason to stay to the end** ("we need a reason to stay to the end also"): the opening's one promise (P18 kept) says what the last tip does, without naming it; the last tip pays it. No "stick around" wording.
- **Hold the reveal, harder** ("we keep saying the sexret powder until its reveal in teh video. ESPECIALLY if we are doing listicle"), and **open the next loop at once after the reveal** in a one-object video ("we must instatnly open another loop").
- **Count the tips** ("we want t count the tips"): the count in the opening, each tip numbered in the body.
- **The book: once, short, general** ("a 2-3 liner only. placed wherever is relevant most to it ... i wont mention it again after this"): two or three sentences, about 25 to 45 words (Werner's block 40 to 60 with the mentor line), after the step it fits best, no chapter, fix or page numbers, never again in the video. Replaces session 6's "a third in, never before the end of item 3" and the profiles' 60 to 80 words with pages. Werner: one marker block, not two.
- **The ending** ("the ending is a comment ask but a easy quick one"): the last tip with tonight's one thing, a quick easy comment question, "I read every one." (kept: "3 yes"). No book at the end. **The Vintage Pipefitter keeps his end subscribe line** ("2 no doesnt apply to vintage"; Claude's reading: only the subscribe-line question didn't apply to him, everything else in P22 does).
- **Length** ("a minimum of 14 mins - but it should be able to go up to 20//25 minutes IF there is enough meat"): 14 minutes at real speed is the floor, never the target; the brief sets the length, about 14 to 16 for a thin brief, 18 to 25 for a full one; never pad. Replaces 2026-10-29's "Real speed, keep 12". Default (c).
- **Approved:** "1 yes", "3 yes", "4 yes and pleas eshow me some example hooks and the rest"
- **After iter-19 (same day):** the count is named for what the tips are and said as what he's about to give them ("i dont like the 'there are nine numbered things in this video' we should word that such as 'there are 9 fixes/methods/xyz i am going to show you today and the ninth ......'"). The book line gets fuller: what the book goes deeper on and why (a "because"), who it's for (people who'd rather fix it themselves than pay an expensive plumber), and where (the top link in the description, the QR code). About 35 to 60 words; Werner's block about 45 to 75 with the mentor line. The operator's example, written for Roger, is on the pages as the shape only ("My book, One Hundred Old-House Fixes That Save You Thousands, goes deeper into toilets and the tank because there are more than just one type of toilet clog. It's for older houses and the people who'd rather fix them themselves than pay an expensive plumber. You can find it in the top the in the description or by scanning the QR code on screen."). The other hooks: "the others are good for now".
- **A thin brief never stops a script** ("if the brief doesnt have enough info. suppliment yourself. dont just claim not ready, OR just make it on the shorter end"): the writer builds out every point and adds what everyday plumbing sense and the price guide support, never an invented dose, price, statistic or claim, and lands at about 14 to 16 minutes. Claude's reading: 14 minutes stays the floor ("the shorter end" of 14 to 25); NOT READY is kept only for no brief, or a brief that can't carry the title's main promise.
- **`script-writer` updated for the simple packs** (the operator: "script writer skill not chnaged?"). P21 had left it on the October hand-off (follow `core/workflow.md` to the end, the old scanner commands with plumbing files that no longer exist). Now, after START and the channel question, plumbing, style, HVAC and woodworking go straight to their pack's steps and `check.py`; electrical runs as before (P21's own plan, SESSION-HANDOVER session 15, next action 6). Style rows 10 and 11 set **ready** in `core/channels.md`, matching the account's `script-writer` (set ready by another chat on 2026-10-31; the session 15 rule: the account versions are current where they differ). Sawdust Sam off the description. (a test round, iter-19, one script per channel, before the skills are rebuilt and sent).

### Operator decisions, 2026-11-17, session 17 (P23: the style review)

After the style review (`studies/recent-uploads-2026-11-16/`), for **Scarlett Starling and Diane de Chambray only**. P23 in `PROPOSALS.md`; the draft is `drafts/p23-style-reveal-shape-turns-DRAFT.md`.
- **Makeup tips are fine** ("i dont care if makeup tips creep in"). The P21 style pages already allowed them; a title wholly about makeup still stops with NOT READY (not asked yet). The ideation batch-mix cap on makeup titles stays.
- **No answer given away early** ("we cant have answers be given away early"): the hook names no tip and no rule; a "one mistake" video shows the mistake, not the fixing rule; the signpost names the question, not the answer; a bridge never names the next answer.
- **No one-template tips** ("we dont want this: Every tip runs one template."): tips open and end differently; no beat names as lines ("the rule I always give", "my rule", "the rule is ... the result is"); a line in three tips is rewritten; tips differ in length.
- **The voice's turns** ("The voice lost its turns. this is not good"): most tips turn at least once (belief, then "but" the truth); the style check fails under 2.5 "but" per 1,000 words, a floor, not a target.
- **Into ideation, style only** ("push it to the style ideation and ideation core ensuring it only effects style scripts here"): `style-ideation` §4b (briefs give each item its problem with the answer kept apart, a fact of its own, and a belief and the truth; season and two-week repeats), and one style-only pointer in `ideation-core` `rules-and-specs.md` §4. `style-ideation` was not in this repo: it is copied from the account's synced copy (2026-11-17) into `ideation/style-ideation/` and now builds from here. Its home was `KPMYT/niche-research`; that copy should be synced from this one.
- **Not yet answered:** the plumbing fixes for style (P23 draft §5, a to f: the reason to stay, the book once and short, the comment rotation, the design-lines cap, 14 minutes, the shorter hook), makeup-only titles, and the template and turns checks for plumbing.

### Operator decisions, 2026-12-08, session 18 (P24 and P25: the cheat sheets and the reference transcript, plumbing)

For the **four plumbing channels only**. P24 and P25 in `PROPOSALS.md`.
- **One free cheat sheet, no book** (P24): each script has exactly one CTA, a free cheat sheet matching the video's topic, in the top link of the description; signing up adds them to the email list; the book is sold by email only and is never mentioned in a script. The script-writer picks the sheet from the title and brief (the VA may override, never has to), in the operator's priority order, Sheet 00 when unsure, never a new sheet; it shows `CHEAT SHEET: NN Name, because ...` at the top. The CTA: after the main value, never in the opening or the outro, four beats, the closing line word for word ("It's free to download, and it's the top link in the description."; Mark and Werner: "It is ... it is ...", "3 yes"), about 15 seconds (fails over 17, "thats fine"), never a website, the book, scarcity, the email list or a QR code. ~~The script never contradicts the sheet; if the inputs would, it stops and says so.~~ Replaced the same day, after iter-22: the brief and the reference win (below). Under the script: the description's first two lines and a pinned comment.
- **Werner:** one marker block around the CTA, `===START CTA(Cheat Sheet)===` ... `===END CTA===`. His mentor line is dropped ("drop").
- **Subscribe line on all four** ("we now are allowed for subscribe asks, you can make a few variations ... always max 2 sentences, more often than not we do 1 sentence"): once, roughly in the middle (40% to 60%), never next to the cheat sheet (a tip, or about a minute of speech, between them: Mark's iter-19 list has a first tip running from 4% to 62%, where a whole tip between them can't fit); the Vintage Pipefitter's end line moves to the middle. The comment ask and "I read every one." stay last.
- **The outro is short** ("the last tip should be at 95% words where it ends ... the outro should be short and concsie after the last tip"; "we are only talking about plumbing here"): the check fails an outro over 8% of the words.
- **The reference transcript** (P25, plumbing only for now): the brief tags its reference video TOPIC (process), TOPIC (list) or FORMAT, and the VA pastes the transcript at START. TOPIC: follow their steps (process) or their items (list: their first one or two first, our extras spread between theirs, their item last; a shorter list takes their most valuable, opening on their item one, "d - yes"), in our words. FORMAT: structure and segment lengths only, never their information, feelings or language. The brief is optional with a TOPIC reference; only when our title twists theirs does it carry `ADD:` and `CHANGE:` ("this will not be invented too often").
- **Ideation:** briefs name no sheet and no book match.
- **The brief and the reference always win over the sheet** (after iter-22, where three scripts differed from their sheet on a dose, a routine or a safety step, all from the briefs: "the brief / comeptitors transcript always wins"). The script follows the brief or the reference where a sheet differs; the sheet is never a reason to stop or to change a line; it only decides the CTA, whose beat 3 comes from a part of the sheet the script agrees with. The pack's and the pages' own safety rules still apply to a reference's steps.
- **Two exceptions to "the brief and the reference win"** ("1.2 yes agreed", answering: a safety rule that holds whatever the brief says; drop a competitor's claim a sheet says is false): (1) a drain with chemical cleaner in it is never plunged, snaked or opened (trap, pivot nut, cleanout), whatever the brief or the reference says (iter-22: Werner's brief had the nut off with cleaner in the drain); `check.py` fails it. (2) A reference's claim that a cheat sheet says is false or doesn't work is left out (a different dose, method or schedule is not false: theirs stands); a list item whose main claim is false is replaced. Read as answering questions 1 and 2 of the 2026-12-08 message; revisit if the operator meant otherwise.
- **Sheet 00's name** ("change 00s name"): "Home Plumbing Survival Cheat Sheet", so the video says "my Home Plumbing Survival Cheat Sheet", not "...Survival Sheet Cheat Sheet". Changed in `cheat-sheets.md` (with a note there); the PDF's title should match.
- **The iter-22 fixes** ("yes we can save update the skills and push", to the list offered: own words with a reference, variety in the CTA and subscribe wording, two check bugs): say it in our own words, never their sentences reworded (the check warns at six or more runs of five of their words); CTA beats 1 and 2, the subscribe line and the count sentence worded fresh each video; a recap near the end fails; "go back to step six" inside a step is not a new tip; the NOT READY reply for a missing transcript says how to copy one from YouTube.
- **The video description** (2026-12-14: "i want to save the skills such that it outputs a description of the video after it also ... the top of the description will be the free sheet link and then just a seo and keyword filled ... one para summary of the script"): every plumbing script ends with `DESCRIPTION:`, line one `FREE [Sheet name] Cheat Sheet: [link]` with this channel's own link for the chosen sheet (the operator's eight links per channel, on each persona page; same slugs everywhere: survival, unclog, neverclog, toilet, remedies, fittings, limescale, waterheater), then one paragraph (about 80 to 150 words) summing up only what the script covers, with the search words. No book, other link, hashtags, keyword list or timestamps. The pinned comment stays as it was.
- **Base:** this session built on `claude/vigilant-pasteur-no72zf` (session 17, never merged into `main`; it matches the account's plumbing skills) by fast-forward ("1 - yes"), and re-copied the account's `plumbing-ideation`.

### Rejected, so they don't come back

- **An API pipeline:** too expensive.
- **Team plan seats for VAs:** VAs use their own Claude or Cowork accounts.
- **An automatic rotation-log file:** VAs work on different PCs.
- **Twin-channel cross-checks.**
- **Adding faceless competitors.**
- **Jokes.**
- **Retention coaching.**
- **The Four Pillars header.**
- **Hourly framing.**
- **Fixed CTA lengths, or e-book-only CTAs.**

## 4. Competitor findings worth keeping (woodworking)

- **Script length:** winning scripts ran 1,135-2,408 words, about 1,900 typical. Dale's and Hank's ran about 2,900.
- **Specific numbers per minute:** about 5.5 for the winners, against 2.9 (Dale) and 3.8 (Hank).
- **Words spent on build steps:** about 44% for the winners, against 21-25% for Dale and Hank.
- **First-person "I" per 1,000 words:** about 28 for the winners (they're real people). Dale about 4, Hank about 7.
- **Channel intro:** never, for the winners. Dale and Hank had one in every video.
- **Retention teases:** none for the winners. Dale averaged three per video.
- **Words spent on CTAs:** about 45-65 for the winners, about 125-130 for Dale and Hank.
- **Comments:** about 40% of Dale's and 36% of Hank's were "AI" or "fake" remarks. The most-liked complaints were about narration not matching the footage.
- **Hank's faceless versus avatar results** were confounded (best-of against all, different video ages). Don't treat them as evidence.

## 5. Known limits

- **The scanner's number check matches values, not meanings.** "40 pieces" can match a $40 price. For plumbing it reads the brief and the price guide together, and the guide holds so many figures that an invented price near any of them passes: the audit's D4 (each price named to the brief or the guide row) is the real check.
- **Facebook Marketplace's fee for shipped orders** isn't settled in published sources. The research pack must verify it every time.
- **No real end-to-end run has happened yet.** Persona profiles and the research stage don't exist yet.
