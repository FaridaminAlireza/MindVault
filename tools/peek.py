import sys, re
from apply import split, V
N = int(sys.argv[1]) if sys.argv[1].isdigit() else 60
for rel in sys.argv[2:]:
    s = open(f"{V}/second_brain/{rel}").read(); pre, mid, suf = split(s)
    heads = [l for l in mid.split("\n") if l.startswith("#")][:12]
    words = " ".join(mid.split()[:N])
    code = ""
    if len(mid.split()) < 40:
        m = re.search(r"## Code\n+```\w*\n(.*?)```", suf, re.S)
        if m: code = "\n".join(m.group(1).split("\n")[:22])
    print(f"\n#### {rel}\nHEADS: {' | '.join(heads)}\nTEXT: {words}\n" + (f"CODE:\n{code}" if code else ""))
