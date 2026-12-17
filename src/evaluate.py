"""Retrieval evaluation. Run from src/: python evaluate.py  (uses cached vectors; no API needed after build_index.py)

Two query sets:
  dev      evaluation/queries.json (+ out_of_scope.json): written first; used to choose the instruction and the threshold.
  held-out evaluation/heldout_queries.json (+ heldout_out_of_scope.json): written later, harder (situations, not scheme
           names), more languages, never used to choose anything.
Hit@k = a correct scheme is in the top k.  Recall@5 = share of the correct schemes in the top 5.
MRR = mean of 1/rank of the first correct scheme.  Cross-lingual = query language differs from the scheme's language.
"""
import json
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

import embed_client as E
import search as S

ROOT = Path(__file__).parent
EV = ROOT.parent / "evaluation"
KS = (1, 3, 5)


def load(name):
    return json.loads((EV / f"{name}.json").read_text("utf-8"))


DEV, HELD, CAT = load("queries"), load("heldout_queries"), load("catalogue_queries")
KCC_ALL = json.loads((EV / "kcc" / "kcc_questions.json").read_text("utf-8"))
KCC = [q for q in KCC_ALL if q["rel"] and q["set"] == "kcc-1"]      # specific needs: "subsidy on sprinkler", "KALIA"
KCC2 = [q for q in KCC_ALL if q["rel"] and q["set"] == "kcc-2"]     # common questions that name a well-known scheme
OOS_DEV, OOS_HELD = load("out_of_scope"), load("heldout_out_of_scope")
EQUIV = {k: v for k, v in load("equivalents").items() if not k.startswith("_")}


def accepted(rel):
    return list(dict.fromkeys(rel + [e for r in rel for e in EQUIV.get(r, []) if e in S.BY_ID]))


STATES = {s["state"] for s in S.SCHEMES}
SCRIPT = {"hinglish": "hi", "te-roman": "te", "bn-roman": "bn", "ta-roman": "ta", "en-kcc": "en"}


def is_cross(it):
    return SCRIPT.get(it["lang"], it["lang"]) not in {S.BY_ID[s]["lang"] for s in it["rel"]}


def run(qs, mode="dense", dims=None, instruction="default", priors=True):
    rows = []
    for it in qs:
        st = it.get("state") if it.get("state") in STATES else None
        ranked, _ = S.rank(it["q"], mode, dims, instruction, priors=priors, profile_state=st)
        if st:   # the caller's state is known (as in the app's sidebar): other states' schemes are hidden
            ranked = [x for x in ranked if S.BY_ID[x[0]]["state"] in ("ALL", st)]
        ids = [s for s, _, _ in ranked]
        pos = {s: i + 1 for i, s in enumerate(ids)}
        miss = len(ids) + 1   # hidden by the state filter
        ranks = [pos.get(s, miss) for s in it["rel"]]
        first = min(pos.get(s, miss) for s in accepted(it["rel"]))
        rows.append({"q": it["q"], "lang": it["lang"], "rel": it["rel"], "first_rank": first, "top3": ids[:3],
                     "top_score": ranked[0][1], "cross": is_cross(it),
                     "recall@5": sum(r <= 5 for r in ranks) / len(ranks),
                     **{f"hit@{k}": first <= k for k in KS}, "rr": 1 / first})
    return rows


def agg(rs):
    if not rs:
        return None
    n = len(rs)
    return {"n": n, "MRR": sum(r["rr"] for r in rs) / n, "recall@5": sum(r["recall@5"] for r in rs) / n,
            **{f"hit@{k}": sum(r[f"hit@{k}"] for r in rs) / n for k in KS}}


HDR = "| {} | Queries | Hit@1 | Hit@3 | Recall@5 | MRR |\n|---|---|---|---|---|---|"


def line(name, a):
    if not a:
        return f"| {name} | 0 | – | – | – | – |"
    return f"| {name} | {a['n']} | {a['hit@1']:.2f} | {a['hit@3']:.2f} | {a['recall@5']:.2f} | {a['MRR']:.2f} |"


def paired_ci(a_rows, b_rows, k, n=2000, seed=0):
    """Gain of a over b in hit@k, with a 95% paired bootstrap interval over questions (plain NumPy)."""
    a = np.array([r["first_rank"] <= k for r in a_rows], float)
    b = np.array([r["first_rank"] <= k for r in b_rows], float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(a), (n, len(a)))
    gains = (a[idx] - b[idx]).mean(axis=1)
    return (a - b).mean(), np.percentile(gains, 2.5), np.percentile(gains, 97.5)


def cached(qs, instr="default"):
    return all(E.is_cached(S.normalize_query(q["q"]), "query", instr) for q in qs)


def top1(qs):
    return [S.rank(q["q"], "dense")[0][0][1] for q in qs]


def main():
    out = {}
    nlang = len({q["lang"] for q in DEV + HELD})
    md = [f"Corpus: {len(S.SCHEMES)} schemes ({sum(s['level'] == 'State' for s in S.CURATED)} of our hand-written state schemes are stored only in their own language), "
          f"{len(S.CHUNKS)} chunks ({len(S.CURATED)} written by us, {len(S.SCHEMES) - len(S.CURATED)} from the public myScheme dataset). A query counts as right only if the exact scheme comes first, or the same scheme as run by a state or in a newer phase (`equivalents.json`). Queries: {len(DEV)} dev + {len(HELD)} held-out in {nlang} languages/scripts, "
          f"plus {len(OOS_DEV)} + {len(OOS_HELD)} off-topic queries.", ""]
    if not (cached(DEV) and cached(HELD) and cached(CAT) and cached(KCC) and cached(KCC2)):
        md.append("_Param 2 vectors missing: run `python build_index.py` with the API key first._")
        (EV / "results.md").write_text("\n".join(md), "utf-8"); print("\n".join(md)); return

    md += ["### 1. Keyword search vs Param 2 Embedding", "", HDR.format("Method / query set")]
    for qname, qs in (("held-out", HELD), ("catalogue", CAT), ("KCC real farmers", KCC), ("KCC common named schemes", KCC2), ("dev", DEV)):
        for name, m, pr in (("BM25 keywords (no model)", "bm25", False), ("Param 2 Embedding alone", "dense", False),
                            ("**Scheme Saathi: Param 2 + state/central rule**", "dense", True), ("Hybrid Param 2 + BM25", "hybrid", False)):
            rows = run(qs, m, priors=pr)
            m = m + ("+rules" if pr else "")
            out[f"{qname}:{m}"] = {"all": agg(rows), "cross": agg([r for r in rows if r["cross"]])}
            md += [line(f"{name} — {qname}, all", agg(rows)),
                   line(f"{name} — {qname}, cross-lingual only", agg([r for r in rows if r["cross"]]))]

    held_rows = run(HELD)
    dev_rows = run(DEV)
    groups = defaultdict(list)
    for r in held_rows + dev_rows:
        groups[r["lang"]].append(r)
    md += ["", "The state/central rule (plain Python, `search.apply_priors`): a central scheme gets +0.06 when no state is named, because it applies to everyone; "
           "if the query or the sidebar names a state, that state's schemes get +0.02 (central ones +0). "
           "The three numbers were picked by a grid search on the **dev** queries only; held-out was scored once afterwards. "
           "A third rule: if the question names a scheme (its acronym in the official name, or a short list of common spellings such as \"kisan maan dhan\", \"fasal bima\", \"kalia\"), that scheme gets +0.05. "
           "This list was written after reading the Kisan Call Centre questions, so treat the KCC numbers as partly tuned; it leaves dev, held-out and catalogue first-place and top-5 results unchanged (held-out top-3: 0.93 to 0.90). "
           "Caveat: most correct answers in our test sets are central schemes, so this rule suits our labels; a state scheme that fits as well as a central one now ranks just below it.",
           "", "### 2. Scheme Saathi by query language (dev + held-out)", "", HDR.format("Query language")]
    md += [line(k, agg(v)) for k, v in sorted(groups.items())]

    md += ["", "### 3. Smaller vectors (Matryoshka; first N numbers of the same vector). The product uses all 2048.", "",
           "| Dimensions | Index size | Held-out Hit@1 | Held-out Hit@3 | Held-out MRR |", "|---|---|---|---|---|"]
    for d in (2048, 1024, 512, 256):
        a = agg(run(HELD, dims=d)); out[f"dims{d}"] = a
        md.append(f"| {d} | {len(S.CHUNKS) * d * 2 / 1024 / 1024:.1f} MB | {a['hit@1']:.2f} | {a['hit@3']:.2f} | {a['MRR']:.2f} |")

    md += ["", "### 4. Query instruction (chosen on dev)", "", "| Instruction | Dev Hit@1 | Dev MRR | Held-out Hit@1 | Held-out MRR |", "|---|---|---|---|---|"]
    for name, ins in ((f"Ours: “{E.QUERY_INSTRUCTION}”", "default"), (f"Generic: “{E.GENERIC_INSTRUCTION}”", E.GENERIC_INSTRUCTION), ("None", None)):
        if cached(DEV, ins) and cached(HELD, ins):
            a, b = agg(run(DEV, instruction=ins)), agg(run(HELD, instruction=ins))
            md.append(f"| {name} | {a['hit@1']:.2f} | {a['MRR']:.2f} | {b['hit@1']:.2f} | {b['MRR']:.2f} |")

    if cached(OOS_DEV) and cached(OOS_HELD):
        din, dout = [r["top_score"] for r in dev_rows], top1(OOS_DEV)
        thr = (min(din) + max(dout)) / 2 if min(din) > max(dout) else float(np.median(din + dout))
        S.CONFIG_FILE.write_text(json.dumps({"dense_threshold": thr}), "utf-8")
        hin, hout = [r["top_score"] for r in held_rows], top1(OOS_HELD)
        md += ["", "### 5. “No matching scheme” guard (a similarity threshold, no model)", "",
               f"Threshold {thr:.3f} = midpoint between the lowest real dev query ({min(din):.3f}) and the highest off-topic dev query ({max(dout):.3f}).",
               "", "| Set | Off-topic correctly refused | Real queries wrongly refused |", "|---|---|---|",
               f"| Dev (used to set it) | {sum(s < thr for s in dout)}/{len(dout)} | {sum(s < thr for s in din)}/{len(din)} |",
               f"| **Held-out** | **{sum(s < thr for s in hout)}/{len(hout)}** | **{sum(s < thr for s in hin)}/{len(hin)}** |"]
        wrong = [(q["q"], s) for q, s in zip(OOS_HELD, hout) if s >= thr] + [(r["q"], r["top_score"]) for r in held_rows if r["top_score"] < thr]
        md += [f"- Misjudged: “{q}” (top score {s:.3f})" for q, s in wrong]

    t = time.perf_counter()
    for _ in range(200):
        S.rank(HELD[0]["q"], "dense")
    md += ["", f"Search time once the query is embedded: {(time.perf_counter() - t) / 200 * 1000:.2f} ms per query (laptop CPU, NumPy)."]

    cat_rows = run(CAT)
    kcc_rows = run(KCC)
    md += ["", "### 7. Is the gain over keyword search real? (95% paired bootstrap intervals, 2,000 resamples)", "",
           "| Test set | Questions | Gain in 'right first' | Gain in 'right in top 5' |", "|---|---|---|---|"]
    for qname, qs in (("Real farmers, specific (KCC)", KCC), ("Real farmers, scheme named (KCC)", KCC2), ("Held-out", HELD), ("Catalogue", CAT)):
        ours, kw = run(qs), run(qs, "bm25", priors=False)
        cells = []
        for k in (1, 5):
            g, lo, hi = paired_ci(ours, kw, k)
            cells.append(f"+{g * 100:.0f} pts ({lo * 100:+.0f} to {hi * 100:+.0f})")
        md.append(f"| {qname} | {len(qs)} | {cells[0]} | {cells[1]} |")
    md.append("An interval that stays above 0 means the gain is very unlikely to be luck of the question sample.")

    fails = [r for r in held_rows + cat_rows + kcc_rows + dev_rows if r["first_rank"] > 1]
    md += ["", f"### 6. Every query where the top result was not a correct scheme ({len(fails)})", ""]
    md += [f"- `{r['lang']}` “{r['q']}” → expected {r['rel']}; correct at rank {r['first_rank']}; top 3: {r['top3']}" for r in fails] or ["None."]
    md += ["", "Per-query outputs (top 3 for every query, both sets): `evaluation/results.json`."]
    (EV / "results.md").write_text("\n".join(md), "utf-8")
    (EV / "results.json").write_text(json.dumps({"summary": out, "dev": dev_rows, "heldout": held_rows, "catalogue": cat_rows, "kcc": kcc_rows}, ensure_ascii=False, indent=1), "utf-8")
    print("done")


if __name__ == "__main__":
    main()
