#!/usr/bin/env python3
"""Builds catalogue/README.md (the My Picks index) from catalogue/items/*.md
and makes sure the main README links to it.

Usage:
  python3 .github/scripts/build-catalogue.py              # index + README link
  python3 .github/scripts/build-catalogue.py --readme-only
No dependencies beyond the Python standard library.
"""
import datetime, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ITEMS = ROOT / "catalogue" / "items"
INDEX = ROOT / "catalogue" / "README.md"
MAIN_README = ROOT / "README.md"
LINK_MARK = "My Picks"
LINK_LINE = "- ⭐ My Picks (my personal catalogue of skills and agents): [catalogue/README.md](catalogue/README.md)"

STATUS = {
    "trying": "🧪 Trying now",
    "using": "⭐ Using regularly",
    "tried-keep": "✅ Tried — keep",
    "want-to-try": "💡 Want to try",
    "not-for-me": "❌ Not for me",
    "archived": "🗄️ Archived",
}
PRIORITY_ORDER = {"high": 0, "medium": 1, "low": 2}


def parse_front_matter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, val = line.split(":", 1)
        val = re.sub(r"\s+#.*$", "", val).strip()
        if val.startswith("[") and val.endswith("]"):
            val = [v.strip().strip("'\"") for v in val[1:-1].split(",") if v.strip()]
        else:
            val = val.strip("'\"")
        meta[key.strip()] = val
    return meta, m.group(2)


def section(body, heading):
    m = re.search(r"^##\s+" + re.escape(heading) + r"\s*\n(.*?)(?=^##\s|\Z)", body, re.S | re.M)
    if not m:
        return ""
    txt = re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S)
    lines = [l.strip().lstrip("-* ").strip() for l in txt.splitlines()]
    return " ".join(l for l in lines if l)


def cell(s, limit=140):
    s = (s or "").replace("|", "\\|").replace("\n", " ").strip()
    return s if len(s) <= limit else s[: limit - 1].rstrip() + "…"


def stars(r):
    try:
        n = max(0, min(5, int(float(r))))
    except (TypeError, ValueError):
        return ""
    return "⭐" * n


def load_items():
    items = []
    for p in sorted(ITEMS.glob("*.md")):
        meta, body = parse_front_matter(p.read_text(encoding="utf-8"))
        meta["_file"] = f"items/{p.name}"
        meta["_what"] = section(body, "What it does")
        meta["_why"] = section(body, "Why I saved it")
        meta["_verdict"] = section(body, "My verdict")
        status = (meta.get("status") or "want-to-try").strip().lower()
        meta["status"] = status if status in STATUS else "want-to-try"
        items.append(meta)
    return items


def plat(m):
    p = m.get("platforms") or []
    return ", ".join(p) if isinstance(p, list) else str(p)


def name_link(m):
    return f"[{cell(m.get('title') or m['_file'], 60)}]({m['_file']})"


def build_index(items):
    by = {k: [i for i in items if i["status"] == k] for k in STATUS}
    today = datetime.date.today().isoformat()
    counts = " · ".join(f"{len(by[k])} {STATUS[k].split(' ', 1)[1].lower()}" for k in STATUS if by[k])
    out = [
        "# ⭐ My Picks",
        "",
        "My personal catalogue of agent skills, agents and AI tools: what I want to try, what I tried, and what I learned. "
        "Companion to the weekly [Agent Skills Radar](../README.md).",
        "",
        f"*{len(items)} item{'s' if len(items) != 1 else ''}" + (f" · {counts}" if counts else "") + f" · updated {today}*",
        "",
    ]

    def table(title, rows, header):
        if not rows:
            return
        out.extend([f"## {title}", "", "| " + " | ".join(header) + " |", "|" + "---|" * len(header)])
        out.extend(rows)
        out.append("")

    tr = by["trying"]
    table(STATUS["trying"], [
        f"| {name_link(m)} | {cell(m.get('type'),20)} | {cell(plat(m),60)} | {cell(m.get('category'),30)} | {cell(m['_why'])} |"
        for m in sorted(tr, key=lambda m: m.get("date_tried") or m.get("date_found") or "", reverse=True)
    ], ["Name", "Type", "Platforms", "Category", "Why I saved it"])

    keep = by["using"] + by["tried-keep"]
    table("✅ Tried — keep / ⭐ Using", [
        f"| {name_link(m)} | {'⭐ Using' if m['status']=='using' else '✅ Keep'} | {stars(m.get('rating'))} | {cell(m['_verdict'] or m['_what'])} | {cell(plat(m),60)} | {cell(m.get('date_tried'),12)} |"
        for m in sorted(keep, key=lambda m: (m["status"] != "using", -(int(m.get('rating') or 0) if str(m.get('rating') or '').isdigit() else 0)))
    ], ["Name", "Status", "Rating", "Verdict", "Platforms", "Tried"])

    wt = by["want-to-try"]
    table(STATUS["want-to-try"], [
        f"| {name_link(m)} | {cell(m.get('type'),20)} | {cell((m.get('priority') or '').capitalize(),10)} | {cell(plat(m),60)} | {cell(m.get('category'),30)} | {cell(m['_why'])} | {cell(m.get('date_found'),12)} |"
        for m in sorted(wt, key=lambda m: (PRIORITY_ORDER.get((m.get('priority') or 'medium').lower(), 1), m.get('date_found') or ''))
    ], ["Name", "Type", "Priority", "Platforms", "Category", "Why I saved it", "Found"])

    table(STATUS["not-for-me"], [
        f"| {name_link(m)} | {cell(m['_verdict'] or m['_why'])} | {cell(m.get('date_tried'),12)} |" for m in by["not-for-me"]
    ], ["Name", "Why not", "Tried"])

    table(STATUS["archived"], [
        f"| {name_link(m)} | {cell(m.get('type'),20)} | {cell(m['_verdict'] or m['_what'])} |" for m in by["archived"]
    ], ["Name", "Type", "Note"])

    if not items:
        out += ["*Nothing here yet.*", ""]

    out += [
        "## Adding to the catalogue",
        "",
        "- Copy [`_template.md`](https://github.com/Kumar-Ashwin-Hubert/agent-skills-radar/blob/main/catalogue/_template.md) "
        "to `catalogue/items/<owner>-<repo>.md` and fill it in, or ask Copilot to add it.",
        "- Statuses: `want-to-try` → `trying` → `tried-keep` / `using` / `not-for-me` (or `archived`).",
        "- This index is rebuilt automatically whenever an item changes.",
        "",
        "*Personal notes and opinions, not endorsements. Review any skill's code and permissions before installing it.*",
        "",
    ]
    return "\n".join(out)


def ensure_readme_link():
    if not MAIN_README.exists():
        return False
    text = MAIN_README.read_text(encoding="utf-8")
    if "catalogue/README.md" in text:
        return False
    lines = text.splitlines()
    idx = next((i for i, l in enumerate(lines) if l.startswith("- RSS:")), None)
    if idx is None:
        idx = next((i for i, l in enumerate(lines) if l.startswith("- Website:")), None)
    if idx is not None:
        lines.insert(idx + 1, LINK_LINE)
    else:
        # after the first paragraph
        j = next((i for i, l in enumerate(lines) if i > 0 and not l.strip()), len(lines))
        lines[j:j] = ["", LINK_LINE]
    MAIN_README.write_text("\n".join(lines) + ("\n" if text.endswith("\n") else ""), encoding="utf-8")
    return True


if __name__ == "__main__":
    if "--readme-only" not in sys.argv:
        new = build_index(load_items())
        old = INDEX.read_text(encoding="utf-8") if INDEX.exists() else ""
        # ignore the date line when deciding whether anything changed
        strip = lambda s: re.sub(r"updated \d{4}-\d{2}-\d{2}", "", s)
        if strip(new) != strip(old):
            INDEX.write_text(new, encoding="utf-8")
            print("Rebuilt catalogue/README.md")
        else:
            print("Catalogue index unchanged")
    print("Added My Picks link to README.md" if ensure_readme_link() else "README.md already links to My Picks")
