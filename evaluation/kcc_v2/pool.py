import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "."); import search as S
HERE = Path("../evaluation/kcc_v2")
items = json.loads((HERE / "sample400.json").read_text("utf-8"))
STATES = {s["state"] for s in S.SCHEMES}
FIX = {"JHARKAND": "Jharkhand", "TAMILNADU": "Tamil Nadu", "NA": None, "CHATTISGARH": "Chhattisgarh"}
def state(s):
    s2 = FIX.get(s, s.title().replace(" And ", " and ") if s else None)
    return s2 if s2 in STATES else None
out = []
for i, it in enumerate(items):
    st = state(it["kcc_state"]); it["state"] = st
    a = [r["scheme"]["id"] for r in S.search(it["q"], {"state": st}, top_k=5)["results"]]
    b = [r["scheme"]["id"] for r in S.search(it["q"], {"state": st}, top_k=5, mode="bm25")["results"]]
    it["pool"] = list(dict.fromkeys(a + b)); out.append(it)
(HERE / "sample400.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), "utf-8")
for i, it in enumerate(out):
    if it["rule"]: continue
    print(f"#{i} [{it['state']}] {it['q'][:90]}")
    print("   " + " | ".join(f"{j}:{S.BY_ID[s]['name'][:38]}" for j, s in enumerate(it["pool"])))
