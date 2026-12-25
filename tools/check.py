#!/usr/bin/env python3
"""Check every game page, then rebuild index.md and the a-z folder. Needs only Python 3."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABELS = ["Also called", "You might say", "Games like this", "Not quite this?"]
MUST = ["**In one sentence:**", "**How hard for one person:**", "## What the player keeps doing",
        "## What it needs", "**Must have**", "**Add later**", "**Skip at first**",
        "## Things people will ask for", '## If they say "make it better"', "## What usually goes wrong", "## Art, sound and technical needs",
        "## The smallest version worth making", "## Mixes well with", "## Copy and paste this", "## Sources"]


GUIDE = ["> **Use this when:**", "> **You might say:**", "**In one sentence:**", "## What the AI should do",
         "## What usually goes wrong", "## Copy and paste this", "## Sources"]


def label(text, name):
    found = re.search(r"^> \*\*" + re.escape(name) + r":?\*\* ?(.+)$", text, re.M)
    return found.group(1).strip() if found else ""


PARTS = ["0-9 and A", "B-C", "D-F", "G-K", "L-O", "P-R", "S", "T-Z"]


def starts(cell):
    """Every letter a row could be looked up under, ignoring A, An and The."""
    found = set()
    for name in re.split(r",\s*", cell.strip().strip('"')):
        for form in (name, re.sub(r"^(the|an?) ", "", name, flags=re.I)):
            first = re.search(r"[^\W_]", form)
            if first:
                found.add(first.group(0).upper())
    return found


def part_of(letter):
    for i, last in enumerate("ACFKORSZ"):
        if letter.isdigit() or letter <= last:
            return i
    return len(PARTS) - 1


def split_by_letter(source, kind, heading, head_row):
    """Write one short page per range of letters, so nobody has to open the full list."""
    folder, parts = ROOT / "a-z", [[] for _ in PARTS]
    folder.mkdir(exist_ok=True)
    for line in (ROOT / "tools" / source).read_text(encoding="utf-8").split("\n"):
        cells = line.split("|")
        if not line.startswith("| ") or cells[1].strip() in ("If they say", "Game", "Letters"):
            continue
        if len(cells) == 4:  # the "letters" table has no page column
            line = line + " |"
        for i in {part_of(c) for c in starts(cells[1])}:
            parts[i].append(line)
    for name, rows in zip(PARTS, parts):
        slug = name.lower().replace(" and ", "-").replace(" ", "-")
        rows.sort(key=lambda r: r.split("|")[1].strip().lower())
        (folder / f"{kind}-{slug}.md").write_text(
            f"# {heading}: {name}\n\nMade from [tools/{source}](../tools/{source}). Change that file, not this one.\n\n"
            + head_row + "\n|---|---|---|\n" + "\n".join(rows) + "\n", encoding="utf-8")


def main():
    problems, groups = [], {}
    types = json.loads((ROOT / "tools/types.json").read_text(encoding="utf-8"))
    names = {t["title"]: t["page"] for t in types}
    for page in sorted((ROOT / "games").glob("*/*.md")):
        text, where = page.read_text(encoding="utf-8"), page.relative_to(ROOT).as_posix()
        problems += [f"{where}: missing {m}" for m in MUST if m not in text]
        problems += [f"{where}: missing the '{n}' line" for n in LABELS if not label(text, n)]
        words = len(text.split())
        if not 550 <= words <= 1100:
            problems.append(f"{where}: {words} words, aim for 650 to 1,000")
        title = text.splitlines()[0].lstrip("# ").strip()
        if names.get(title) != where:
            problems.append(f"{where}: title or file name doesn't match tools/types.json")
        mixes = re.search(r"## Mixes well with\n\n(.+)", text)
        used = [m.strip() for m in mixes.group(1).split(",")] if mixes else []
        used += re.findall(r"\*([^*]+)\*", label(text, LABELS[3]))
        problems += [f"{where}: '{u}' isn't a name in tools/types.json" for u in used if u not in names]
        if text.split("## Sources")[-1].count("](http") < 3:
            problems.append(f"{where}: needs at least 3 sources")
        if label(text, LABELS[0]).count(",") < 2:
            problems.append(f"{where}: needs at least 3 other names")
        groups.setdefault(page.parent.name, []).append(
            (title, where, label(text, LABELS[0]), label(text, LABELS[1]), label(text, LABELS[2])))

    for page in sorted((ROOT / "building").glob("*.md")):
        text, where = page.read_text(encoding="utf-8"), page.relative_to(ROOT).as_posix()
        if page.stem.endswith("-template"):
            continue
        problems += [f"{where}: missing {m}" for m in GUIDE if m not in text]
        if where not in (ROOT / "building.md").read_text(encoding="utf-8"):
            problems.append(f"{where}: not listed in building.md")
        if not 450 <= len(text.split()) <= 1100:
            problems.append(f"{where}: {len(text.split())} words, aim for 550 to 1,000")
        if text.split("## Sources")[-1].count("](http") < 2:
            problems.append(f"{where}: needs at least 2 sources")

    total = sum(len(g) for g in groups.values())
    out = ["# Index", "", f"{total} types of game. Find the closest match, then open only that page.", "",
           "If they named a game, look it up in [known-games.md](known-games.md). If they described how it looks, "
           "such as \"a side-scroller\", use [views.md](views.md).", ""]
    for group, pages in groups.items():
        out += [f"## {group.replace('-', ' ').capitalize()}", ""]
        out += [f"- [{title}]({where}): {also}" for title, where, also, _, _ in pages] + [""]
    waiting = [t["title"] for t in types if not (ROOT / t["page"]).exists()]
    if waiting:
        out += ["## Not written yet", "", "There's no page for these, so say so: " + ", ".join(waiting) + ".", ""]
    if "--no-index" not in sys.argv:
        (ROOT / "index.md").write_text("\n".join(out), encoding="utf-8")

    # In the lookup pages, turn the name of every finished type into a link.
    ready = sorted((n for n, p in names.items() if (ROOT / p).exists()), key=len, reverse=True)
    pattern = re.compile(r"\[[^\]]*\]\([^)]*\)|(?<![\w-])(" + "|".join(map(re.escape, ready)) + r")(?![\w-])")
    for lookup in ("tools/known-games.md", "views.md", "tools/names.md"):
        path, lines, up = ROOT / lookup, [], "../" * lookup.count("/")
        for line in path.read_text(encoding="utf-8").split("\n"):
            cells = line.split("|")
            if line.startswith("| ") and len(cells) > 3:
                cells[-2] = pattern.sub(
                    lambda m: f"[{m.group(1)}]({up}{names[m.group(1)]})" if m.group(1) else m.group(0), cells[-2])
                line = "|".join(cells)
            lines.append(line)
        if "--no-index" not in sys.argv:
            path.write_text("\n".join(lines), encoding="utf-8")
    if "--no-index" not in sys.argv:
        split_by_letter("known-games.md", "games", "Games people name", "| Game | Looks like | Plays as |")
        split_by_letter("names.md", "names", "Less common names", "| If they say | They mean | Page |")
    readme = ROOT / "README.md"
    if "--no-index" not in sys.argv:
        readme.write_text(re.sub(r"\d+ types of game", f"{total} types of game",
                                 readme.read_text(encoding="utf-8")), encoding="utf-8")

    for md in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\((?!https?://|#)([^)#]+)", md.read_text(encoding="utf-8")):
            if not (md.parent / link).exists():
                problems.append(f"{md.relative_to(ROOT)}: broken link {link}")
    print("\n".join(problems) or f"All {total} pages are fine.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
