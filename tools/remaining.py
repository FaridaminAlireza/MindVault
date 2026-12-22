import os, json, sys
V=(os.environ.get("MINDVAULT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/second_brain"; done=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"logs")+"/done.json"))
sub=sys.argv[1]
for f in sorted(os.listdir(f"{V}/{sub}")):
    if not f.endswith(".md"): continue
    rel=f"{sub}/{f}"; s=open(f"{V}/{rel}").read()
    if "type: topic" in s.split("---")[1] or rel in done: continue
    code_only = "*(This file holds code only.)*" in s
    print(len(s.split()), rel, "(code only)" if code_only else "")
