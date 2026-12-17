"""Turn the public myScheme-derived dataset (CC-BY-4.0, smartduketech/indian-government-schemes-2025 on Hugging Face)
into our scheme format: data/raw/Schemes.csv -> data/myscheme.json. Plain text cleaning, no model."""
import collections
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
csv.field_size_limit(10**8)

# Rows that are the same scheme as one of our hand-written entries (data/schemes.json): dropped, ours is kept
DUPLICATES = {"pm-kisan", "pmfby", "kcc", "pmkmdy", "ab-pmjay", "pmmvy", "jsy1", "pmuy", "pmay-g", "pmsgmb", "pmmy", "sui",
              "pm-svanidhi", "pmv", "pmjdy", "apy", "pm-sym", "pmjjby", "pmsby", "mgnrega", "pm-gkay", "day-nrlm", "mmlby",
              "lbs-wb", "wbkanyashree", "vdy", "cmlby", "subhadra", "ignwps", "nfbs", "pmegp", "pmbjp", "pmmsy", "naps",
              "ddugku", "nmmss", "pmvs", "npsvs", "pmay-u", "sadppfaa", "pmkvy-stt",
              # same schemes under another spelling, found by comparing names and vectors
              "gls", "jmmsy", "pmsfss", "pre-sc", "pm-poshan", "igndps", "nsap-ignoaps", "pmis"}


def clean(t, limit=None):
    t = re.sub(r"<br\s*/?>", "\n", t or "", flags=re.I)
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t).strip()
    if limit and len(t) > limit:
        t = t[:limit].rsplit(" ", 1)[0] + " …"
    return t


def num(v):
    try:
        x = float(v)
        return None if x != x else x
    except (TypeError, ValueError):
        return None


def main():
    rows = list(csv.DictReader(open(ROOT / "data" / "raw" / "Schemes.csv", encoding="utf-8")))
    ages = collections.Counter((r["eligibility_age_min"], r["eligibility_age_max"]) for r in rows)
    out = []
    for r in rows:
        if r["slug"] in DUPLICATES:
            continue
        rules = {}
        if r["eligibility_gender"] in ("female", "male"):
            rules["gender"] = r["eligibility_gender"]
        lo, hi = num(r["eligibility_age_min"]), num(r["eligibility_age_max"])
        if lo is not None and lo > 0:
            rules["min_age"] = int(lo)
        if hi is not None and hi < 120:
            rules["max_age"] = int(hi)
        inc = num(r["eligibility_income_max"])
        if inc:
            rules["max_income"] = int(inc)
        try:
            castes = [c for c in json.loads(r["eligibility_caste"] or "[]") if c in ("SC", "ST", "OBC")]
        except json.JSONDecodeError:
            castes = []
        if castes:
            rules["social"] = castes
        state = (r["state"] or "").strip()
        state = "ALL" if state in ("", "None", "Central") else state
        docs = [d.strip(" -*•") for d in clean(r["documents_required"]).split("\n") if d.strip(" -*•")]
        out.append({
            "id": "ms-" + r["slug"], "name": clean(r["name"]).strip('" '), "level": "Central" if state == "ALL" else "State",
            "state": state, "category": (r["category"] or "").split(",")[0].strip() or "Other", "lang": "en",
            "url": r["official_url"] or r["apply_url"], "rules": rules, "source": "myscheme-dataset",
            "text": {"overview": clean(r["description"], 600), "eligibility": clean(r["eligibility_text"], 1500),
                     "benefits": clean(r["benefits"], 1500)},
            "documents": docs[:8],
        })
    # Second source: "Indian Government Schemes Data - September 2026" (Kaggle, suyashbaoney, Apache-2.0).
    # Same myScheme slugs; we add only schemes the first dataset does not have.
    k = ROOT / "data" / "raw" / "kaggle2026" / "structured_govt_schemes_converted.csv"
    added = 0
    if k.exists():
        have = {r["slug"] for r in rows}
        for r in csv.DictReader(open(k, encoding="utf-8-sig")):
            if r["slug"] in have or r["slug"] in DUPLICATES:
                continue
            state = (r["state"] or "").strip()
            state = "ALL" if state in ("", "None", "Pan India", "Central") or r["level"].strip().lower() == "central" else state
            docs = [d.strip(" -*•") for d in clean(r["documents"]).split("\n") if d.strip(" -*•")]
            url = next((u for u in re.findall(r"https?://\S+", r["source_url"] or "")), f"https://www.myscheme.gov.in/schemes/{r['slug']}")
            out.append({
                "id": "ms-" + r["slug"], "name": clean(r["scheme_name"]).strip('" '), "level": "Central" if state == "ALL" else "State",
                "state": state, "category": (r["categories"] or "").split(",")[0].strip() or "Other", "lang": "en",
                "url": url, "rules": {}, "source": "myscheme-dataset-2026",
                "text": {"overview": clean(r["brief_description"] or r["description"], 600), "eligibility": clean(r["eligibility_criteria"], 1500),
                         "benefits": clean(r["benefits"], 1500)},
                "documents": docs[:8],
            })
            added += 1
    print("added from the September 2026 dataset:", added)
    (ROOT / "data" / "myscheme.json").write_text(json.dumps(out, ensure_ascii=False), "utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(len(rows), "rows ->", len(out), "kept;", "top age pairs:", ages.most_common(5))
    print("rules present:", collections.Counter(k for s in out for k in s["rules"]))


if __name__ == "__main__":
    main()
