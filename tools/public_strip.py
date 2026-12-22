"""Remove personal / career content from a note before it goes to wiki_public."""
import re
SECTIONS = ["Interview questions", "Social interaction extension - advantages"]
SUBS = [
    (r"\s*You need both for interviews in ecology groups\.", ""),
    (r"\n*Your earlier ABM work \(Ottawa publication, UvA courses\) is where you can show\s+you know these richer forms\.\n*", "\n\n"),
    (r"\s*Saying this unprompted in an interview is a strong signal\.", ""),
    (r"\s*This is what interviewers in ecology groups will probe\.", ""),
    (r'### "Why didn\'t you use an HMM\?" A good answer', "### Why this project used a GMM rather than an HMM"),
    (r"but it reuses graph analysis \(your thesis on network comparison\) directly:", "but graph analysis applies directly:"),
]
def strip(text):
    for sec in SECTIONS:
        text = re.sub(r"\n## " + re.escape(sec) + r"\n.*?(?=\n## |\Z)", "\n", text, flags=re.S)
    for a, b in SUBS: text = re.sub(a, b, text)
    return re.sub(r"\n{3,}(?=## )", "\n\n", text)
