#!/usr/bin/env python3
"""The hard-rules check for plumbing scripts (P21, the simple way; P24 cheat sheet, 2026-12-08).

Usage:
    python3 check.py SCRIPT --channel roger|mark|vintage|werner --title "LOCKED TITLE"
                     [--brief BRIEF] [--reference TRANSCRIPT ...] [--sheet "03"]
                     [--models DIR] [--prices FILE] [--sheets FILE]

SCRIPT may be the script alone or the whole output. The sheet comes from the
output's "CHEAT SHEET:" line, or from --sheet when the script is saved alone.
A brief, a reference transcript or both must be given (P25: a TOPIC reference
may stand without a brief).

It checks only hard rules and never asks for a line to be added to meet a count:
length at the channel's real speed, the one cheat-sheet CTA (its four beats,
the closing line, its sheet, its place and length), the subscribe line in the
middle, the short outro after the last tip, banned lines, the safety
requirements, prices against the brief and the price guide, the voice, lists in
the opening, and copying from a model or the reference.
FAIL lines must be fixed; INFO lines are for reading only.
The last line is "RESULT: PASS" or "RESULT: FAIL (n)".

Not checked, on the operator's word (2026-10-21, "dont even flag them"): boiling
water and dry washing soda. The brief wins on safety; the page carries the defaults.
"""
import argparse
import math
import os
import re
import sys

MAX_SENTENCE = 35
COPY_RUN = 8                    # words in a row shared with a model
CLOSE_RUN, CLOSE_WARN = 5, 6    # P25: runs of 5 of a reference's words; at 6 or more, a NOTE to rewrite in our own words
MIN_MINUTES = 14               # P22, 2026-11-15: 14 minutes is the floor, never the target
SWEET_MAX_MINUTES = 25

# P24 (operator, 2026-12-08): one free cheat sheet per video, no book.
# the description's first line links the chosen sheet on the channel's own site (operator, 2026-12-14; the persona pages list them)
SHEET_LINK = {"00": "survival", "01": "unclog", "02": "neverclog", "03": "toilet", "04": "remedies", "05": "fittings", "06": "limescale", "07": "waterheater"}
TITLE_STOP = {"this", "that", "these", "those", "your", "with", "from", "will", "what", "when", "they", "them", "have", "been", "every", "never", "things", "thing", "should", "would", "could", "just", "into", "about", "more", "than", "here", "there", "it's", "you've", "don't", "doesn't", "isn't", "carries", "works", "work"}
DESC_MIN, DESC_MAX = 50, 200    # the description's paragraph, in words (aim for about 80 to 150)
CLOSE_LINE = {True: "It's free to download, and it's the top link in the description.",
              False: "It is free to download, and it is the top link in the description."}  # no-contraction voices (Mark, Werner)
CTA_START_MIN = 0.25           # the CTA starts after the first 25% of the words...
CTA_END_MAX = 0.85             # ...and ends before the last 15%
CTA_SECONDS_FAIL = 17          # about 15 seconds or less (operator: "thats fine" to fail over 17, note over 15)
CTA_SECONDS_NOTE = 15
SUB_START, SUB_END = 0.40, 0.60  # the subscribe line, roughly in the middle
SUB_GAP_MINUTES = 1            # never next to the cheat sheet: a numbered tip, or about a minute of speech, between them
END_RECAP = (r"\bput (?:the|all|those|these) (?:\w+ )?(?:together|side by side)\b|\bthink (?:back )?(?:about|to) where (?:this|we|it|all this) started\b"
             r"|\b(?:let'?s|let me|we'?ll) (?:go|run|walk) back (?:over|through)\b|\bmatch the (?:fix|cure|cleaner|powder|tool) to the (?:problem|job|stain)\b|\bso there (?:it is|you have it)\b")
OPEN_DRAIN = (r"\b(?:nut|trap|cleanout) (?:comes|come) off\b|\b(?:take|takes|taking|pull|pulls|pulling|get|getting) (?:the |that )?(?:trap|pivot nut|nut|cleanout cap|cleanout|u-bend) (?:off|out|apart)\b"
              r"|\b(?:remove|removing|unscrew|unscrewing|loosen|loosening|open|opening) (?:the |that )?(?:trap|pivot nut|slip nut|cleanout|u-bend)\b|\btake (?:the )?drain apart\b")
NEVER_OPEN = (r"\b(?:never|don'?t|do not|not)\b[^.!?]{0,60}\b(?:open|take|remove|unscrew|loosen|pull)\w*\b[^.!?]{0,40}\b(?:trap|nut|drain|pipe|cleanout)"
              r"|\b(?:never|don'?t|do not)\b[^.!?]{0,30}\b(?:plunge|snake),? (?:or )?(?:open|take)")
OUTRO_MAX = 0.08               # the last tip runs to about 95%; the outro after it stays short
WERNER_START = "===START CTA(Cheat Sheet)==="

CONTRACTION = r"\b\w+(?:n't|'re|'ve|'ll|'d|'m)\b|\b(?:it|that|there|here|what|he|she|who|let|where|how|why|when|nothing|something)'s\b"
COMMENT_END = r"\bI read every ?one\b"

CHANNELS = {
    "roger": {
        "name": "Roger the Pipe Guy", "site": "rogerthepipeguybooks.com", "wpm": 170, "type": "classic",
        "tenure": 45, "contractions": True,
        "facts": set(),
        "ban": [
            (r"\broger the hvac guy\b|\bmy (?:hvac|heating) channel\b", "the other Roger channel (the two never mention each other)"),
            (r"\bhere(?:'?s| is) the part (?:people skip|nobody tells you)\b", "a stock line ('here's the part people skip')"),
        ],
        "once": [
            (r"\bfirst saturday\b", "his first-Saturday drain check"),
        ],
    },
    "mark": {
        "name": "Mark Silverbridge", "site": "marksilverbridge.com", "wpm": 181, "type": "classic",
        "tenure": 40, "contractions": False,
        "facts": set(),
        "ban": [
            (r"\bhere(?:'?s| is) the part (?:people skip|nobody tells you)\b", "a stock line ('here is the part people skip')"),
        ],
        "once": [],
    },
    "vintage": {
        "name": "The Vintage Pipefitter", "site": "vintagepipefitter.com", "wpm": 190, "type": "classic",
        "tenure": 45, "contractions": True,
        "facts": set(),
        "ban": [
            (r"\buncle ray\b", "a named mentor (none)"),
        ],
        "once": [
            (r"\bI'?ll tell you\b", "his aside 'I'll tell you'"),
            (r"\bnow here'?s the thing\b", "his aside 'now here's the thing'"),
            (r"\bhere(?:'?s| is) the part (?:people skip|nobody tells you)\b", "his aside 'here's the part people skip'"),
        ],
    },
    "werner": {
        "name": "Werner Finkbeiner", "site": "wernerfinkbeiner.com", "wpm": 181, "type": "talking",
        "tenure": 30, "contractions": False,
        "facts": set(),
        "ban": [
            (r"\bI(?:'m| am) Werner\b|\bmy name(?:'s| is) Werner\b|\bWerner Finkbeiner here\b", "a name intro"),
            (r"\bFinkbinder\b|\bFinkbiener\b|\bFinkbeimer\b|\bVerner\b", "a near-miss name"),
            (r"\beuros?\b", "a price in euros"),
            (r"\bBertha\b|\bMarcus\b|\bTexas\b", "the book's own stories"),
            (r"\bI once paid\b|\bninety-five dollars? to turn\b|\bthe first house I owned\b", "the book's own first-person stories"),
            (r"\bwhen I (?:came|moved|arrived) (?:to|in) (?:America|the States|the US|the United States)\b|\bmy first (?:year|winter|house|apartment) in (?:America|the States)\b", "an arrival story"),
            (r"\b(?:I grew up|back home|at home|my hometown|my village|where I come from) in (?:Munich|Berlin|Hamburg|Stuttgart|Cologne|Frankfurt|Bavaria|Swabia|the Black Forest|Saxony|Hesse)\b", "a hometown"),
            (r"\bmy (?:Meister|master'?s (?:certificate|exam|title)|apprenticeship|licen[cs]e|journeyman)\b", "a credential claim"),
            (r"\b(?:illegal|against the law|banned|forbidden) in Germany\b|\bGerman law (?:says|requires|forbids|bans)\b", "a German law claimed"),
            (r"\blederhosen\b|\boktoberfest\b|\bbratwurst\b|\bsauerkraut\b|\bdanke\b|\bja\b|\bnein\b|\bachtung\b|\bwunderbar\b", "comedy German or a national cliche"),
            (r"\bthe honest part I promised\b|\bthat number comes right after\b|\bat the very end, this same\b", "his old tease lines"),
            (r"\bthree small things for this week\b|\bthey were never separate (?:tricks|items|things)\b|\bhalfway,? and worth (?:one|a) look back\b", "his old recap moves"),
            (r"\bthe free in that name\b|\bfree repairs\b", "his old book line"),
            (r"\benough for today\b", "his old sign-off"),
            (r"\bhere(?:'?s| is) the part (?:people skip|nobody tells you)\b", "a stock line"),
        ],
        "once": [
            (r"\bFeierabend\b", "Feierabend"), (r"\bmy friend\b", "'my friend'"),
            (r"\bPfusch\b", "Pfusch"), (r"\bOrdnung\b", "Ordnung"),
        ],
    },
}

RELATIVES = r"\bmy (?:father|dad|mother|mom|papa|mama|grandfather|grandmother|grandpa|grandma|opa|oma|uncle|aunt|wife|husband|son|daughter|brother|sister|family|parents|kids)\b"
GERMAN_WORDS = ["Feierabend", "Ordnung", "Werkstatt", "Handarbeit", "Sparsamkeit", "Wartung", "Vorsorge", "Pfusch", "Werkzeug", "Hausmittel"]
WERNER_DETAILS = [
    (r"\bI grew up in Germany\b|\bgrowing up in Germany\b|\bthe way I (?:was|got) trained\b|\bhow I was trained\b", "his German upbringing or training"),
    (r"\bthe heating goes off\b|\bspring check\b", "his spring check"),
    (r"\bscrew tin\b|\btin (?:on|from) the shelf\b|\bin the tin\b", "the screw tin"),
]

COMMON_BAN = [
    (r"\btoday,? (?:we'?re|we are|I'?m|I am) going to\b|\bin (?:today'?s|this) video,? (?:I|we)(?:'ll| will|'m| am|'re| are) (?:going to )?(?:show|teach|cover|look)\b|\bwelcome (?:back|to) (?:the|my) channel\b|\bthis channel (?:is for|exists|is all about)\b|\bmy name(?:'s| is)\b", "a channel or name intro, or 'today we're going to'"),
    (r"\bstay (?:till|until|to) the (?:very )?end\b|\bstick (?:around|with me)\b|\bby the end of (?:this|the) video\b|\bstay tuned\b|\bcoming up (?:next|later|in this)\b|\bstill to come\b|\blater in (?:this|the) video\b|\bhang around\b|\bmake sure you watch\b|\bwait (?:for|till|until) the (?:end|last one)\b|\bbonus tip\b", "a tease"),
    (r"\b(?:to|let'?s|quick) recap\b|\bto sum (?:it )?up\b|\bin summary\b", "a recap"),
    (r"\bhomework\b", "a homework list (one small thing, never a list)"),
    (r"\b(?:ring|hit|tap|click) (?:the|that) bell\b|\bbell icon\b|\bnotification bell\b|\blike button\b|\bthumbs up\b|\bhit (?:that )?like\b|\bshare this video\b", "a like, bell or share ask"),
    (r"\bI(?:'ve| have)? (?:tested|tried|ran (?:a |the |some |my )?tests?)\b|\bmy (?:own )?(?:test|tests|testing|results)\b|\bwatch me\b", "a first-person test or demonstration"),
    (r"\bas you can see\b|\byou can see (?:here|that|this|right)\b|\blook at this\b|\bright here\b|\blook at the \w+(?: \w+)? on the (?:left|right)\b|\bas we zoom in\b", "pointing at the screen"),
    (r"\bnot a scam\b|\bisn'?t the scam\b|\bjust (?:plain )?(?:economics|arithmetic)\b|\bno conspiracy\b|\bgrab it now or later\b|\byour (?:wallet|pipes) will thank you\b|\b(?:just )?(?:do not|don'?t) volunteer it\b|\blet'?s (?:continue|keep going)\b|\bcommon problems you might run into\b", "a template stock line"),
    (r"\bif you (?:take|remember) (?:only )?one thing (?:home )?from this (?:whole )?video\b|\bif you do (?:only )?one thing from this video\b", "the stock priority line ('if you take one thing from this video')"),
    (r"\bhorror movie\b|\bbrutal (?:honest )?(?:tests?|truth)\b", "hype that got mocked"),
    (r"\bscam\b|\brip(?:ping)? you off\b|\bgreed\w*\b|\bpays? (?:his|their) mortgage\b|\bbecause they (?:want|make|need) (?:your )?money\b|\bnobody who gets paid\b", "the trade's motives (say the price and the silence, never why)"),
    (r"\b(?:a|one|this) (?:homeowner|customer|client|neighbou?r|lady|gentleman|family) (?:once |I knew )?(?:asked|told|called|showed|had)\b|\bI once (?:fixed|found|opened|saw)\b|\bmy (?:customers?|clients?)\b|\bI had a (?:homeowner|customer|client)\b|\bI got called to\b", "a customer or job story"),
    (r"\bstudies show\b|\bresearch shows\b|\b(?:experts|scientists) say\b", "'studies show'"),
    (r"\be-?books?\b|\bbooks?\b", "the book (P24: never in a script; the book is sold by email only)"),
    (r"\bQR\b", "a QR code (P24: the closing line names the top link in the description only)"),
    (r"\bold[- ]house fixes\b|\beasy plumbing fixes\b|\bways to unclog any drain\b", "a book's title (P24: never in a script)"),
    (r"\bdot com\b|\bwww\b|\bhttps?\b|\.(?:com|net|org)\b|\bwebsite\b|\bweb site\b|\bweb address\b", "a website address said out loud (P24)"),
    (r"\be-?mail (?:list|address)\b|\bmailing list\b|\bnewsletter\b|\bsign(?:ing|s)? ?up\b|\bjoin (?:my|the|our) list\b|\binbox\b", "an email-list or sign-up ask (P24: the signup page handles that)"),
    (r"\blimited time\b|\bwhile (?:it lasts|supplies last|it'?s (?:still )?(?:free|up))\b|\bbefore it'?s gone\b|\b(?:won'?t|will not) (?:be free|stay free|be up) (?:for )?(?:long|forever)\b|\blast chance\b|\bhurry,? (?:and |up and )?(?:grab|get|download)\b|\bonly (?:for )?(?:today|this week|a few (?:days|copies))\b|\bfor a limited\b", "fake scarcity (P24)"),
    (r"\b(?:damn|dammit|hell|crap|shit|ass|bastard|pissed)\b", "swearing (none in plumbing)"),
    (r"\bnext video\b|\bupcoming video\b|\bin (?:a|my) (?:future|next|upcoming) video\b|\bsee you (?:next time|in the next)\b", "a future video"),
    (r"\blet me know if you\b", "a chatbot leftover ('let me know if you')"),
    (r"\bguarantee\w*\b", "a guarantee (never a guaranteed result or saving)"),
    (r"\bopen (?:the|all the|your) windows\b[^.!?]{0,60}\bgas\b|\bgas\b[^.!?]{0,60}\bopen (?:the|all the|your) windows\b|\bshut (?:it|the gas) off at the meter\b", "gas-leak advice the gas utilities don't give"),
    (r"\b(?:five|5) seconds\b[^.!?]{0,60}\b(?:burn|scald)\w*|\b(?:burn|scald)\w*\b[^.!?]{0,60}\b(?:five|5) seconds\b", "the scald time (about six seconds at 140 degrees, never five)"),
]
COMMON_ONCE = [
    (r"\bnine (?:times )?out of (?:10|ten)\b", "'nine times out of ten'"), (r"\bbetween you and me\b", "'between you and me'"),
    (r"\bask me how I know\b", "'ask me how I know'"), (r"\bI(?:'?ll| will) be (?:straight|square|honest) with you\b", "'I'll be straight with you'"),
    (r"\bthat(?:'?s| is) the whole (?:trick|method|job|game)\b", "'that's the whole trick'"), (r"\bin your pocket\b", "'in your pocket'"),
    (r"\bwhich (?:brings us|leaves)\b", "'which brings us'"), (r"\bhold that thought\b|\bput a pin in\b", "'hold that thought'"),
    (r"\bthe big one\b", "'the big one'"), (r"\bthe real kicker\b", "'the real kicker'"), (r"\bquick (?:thing|pause|one)\b", "'quick thing'"),
    (r"\bno shame in\b", "'no shame in'"), (r"\bfull stop\b", "'full stop'"), (r"\btrust me\b", "'trust me'"),
    (r"\babsolutely criminal\b", "'absolutely criminal'"), (r"\bhere'?s what (?:you|to) do\b|\bhere is what (?:you|to) do\b", "'here's what you do'"),
]
OPENING_BAN = [
    (r"\btoday,? (?:you(?:'ll| will)? (?:learn|see|find out)|I(?:'ll| will) show you|we(?:'ll| will) (?:learn|look at|fix))\b", "'today you learn'"),
    (r"\b(?:you(?:'ll| will)|I(?:'ll| will)|we(?:'ll| will))\b[^.!?]{0,40}\bin (?:the next )?(?:a few|two|three|five|ten|sixty|ninety|\d+) (?:minutes?|seconds?)\b", "a promise with a time on it"),
    (r"\bnumber (?!one\b)(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|\d+) (?:is|can|will|saves?|costs?)\b", "a run-down of what a later item holds"),
]
OPENING_PROMISE = r"\byou(?:'ll| will) (?:hear|see|learn|know|find out|get)\b|\bI(?:'ll| will) (?:show|tell|teach|give)\b|\b(?:and|but) (?:that|this) comes (?:at|later)\b|\b(?:comes|is coming|waits) (?:at|in) the (?:last|final|end|very end)\b|\bcomes later\b"
NO_PLUMBER = r"\bnothing (?:here|in this (?:video|one)) needs a plumber\b|\bnone of this needs a plumber\b|\byou(?:'ll| will) never (?:need|call) a plumber\b|\bno plumber needed\b"
A_CALL = r"\bthat(?:'?s| is) a call\b|\bcall (?:a|the|your|in a) (?:plumber|pro|professional|licensed)\b|\bpick up the phone\b|\bcall someone\b|\bthen call\b|\band call\b|\bmake (?:that|the) call\b"
ITEM_ONE = r"\b(?:number one|level one|step one|first up|the first (?:step|thing|fix|check|reason|cause|mistake|tip|level))\b"

# P24: outside the one CTA, nothing about the sheet, a download, a free offer or the description.
OUTSIDE_CTA = r"\bcheat ?sheets?\b|\bdownload\w*\b|\bdescription\b|\bfree (?:sheet|guide|checklist|chart|pdf|printable|copy|gift|download|resource|cheat)\w*\b|\bchecklists?\b|\bpdfs?\b|\bprintables?\b|\b(?:grab|get) (?:it|this|one|yours|a copy) (?:for )?free\b|\bfree for you\b"
SUBSCRIBE = r"\bsubscrib\w*\b"
# the old stock line, allowed only inside the subscribe line (operator, 2026-12-08)
HELPFUL = r"\bif (?:you'?re|you are) finding this (?:helpful|valuable|useful)\b|\bif this is helping\b"


def load_sheets(path):
    """{"03": "Toilet Troubleshooter", ...} from references/cheat-sheets.md."""
    sheets = {}
    if not path or not os.path.isfile(path):
        return sheets
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^#{1,4}\s*(?:Sheet\s*)?(\d{2})\s*[:.\-–—]?\s*(.+?)\s*$", line.strip(), re.I)
        if m and m.group(1) not in sheets:
            name = re.sub(r"\s*(?:cheat sheet)\s*$", "", m.group(2).strip(" *"), flags=re.I)
            sheets[m.group(1)] = name
    return sheets


def spoken_sheet(name):
    """How the script names the sheet: "[Sheet name] Cheat Sheet"."""
    return f"{name} Cheat Sheet"


def bare(name):
    """The name without a leading 'The' or a trailing 'Cheat Sheet' ("my Never-Clog Routine Cheat Sheet", never "my The ...")."""
    w = norm_words(name)
    if w[:1] == ["the"]:
        w = w[1:]
    if w[-2:] == ["cheat", "sheet"]:
        w = w[:-2]
    return " ".join(w)


UNITS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split())}
TENS = {w: 10 * (i + 2) for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split())}
SCALES = {"hundred": 100, "thousand": 1000, "million": 1000000}
NUMWORD = "|".join(list(UNITS) + list(TENS) + list(SCALES))


def numbers_in(text):
    """Every number in the text, from digits and from number words."""
    found = set()
    for m in re.finditer(r"\d[\d,]*(?:\.\d+)?", text):
        try:
            found.add(int(float(m.group().replace(",", ""))))
        except ValueError:
            pass
    low = re.sub(r"\ba (hundred|thousand|million)\b", r"one \1", text.lower().replace("-", " "))
    tokens = re.findall(r"[a-z]+", low)
    cur, total, active = 0, 0, False
    for t in tokens + ["."]:
        if t in UNITS:
            cur += UNITS[t]; active = True
        elif t in TENS:
            cur += TENS[t]; active = True
        elif t in SCALES and active:
            if t == "hundred":
                cur = (cur or 1) * 100
            else:
                total += (cur or 1) * SCALES[t]; cur = 0
        elif t == "and" and active:
            continue
        else:
            if active:
                found.add(total + cur)
            cur, total, active = 0, 0, False
    return found


def norm_words(text):
    return re.findall(r"[a-z0-9']+", text.lower().replace("’", "'"))


def sentences(text):
    flat = re.sub(r"\s+", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", flat) if s.strip()]


def sentence_with(text, start):
    left = max(text.rfind(".", 0, start), text.rfind("?", 0, start), text.rfind("!", 0, start), text.rfind("\n", 0, start))
    right = min([i for i in (text.find(".", start), text.find("?", start), text.find("!", start), text.find("\n", start)) if i != -1] or [len(text)])
    return re.sub(r"\s+", " ", text[left + 1:right + 1]).strip()[:160]


def paragraphs(text):
    return [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


MONEY_DIGITS = r"\$\s?\d[\d,]*(?:\.\d+)?(?:\s?(?:to|and|or|-)\s?\$?\s?\d[\d,]*(?:\.\d+)?)?(?:\s(?:thousand|million))?"
MONEY_WORDS = r"\b(?:(?:%s|a|and|to|or)(?:[- ]|\s+))*(?:%s)\s+(?:dollars?|bucks)\b" % (NUMWORD, NUMWORD)


def load_models(folder):
    """(name, transcript text, signature phrases) for every model file."""
    models = []
    if not folder or not os.path.isdir(folder):
        return models
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".md"):
            continue
        raw = open(os.path.join(folder, fn), encoding="utf-8").read()
        body = raw.split("## Transcript", 1)[1] if "## Transcript" in raw else raw
        sig = []
        m = re.search(r"## Signature phrases[^\n]*\n(.*?)(?:\n## |\Z)", raw, re.S)
        if m:
            sig = [q for q in re.findall(r'"([^"]{8,})"', m.group(1))]
        models.append((fn, body, sig))
    return models


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--channel", required=True, choices=sorted(CHANNELS))
    ap.add_argument("--title", required=True)
    ap.add_argument("--brief", default=None, help="the brief (optional only when a TOPIC reference is given)")
    ap.add_argument("--reference", action="append", default=[], help="a reference transcript (TOPIC or FORMAT); repeatable")
    ap.add_argument("--sheet", default=None, help="the sheet number, when the script has no CHEAT SHEET: line")
    ap.add_argument("--models", default=os.path.join(here, "references", "models"))
    ap.add_argument("--prices", default=os.path.join(here, "references", "price-guide.md"))
    ap.add_argument("--sheets", default=os.path.join(here, "references", "cheat-sheets.md"))
    a = ap.parse_args()
    ch = CHANNELS[a.channel]
    full = open(a.script, encoding="utf-8").read()
    if not a.brief and not a.reference:
        print("FAIL inputs: give the brief, a reference transcript, or both")
        print("RESULT: FAIL (1)")
        return 1
    brief = open(a.brief, encoding="utf-8").read() if a.brief else ""
    refs = [(os.path.basename(r), open(r, encoding="utf-8").read()) for r in a.reference]
    prices = open(a.prices, encoding="utf-8").read() if os.path.isfile(a.prices) else ""
    sheets = load_sheets(a.sheets)
    fails, infos = [], []

    def fail(rule, detail=""):
        fails.append(f"FAIL {rule}" + (f": {detail}" if detail else ""))

    if not prices:
        infos.append(f"INFO no price guide at {a.prices}: prices checked against the brief only")

    # 0. The sheet (P24): the output's CHEAT SHEET: line, or --sheet.
    hm = re.search(r"^\s*CHEAT SHEET:\s*(\d{2})\b\s*([^,\n]*?)\s*(?:,\s*because\b(.*))?$", full, re.M | re.I)
    num = hm.group(1) if hm else (re.match(r"\s*(\d{2})", a.sheet).group(1) if a.sheet and re.match(r"\s*\d{2}", a.sheet) else None)
    sheet_name = None
    if not num:
        fail("cheat sheet", "no 'CHEAT SHEET: [number and name], because [one line]' line at the top (or --sheet)")
    elif not sheets:
        fail("cheat sheet", f"no sheet list at {a.sheets}: references/cheat-sheets.md is required reading")
    elif num not in sheets:
        fail("cheat sheet", f"sheet {num} isn't one of the sheets ({', '.join(sorted(sheets))}); never a new sheet")
    else:
        sheet_name = sheets[num]
        if hm:
            given = hm.group(2).strip()
            if given and bare(given) != bare(sheet_name):
                fail("cheat sheet", f"the header names '{given}', but sheet {num} is '{sheet_name}'")
            if not (hm.group(3) or "").strip():
                fail("cheat sheet", "the CHEAT SHEET: line needs its reason ('because ...')")

    # Keep only the script if a whole output was pasted; drop the header lines and a TEST label line.
    raw = re.split(r"\n\s*(?:CHECK:|VO COPY|DESCRIPTION(?: \(|:)|PINNED COMMENT:)", "\n" + full)[0]
    raw = re.sub(r"^[ \t]*(?:CHEAT SHEET|SCRIPT TYPE):[^\n]*$", "", raw, flags=re.M)
    raw = re.sub(r"^\s*TEST\b[^\n]*\n", "", raw.lstrip())
    lines = raw.strip("\n").split("\n")

    # 1. Markers: Talking Head (Werner) has one CTA block around the cheat-sheet CTA (P24); Classic has none.
    blocks, spoken_lines, inside, cur = [], [], False, None
    for line in lines:
        s = line.strip()
        if "===" in s or "START CTA" in s:
            if ch["type"] == "classic":
                fail("markers", f"a Classic script has no CTA markers: {s[:80]}")
                continue
            if s.startswith("===START CTA") and not inside:
                if s != WERNER_START:
                    fail("CTA marker", f"the start marker must read {WERNER_START}, found {s}")
                inside, cur = True, {"start": len(spoken_lines), "lines": []}
            elif s == "===END CTA===" and inside:
                inside = False; cur["end"] = len(spoken_lines); blocks.append(cur)
            else:
                fail("CTA marker", f"a marker out of place or not alone on its line: {s[:80]}")
            continue
        spoken_lines.append(line)
        if inside:
            cur["lines"].append(line)
    if inside:
        fail("CTA marker", "a START CTA marker with no END CTA")
    if ch["type"] == "talking" and len(blocks) != 1:
        fail("CTA blocks", f"need exactly one CTA block, around the cheat-sheet CTA (P24), found {len(blocks)}")

    spoken = "\n".join(spoken_lines)
    words = norm_words(spoken)
    n = len(words)
    paras = paragraphs(spoken)
    sents = sentences(spoken)

    # 2. Length at the channel's real speed.
    min_words = math.ceil(MIN_MINUTES * ch["wpm"])
    minutes = n / ch["wpm"]
    if n < min_words:
        fail("length", f"{n} words ({minutes:.1f} minutes at {ch['wpm']}); needs at least {min_words} ({MIN_MINUTES} minutes)")
    elif minutes > SWEET_MAX_MINUTES:
        infos.append(f"INFO {minutes:.1f} minutes: past 25 minutes (fine only if every minute is the brief's meat)")

    # 3. The opening: before item one, or the first 45 seconds if no signpost is found.
    flat_words = " ".join(words)
    m1 = re.search(ITEM_ONE, flat_words)
    k1 = len(flat_words[:m1.start()].split()) if m1 else None
    opening_limit = k1 if k1 is not None else round(ch["wpm"] * 0.75)
    opening, seen = [], 0
    for s_ in sents:
        if seen >= opening_limit:
            break
        opening.append(s_)
        seen += len(norm_words(s_))
    opening_text = " ".join(opening)
    for rx, why in OPENING_BAN:
        for m in re.finditer(rx, opening_text, re.I):
            fail("opening", f"{why}: \"{sentence_with(opening_text, m.start())}\"")
    first_minute = " ".join(words[:ch["wpm"]])
    proms = re.findall(OPENING_PROMISE, first_minute, re.I)
    if len(proms) > 1:
        fail("opening promises", f"{len(proms)} promises in the first minute ({', '.join(proms)}); at most one, and only one the end pays")
    for s_ in opening:
        body = re.sub(r"^(?:so|now|but|and|well|okay|look|listen|first|then|yes|no),\s*", "", s_, flags=re.I)
        parts = [len(norm_words(x)) for x in re.split(r",|\band\b|\bor\b", body)]
        if body.count(",") >= 3 and sum(1 for k in parts if 0 < k <= 5) >= 4:
            fail("opening list", f"a list of more than three in the opening (three at most; no tool list): \"{s_[:160]}\"")
    if k1 is not None:
        infos.append(f"INFO the opening: {k1} words before item one, about {k1 / ch['wpm'] * 60:.0f} seconds (the first real step by about 45)")
    else:
        infos.append("INFO no 'number one', 'level one' or 'step one' found: check the first real step lands by about 45 seconds")
    for m in re.finditer(A_CALL + r"|\bthe (?:one )?call (?:in this video|here)\b|\byours (?:to do )?until\b|\bwhere (?:the job|it|this) stops being (?:yours|theirs)\b|\bthe one (?:machine|job|clog|case) that isn'?t\b", opening_text, re.I):
        fail("opening", f"a call or a limit line in the opening (P22: no plumber in the opening; the trade's price as the villain is fine): \"{sentence_with(opening_text, m.start())}\"")
    count = re.search(r"\b(?:" + NUMWORD + r"|\d+)\s+(?:[\w-]+\s+){0,3}?(?:tips?|things?|ways?|steps?|mistakes?|uses?|jobs?|fixes?|signs?|reasons?|rules?|habits?|checks?|levels?|tricks?|powders?|liquids?|items?)\b", opening_text, re.I)
    infos.append("INFO the count in the opening: " + (f"\"{count.group(0)}\"" if count else "none found (P22: say how many tips, then number them)"))
    op_money = len(re.findall(MONEY_DIGITS + "|" + MONEY_WORDS, opening_text, re.I))
    infos.append(f"INFO dollar figures in the opening: {op_money} (one at most, often none)")
    if re.search(NO_PLUMBER, spoken, re.I) and re.search(A_CALL, spoken, re.I):
        m = re.search(NO_PLUMBER, spoken, re.I)
        fail("scope", f"'no plumber needed' while a step ends in a call: \"{sentence_with(spoken, m.start())}\"")

    # 4. The ending, the one cheat-sheet CTA (P24), the subscribe line and the outro.
    last = paras[-1] if paras else ""
    if not (re.search(r"\bcomments?\b", last, re.I) and ("?" in last or re.search(r"\btell me\b", last, re.I))):
        fail("ending", "the last paragraph must be the comment ask: an outright ask to comment and one question about their house")
    if not sents or not re.search(COMMENT_END, sents[-1], re.I):
        fail("ending", "the last line must close the comment ask with 'I read every one.'")

    # word offsets of every sentence, and of the numbered signposts
    s_start, acc = [], 0
    for s_ in sents:
        s_start.append(acc)
        acc += len(norm_words(s_))
    s_end = s_start[1:] + [acc]
    n = acc or n
    sent_at = lambda w: max([i for i, st in enumerate(s_start) if st <= w] or [0])
    # a numbered tip starts a sentence ("Number three is...", "Step six."); "go back to step six" inside a step is not a new tip (iter-22)
    POST = r"^\W*(?:(?:and|so|now|then|okay),?\s+)?(?:number|step|level) (?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|\d+)\b"
    posts = [s_start[i] for i, s_ in enumerate(sents) if re.match(POST, s_, re.I)]
    pct = lambda w: 100 * w // max(n, 1)

    def find_seq(seq):
        L = len(seq)
        return [j for j in range(len(words) - L + 1) if words[j:j + L] == seq]

    close_ok = norm_words(CLOSE_LINE[ch["contractions"]])
    close_other = norm_words(CLOSE_LINE[not ch["contractions"]])
    hits_ok, hits_other = find_seq(close_ok), find_seq(close_other)
    cheat_at = [j for j in range(len(words)) if words[j] == "cheatsheet" or (words[j] == "cheat" and j + 1 < len(words) and words[j + 1] in ("sheet", "sheets"))]
    cta = None  # (first word, end word) of the CTA
    if hits_other:
        fail("closing line", f"'{CLOSE_LINE[not ch['contractions']]}' is the other channels' form; this voice says, word for word: {CLOSE_LINE[ch['contractions']]}")
    if not hits_ok and not hits_other:
        if cheat_at or re.search(r"\bfree to download\b|\btop link\b", spoken, re.I):
            fail("closing line", f"the CTA must close with this line, word for word: {CLOSE_LINE[ch['contractions']]}")
        else:
            fail("cheat-sheet CTA", "no cheat-sheet CTA: one per script, after the main value (P24)")
    hits = hits_ok + hits_other
    if len(hits) > 1:
        fail("cheat-sheet CTA", f"the closing line is said {len(hits)} times; one CTA, said once (no teaser, no reminder)")
    if hits:
        c0 = hits[0]
        c1 = c0 + len(close_ok if hits_ok else close_other)
        i_close = sent_at(c0)
        named = [sent_at(j) for j in cheat_at if j < c0]
        if not named:
            fail("cheat-sheet CTA", "the CTA never names the sheet ('[Sheet name] Cheat Sheet') before its closing line")
            cta = (s_start[i_close], c1)
        else:
            i_name = named[-1]
            if i_name == i_close:
                fail("cheat-sheet CTA", "the sheet is named in the closing line's sentence; the four beats are: the result, the sheet for next time, the one thing on it, the closing line")
            elif i_close - i_name == 1:
                fail("cheat-sheet CTA", "beat 3 is missing: one specific thing from the sheet, between naming it and the closing line")
            elif i_close - i_name > 3:
                fail("cheat-sheet CTA", f"{i_close - i_name - 1} sentences between naming the sheet and the closing line; one specific thing, then the line")
            cta = (s_start[max(i_name - 1, 0)], c1)
            if sheet_name:
                said = sents[i_name]
                if bare(sheet_name) + " cheat sheet" not in " ".join(norm_words(said)):
                    fail("sheet name", f"the CTA must name '{spoken_sheet(sheet_name)}', as the CHEAT SHEET: line says (sheet {num}): \"{said[:140]}\"")
    if ch["type"] == "talking" and blocks:
        bw0 = len(norm_words("\n".join(spoken_lines[:blocks[0]["start"]])))
        bw1 = bw0 + len(norm_words(" ".join(blocks[0]["lines"])))
        btext = " ".join(blocks[0]["lines"])
        if hits and not (bw0 <= hits[0] and hits[0] + len(close_ok if hits_ok else close_other) <= bw1):
            fail("CTA block", "the closing line sits outside the CTA markers")
        if not re.search(r"\bcheat ?sheet\b", btext, re.I):
            fail("CTA block", "the CTA markers don't hold the sheet's name")
        if sents and hits and sent_at(bw1 - 1) != sent_at(hits[0]):
            fail("CTA block", "the CTA block must end on the closing line")
        if len(sentences(btext)) < 4:
            fail("CTA block", "the block holds the four beats: the result, the sheet for next time, the one thing on it, the closing line")
        cta = (bw0, bw1)
    for k, nm in sheets.items():
        if nm != sheet_name:
            for m in re.finditer(r"\b" + r"\W+".join(map(re.escape, bare(nm).split())) + r"\W+cheat\W+sheet", spoken, re.I):
                fail("sheet name", f"another sheet named (sheet {k}, {nm}); one sheet per video: \"{sentence_with(spoken, m.start())}\"")
    if cta:
        cw = cta[1] - cta[0]
        secs = cw / ch["wpm"] * 60
        cta_text = " ".join(words[cta[0]:cta[1]])
        infos.append(f"INFO cheat-sheet CTA: {cw} words, about {secs:.0f} seconds, from {pct(cta[0])}% to {pct(cta[1])}% of the script (judge beat 3 by eye: on the sheet, not already covered, no promise beyond it): \"{' '.join(sents[sent_at(cta[0]):sent_at(cta[1] - 1) + 1])[:400]}\"")
        if secs > CTA_SECONDS_FAIL:
            fail("CTA length", f"about {secs:.0f} seconds ({cw} words at {ch['wpm']} a minute); about 15 seconds or less")
        elif secs > CTA_SECONDS_NOTE:
            infos.append(f"INFO the CTA runs about {secs:.0f} seconds: over 15, under the {CTA_SECONDS_FAIL}-second limit")
        if cta[0] < CTA_START_MIN * n or (k1 is not None and cta[0] < k1):
            fail("CTA place", f"the CTA starts at {pct(cta[0])}% of the script, too early; it goes after the main value, never in the opening, and not before the first {int(CTA_START_MIN * 100)}% is done")
        if cta[1] > CTA_END_MAX * n:
            fail("CTA place", f"the CTA ends at {pct(cta[1])}% of the script, in the ending; it ends before the last {100 - int(CTA_END_MAX * 100)}%")
        # nothing about the sheet, a download, a free offer or the description outside the CTA
        i0, i1 = sent_at(cta[0]), sent_at(cta[1] - 1)
        for s_ in sents[:i0] + sents[i1 + 1:]:
            for m in re.finditer(OUTSIDE_CTA, s_, re.I):
                fail("outside the CTA", f"'{m.group()}' outside the one CTA (no teaser, no reminder, no second mention): \"{s_[:160]}\"")
    else:
        for m in re.finditer(OUTSIDE_CTA, spoken, re.I):
            fail("outside the CTA", f"'{m.group()}' with no proper CTA around it: \"{sentence_with(spoken, m.start())}\"")

    # the subscribe line: one place, one or two sentences, roughly in the middle, never next to the CTA
    sub = [i for i, s_ in enumerate(sents) if re.search(SUBSCRIBE, s_, re.I)]
    if not sub:
        fail("subscribe", "no subscribe line: one or two sentences, roughly in the middle of the video (operator, 2026-12-08)")
    else:
        if len(sub) > 2 or sub[-1] - sub[0] > 1:
            fail("subscribe", f"subscribe asked in {len(sub)} sentences; once, one or two sentences in one place")
        sw0, sw1 = s_start[sub[0]], s_end[sub[-1]]
        infos.append(f"INFO subscribe line at {pct(sw0)}%: \"{' '.join(sents[sub[0]:sub[-1] + 1])[:200]}\"")
        if not SUB_START * n <= sw0 <= SUB_END * n:
            fail("subscribe place", f"the subscribe line is at {pct(sw0)}% of the script; roughly the middle, between {int(SUB_START * 100)}% and {int(SUB_END * 100)}%")
        if cta:
            lo, hi = (sw1, cta[0]) if sw1 <= cta[0] else (cta[1], sw0)
            between = [w for w in posts if lo <= w < hi]
            if hi < lo or (not between and hi - lo < SUB_GAP_MINUTES * ch["wpm"]):
                fail("subscribe place", f"the subscribe line sits next to the cheat-sheet CTA ({max(hi - lo, 0)} words apart); keep a tip, or about a minute, between them")
        for i in sub:
            if ch["type"] == "talking" and blocks and cta and cta[0] <= s_start[i] < cta[1]:
                fail("subscribe place", "the subscribe line is inside the CTA markers")
    for i, s_ in enumerate(sents):
        if i not in sub and re.search(HELPFUL, s_, re.I):
            fail("banned", f"a template stock line ('if you're finding this helpful'), allowed only in the subscribe line: \"{s_[:140]}\"")

    # the outro: the last tip runs to about 95%; after it, tonight's one thing and the quick comment ask, short
    # it starts at the first "tonight" sentence after the last numbered tip and in the last 15%, or else at the comment ask's paragraph
    out0 = len(norm_words("\n".join(paras[:-1]))) if len(paras) > 1 else 0
    floor = max([0.85 * n] + ([posts[-1]] if posts else []))
    tonight = [s_start[i] for i, s_ in enumerate(sents) if re.search(r"\btonight\b", s_, re.I) and floor <= s_start[i] < out0]
    if tonight:
        out0 = tonight[0]
    infos.append(f"INFO the outro starts at {pct(out0)}% ({n - out0} words)" + (f"; the last numbered tip starts at {pct(posts[-1])}%" if posts else ""))
    if n and (n - out0) / n > OUTRO_MAX:
        fail("outro", f"the outro after the last tip runs {100 * (n - out0) // n}% of the script ({n - out0} words); the last tip runs to about 95%, then a short outro")
    # a recap near the end (iter-22: "So match the fix to the problem.", "Put the three together...", "Think about where this started.")
    for i, s_ in enumerate(sents):
        if s_start[i] >= 0.85 * n and re.search(END_RECAP, s_, re.I):
            fail("recap", f"a run-back over the tips near the end (no recap: the last tip runs to about 95%, then the short outro): \"{s_[:140]}\"")

    # the description and the pinned comment, when the whole output was given
    if hm and sheet_name and re.search(r"^\s*SCRIPT TYPE:", full, re.M):
        dm = re.search(r"^DESCRIPTION:[ \t]*\n+[ \t]*([^\n]+)\n(.*?)(?=^\s*PINNED COMMENT:|\Z)", full, re.M | re.S)
        pm = re.search(r"PINNED COMMENT:[ \t]*\n+[ \t]*([^\n]+)", full)
        if not dm:
            fail("description", "no 'DESCRIPTION:' block under the script (its first line the sheet's link, then one paragraph)")
        else:
            line1, para = dm.group(1).strip(), dm.group(2).strip()
            name_pat = r"[\s\-]+".join(map(re.escape, bare(sheet_name).split()))
            url = f"https://{ch['site']}/{SHEET_LINK.get(num, '?')}"
            if not re.match(r"^FREE (?:The )?" + name_pat + r" Cheat Sheet: ", line1, re.I):
                fail("description", f"line one must read 'FREE {spoken_sheet(sheet_name)}: {url}', found \"{line1[:100]}\"")
            elif not line1.endswith(": " + url):
                fail("description", f"line one's link must be this channel's link for sheet {num}: {url} (found \"{line1.split(': ', 1)[-1][:80]}\")")
            if not para:
                fail("description", "no paragraph after the link line: one paragraph summing up the video for search")
            else:
                if re.search(r"\n\s*\n", para):
                    fail("description", "one paragraph only after the link line")
                pw = len(norm_words(para))
                if not DESC_MIN <= pw <= DESC_MAX:
                    fail("description", f"the paragraph runs {pw} words; about 80 to 150 (between {DESC_MIN} and {DESC_MAX})")
                if re.search(r"\bbook\b|\be-?books?\b", para, re.I):
                    fail("description", "the paragraph mentions the book")
                if re.search(r"https?://|www\.|\.com\b|\.net\b|\.org\b", para, re.I):
                    fail("description", "a link in the paragraph (the only link is the sheet's, on line one)")
                if re.search(r"(?:^|\s)#\w", para):
                    fail("description", "a hashtag in the paragraph")
                tw = {w for w in norm_words(a.title) if len(w) > 3 and w not in TITLE_STOP}
                hit = tw & set(norm_words(para))
                if tw and len(hit) < min(2, len(tw)):
                    fail("description", f"the paragraph uses too few of the title's words for search ({', '.join(sorted(hit)) or 'none'} of {', '.join(sorted(tw))})")
                infos.append(f"INFO description: {pw} words; the title's words in it: {', '.join(sorted(hit)) or 'none'}")
        if not pm:
            fail("pinned comment", "no 'PINNED COMMENT:' line under the script")
        else:
            pc = pm.group(1).strip()
            if bare(sheet_name) not in " ".join(norm_words(pc)):
                fail("pinned comment", f"it must offer the same sheet ({spoken_sheet(sheet_name)})")
            if not re.search(r"link at the top of the description[.!]?$", pc, re.I):
                fail("pinned comment", "it must end 'link at the top of the description'")
            if len(sentences(pc)) > 1:
                fail("pinned comment", "one sentence")

    # 5. Banned lines and once-only phrases.
    for rx, why in COMMON_BAN + ch["ban"]:
        for m in re.finditer(rx, spoken, re.I):
            fail("banned", f"{why}: \"{sentence_with(spoken, m.start())}\"")
    for m in re.finditer(RELATIVES + r"|\bmy (?:old )?mentor\b|\bmentor\b", spoken, re.I):
        fail("banned", f"a relative or a mentor (none on any plumbing channel; Werner's mentor line went with the book, P24): \"{sentence_with(spoken, m.start())}\"")
    once = COMMON_ONCE + ch["once"]
    if a.channel == "vintage":
        once = [o for o in once if "people skip" not in o[0]]
    for rx, why in once:
        k = len(re.findall(rx, spoken, re.I))
        if k > 1:
            fail("said twice", f"{why}, said {k} times (never the same phrase twice)")
    if not ch["contractions"]:
        for m in re.finditer(CONTRACTION, spoken.replace("’", "'"), re.I):
            fail("contraction", f"'{m.group()}' (this voice mishandles contractions): \"{sentence_with(spoken, m.start())}\"")

    # 6. The tenure: the profile's figure or the title's, once at most.
    tn = r"\b((?:(?:twenty|thirty|forty|fifty|sixty)[- ])?\w+(?:-\w+)?)\s+years?\s+(?:in (?:the|this) trade|as a plumber|of plumbing|in plumbing|on the job|doing this|on the tools|in the business)\b|\bin (?:the|this) trade,? (?:for )?((?:(?:twenty|thirty|forty|fifty|sixty)[- ])?\w+(?:-\w+)?) years\b"
    allowed_tenure = {ch["tenure"]} | numbers_in(a.title)
    hits = list(re.finditer(tn, spoken, re.I))

    # Tenure said with "been", "spent" or "worked" (main session, 2026-11-06: the old scanner caught these).
    for mm in re.finditer(r"\b(?:I(?:'ve| have)? been|been at (?:it|this)|I(?:'ve| have) (?:spent|worked))\b[^.!?]{0,40}?\b((?:(?:twenty|thirty|forty|fifty|sixty)[- ])?[\w]+)\s+years\b", spoken, re.I):
        got = numbers_in(mm.group(1))
        if got and not got <= allowed_tenure:
            fail("tenure", f"a tenure number other than the channel's or the title's: \"{sentence_with(spoken, mm.start())}\"")
    for m in hits:
        got = numbers_in(m.group())
        if got and not got <= allowed_tenure:
            fail("tenure", f"{', '.join(map(str, sorted(got)))} years; the channel's figure is {ch['tenure']} (or the title's): \"{sentence_with(spoken, m.start())}\"")
    if len(hits) > 1:
        fail("tenure", f"the years in the trade said {len(hits)} times; once at most")

    # 7. Werner: the German words and the personal details.
    if a.channel == "werner":
        used = [w for w in GERMAN_WORDS if re.search(r"\b" + w + r"\b", spoken)]
        if len(used) > 3:
            fail("German words", f"{len(used)} German words ({', '.join(used)}); up to three")
        got = [why for rx, why in WERNER_DETAILS if re.search(rx, spoken, re.I)]
        if len(got) > 1:
            fail("personal details", f"{len(got)} personal details ({', '.join(got)}); one at most")
        for rx, why in WERNER_DETAILS:
            k = len(re.findall(rx, spoken, re.I))
            if k > 1:
                fail("said twice", f"{why}, said {k} times")
        starts = [bool(re.match(r"^So\b", p)) for p in paras]
        for i in range(1, len(starts)):
            if starts[i] and starts[i - 1]:
                fail("'So.'", f"two paragraphs running open on 'So': \"{paras[i][:80]}\"")

    # 8. Safety requirements (the brief wins: these fire only where the script raises the risk).
    plunger = list(re.finditer(r"\bplung(?:e|er|ers|ing)\b|\bsnake\b|\bauger\b", spoken, re.I))
    chem = re.search(r"\b(?:chemical|caustic|lye)\b[^.!?]{0,30}\b(?:drain )?cleaners?\b|\bdrain cleaners?\b|\bthe jug\b", spoken, re.I)
    if plunger and chem:
        warn = r"\b(?:don'?t|do not|never|no)\b[^.!?]{0,40}\b(?:plung\w*|snake)\b|\bcan(?:'?t|not) (?:safely )?plunge\b|\bnothing (?:else )?(?:goes|gets added|is added|added)\b[^.!?]{0,60}\b(?:chemical|cleaner)|\b(?:chemical|cleaner)\b[^.!?]{0,80}\b(?:don'?t|do not|never|stop)\b"
        w = re.search(warn, spoken, re.I)
        op_end = len(opening_text)
        flat = " ".join(paras)
        later = [m for m in re.finditer(r"\bplung(?:e|er|ers|ing)\b|\bsnake\b|\bauger\b", flat, re.I) if m.start() > op_end]
        wf = re.search(warn, flat, re.I)
        if not w:
            fail("safety", "chemical cleaner and a plunger or snake in the same script, with no line saying never to plunge or add anything to a drain with chemical cleaner in it")
        elif later and wf.start() > later[0].start():
            fail("safety", f"the chemical-cleaner check comes after the first plunger or snake step; it goes before: \"{sentence_with(flat, later[0].start())}\"")
    # P24 follow-up (operator, 2026-12-08, "yes agreed"; iter-22 Werner: "Gloves on and goggles on before the nut comes off"):
    # a drain with chemical cleaner in it is never opened, whatever the brief or the reference says
    opens = list(re.finditer(OPEN_DRAIN, spoken, re.I))
    if opens and chem:
        if not re.search(NEVER_OPEN, spoken, re.I):
            fail("safety", f"chemical cleaner and taking the drain apart in the same script, with no line saying never to open a trap or drain with chemical cleaner in it: \"{sentence_with(spoken, opens[0].start())}\"")
        for s_ in sents:
            if re.search(OPEN_DRAIN, s_, re.I) and re.search(r"\b(?:chemical|caustic|lye|drain cleaner)", s_, re.I) and not re.search(r"\b(?:never|don'?t|do not|not|no)\b", s_, re.I):
                fail("safety", f"a drain opened with chemical cleaner in it (never, whatever the brief says): \"{s_[:160]}\"")
    backup = [s_ for s_ in sents if re.search(r"\bmain(?: sewer)? line\b|\bthe main\b", s_, re.I) and re.search(r"\bback(?:s|ing|ed)? up\b|\bcom(?:e|es|ing) up\b|\btwo (?:or more )?(?:drains|fixtures)\b|\bmore than one drain\b", s_, re.I)]
    if backup:
        if not re.search(r"\bstop (?:running|using|sending) (?:any )?(?:the )?water\b|\bstop (?:every|all) (?:the )?(?:taps?|faucets?|flush\w*)\b|\b(?:don'?t|do not) (?:run|use|flush)\b[^.!?]{0,30}\b(?:water|tap|toilet|anything)\b|\bno more water\b|\bstop (?:the )?water\b|\bstop running\b|\bstop using\b", spoken, re.I):
            fail("safety", f"a main-line backup with no line to stop running water: \"{backup[0][:140]}\"")
        if not re.search(A_CALL, spoken, re.I):
            fail("safety", "a main-line backup with no call named")
    if re.search(r"\bgas leak\b|\bsmell (?:of )?gas\b|\bsmell gas\b|\brotten eggs?\b", spoken, re.I):
        need = [(r"\b(?:get|everyone|everybody|all of you)\b[^.!?]{0,40}\bout\b|\bleave the house\b", "everyone out"),
                (r"\bswitch", "no light switches"), (r"\b(?:light anything|flames?|match(?:es)?|lighter|candles?|light a)\b", "nothing lit"),
                (r"\bcars?\b", "no car started"), (r"\b911\b|\bnine[- ]one[- ]one\b", "911"), (r"\bgas company\b|\butility\b", "the gas company")]
        miss = [why for rx, why in need if not re.search(rx, spoken, re.I)]
        if miss:
            fail("safety", f"a gas leak gets every step; missing: {', '.join(miss)}")
    # P22: a call only for real danger (gas, live wiring, sewage or the main line).
    DANGER = r"\bgas\b|\bwir(?:e|es|ing)\b|\belectric\w*\b|\bpanel\b|\bbreaker\b|\bmain(?: sewer)? line\b|\bthe main\b|\bsewage\b|\bsewer\b|\btwo (?:or more )?drains\b|\bmore than one drain\b|\bback(?:s|ing|ed)? up\b|\b911\b"
    for i, s_ in enumerate(sents):
        if re.search(A_CALL, s_, re.I):
            ctx = " ".join(sents[max(0, i - 2):i + 1])
            if not re.search(DANGER, ctx, re.I):
                fail("call", f"a call that isn't about gas, live wiring or the main line (P22: everything else is theirs): \"{s_[:140]}\"")
            else:
                infos.append(f"INFO call (danger): \"{s_[:100]}\"")
    for thing, other, why in [(r"\bbleach\b", r"\bammonia\b|\bvinegar\b|\bacids?\b|\bcitric\b", "bleach with ammonia, vinegar or an acid"),
                              (r"\bperoxide\b", r"\bvinegar\b", "peroxide with vinegar")]:
        if re.search(thing, spoken, re.I) and re.search(other, spoken, re.I):
            ok = any(re.search(thing, s_, re.I) and re.search(r"\b(?:never|don'?t|do not|not|no)\b", s_, re.I) and re.search(r"\bmix\w*|\btogether\b|\bmeet\b|\bsame\b|\bwith\b|\bone (?:cleaner )?at a time\b", s_, re.I) for s_ in sents) \
                or re.search(r"\bone cleaner at a time\b", spoken, re.I)
            if not ok:
                fail("safety", f"{why} both in the script, with no line saying never to mix them")
    if re.search(r"\b(?:flush|drain)(?:ing|ed)? (?:the |your |a )?(?:water heater|tank heater|heater tank)\b|\banode rod\b|\bwater heater\b[^.!?]{0,60}\b(?:element|thermostat|drain valve)\b", spoken, re.I):
        if not re.search(r"\b(?:power|breaker|gas)\b[^.!?]{0,40}\boff\b|\bturn (?:off|down) the (?:power|gas|breaker)\b|\bvacation\b|\bpilot setting\b", spoken, re.I):
            fail("safety", "a water-heater job with no line turning the power or the gas off first")

    # 9. Prices against the brief and the price guide; figures against the brief.
    sources = [l for l in (brief + "\n" + prices).splitlines() if l.strip()]
    source_sets = [numbers_in(l) for l in sources]
    title_nums = numbers_in(a.title)
    # P25: a reference's figures may stand (its steps are followed), but prices come only from the brief or the price guide
    allowed = numbers_in(brief) | title_nums | ch["facts"] | set().union(*[numbers_in(t) for _, t in refs])
    for m in re.finditer(MONEY_DIGITS + "|" + MONEY_WORDS, spoken, re.I):
        got = numbers_in(m.group())
        if not got:
            continue
        if re.search(r"\$\s?\d+\.\d|\bcents?\b", m.group(), re.I):
            fail("money", f"a price in cents (round it): \"{sentence_with(spoken, m.start())}\"")
            continue
        if got <= title_nums | ch["facts"] or any(got <= s for s in source_sets):
            continue
        fail("money", f"a price not in the brief or the price guide (a range must come from one line of either): \"{sentence_with(spoken, m.start())}\"")
    for m in re.finditer(r"\b\d+ cents\b|\b(?:%s)(?:[- ](?:%s))* cents\b" % (NUMWORD, NUMWORD), spoken, re.I):
        infos.append(f"INFO cents said (only a cost per use may be in cents): \"{sentence_with(spoken, m.start())}\"")
    for s_ in sents:
        if re.search(r"\bper ?cent\b|%|\b\w+ out of (?:every )?(?:\d+|two|three|four|five|ten|a hundred)\b|\bsurvey\b|\bstudy\b|\btimes more\b", s_, re.I):
            extra = {x for x in numbers_in(s_) if x > 1} - allowed
            if extra:
                fail("numbers", f"a figure not in the brief ({', '.join(map(str, sorted(extra)))}): \"{s_[:160]}\"")
    other = sorted(x for x in numbers_in(spoken) - allowed - numbers_in(prices) if x > 12)
    if other:
        infos.append(f"INFO numbers in neither the brief nor the price guide (check each is plain sense, not a claim): {', '.join(map(str, other))}")

    # 10. The voice.
    for i, line in enumerate(spoken_lines, 1):
        for pat, why in [(r"[%&+#=~@°/\\|*_<>{}\[\]()½¼¾]", "a symbol, bracket or label"),
                         (r"[—–]", "a dash"), (r"[‘’“”]", "a curly quote"),
                         (r"\b\d+\s?[x×]\s?\d+\b", "a size with an x"), (r"\b(?:haha|hmm+|ugh)\b", "a sound written as a word"),
                         (r"\d\s?(?:ft|oz|lbs?|gal|psi|in\.|mm|cm)\b", "a unit written short (say the word)"),
                         (r"\b\d[\d,]*\s+\d", "two numbers side by side"),
                         (r"[äöüÄÖÜß]", "an umlaut or eszett (the voice garbles them)"),
                         (r"[\U0001F300-\U0001FAFF☀-➿]", "an emoji")]:
            m = re.search(pat, line, re.I if "x" not in pat else 0)
            if m:
                fail("voice", f"{why} '{m.group()}' on line {i}: \"{line.strip()[:100]}\"")
        if re.match(r"^\s*(?:#|[A-Z][A-Za-z ]{0,30}:\s*$)", line):
            fail("voice", f"a heading or label on line {i}: \"{line.strip()[:80]}\"")
    for s_ in sents:
        w = len(norm_words(s_))
        if w > MAX_SENTENCE:
            fail("long sentence", f"{w} words: \"{s_[:120]}...\"")

    # 11. Copying from a model.
    models = load_models(a.models)
    if not models:
        infos.append(f"INFO no model files found in {a.models}: copying not checked")
    keep = list(CLOSE_LINE.values())  # the fixed closing line (P24)
    # P25: a reference transcript is guarded like a model: follow its steps, never its words
    models += [(fn, body, []) for fn, body in refs]
    allow = set()
    for k in keep:
        kw = norm_words(k)
        for j in range(len(kw) - COPY_RUN + 1):
            allow.add(tuple(kw[j:j + COPY_RUN]))
    script_grams = {}
    for j in range(len(words) - COPY_RUN + 1):
        script_grams.setdefault(tuple(words[j:j + COPY_RUN]), j)
    norm_spoken = " ".join(words)
    for fn, body, sig in models:
        mw = norm_words(body)
        shared = sorted({script_grams[g] for g in (tuple(mw[j:j + COPY_RUN]) for j in range(len(mw) - COPY_RUN + 1)) if g in script_grams and g not in allow})
        runs, last_j = [], -10
        for j in shared:
            if j > last_j + 1:
                runs.append([j, j])
            else:
                runs[-1][1] = j
            last_j = j
        for r0, r1 in runs:
            fail("copied", f"{r1 - r0 + COPY_RUN} words in a row from {fn}: \"{' '.join(words[r0:r1 + COPY_RUN])}\"")
        for phrase in sig:
            if " ".join(norm_words(phrase)) in norm_spoken:
                fail("model's phrase", f"{fn}'s signature phrase: \"{phrase}\"")

    # P25 (iter-22): a reference is followed in our own words, not their sentences reworded. Runs of five of their words
    # in a row are counted; many of them means the script is walking their sentences. A warning to act on, not a fail.
    for fn, body in refs:
        rg = norm_words(body)
        five = {tuple(rg[j:j + CLOSE_RUN]) for j in range(len(rg) - CLOSE_RUN + 1)}
        hit = [j for j in range(len(words) - CLOSE_RUN + 1) if tuple(words[j:j + CLOSE_RUN]) in five and tuple(words[j:j + CLOSE_RUN]) not in allow]
        spans, last_j = [], -10
        for j in hit:
            if j > last_j + 1:
                spans.append([j, j])
            else:
                spans[-1][1] = j
            last_j = j
        if len(spans) >= CLOSE_WARN:
            infos.append(f"NOTE close to {fn}: {len(spans)} runs of {CLOSE_RUN} or more of its words "
                         f"(at {CLOSE_WARN} or more the script is following their sentences; rewrite these in the channel's own words): "
                         + "; ".join('"' + " ".join(words[a:b + CLOSE_RUN]) + '"' for a, b in spans))
        else:
            infos.append(f"INFO {fn}: {len(spans)} runs of {CLOSE_RUN} of its words (under {CLOSE_WARN}: in our own words)")

    # 12. For reading only.
    first = sents[0] if sents else ""
    shared_w = sorted(set(norm_words(first)) & set(norm_words(a.title)) - {"the", "a", "an", "to", "of", "and", "that", "your", "you", "for", "in", "it", "is", "this", "how", "why", "with", "on"})
    infos.append(f"INFO the first sentence (does it make the point?): \"{first[:160]}\" | title words in it: {', '.join(shared_w) or 'none'}")
    infos.append(f"INFO {n} words, about {minutes:.1f} minutes at {ch['wpm']} words a minute")

    for line in fails + infos:
        print(line)
    print("RESULT: PASS" if not fails else f"RESULT: FAIL ({len(fails)})")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
