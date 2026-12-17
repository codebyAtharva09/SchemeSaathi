"""Benchmark v2, step 1 (while the event API still answers): fetch a larger random sample of real
Kisan Call Centre "Government Schemes" questions, drop personal-status / generic / duplicate ones,
and store their Param 2 query vectors. Labelling happens later, offline. The system under test is frozen
at commit 176617a (the submitted version)."""
import json, random, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "src")); sys.stdout.reconfigure(encoding="utf-8")
D = "Omegaindebt/Kisan_Call_Centre_Transcripts"
random.seed(2026)
offsets = sorted(random.sample(range(0, 106000, 100), 40))
rows = []
for off in offsets:
    q = urllib.parse.urlencode({"dataset": D, "config": "default", "split": "train", "where": "\"QueryType\"='Government Schemes'", "offset": off, "length": 100})
    for _ in range(3):
        try:
            j = json.load(urllib.request.urlopen("https://datasets-server.huggingface.co/filter?" + q, timeout=180)); break
        except Exception as e:
            time.sleep(3); j = {"rows": []}
    rows += [{k: r["row"][k] for k in ("StateName", "QueryText", "CreatedOn")} for r in j["rows"]]
    print(off, len(rows), flush=True)
(HERE / "raw_sample.json").write_text(json.dumps(rows, ensure_ascii=False), "utf-8")
PERSONAL = re.compile(r"status|instal|kist|registration no|registration number|kyc|otp|aadhar|aadhaar|account|payment|credited|amount not|not received|beneficiary|helpline|contact|phone|number of|land seeding|correction|call disconnected|incomplete call|sms|ussd|weather|mandi rate", re.I)
GENERIC = re.compile(r"^(query (of|about|related to) )?(govt\.?|government) schemes?\b|^asked about government|scheme related query$|^ask(ed)? about (ongoing )?(govt\.?|government)", re.I)
old = {q["q"] for q in json.loads((HERE.parent / "kcc" / "kcc_questions.json").read_text("utf-8"))}
seen, keep = set(), []
for r in rows:
    t = " ".join(r["QueryText"].split()); k = re.sub(r"[^a-z0-9]", "", t.lower())[:45]
    if len(t) < 12 or k in seen or t in old or PERSONAL.search(t) or GENERIC.search(t): continue
    seen.add(k); keep.append({"q": t, "kcc_state": r["StateName"], "created": r["CreatedOn"][:10]})
(HERE / "candidates.json").write_text(json.dumps(keep, ensure_ascii=False, indent=1), "utf-8")
print("candidates", len(keep))
import embed_client as E, search as S
E.embed_texts([S.normalize_query(c["q"]) for c in keep], kind="query")
print("embedded", len(keep))
