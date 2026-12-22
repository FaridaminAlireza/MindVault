import re, sys, os, hashlib
from apply import split, apply, V
def fix_inline(t):
    out=[]; 
    parts = re.split(r"(\$\$.*?\$\$)", t, flags=re.S)
    for i,p in enumerate(parts):
        if i%2==1:
            inner = p[2:-2].strip()
            out.append("$$\n"+inner+"\n$$" if "\n" in inner else "$$"+inner+"$$"); continue
        p = re.sub(r"\\\((.+?)\\\)", lambda m: "$"+m.group(1).strip()+"$", p)
        p = re.sub(r"^[ \t]*\$[ \t]*\n(.+?)\n[ \t]*\$[ \t]*(?:<br>)?[ \t]*$", lambda m: "$$"+m.group(1).strip()+"$$", p, flags=re.S|re.M)
        p = re.sub(r"(?<!\$)\$(?!\$)([^$\n]+?)\$(?!\$)", lambda m: "$"+m.group(1).strip()+"$", p)
        p = re.sub(r"</?br\s*/?>", "", p)
        out.append(p)
    return "".join(out)
def demote(t, by=1):
    return re.sub(r"^(#{1,5}) ", lambda m: "#"*max(2,len(m.group(1))-by)+" ", t, flags=re.M)
def auto(rel, by=1, extra=None):
    import hashlib, os
    b=os.path.join(os.path.dirname(os.path.abspath(__file__)),"logs","backups")+"/"+hashlib.md5(rel.encode()).hexdigest()+".md"
    s=open(b if os.path.exists(b) else f"{V}/second_brain/{rel}").read(); pre,mid,suf=split(s)
    m=fix_inline(mid); m=demote(m,by)
    if extra: m=extra(m)
    m=re.sub(r"\n{3,}", "\n\n", m)
    apply(rel, m)

def html_heads(m):
    m = re.sub(r"<[hH]3>\s*(.*?)\s*</[hH]3>", r"### \1", m)
    m = re.sub(r"<[hH]4>\s*(.*?)\s*</[hH]4>", r"#### \1", m)
    m = re.sub(r"<[hH]2>\s*(.*?)\s*</[hH]2>", r"## \1", m)
    return m
def normalize_levels(m):
    lv = [len(x) for x in re.findall(r"^(#{1,6}) ", m, flags=re.M)]
    if not lv: return m
    shift = min(lv) - 2
    return re.sub(r"^(#{1,6}) ", lambda k: "#"*max(2, len(k.group(1))-shift)+" ", m, flags=re.M)
def lists_blank(m):
    m = re.sub(r"([^\n])\n(- |\* |1\. )", lambda k: k.group(1)+"\n\n"+k.group(2) if not re.match(r"[-*] |\d+\. ", k.group(1)) else k.group(0), m)
    return m
def md(rel, subs=()):
    def ex(m):
        m = html_heads(m); m = normalize_levels(m)
        for a,b in subs: m = m.replace(a,b)
        return m
    auto(rel, by=0, extra=ex)
