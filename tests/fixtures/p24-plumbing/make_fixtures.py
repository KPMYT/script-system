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
        desc="Find the fault from what your toilet is doing: clogs, running, weak flush, leaks at the base, with the fix for each.",
        pin="If your toilet is doing something odd, grab the free Toilet Troubleshooter Cheat Sheet, link at the top of the description."),
    "mark": dict(rm=r"^My book, Fifty Easy[^\n]*\n\n?", before="Number three", type="Classic",
        sheet="04 The Remedy Chart", why="the video compares cleaning powders, and the chart covers every household cleaner and the mixes never to make",
        cta="That is the scrubbing cut to minutes. Next time you reach under the sink, start with my Remedy Chart Cheat Sheet. It shows which cleaners to keep off natural stone and aluminum. It is free to download, and it is the top link in the description.",
        sub="If you would like more fixes like this one, please consider subscribing.",
        desc="What each household cleaner is good for, where not to use it, and the mixes you must never make.",
        pin="Before you mix anything under your sink, read the free Remedy Chart Cheat Sheet, link at the top of the description."),
    "vintage": dict(rm=r"^If you want more of the cheap old ways[^\n]*\n\n?", before="Number three", type="Classic",
        sheet="02 The Never-Clog Routine", why="the video is about what never goes down a drain, and the routine is the prevention that follows it",
        cta="And that drain stays clear. Next time you're at the sink with something you shouldn't pour, start with my Never-Clog Routine Cheat Sheet. It's got the whole routine on one page. It's free to download, and it's the top link in the description.",
        sub="If this is helping you so far, subscribing to the Vintage Pipefitter is the best way to keep these coming.",
        desc="A few minutes a week that keep every drain in the house running clear: what never goes down, and the routine.",
        pin="The whole routine that keeps your drains clear is on one page in the free Never-Clog Routine Cheat Sheet, link at the top of the description."),
    "werner": dict(rm=r"===START CTA\(.*?\)===\n.*?===END CTA===\n\n?",
        swap=("If anyone poured a chemical drain cleaner down this sink, put on gloves and goggles before the nut comes off, because what comes out of that pipe can burn skin and eyes.",
              "If anyone poured a chemical drain cleaner down this sink, do not take the nut off at all, because what comes out of that pipe can burn skin and eyes."), before="Number four", type="Talking Head",
        sheet="02 The Never-Clog Routine", why="a stuck stopper is upkeep, and the routine has the stopper clean every three months",
        cta="===START CTA(Cheat Sheet)===\nThat is the stopper moving again. The next time a drain starts to slow, start with my Never-Clog Routine Cheat Sheet. It has the whole routine on one page. It is free to download, and it is the top link in the description.\n===END CTA===",
        sub="If you are finding this valuable so far, please consider subscribing. It helps me bring you more content like this.",
        desc="A few minutes a week that keep every drain in the house running clear, from the strainers to the yearly checks.",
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
           f"DESCRIPTION (first two lines):\nFREE {name} Cheat Sheet: [link]\n{k['desc']}\n\nPINNED COMMENT:\n{k['pin']}\n")
    open(f"{OUT}/{c}.txt", "w").write(out)
