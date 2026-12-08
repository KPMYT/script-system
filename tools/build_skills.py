#!/usr/bin/env python3
"""Build the installable skills from the library: python3 tools/build_skills.py

Writes dist/<skill>/ (the folder) and dist/<skill>.skill (the same folder zipped) for:
  script-writer          START -> finished script: the core rules (it finds the other skills by name)
  woodworking-scripts    the woodworking niche pack (P21, 2026-11-06: SKILL.md, check.py and all of references/, as drafts/p21-woodworking/ lays it out)
  plumbing-scripts       the plumbing niche pack (P21: the same, as drafts/p21-plumbing/)
  hvac-scripts           the HVAC niche pack (P21: the same, as drafts/p21-hvac/)
  style-scripts          the style niche pack (P21: the same, as drafts/p21-style/)
  electrical-scripts     the electrical niche pack (without its model-file-spec.md; not P21, unchanged)
  <channel>-persona      one per channel: the persona page (as SKILL.md) and the channel's book text at personas/books/.
                         A P21 page (personas/<channel>.md starting with its own frontmatter) is copied as it is;
                         an older profile (Frederick Barnes) gets the frontmatter written here
  woodworking-ideation the edited woodworking ideation skill (needs ideation-core installed too)
  plumbing-ideation    the edited plumbing ideation skill (needs ideation-core too)
  style-ideation       the style ideation skill (copied from the account 2026-11-17, plus §4b; needs ideation-core too)
  ideation-core        the shared ideation base, an unchanged copy (every niche's ideation skill needs it)
The library files stay the single source; dist/ is regenerated from them every time.
"""
import os, re, shutil, subprocess, zipfile, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")

def commit():
    try:
        return subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    except Exception:
        return "unknown"

STAMP = f"{datetime.date.today().isoformat()} (library commit {commit()})"

SCRIPT_WRITER_SKILL = """---
name: script-writer
description: Writes YouTube scripts for the operator's channels. Runs whenever someone types START (alone or followed by inputs), asks for a new script, or pastes a title with a brief (and, where the niche uses one, a research pack) for a script. It asks which channel, collects exactly the inputs that channel needs, refuses to write until every input is valid, then runs straight through to the finished, checked script and voiceover copy. It reads the channel's niche-pack skill and persona skill; for plumbing, style, HVAC and woodworking the niche pack's own steps take over after the channel question. Channels ready now: Hank Hardwood and Dale Oakfield's Workshop (woodworking for profit); Roger the Pipe Guy, Mark Silverbridge, The Vintage Pipefitter and Werner Finkbeiner (plumbing); Frederick Barnes (home electrical); Roger the HVAC Guy (HVAC); Scarlett Starling and Diane de Chambray (style for women over 60).
---

# Script writer (the core)

**Version:** {stamp}

When someone types **START**, open `core/workflow.md` (in this skill's folder) and follow section 1: the channel question.

**Then, for plumbing, style, HVAC and woodworking (the simple packs, P21):** the channel's niche pack takes over. Open that pack's `SKILL.md` and follow its steps exactly; they replace `core/workflow.md` sections 2 to 6. Read only what the pack says to read (the channel's page, one model transcript or the reference transcript the VA pastes, the title and brief, and whatever else the pack names, such as its price guide, its cheat sheets or a book index). Run the pack's own `check.py`, never `core/script-scanner.py`, and give the output its last step lays out. Don't ask for a rotation log or a research pack unless the pack asks for one, and don't run the core audit.

**For electrical (Frederick Barnes):** follow `core/workflow.md` from section 1 to the end, as before. Everything else is loaded from there.

## The other skills it reads

The script system is split into separate skills, one per layer. They're all installed on the same account, so find each one's folder by its name among the installed skills (for example under `/mnt/skills/`).

| When a file says | It means |
|---|---|
| the niche pack `woodworking-scripts` | the **woodworking-scripts** skill: its `SKILL.md` is the pack's steps, plus `check.py` and its `references/` folder |
| the persona profile `personas/hank-hardwood.md` | the **hank-hardwood-persona** skill: its `SKILL.md` is the profile |
| the persona profile `personas/dale-oakfield.md` | the **dale-oakfield-persona** skill: its `SKILL.md` is the profile |
| the niche pack `plumbing-scripts` | the **plumbing-scripts** skill: its `SKILL.md` is the pack's steps, plus `check.py` and its `references/` folder (models, price guide, and `cheat-sheets.md`, the free cheat sheets read on every plumbing script) |
| the persona profile `personas/roger-the-pipe-guy.md` | the **roger-the-pipe-guy-persona** skill: its `SKILL.md` is the profile |
| the persona profile `personas/mark-silverbridge.md` | the **mark-silverbridge-persona** skill: its `SKILL.md` is the profile |
| the persona profile `personas/vintage-pipefitter.md` | the **vintage-pipefitter-persona** skill: its `SKILL.md` is the profile (his book is not pitched in video) |
| the niche pack `electrical-scripts` | the **electrical-scripts** skill: its `SKILL.md` is the pack's rules, plus its `references/` folder (with `references/models/`) |
| the persona profile `personas/frederick-barnes.md` | the **frederick-barnes-persona** skill: its `SKILL.md` is the profile (this channel has no book) |
| the niche pack `hvac-scripts` | the **hvac-scripts** skill: its `SKILL.md` is the pack's steps, plus `check.py` and its `references/` folder |
| the persona profile `personas/roger-the-hvac-guy.md` | the **roger-the-hvac-guy-persona** skill: its `SKILL.md` is the profile (this channel has no book for now) |
| the persona profile `personas/werner-finkbeiner.md` | the **werner-finkbeiner-persona** skill: its `SKILL.md` is the profile, plus his book index (not pitched in video) |
| the niche pack `style-scripts` | the **style-scripts** skill: its `SKILL.md` is the pack's steps, plus `check.py` and its `references/` folder |
| the persona profile `personas/scarlett-starling.md` | the **scarlett-starling-persona** skill: its `SKILL.md` is the profile |
| the persona profile `personas/diane-de-chambray.md` | the **diane-de-chambray-persona** skill: its `SKILL.md` is the profile |
| a book text `personas/books/<channel>-book.md` | inside that channel's persona skill, at the same path |

If a skill the chosen channel needs isn't installed, stop with the NOT READY block (`core/workflow.md`, section 5) and name the missing skill.

## In this skill

| What | Where |
|---|---|
| The entry point: START, the input gate, the run, the format, the output | `core/workflow.md` |
| The channel list START shows | `core/channels.md` |
| Every other core rule (claims, offers, CTAs, humanizer, voice, retention, rotation, research, structures, audit) | `core/` |
| The checking program for electrical | `core/script-scanner.py` (run it with Python where available; otherwise do its checks by hand, as `core/workflow.md` says). The simple packs carry their own `check.py`. |

## Running the checking program

**Plumbing, style, HVAC and woodworking:** the pack's own `check.py`, with the command its `SKILL.md` gives. Never `core/script-scanner.py` for these.

**Electrical** (copy-guard files: the pack's own SKILL.md, the excerpts, the voice samples and every model file; the facts guide is a fact source, so it goes with the brief, never in --refs). Use the real folders of the other skills in place of the placeholders:

```
python3 core/script-scanner.py SCRIPT --rules <electrical-scripts>/SKILL.md <channel-persona>/SKILL.md --pack BRIEF <electrical-scripts>/references/facts-guide.md --title "LOCKED TITLE" --refs <electrical-scripts>/SKILL.md <electrical-scripts>/references/excerpts.md <electrical-scripts>/references/voice-samples.md <electrical-scripts>/references/models/*.md <channel-persona>/SKILL.md --final
```
"""

INSTALL = """# Installing the skills

**Version:** {stamp}

**P24 and P25 (2026-12-08, plumbing):** each plumbing video now carries one free cheat sheet instead of the book, a subscribe line in the middle and a short outro; a reference transcript (TOPIC or FORMAT) can be pasted at START. Upload `plumbing-scripts`, the four plumbing persona skills, `plumbing-ideation` and `script-writer` together (the account's `script-writer` is from 2026-10-29 and doesn't hand plumbing to the pack's own steps).

**P21 (2026-11-06):** `style-scripts`, `scarlett-starling-persona`, `diane-de-chambray-persona`, `plumbing-scripts`, `roger-the-pipe-guy-persona`, `mark-silverbridge-persona`, `vintage-pipefitter-persona`, `werner-finkbeiner-persona`, `hvac-scripts`, `roger-the-hvac-guy-persona`, `woodworking-scripts`, `hank-hardwood-persona` and `dale-oakfield-persona` are the new simple versions (one page per channel, real model transcripts, a short `check.py`): replace each (delete the old, upload the new). **Sawdust Sam is dropped:** delete `sawdust-sam-persona` from the account; this build has none. The table below is from the earlier builds.

Seventeen skill files, one per layer (`script-writer` also comes as `script-writer.zip`, the same skill). Install them on every account that will do ideation or scripts (yours and each VA's), in claude.ai under Settings, Capabilities, Skills, not in a project. They then work in Claude and in Cowork.

| File | Layer | What it does | On your account now |
|---|---|---|---|
| `script-writer.skill` | Core | Type **START** to write a script. The core rules every channel uses; it reads the skills below. | **New** (not on the account when this was built): upload it. If an older `script-writer` is on the account, delete it first. |
| `woodworking-scripts.skill` | Niche | The woodworking-for-profit rules (structure, money block, proof, safety, voice) and the research-pack template. | **Replace** the copy on the account (delete it, upload this). |
| `hank-hardwood-persona.skill` | Channel | Hank's profile, CTA rules and book. | **Replace** the copy on the account (delete it, upload this). |
| `dale-oakfield-persona.skill` | Channel | Dale's profile, CTA rules and book. | **Replace** the copy on the account (delete it, upload this). |
| `plumbing-scripts.skill` | Niche | The plumbing rules (inputs: title and brief, the opening, promises, the ten video types, CTAs, the ending, length, voice, proof, money, safety), the 38 model scripts and the copy guard's files. | **Replace** the copy on the account (delete it, upload this). |
| `roger-the-pipe-guy-persona.skill` | Channel | Roger's profile, CTA rules and book. | **Replace** the copy on the account (delete it, upload this). |
| `mark-silverbridge-persona.skill` | Channel | Mark's profile, CTA rules and book. | **Replace** the copy on the account (delete it, upload this). |
| `vintage-pipefitter-persona.skill` | Channel | The Vintage Pipefitter's profile and its one-line subscribe ask (no book). | **Replace** the copy on the account (delete it, upload this). |
| `electrical-scripts.skill` | Niche | The electrical rules (inputs: title and brief, no research pack; the stakes with no money; the opening with one value promise; the seven video types; the one-line subscribe ask and the comment ending; 12 minutes minimum; units written for the voice; safety), the facts guide and the model scripts. | **New:** upload it. |
| `frederick-barnes-persona.skill` | Channel | Frederick Barnes's profile (retired electrician, 35 years, Talking Head, a one-line subscribe ask, no book). Ready (2026-10-27); his ElevenLabs voice check is still to report back. | **New:** upload it. |
| `hvac-scripts.skill` | Niche | The HVAC rules for Roger the HVAC Guy (built from the plumbing rules: the opening, emotion, villain, video types, CTAs, the ending, length, voice, proof, money, HVAC safety), the HVAC model scripts, the HVAC price guide and the copy guard's files. | **New:** upload it. |
| `roger-the-hvac-guy-persona.skill` | Channel | Roger the HVAC Guy's profile (the same Roger, in HVAC) and his one-line subscribe ask (no book for now). Ready since 2026-10-27, after two rounds of tests. | **New:** upload it. |
| `werner-finkbeiner-persona.skill` | Channel | Werner Finkbeiner's profile (the German way, plumbing, Talking Head, *Werner's 101 Free Repairs*). Ready since 2026-10-27; his book index (chapters, every repair with page and Money Saved) is inside. | **New:** upload it. |
| `woodworking-ideation.skill` | Ideation | The Etsy-first product scan (30 products), title and thumbnail-text options, fact briefs, the optional research pack. | **Replace** the copy on the account (delete it, upload this). |
| `plumbing-ideation.skill` | Ideation | Plumbing titles and briefs for Roger, Mark, Vintage and Werner; briefs now give each item its cost and the right way (the script fills gaps from the plumbing price guide). | **Replace** the copy on the account (delete it, upload this). |
| `ideation-core.skill` | Ideation | The shared base every ideation skill needs. | **Unchanged:** only install it where it's missing (for example a new VA account). |

All of the script skills must be installed together: `script-writer` stops with NOT READY if the channel's niche or persona skill is missing.

## Steps

1. **Delete** the old copies of `plumbing-ideation`, `woodworking-scripts`, `hank-hardwood-persona`, `dale-oakfield-persona`, `woodworking-ideation`, `plumbing-scripts`, `roger-the-pipe-guy-persona`, `mark-silverbridge-persona` and `vintage-pipefitter-persona`.
2. **Upload all sixteen from this build together**: those nine, `script-writer`, the new `electrical-scripts` and `frederick-barnes-persona`, the new `hvac-scripts` and `roger-the-hvac-guy-persona`, and the new `werner-finkbeiner-persona` (delete any older `script-writer` first). They're built from one library version, so they agree with each other; never mix files from two builds (the version line says which build a file is).
3. **Upload `ideation-core`** only if the account doesn't have it.
4. **Turn them all on.**

## Using them (in Cowork)

- **Ideation:** "Woodworking ideation for Hank" (or Dale). It scans Etsy, shows 30 products, then title options. You pick by number, and it writes the briefs. Ask for the research pack if you want it.
- **Script:** type **START** in the chat where that channel's scripts are written, so each new script reads the rotation log lines of the earlier ones (in a fresh chat, paste the last five ROTATION LOG ENTRY lines, or "none"). Pick the channel, then paste what it asks for: for woodworking, the title, the brief, the research pack (or "none", and the chat builds one) and, in a fresh chat, the rotation log; for plumbing, the title, the brief and, in a fresh chat, the rotation log (no research pack); for electrical (Frederick), the title, the brief and, in a fresh chat, the rotation log (no research pack).
- **Upload rule:** only upload a script whose output says **VERDICT: PASS**. Anything that starts "NOT READY: DO NOT UPLOAD" goes back.

## Updating

The master copies live in the script-system repo. Whenever the rules change, the skills are rebuilt from the repo (`python3 tools/build_skills.py`) and re-uploaded. The version line in each skill and in this file says which build you have.
"""

def copytree(src, dst, ignore=()):
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", *ignore))

def validate(folder):
    """claude.ai's upload rules: exactly one SKILL.md, YAML frontmatter first, a name, a description of at most 1024 characters."""
    found = [os.path.join(d, f) for d, _, fs in os.walk(folder) for f in fs if f == "SKILL.md"]
    assert found == [os.path.join(folder, "SKILL.md")], f"{folder}: needs exactly one SKILL.md at the top, found {found}"
    s = open(found[0], encoding="utf8").read()
    assert s.startswith("---\n"), f"{folder}: SKILL.md must start with YAML frontmatter (---)"
    head = s.split("\n---\n", 1)[0]
    fields = {k.strip(): v.strip().strip('"') for k, _, v in (l.partition(":") for l in head.splitlines()[1:]) if v}
    name, desc = fields.get("name", ""), fields.get("description", "")
    assert re.fullmatch(r"[a-z0-9-]{1,64}", name), f"{folder}: bad name {name!r}"
    assert 0 < len(desc) <= 1024, f"{folder}: description is {len(desc)} characters (limit 1024)"

def zipdir(folder, out):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        base = os.path.dirname(folder)
        for d, _, files in os.walk(folder):
            for f in sorted(files):
                full = os.path.join(d, f)
                z.write(full, os.path.relpath(full, base))

PERSONAS = {
    "hank-hardwood": ("Hank Hardwood", "personas/hank-hardwood.md", "personas/books/hank-hardwood-book.md"),
    "dale-oakfield": ("Dale Oakfield's Workshop", "personas/dale-oakfield.md", "personas/books/dale-oakfield-book.md"),
    # Sawdust Sam: dropped (operator 2026-11-06, "sawdust sam is dropped"); his profile and book are in archive/pre-p21-2026-11-06/
    "roger-the-pipe-guy": ("Roger the Pipe Guy", "personas/roger-the-pipe-guy.md", "personas/books/roger-the-pipe-guy-book.md"),
    "mark-silverbridge": ("Mark Silverbridge", "personas/mark-silverbridge.md", "personas/books/mark-silverbridge-book.md"),
    "vintage-pipefitter": ("The Vintage Pipefitter", "personas/vintage-pipefitter.md", None),  # no book for now
    "frederick-barnes": ("Frederick Barnes", "personas/frederick-barnes.md", None),  # no book for now (operator 2026-10-27)
    "roger-the-hvac-guy": ("Roger the HVAC Guy", "personas/roger-the-hvac-guy.md", None),  # no book for now (2026-10-27)
    "werner-finkbeiner": ("Werner Finkbeiner", "personas/werner-finkbeiner.md", "personas/books/werner-finkbeiner-book.md"),  # relaunched 2026-10-27; an index, not the full text
    "scarlett-starling": ("Scarlett Starling", "personas/scarlett-starling.md", "personas/books/scarlett-starling-book.md"),  # pending; book index from OCR (2026-10-29)
    "diane-de-chambray": ("Diane de Chambray", "personas/diane-de-chambray.md", "personas/books/diane-de-chambray-book.md"),  # pending; book index from OCR (2026-10-29)
}

# niche packs: folder -> what the installed skill leaves out
# (P21, 2026-11-06: the four rebuilt packs ship whole, SKILL.md, check.py and all of references/, exactly as their drafts/p21-*/ folder)
PACKS = {
    "woodworking-scripts": (),
    "plumbing-scripts": (),
    "electrical-scripts": ("model-file-spec.md",),
    "hvac-scripts": (),
    "style-scripts": (),
}
# the nine P21 skills: built from the library copies of drafts/p21-*/ and compared with them after every build (tests/run_checks.py)
P21_SKILLS = {
    "style-scripts": "p21-style", "scarlett-starling-persona": "p21-style", "diane-de-chambray-persona": "p21-style",
    "plumbing-scripts": "p21-plumbing", "roger-the-pipe-guy-persona": "p21-plumbing", "mark-silverbridge-persona": "p21-plumbing",
    "vintage-pipefitter-persona": "p21-plumbing", "werner-finkbeiner-persona": "p21-plumbing",
    "hvac-scripts": "p21-hvac", "roger-the-hvac-guy-persona": "p21-hvac",
    "woodworking-scripts": "p21-woodworking", "hank-hardwood-persona": "p21-woodworking", "dale-oakfield-persona": "p21-woodworking",
}

def stamp_version(path):
    """A P21 page carries its own '**Version:** <date> DRAFT (...)' line: the build puts its stamp in place of '<date> DRAFT'."""
    s = open(path, encoding="utf8").read()
    s2 = re.sub(r"^\*\*Version:\*\* [^(\n]*?(?= \(|$)", "**Version:** " + STAMP, s, count=1, flags=re.M)
    if s2 != s:
        with open(path, "w", encoding="utf8") as f:
            f.write(s2)

def build_script_writer():
    out = os.path.join(DIST, "script-writer")
    copytree(os.path.join(ROOT, "core"), os.path.join(out, "core"))
    with open(os.path.join(out, "SKILL.md"), "w") as f:
        f.write(SCRIPT_WRITER_SKILL.replace("{stamp}", STAMP))
    return out

def build_pack(name):
    out = os.path.join(DIST, name)
    copytree(os.path.join(ROOT, name), out, ignore=PACKS[name])
    if name in P21_SKILLS:
        stamp_version(os.path.join(out, "SKILL.md"))
    return out

def build_persona(slug):
    channel, profile, book = PERSONAS[slug]
    out = os.path.join(DIST, f"{slug}-persona")
    os.makedirs(out)
    if book:
        os.makedirs(os.path.join(out, os.path.dirname(book)))
        shutil.copy(os.path.join(ROOT, book), os.path.join(out, book))
    page = open(os.path.join(ROOT, profile), encoding="utf8").read()
    if page.startswith("---\n"):   # a P21 page: its own frontmatter and version line, copied as it is (then stamped)
        with open(os.path.join(out, "SKILL.md"), "w", encoding="utf8") as f:
            f.write(page)
        stamp_version(os.path.join(out, "SKILL.md"))
        return out
    what = "CTA rules, ending and the channel's book text" if book else "CTA rules and ending (this channel has no book)"
    head = (f"---\nname: {slug}-persona\ndescription: The channel profile for {channel}: persona, personal details, "
            f"{what}. Read by the script-writer skill when a script is written "
            f"for this channel (START). Not used on its own.\n---\n\n**Version:** {STAMP}\n\n")
    with open(os.path.join(out, "SKILL.md"), "w") as f:
        f.write(head + open(os.path.join(ROOT, profile), encoding="utf8").read())
    return out

def build_ideation(name="woodworking-ideation"):
    out = os.path.join(DIST, name)
    copytree(os.path.join(ROOT, "ideation", name), out)
    return out

def build_ideation_core():
    out = os.path.join(DIST, "ideation-core")
    copytree(os.path.join(ROOT, "ideation", "ideation-core"), out)
    return out

def keep(name):
    """Dated upload sets and older dated bundles in dist/ are history: a rebuild never deletes them (session 18, 2026-12-08)."""
    today = datetime.date.today().isoformat()
    return bool(re.match(r"upload-\d{4}-\d{2}-\d{2}", name)) or (bool(re.search(r"-\d{4}-\d{2}-\d{2}\.zip$", name)) and today not in name)


def main():
    if os.path.isdir(DIST):
        for name in os.listdir(DIST):
            if keep(name):
                continue
            full = os.path.join(DIST, name)
            shutil.rmtree(full) if os.path.isdir(full) and not os.path.islink(full) else os.remove(full)
    os.makedirs(DIST, exist_ok=True)
    for folder in (build_script_writer(), *[build_pack(p) for p in PACKS], *[build_persona(s) for s in PERSONAS], build_ideation(), build_ideation("plumbing-ideation"), build_ideation("style-ideation"), build_ideation_core()):
        validate(folder)
        zipdir(folder, folder + ".skill")
        if os.path.basename(folder) == "script-writer":
            zipdir(folder, folder + ".zip")   # the operator uploads the core as a zip (2026-10-20)
        n = sum(len(fs) for _, _, fs in os.walk(folder))
        size = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(folder) for f in fs)
        lines = sum(1 for _ in open(os.path.join(folder, "SKILL.md"), encoding="utf8"))
        print(f"built {os.path.relpath(folder, ROOT)}/ ({n} files, {size // 1024} KB unzipped, {os.path.getsize(folder + '.skill') // 1024} KB zipped, SKILL.md {lines} lines) and {os.path.relpath(folder, ROOT)}.skill")
    with open(os.path.join(DIST, "INSTALL.md"), "w") as f:
        f.write(INSTALL.replace("{stamp}", STAMP))
    # one folder (zipped) with every skill file and the install guide, for Drive
    bundle = os.path.join(DIST, f"script-system-skills-{datetime.date.today().isoformat()}.zip")
    with zipfile.ZipFile(bundle, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(os.listdir(DIST)):
            if f.endswith(".skill") or f == "INSTALL.md":
                z.write(os.path.join(DIST, f), os.path.join("script-system-skills", f))
    print(f"bundle: {os.path.relpath(bundle, ROOT)}")
    # the same skills as plain, readable files (a normal zip that opens on any computer)
    readable = os.path.join(DIST, f"script-system-skills-readable-{datetime.date.today().isoformat()}.zip")
    with zipfile.ZipFile(readable, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(DIST, "INSTALL.md"), os.path.join("script-system-skills-readable", "INSTALL.md"))
        for name in sorted(os.listdir(DIST)):
            folder = os.path.join(DIST, name)
            if os.path.isdir(folder) and not keep(name):
                for d, _, files in os.walk(folder):
                    for f in sorted(files):
                        full = os.path.join(d, f)
                        z.write(full, os.path.join("script-system-skills-readable", os.path.relpath(full, DIST)))
    print(f"readable: {os.path.relpath(readable, ROOT)}")
    print(f"version: {STAMP}")

if __name__ == "__main__":
    main()
