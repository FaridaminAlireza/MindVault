"""Copy animal_tracking/docs/theory into the vault (second_brain and wiki_public).
The body comes from docs/theory; each vault note keeps its properties, title, top line
and 'See also' section. wiki_public copies go through public_strip. Links to sections
of the theory notes are re-pointed with logs/theory_section_map.json (old part title ->
section heading); anchors that do not exist, or contain [ ] (which break links), fall
back to a plain link to the note.
Usage: python3 theory_sync.py <docs/theory> <MindVault folder> [--write]"""
import os, re, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from public_strip import strip
DOCS, MV = sys.argv[1], sys.argv[2]; WRITE = "--write" in sys.argv
SECMAP = json.load(open(os.path.join(HERE, "logs", "theory_section_map.json")))
def convert(md, num_to_name):
    lines = md.split("\n")
    if lines[0].startswith("# "): lines[0] = "**" + lines[0][2:].strip() + "**"
    t = "\n".join(lines)
    t = re.sub(r'<p[^>]*>\s*<img src="figures/([^"]+)"[^>]*?(?:width="(\d+)")?[^>]*>\s*</p>',
               lambda m: f"![[{m.group(1)}|{m.group(2)}]]" if m.group(2) else f"![[{m.group(1)}]]", t)
    def link(m):
        text, target = m.group(1), m.group(2)
        mm = re.match(r"(\d+a?)_[^#)]*\.md(#.*)?$", target)
        if mm and mm.group(1) in num_to_name: return f"[[{num_to_name[mm.group(1)]}|{text}]]"
        if ".md" in target: return f"{text} (`{os.path.basename(target.split('#')[0])}`)"
        return m.group(0)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, t)
def headings(text):
    out, fence = set(), False
    for l in text.split("\n"):
        if l.strip().startswith("```"): fence = not fence
        m = re.match(r"#{1,6} (.+?)\s*$", l)
        if not fence and m: out.add(m.group(1))
    return out
for root in ("second_brain", "wiki_public"):
    TH = os.path.join(MV, root, "Projects", "Stork project", "Theory")
    vault = {re.match(r"Theory (\d+a?) ", f).group(1).lstrip("0"): f[:-3] for f in os.listdir(TH) if f.startswith("Theory ")}
    new = {}
    for f in sorted(os.listdir(DOCS)):
        m = re.match(r"(\d+a?)_", f)
        if not m or m.group(1) not in vault: continue
        name = vault[m.group(1)]; vp = os.path.join(TH, name + ".md")
        old = open(vp).read(); _, fm, body = old.split("---", 2)
        bl = body.strip("\n").split("\n"); title = bl[0]
        top = bl[2] if len(bl) > 2 and bl[2].startswith(("Project:", "Index:")) else ""
        see = re.search(r"\n## See also \(other sources\)\n.*\Z", body, re.S)
        text = "---" + fm + "---\n" + title + "\n\n" + (top + "\n\n" if top else "") + convert(open(os.path.join(DOCS, f)).read(), vault).strip() + "\n" + (see.group(0) if see else "")
        new[name] = strip(text) if root == "wiki_public" else text
    H = {n: headings(t) for n, t in new.items()}
    stats = {"remapped": 0, "dropped": 0}
    def fix(t):
        def r(m):
            note, anc, alias = m.group(1), m.group(2), m.group(3)
            if note not in H: return m.group(0)
            target = SECMAP.get(note, {}).get(anc, anc)
            if target in H[note] and not re.search(r"[\[\]|#^]", target):
                if target != anc: stats["remapped"] += 1
                return f"[[{note}#{target}|{alias or anc}]]"
            stats["dropped"] += 1
            return f"[[{note}|{alias or anc}]]"
        return re.sub(r"\[\[([^\]|#]+)#([^\]|]+?)(?:\|([^\]]+))?\]\]", r, t)
    changed = 0
    for dp, _, fs in os.walk(os.path.join(MV, root)):
        for f in fs:
            if not f.endswith(".md"): continue
            p = os.path.join(dp, f); cur = open(p).read(); t = fix(new.get(f[:-3], cur)) if dp == TH or f[:-3] not in new else fix(cur)
            if t != cur:
                changed += 1
                if WRITE: open(p, "w").write(t)
    print(root, "notes", len(new), "files changed", changed, stats, "write", WRITE)
