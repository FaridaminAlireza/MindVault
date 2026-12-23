"""Apply exact text replacements to a note in second_brain and wiki_public and drop its '⁂ !' warning box.
Usage from Python: fix(rel_path, [(old, new), ...], drop_warning=True)"""
import pathlib,re
MV=pathlib.Path(__file__).resolve().parents[1]
def drop_warning(s,which=None):
    L=s.split("\n"); out=[]; i=0; k=0
    while i<len(L):
        if L[i].startswith("> [!warning] ⁂ !"):
            hit = which is None or k==which; k+=1
            if hit:
                i+=1
                while i<len(L) and L[i].startswith(">"): i+=1
                if i<len(L) and L[i]=="" and out and out[-1]=="": i+=1
                continue
        out.append(L[i]); i+=1
    return "\n".join(out)
def fix(rel,reps,drop=True,which=None):
    for root in ("second_brain","wiki_public"):
        p=MV/root/rel
        if not p.exists(): print("  (not in",root+")"); continue
        s=p.read_text()
        for a,b in reps:
            if a not in s: raise SystemExit(f"NOT FOUND in {root}/{rel}: {a[:60]!r}")
            s=s.replace(a,b,1)
        if drop: s=drop_warning(s,which)
        p.write_text(s); print("  fixed",root+"/"+rel)
