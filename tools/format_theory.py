"""Format animal_tracking/docs/theory markdown without changing words:
join hard-wrapped paragraph and list lines, put blank lines around headings,
lists, code, math blocks, tables and figures. Code, math and tables are untouched.
Usage: python3 format_theory.py file.md [--write]"""
import re, sys
def fmt(s):
    L = s.split("\n"); out = []; i = 0
    def blank():
        if out and out[-1] != "": out.append("")
    while i < len(L):
        l = L[i]; st = l.strip()
        if st.startswith("```"):                      # code block
            blank(); out.append(l); i += 1
            while i < len(L) and not L[i].strip().startswith("```"): out.append(L[i]); i += 1
            if i < len(L): out.append(L[i]); i += 1
            out.append(""); continue
        if st.startswith("$$"):                       # display math
            blank(); out.append(l); i += 1
            if st != "$$" and st.endswith("$$") and len(st) > 2: out.append(""); continue
            while i < len(L) and not L[i].strip().endswith("$$"): out.append(L[i]); i += 1
            if i < len(L): out.append(L[i]); i += 1
            out.append(""); continue
        if st.startswith("|"):                        # table
            blank()
            while i < len(L) and L[i].strip().startswith("|"): out.append(L[i]); i += 1
            out.append(""); continue
        if re.match(r"#{1,6} ", st) or st in ("---", "***") or st.startswith("<"):
            blank(); out.append(l); out.append(""); i += 1; continue
        if st == "": blank(); i += 1; continue
        # paragraph, list item or quote: collect continuation lines
        m = re.match(r"(\s*)([-*+]|\d+[.)])\s+", l)
        q = st.startswith(">")
        if m: blank() if not (out and re.match(r"\s*([-*+]|\d+[.)])\s+", out[-1] if out else "")) and (out and out[-1] != "") else None
        cur = l.rstrip(); i += 1
        while i < len(L):
            n = L[i]; ns = n.strip()
            if ns == "" or ns.startswith(("```", "$$", "|", "#", "<", "---")): break
            if re.match(r"\s*([-*+]|\d+[.)])\s+", n): break
            if q != ns.startswith(">"): break
            if q: ns = ns[1:].strip()
            if cur.endswith("  ") or cur.endswith("\\"): break   # explicit line break
            cur = cur + " " + ns; i += 1
        if not m and not q: blank()
        out.append(cur)
        if not m and not q and i < len(L) and L[i].strip() != "" and not re.match(r"\s*([-*+]|\d+[.)])\s+", L[i]): pass
    t = "\n".join(out)
    t = re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"
    return t
if __name__ == "__main__":
    p = sys.argv[1]; s = open(p).read(); t = fmt(s)
    words = lambda x: re.findall(r"\S+", re.sub(r"\s+", " ", x))
    a, b = "".join(s.split()), "".join(t.split())
    print(p, "chars-without-space equal:", a == b, len(s.split("\n")), "->", len(t.split("\n")))
    if "--write" in sys.argv: open(p, "w").write(t)
    else: open("/tmp/fmt_preview.md", "w").write(t)
