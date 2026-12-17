"""Builds src/web-react/public/data.json: saved Param 2 search results for every question whose vector is already cached.
Reads the repo's own cache; makes NO model call and needs no API key."""
import json, sys, pathlib, re, html
SRC = pathlib.Path(__file__).resolve().parents[2]   # src/
sys.path.insert(0, str(SRC)); sys.stdout.reconfigure(encoding="utf-8")
import search as S, embed_client as E
EV = SRC.parent / "evaluation"

def clean(t):
    """Display-only tidy of the dataset's text: HTML entities, markdown stars, '- ' list markers. Wording is untouched."""
    t = html.unescape(t or "").replace("**", "")
    t = re.sub(r"#{1,6}\s*", "", t); t = re.sub(r"(?<!\w)\*(?=\S)|(?<=\S)\*(?!\w)", "", t)
    t = re.sub(r"(^|\s)-\s+(?=[A-Z0-9(])", r"\1• ", t)
    return " ".join(t.split()).replace("• •", "•").lstrip("• ").strip()

def cut(t, n): t = clean(t); return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"

def card(r):
    s = r["scheme"]; tx = s["text"]
    return {"id": s["id"], "name": s["name"], "level": s["level"], "state": s["state"], "category": s.get("category", ""),
            "url": s.get("url", ""), "score": round(float(r["score"]), 3), "matched": r["matched_section"],
            "matched_text": cut(r["matched_text"], 320), "lang": s.get("lang", "en"),
            "overview": cut(tx.get("overview", ""), 260), "benefits": cut(tx.get("benefits", ""), 320),
            "eligibility": cut(tx.get("eligibility", ""), 320), "documents": [cut(d, 70) for d in (s.get("documents") or [])[:6]],
            "rules": s.get("rules") or {}}

def run(q, state=None):
    prof = {"state": state} if state else {}
    out = S.search(q, prof, top_k=5, hide_ineligible=False)
    return {"confident": bool(out["confident"]), "top_score": round(float(out["top_score"]), 3), "results": [card(r) for r in out["results"]]}

items, seen = [], set()
def add(q, label, lang, state=None, src=""):
    if q in seen or not E.is_cached(S.normalize_query(q)): return
    seen.add(q)
    try: items.append({"q": q, "label": label, "lang": lang, "state": state, "src": src, **run(q, state)})
    except Exception as e: print("skip", q[:40], e)

for e in json.load(open(SRC / "data/examples.json", encoding="utf-8")): add(e["q"], e["label"], "", src="example")
for f, src in (("heldout_queries", "held-out"), ("queries", "dev"), ("catalogue_queries", "catalogue")):
    for it in json.load(open(EV / f"{f}.json", encoding="utf-8")): add(it["q"], "", it.get("lang", ""), src=src)
for it in json.load(open(EV / "kcc/kcc_questions.json", encoding="utf-8")):
    if it.get("rel"): add(it["q"], "", "en", it.get("state"), "kcc")
# The 400 random Kisan Call Centre questions of benchmark v2 (evaluation/kcc_v2), searched with the caller's state.
# Includes the non-scheme ones, so the page also shows the "no matching scheme" guard on real calls.
for it in json.load(open(EV / "kcc_v2/sample400_labelled.json", encoding="utf-8")): add(it["q"], "", "en", it.get("state"), "kcc")
blob = json.dumps({"schemes": len(S.SCHEMES), "items": items}, ensure_ascii=False, separators=(",", ":"))
(SRC / "web-react" / "public" / "data.json").write_text(blob, encoding="utf-8")
print(len(items), "saved questions", len(S.SCHEMES), "schemes")
