"""Move notes between subject folders, keeping indexes, frontmatter and Index: lines in step.
Usage: python3 tools/move_notes.py <MindVault>   (moves listed in MOVES; runs on second_brain and wiki_public)"""
import pathlib,re,sys
MV=pathlib.Path(sys.argv[1])
M,A,P="Mathematics","Applied mathematics","Programming"
NM=f"{M}/Numerical methods"
MOVES=[("Binomial and geometric distributions",f"{M}/Algebra and combinatorics",f"{M}/Probability and statistics"),
("Circle terms",f"{M}/Calculus",f"{M}/Trigonometry"),
("Jacobian of polar coordinates",f"{M}/Trigonometry",f"{M}/Calculus"),
("Mahalanobis distance",f"{M}/Linear algebra",f"{M}/Probability and statistics"),
("2D Fourier transform",f"{M}/Linear algebra",f"{A}/Image processing"),
("Fast power",f"{P}/Dynamic programming",f"{P}/Mathematical algorithms"),
("Tower of Hanoi",f"{P}/Dynamic programming",f"{P}/Recursion"),
("DFS (recursion)",f"{P}/Recursion",f"{P}/Graph search and path finding"),
("Top-down vs bottom-up",f"{P}/CS notes",f"{P}/Dynamic programming"),
("Modular arithmetic",f"{P}/CS notes",f"{P}/Mathematical algorithms")]
for n in ["Newton's method (code)","Newton's method convergence","Fixed-point iteration methods","Central finite difference","Finite-difference numerical differentiation","Simpson's rule","Trapezoidal rule","Horner's method and recurrence","How computers compute roots and powers","Lagrange interpolation (calculus notes)"]:
    MOVES.append((n,f"{M}/Calculus",NM))
MOVES.append(("Lagrange interpolation",f"{M}/Linear algebra",NM))

def entry_block(lines,name):
    for i,l in enumerate(lines):
        if l.startswith(f"- [[{name}]]") or l.startswith(f"- [[{name}|"):
            j=i+1
            while j<len(lines) and lines[j].startswith("    "): j+=1
            return i,j
    return None
def topic_lines(lines): return [i for i,l in enumerate(lines) if l.startswith("- [[")]
def recount(lines):
    n=len(topic_lines(lines))
    return [re.sub(r"^\d+ topics\.$",f"{n} topics.",l) for l in lines],n
def insert_sorted(lines,block):
    key=block[0][4:].lower(); idx=topic_lines(lines)
    pos=next((i for i in idx if lines[i][4:].lower()>key),None)
    if pos is None:
        if idx:
            pos=idx[-1]+1
            while pos<len(lines) and lines[pos].startswith("    "): pos+=1
        else: pos=len(lines)
    return lines[:pos]+block+lines[pos:]
for root in ("second_brain","wiki_public"):
    R=MV/root
    nmdir=R/NM
    if not nmdir.exists():
        nmdir.mkdir()
        (nmdir/"index.md").write_text("---\ntitle: Numerical methods\ntype: index\n---\n# Numerical methods\n\nUp: [[Mathematics/index|Mathematics]] · [[Home]]\n\n0 topics.\n\n")
    for name,src,dst in MOVES:
        f=R/src/f"{name}.md"
        if not f.exists(): print("skip (not in",root+")",name); continue
        sub=dst.split("/")[-1]; s=f.read_text()
        s=re.sub(r"^subject: .*$",f"subject: {sub}",s,count=1,flags=re.M)
        s=re.sub(r"^Index: \[\[[^\]]*\]\]",f"Index: [[{dst}/index|{sub}]]",s,count=1,flags=re.M)
        f.write_text(s); f.rename(R/dst/f"{name}.md")
        si=R/src/"index.md"; L=si.read_text().split("\n"); b=entry_block(L,name)
        block=L[b[0]:b[1]] if b else [f"- [[{name}]]"]
        if b: L=L[:b[0]]+L[b[1]:]
        si.write_text("\n".join(recount(L)[0]))
        di=R/dst/"index.md"; L=di.read_text().split("\n"); L=insert_sorted(L,block); di.write_text("\n".join(recount(L)[0]))
    # parent index counts
    for top in (M,A,P):
        ti=R/top/"index.md"; L=ti.read_text().split("\n")
        if top==M and not any("Numerical methods/index" in l for l in L):
            L=insert_sorted(L,[f"- [[{NM}/index|Numerical methods]] (0 notes)"])
        out=[]
        for l in L:
            m=re.match(r"- \[\[(.+?)/index\|(.+?)\]\] \((\d+) notes\)",l)
            if m:
                n=len([p for p in (R/m.group(1)).glob("*.md") if p.name!="index.md"]); l=f"- [[{m.group(1)}/index|{m.group(2)}]] ({n} notes)"
            out.append(l)
        ti.write_text("\n".join(out))
print("done")
