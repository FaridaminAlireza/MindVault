"""add(rel, overview, warn=None): put clearly marked *(added)* callouts at the top of a note's body.
Never removes the author's text. Re-running replaces only earlier *(added)* callouts. Mirrors to wiki_public."""
import os, re, json, shutil, hashlib
from apply import split, V
LOGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
ADDLOG = LOGS + "/added.json"
def _callout(kind, title, text):
    body = "\n".join("> " + l if l.strip() else ">" for l in text.strip().split("\n"))
    return f"> [!{kind}] {title} *(added)*\n{body}"
ADDED = re.compile(r"(?:> \[!\w+\] [^\n]*\*\(added\)\*\n(?:>[^\n]*\n)*\n?)+")
def add(rel, overview=None, warn=None):
    p = f"{V}/second_brain/{rel}"; s = open(p).read()
    b = f"{LOGS}/backups_added/{hashlib.md5(rel.encode()).hexdigest()}.md"
    os.makedirs(os.path.dirname(b), exist_ok=True)
    if not os.path.exists(b): shutil.copy(p, b)
    pre, mid, suf = split(s)
    def _old(kind):
        m = re.search(r"> \[!" + kind + r"\] [^\n]*\*\(added\)\*\n((?:>[^\n]*\n)*)", mid)
        return "\n".join(l[2:] if l.startswith("> ") else "" for l in m.group(1).rstrip("\n").split("\n")) if m else None
    if overview is None: overview = _old("abstract")
    if warn is None: warn = _old("warning")
    mid = ADDED.sub("", mid.lstrip("\n"), count=1)
    blocks = []
    if overview: blocks.append(_callout("abstract", "Overview", overview))
    if warn: blocks.append(_callout("warning", "Check", warn))
    new = pre.rstrip("\n") + "\n\n" + "\n\n".join(blocks) + ("\n\n" + mid.strip() if mid.strip() else "") + "\n" + ("\n" + suf.lstrip("\n") if suf else "")
    w = f"{V}/wiki_public/{rel}"; mirrored = os.path.exists(w) and open(w).read() == s
    open(p, "w").write(new)
    if mirrored: shutil.copy(p, w)
    log = json.load(open(ADDLOG)) if os.path.exists(ADDLOG) else {}
    log[rel] = {"overview": bool(overview), "warn": bool(warn)}; json.dump(log, open(ADDLOG, "w"), indent=0)
    print(f"{rel.split('/')[-1][:55]:55s} wiki={'yes' if mirrored else 'NO'}")
