import json, os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)),"logs")+"/flags.json"
def flag(note, issue):
    d = json.load(open(F)) if os.path.exists(F) else []
    d.append({"note": note, "issue": issue}); json.dump(d, open(F, "w"), indent=1, ensure_ascii=False)
