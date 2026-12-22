"""Check wiki links and heading anchors in a vault folder. Usage: python3 check_links.py <root>"""
import os, re, sys
root = sys.argv[1]; names = {}; heads = {}
for dp, _, fs in os.walk(root):
    for f in fs: names[f[:-3] if f.endswith(".md") else f] = os.path.join(dp, f)
bad, badanc = set(), set()
for dp, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".md"): continue
        t = re.sub(r"```.*?```", "", open(os.path.join(dp, f)).read(), flags=re.S); t = re.sub(r"`[^`\n]*`", "", t)
        for tgt, anc in re.findall(r"\[\[([^\]|#]*)(?:#([^\]|]+))?", t):
            n = tgt.strip().split("/")[-1] or f[:-3]
            if n not in names: bad.add((f, tgt)); continue
            if anc and names[n].endswith(".md"):
                if n not in heads: heads[n] = set(h.strip() for h in re.findall(r"^#+ (.+?)\s*$", open(names[n]).read(), re.M))
                if anc.strip() not in heads[n]: badanc.add((f, n, anc))
print(root, "broken links:", len(bad), sorted(bad)[:8], "| broken anchors:", len(badanc), sorted(badanc)[:12])
