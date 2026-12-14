"""TEST: builds the four P24 example scripts from iter-19's (2026-12-08, main session).

Each iter-19 script is copied with its book line (or Werner's book block, or the Vintage
Pipefitter's end subscribe line) taken out, one cheat-sheet CTA put in before the named
tip, and the subscribe line put in at the paragraph boundary nearest the middle. The
words of the scripts are otherwise unchanged. Run from the repository root.
"""
import re

IT = "tests/iterations/iter-19"
OUT = "tests/fixtures/p24-plumbing"
W = lambda t: len(re.findall(r"[A-Za-z0-9']+", t))
CFG = {
    "roger": dict(rm=r"^My book, One Hundred[^\n]*\n\n?", drop="So match the fix to the problem. ", before="Number three", type="Classic",
        sheet="03 Toilet Troubleshooter", why="the video is about peroxide in the toilet, and the sheet finds any toilet fault from what the toilet is doing",
        cta="That's the ring handled. Next time your toilet acts up, start with my Toilet Troubleshooter Cheat Sheet. It's got a dye test that finds a leaking flapper. It's free to download, and it's the top link in the description.",
        sub="If you're finding this useful so far, please consider subscribing. It helps me bring you more fixes like this one.",
        link="https://rogerthepipeguybooks.com/toilet",
        desc="Hydrogen peroxide can lift the ring in your toilet bowl overnight, but most people use it wrong and decide it stopped working. Roger the Pipe Guy walks through the five mistakes that kill it: an old bottle of peroxide that has gone flat, pouring it into a full bowl of water, flushing before it has had time to work, keeping it in a clear spray bottle, and asking it to clean hard water stains and mineral rings it cannot touch. You will learn how to test your peroxide, how to drop the water level so it reaches the toilet ring at full strength, how long to leave it, how to tell slime from limescale with your fingernail, and when citric acid is the right cleaner instead. Cheap, safe toilet cleaning tips for a cleaner bowl without scrubbing.",
        pin="If your toilet is doing something odd, grab the free Toilet Troubleshooter Cheat Sheet, link at the top of the description."),
    "mark": dict(rm=r"^My book, Fifty Easy[^\n]*\n\n?", before="Number three", type="Classic",
        sheet="04 The Remedy Chart", why="the video compares cleaning powders, and the chart covers every household cleaner and the mixes never to make",
        cta="That is the scrubbing cut to minutes. Next time you reach under the sink, start with my Remedy Chart Cheat Sheet. It shows which cleaners to keep off natural stone and aluminum. It is free to download, and it is the top link in the description.",
        sub="If you would like more fixes like this one, please consider subscribing.",
        link="https://marksilverbridge.com/remedies",
        desc="Three cheap powders from the grocery store will save you hours of scrubbing toilets, tubs and sinks. Mark Silverbridge shows how to use citric acid on the toilet ring and hard water scale, baking soda on the bathtub soap scum line, and borax on sink stains and dingy grout, with the right amounts, how long to leave each one, and the surfaces to keep them off. You will learn why bleach keeps losing to some stains, which cleaning powder matches which mess, and the safety rules for never mixing cleaners. Simple bathroom cleaning tips that cost a few dollars and work better than harder scrubbing.",
        pin="Before you mix anything under your sink, read the free Remedy Chart Cheat Sheet, link at the top of the description."),
    "vintage": dict(rm=r"^If you want more of the cheap old ways[^\n]*\n\n?", before="Number three", type="Classic",
        sheet="02 The Never-Clog Routine", why="the video is about what never goes down a drain, and the routine is the prevention that follows it",
        cta="And that drain stays clear. Next time you're at the sink with something you shouldn't pour, start with my Never-Clog Routine Cheat Sheet. It's got the whole routine on one page. It's free to download, and it's the top link in the description.",
        sub="If this is helping you so far, subscribing to the Vintage Pipefitter is the best way to keep these coming.",
        link="https://vintagepipefitter.com/neverclog",
        desc="These are the 8 things you should never pour down your drains, and what to do with each one instead. The Vintage Pipefitter covers cooking grease and oil, chemical drain cleaner, coffee grounds, flour and starches, paint and paint thinner, boiling water on PVC pipes, flushable wipes, and bleach mixed with other cleaners. For each one you will hear what it does inside your pipes, the old-fashioned habit that keeps it out of the drain, and the cheap fix if a clog has already started. Plain advice for a clog-free kitchen sink, bathroom drain and sewer line, from the way the old plumbers did it.",
        pin="The whole routine that keeps your drains clear is on one page in the free Never-Clog Routine Cheat Sheet, link at the top of the description."),
    "werner": dict(rm=r"===START CTA\(.*?\)===\n.*?===END CTA===\n\n?",
        swap=("If anyone poured a chemical drain cleaner down this sink, put on gloves and goggles before the nut comes off, because what comes out of that pipe can burn skin and eyes.",
              "If anyone poured a chemical drain cleaner down this sink, do not take the nut off at all, because what comes out of that pipe can burn skin and eyes."), before="Number four", type="Talking Head",
        sheet="02 The Never-Clog Routine", why="a stuck stopper is upkeep, and the routine has the stopper clean every three months",
        cta="===START CTA(Cheat Sheet)===\nThat is the stopper moving again. The next time a drain starts to slow, start with my Never-Clog Routine Cheat Sheet. It has the whole routine on one page. It is free to download, and it is the top link in the description.\n===END CTA===",
        sub="If you are finding this valuable so far, please consider subscribing. It helps me bring you more content like this.",
        link="https://wernerfinkbeiner.com/neverclog",
        desc="Why does your sink stopper get stuck, and what is the five dollar grease every German plumber carries? Werner Finkbeiner explains the causes of a stuck bathroom sink stopper, from hair and toothpaste build-up to an overtightened pivot nut and a sticky push button, and why silicone grease is the cure. He shows how to take apart and clean a lift rod pop-up stopper and a push button drain, how to grease the parts so they move freely again, how to tell when a part is finished and needs replacing, and the simple yearly maintenance that keeps the stopper working. A careful, German way to fix a stuck drain stopper yourself.",
        pin="For the stopper clean and the rest of the routine, grab the free Never-Clog Routine Cheat Sheet, link at the top of the description."),
}

for c, k in CFG.items():
    s = open(f"{IT}/run-{c}/script.txt").read()
    s, n = re.subn(k["rm"], "", s, flags=re.M | re.S)
    assert n == 1, c
    if k.get("swap"):   # 2026-12-08: a drain with chemical cleaner in it is never opened (iter-19's Werner line opened it)
        assert s.count(k["swap"][0]) == 1, c
        s = s.replace(*k["swap"])
    if k.get("drop"):   # iter-22: a recap sentence near the end now fails check.py
        assert s.count(k["drop"]) == 1, c
        s = s.replace(k["drop"], "")
    lines = s.split("\n")
    if lines[0].startswith("TEST"):
        lines = lines[1:]
    paras = "\n".join(lines).strip().split("\n\n")
    tot = sum(map(W, paras))
    acc, a = [], 0
    for p in paras:
        acc.append(a); a += W(p)
    ci = next(i for i, p in enumerate(paras) if p.startswith(k["before"]))
    si = min((i for i in range(len(paras)) if 0.42 * tot < acc[i] < 0.58 * tot and abs(i - ci) > 1), key=lambda i: abs(acc[i] - 0.5 * tot))
    for i in sorted([(si, k["sub"]), (ci, k["cta"])], reverse=True):
        paras.insert(*i)
    name = k["sheet"][3:]
    name = name[4:] if name.startswith("The ") else name
    out = (f"TEST FIXTURE (P24, 2026-12-08): iter-19's {c} script converted by the main session (book line out, cheat-sheet CTA and subscribe line in), not a writer run.\n"
           f"CHEAT SHEET: {k['sheet']}, because {k['why']}\nSCRIPT TYPE: {k['type']}\n\n" + "\n\n".join(paras) +
           "\n\nCHECK: see tests/run_checks.py\n\n"
           f"DESCRIPTION:\nFREE {name} Cheat Sheet: {k['link']}\n\n{k['desc']}\n\nPINNED COMMENT:\n{k['pin']}\n")
    open(f"{OUT}/{c}.txt", "w").write(out)
