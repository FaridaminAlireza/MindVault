"""Rearrange a note into: opening -> ## Key idea -> ## Example -> ## Code -> ## Proof / derivation
-> ## Pitfalls -> ## Related, without changing or removing any text.
Each top-level (##) section is put in a bucket by its heading; inside a bucket the original
sections become ### (their own sub-headings move down one level), in their original order.
Usage: python3 restructure.py <root> [--write] [--only "Note name" ...]"""
import os, re, sys
ROOT = sys.argv[1]; WRITE = "--write" in sys.argv
ONLY = sys.argv[sys.argv.index("--only") + 1:] if "--only" in sys.argv else None
SKIP_DIRS = ("Stork project", "Indexes", "Templates")
BUCKETS = [
    ("Example", r"\bexamples?\b|worked|numerical|numeric check|illustrat|\bdemo|try it|in practice"),
    ("Proof / derivation", r"\bproofs?\b|derivation|\blemma\b|why .* (works|holds)"),
    ("Pitfalls", r"pitfall|caveat|limitation|mistake|misunderstand|subtlet|warning|edge case|common error|be careful"),
]
ORDER = ["Key idea", "Example", "Code", "Proof / derivation", "Pitfalls", "Related"]
def sections(body):
    """split body into (heading or None, text) at '## ' lines outside code fences"""
    out, cur, h, fence = [], [], None, False
    for l in body.split("\n"):
        if l.strip().startswith("```"): fence = not fence
        if not fence and l.startswith("## "):
            out.append((h, "\n".join(cur))); cur, h = [], l[3:].strip(); continue
        cur.append(l)
    out.append((h, "\n".join(cur))); return out
def demote(text, n=1):
    out, fence = [], False
    for l in text.split("\n"):
        if l.strip().startswith("```"): fence = not fence
        m = re.match(r"(#{1,5}) ", l)
        if not fence and m: l = "#" * min(6, len(m.group(1)) + n) + l[len(m.group(1)):]
        out.append(l)
    return "\n".join(out)
def bucket(h):
    if h in ("Code",): return "Code"
    if h.startswith("See also") or h in ("Related", "References"): return "Related"
    for name, pat in BUCKETS:
        if re.search(pat, h, re.I): return name
    return "Key idea"
def restructure(s):
    if not s.startswith("---"): return s
    _, fm, body = s.split("---", 2)
    if re.search(r"^type:\s*(index|home|project|theory)", fm, re.M): return s
    if re.search(r"^## (Key idea|Related)$", body, re.M): return s     # already done
    lines = body.strip("\n").split("\n")
    # head = title, Index line, figures, ⁂ boxes
    i = 1
    while i < len(lines) and (not lines[i].strip() or lines[i].startswith(("Index:", "![[", "*Figure", ">"))): i += 1
    head = "\n".join(lines[:i]).rstrip(); rest = "\n".join(lines[i:])
    secs = sections(rest)
    intro = secs[0][1].strip(); secs = secs[1:]
    groups = {k: [] for k in ORDER}
    for h, t in secs:
        b = bucket(h)
        if b in ("Code", "Related"): groups[b].append(t.strip())
        else: groups[b].append(f"### {h}\n\n" + demote(t.strip()))
    if not secs and intro:            # no sections at all: body is the key idea
        groups["Key idea"].append(intro); intro = ""
    parts = [head]
    if intro: parts.append(intro)
    for k in ORDER:
        if groups[k]: parts.append(f"## {k}\n\n" + "\n\n".join(x for x in groups[k] if x))
    return "---" + fm + "---\n" + "\n\n".join(parts).rstrip() + "\n"
if __name__ == "__main__":
    import collections; stats = collections.Counter(); n = 0
    for dp, _, fs in os.walk(ROOT):
        if any(d in dp for d in SKIP_DIRS): continue
        for f in fs:
            if not f.endswith(".md") or (ONLY and f[:-3] not in ONLY): continue
            p = os.path.join(dp, f); s = open(p).read(); t = restructure(s)
            if t == s: continue
            n += 1
            for k in ORDER:
                if re.search(rf"^## {re.escape(k)}$", t, re.M): stats[k] += 1
            if WRITE: open(p, "w").write(t)
            elif ONLY: open("/tmp/rs_" + f, "w").write(t)
    print(ROOT, "notes changed", n, dict(stats), "write", WRITE)
