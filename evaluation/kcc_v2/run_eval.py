"""Step 3: run the frozen system (commit 176617a code) once on the locked labels."""
import json, sys
import numpy as np
from pathlib import Path
sys.path.insert(0, "."); sys.stdout.reconfigure(encoding="utf-8")
import search as S
HERE = Path("../evaluation/kcc_v2")
items = json.loads((HERE / "sample400_labelled.json").read_text("utf-8"))
def ranks(it, mode, priors):
    st = it.get("state")
    ranked, _ = S.rank(it["q"], mode, priors=priors, profile_state=st)
    if st: ranked = [x for x in ranked if S.BY_ID[x[0]]["state"] in ("ALL", st)]
    ids = [s for s, _, _ in ranked]; pos = {s: i + 1 for i, s in enumerate(ids)}
    return min(pos.get(s, len(ids) + 1) for s in it["rel"])
ans = [it for it in items if it["status"] == "answerable" and it["rel"]]
rows = {m: np.array([ranks(it, *m) for it in ans]) for m in (("dense", True), ("bm25", False))}
def stats(r): return {f"top{k}": round(float((r <= k).mean()) * 100, 1) for k in (1, 3, 5, 10)} | {"MRR": round(float((1 / r).mean()), 3)}
def ci(a, b, k, n=2000):
    rng = np.random.default_rng(0); A = (a <= k).astype(float); B = (b <= k).astype(float)
    idx = rng.integers(0, len(A), (n, len(A))); g = (A[idx] - B[idx]).mean(1)
    return round((A - B).mean() * 100, 1), round(np.percentile(g, 2.5) * 100, 1), round(np.percentile(g, 97.5) * 100, 1)
out = {"sample": len(items), "answerable": len(ans),
       "not_scheme": sum(it["status"] == "not a scheme question" for it in items),
       "gap": sum(it["status"].startswith("gap") for it in items),
       "scheme_saathi": stats(rows[("dense", True)]), "keyword": stats(rows[("bm25", False)]),
       "gain_top1": ci(rows[("dense", True)], rows[("bm25", False)], 1), "gain_top5": ci(rows[("dense", True)], rows[("bm25", False)], 5)}
for name, sel in (("rule_labelled", lambda it: it["rule"]), ("case_judged", lambda it: not it["rule"])):
    m = np.array([sel(it) for it in ans])
    out[name] = {"n": int(m.sum()), "scheme_saathi": stats(rows[("dense", True)][m]), "keyword": stats(rows[("bm25", False)][m])}
nq = [it for it in items if it["status"] == "not a scheme question"]
out["off_topic_refused"] = f'{sum(not S.search(it["q"], {"state": it.get("state")})["confident"] for it in nq)}/{len(nq)}'
(HERE / "results_v2.json").write_text(json.dumps(out, indent=1), "utf-8")
print(json.dumps(out, indent=1))
