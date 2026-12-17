"""Pick specific, answerable questions from the KCC sample (indices chosen by reading the filtered list) and
pool the top 5 of Scheme Saathi and of keyword search for relevance judging. State = the caller's state in KCC."""
import json, re, sys
sys.path.insert(0, "src"); sys.stdout.reconfigure(encoding="utf-8")
PICK = [1,2,8,10,11,12,14,21,30,33,36,38,40,49,51,56,58,59,60,61,62,65,69,71,77,81,85,95,106,116,129,130,140,141,144,158,169,194,196,201,205,206,207,245,249,263,284,305,311,316,319,323,326,337,342,350,358,365,371,376,379,382,393,423]
rows = json.load(open("evaluation/kcc/kcc_gov_scheme_sample_raw.json", encoding="utf-8"))
PERSONAL = re.compile(r"status|instal|kist|registration no|registration number|kyc|otp|aadhar|aadhaar|account|payment|credited|amount not|not received|beneficiary|helpline|contact|phone|number of|land seeding|correction", re.I)
GENERIC = re.compile(r"^(query of )?government scheme|^govt\.? scheme|scheme related query$", re.I)
seen, keep, pk = set(), [], 0
for r in rows:
    t = " ".join(r["QueryText"].split()); k = t.lower()[:50]
    if k in seen or len(t) < 12: continue
    seen.add(k)
    if PERSONAL.search(t) or GENERIC.search(t): continue
    if re.search(r"kisan samman|pm.?kisan", t, re.I):
        pk += 1
        if pk > 4: continue
    keep.append((r["StateName"], t))
FIX = {"JHARKAND": "Jharkhand", "TAMILNADU": "Tamil Nadu", "NA": None}
def state(s):
    return FIX[s] if s in FIX else s.title().replace(" And ", " and ")
qs = [{"q": keep[i][1], "state": state(keep[i][0]), "kcc_state": keep[i][0]} for i in PICK]
json.dump(qs, open("evaluation/kcc/kcc_questions.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(qs))
