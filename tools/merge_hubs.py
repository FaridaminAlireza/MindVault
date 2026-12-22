"""Merge each hub note (type: topic) and its parts (part_of: hub) into one note.
Parts become '## <part title>' sections; their own headings move one level down.
Links to a part become links to the section: [[Hub#Part|Part]]. Usage: python3 merge_hubs.py <root> [--write]"""
import os, re, sys
root = sys.argv[1]; WRITE = "--write" in sys.argv
files = {}
for dp, _, fs in os.walk(root):
    for f in fs:
        if f.endswith(".md"): files[f[:-3]] = os.path.join(dp, f)
def fm_body(s):
    if not s.startswith("---"): return "", s
    _, fm, body = s.split("---", 2); return fm, body
def tags(fm):
    m = re.search(r"^tags:\s*\[(.*)\]", fm, re.M)
    return [t.strip() for t in m.group(1).split(",") if t.strip()] if m else []
def links_in(text): return re.findall(r"\[\[([^\]|#]+)", text)
def demote(text):
    """shift headings so the highest one inside a part becomes ###"""
    lines, fence, lv = text.split("\n"), False, []
    for l in lines:
        if l.lstrip().startswith("```"): fence = not fence
        m = re.match(r"(#{1,6}) ", l)
        if not fence and m: lv.append(len(m.group(1)))
    shift = 3 - min(lv) if lv else 0
    out, fence = [], False
    for l in lines:
        if l.lstrip().startswith("```"): fence = not fence
        m = re.match(r"(#{1,6}) ", l)
        if not fence and m: l = "#" * min(6, len(m.group(1)) + shift) + l[len(m.group(1)):]
        out.append(l)
    return "\n".join(out)
def split_tail(body):
    """return main, topics(list of link strings), seealso(lines)"""
    topics, seealso = [], []
    m = re.search(r"\n## Topics\n(.*?)(?=\n## |\n← |\n\[\[[^\n]*→\s*$|\Z)", body, re.S)
    if m: topics = re.findall(r"\[\[[^\]]+\]\]", m.group(1))
    m2 = re.search(r"\n## See also \(other sources\)\n(.*?)(?=\n## |\n← |\Z)", body, re.S)
    if m2: seealso = [l for l in m2.group(1).strip().split("\n") if l.strip()]
    cut = len(body)
    for pat in [r"\n## Topics\n", r"\n## See also \(other sources\)\n", r"\n← \[\[", r"\n\[\[[^\n]*\]\] →\s*$"]:
        mm = re.search(pat, body, re.M)
        if mm: cut = min(cut, mm.start())
    return body[:cut], topics, seealso
hubs = {}
for name, p in files.items():
    fm, _ = fm_body(open(p).read())
    m = re.search(r'^part_of:\s*"\[\[(.+?)\]\]"', fm, re.M)
    if m: hubs.setdefault(m.group(1), []).append(name)
redirect = {}  # part -> hub
merged = {}
for hub, parts in hubs.items():
    if hub not in files: print("hub missing", hub); continue
    hs = open(files[hub]).read(); hfm, hbody = fm_body(hs)
    order = [l for l in links_in(hbody) if l in parts]
    order = list(dict.fromkeys(order + sorted(parts, key=lambda x: x)))
    sections, alltopics, allsee, alltags, ptype = [], [], [], [], None
    hmain, htop, hsee = split_tail(hbody)
    alltopics += htop; allsee += hsee
    for part in order:
        ps = open(files[part]).read(); pfm, pbody = fm_body(ps)
        ptype = ptype or (re.search(r"^type:\s*(\S+)", pfm, re.M) or [None, None])[1]
        alltags += tags(pfm)
        lines = pbody.strip("\n").split("\n")
        assert lines[0].startswith("# "), (part, lines[0])
        rest = "\n".join(lines[1:])
        rest = re.sub(r"\A\s*\n?(Part \d+ of |From \[\[|Map: )[^\n]*\n", "\n", rest)
        main, t, se = split_tail(rest)
        alltopics += t; allsee += se
        sections.append(f"## {part}\n\n" + demote(main.strip("\n")).strip())
        redirect[part] = hub
    merged_body = "\n\n".join(sections)
    # replace the hub's list of parts
    new = re.sub(r"This topic is split into \d+ notes:\n\n(?:\d+\. \[\[[^\n]*\n?)+", lambda _m: merged_body + "\n", hmain)
    if new == hmain:
        new = re.sub(r"## Sections\n\n(?:- \[\[[^\n]*\n?)+", lambda _m: merged_body + "\n", hmain)
    if new == hmain: print("NO LIST FOUND in", hub); new = hmain.rstrip() + "\n\n" + merged_body + "\n"
    tl = list(dict.fromkeys([x for x in tags(hfm) + alltags if x != "hub"]))
    hfm2 = re.sub(r"^tags:.*$", "tags: [" + ", ".join(tl) + "]", hfm, flags=re.M)
    if ptype: hfm2 = re.sub(r"^type:\s*topic\s*$", f"type: {ptype}", hfm2, flags=re.M)
    tail = ""
    tp = list(dict.fromkeys(alltopics))
    if tp: tail += "\n## Topics\n\n" + " · ".join(tp) + "\n"
    se = list(dict.fromkeys(allsee))
    if se: tail += "\n## See also (other sources)\n\n" + "\n".join(se) + "\n"
    merged[hub] = "---" + hfm2 + "---" + new.rstrip() + "\n" + tail
# rewrite links everywhere
def fix(text, own=None):
    def r(m):
        tgt, anchor, alias = m.group(1), m.group(2), m.group(3)
        if tgt in redirect:
            h = redirect[tgt]
            return f"[[{h}#{tgt}|{alias or tgt}]]"
        return m.group(0)
    return re.sub(r"\[\[([^\]|#]+)(#[^\]|]*)?(?:\|([^\]]+))?\]\]", r, text)
changed = 0
for name, p in files.items():
    if name in redirect: continue
    s = merged.get(name, open(p).read())
    t = fix(s)
    if t != open(p).read():
        changed += 1
        if WRITE: open(p, "w").write(t)
if WRITE:
    for part in redirect: os.remove(files[part])
print(f"{root}: hubs={len(merged)} parts={len(redirect)} files changed={changed} write={WRITE}")
if not WRITE:
    open("/tmp/sample_merged.md", "w").write(fix(merged.get("Support vector machines", "")))
    open("/tmp/sample_merged2.md", "w").write(fix(merged.get("Theory 02 - Median filter and outliers", "")))
