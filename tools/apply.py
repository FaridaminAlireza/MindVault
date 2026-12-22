import os, re, sys, json, hashlib, collections, shutil
V = os.environ.get("MINDVAULT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BK = os.path.join(os.path.dirname(os.path.abspath(__file__)),"logs")+"/backups"; LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)),"logs")+"/done.json"
done = json.load(open(LOG)) if os.path.exists(LOG) else {}
tok = lambda s: collections.Counter(re.findall(r"[A-Za-z0-9]+", s))
END = re.compile(r"\n(## Code\n|## Topics\n|## See also|← \[\[|\[\[[^\]]+\]\] →)")
def split(s):
    lines = s.split("\n"); i = next(k for k, l in enumerate(lines) if (l.startswith("Map: ") or l.startswith("Index: ")) or l.startswith("Part ") or l.startswith("From [["))
    j = i + 1
    while j < len(lines) and (not lines[j].strip() or lines[j].startswith("![[") or lines[j].startswith("*Figure:")): j += 1
    pre = "\n".join(lines[:j]); rest = "\n".join(lines[j:]); m = END.search("\n" + rest)
    mid, suf = (rest[:m.start()], rest[m.start():]) if m else (rest, "")
    return pre, mid, suf
def apply(rel, newmid):
    p = f"{V}/second_brain/{rel}"; s = open(p).read(); key = hashlib.md5(rel.encode()).hexdigest()
    b = f"{BK}/{key}.md"
    if not os.path.exists(b): shutil.copy(p, b)
    orig = open(b).read(); pre, mid, suf = split(s)
    new = pre + "\n\n" + newmid.strip() + "\n" + ("\n" + suf.lstrip("\n") if suf else "")
    open(p, "w").write(new)
    miss = tok(split(orig)[1]) - tok(newmid)
    w = f"{V}/wiki_public/{rel}"; mirrored = False
    if os.path.exists(w) and open(w).read() in (orig, s): shutil.copy(p, w); mirrored = True
    done[rel] = 1; json.dump(done, open(LOG, "w"))
    print(f"{rel.split('/')[-1][:60]:60s} missing={dict(miss)} wiki={'yes' if mirrored else 'NO'}")
