"""Step 2: draw 400 of the 1,299 candidates at random (seed 7) and apply topic rules for questions that
name a well-known scheme or a clear topic. Everything else is listed for case-by-case judging."""
import json, random, re, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "src")); sys.stdout.reconfigure(encoding="utf-8")
cands = json.loads((HERE / "candidates.json").read_text("utf-8"))
random.seed(7)
sample = random.sample(cands, 400)
RULES = [
    (r"kisan credit|\bkcc\b|crop loan|fasal (rin|loan)|krishi (rin|loan)", ["kcc"]),
    (r"fasal bi[mh]a|fasal beema|crop insurance|pmfby|pm fby|pradhan ?mantri fasal|insurance of crop|crop (damage|loss) claim", ["pmfby", "ms-nai", "ms-wbcism"]),
    (r"shram ?yogi|pmsym|pm-sym|shramyogi", ["pm-sym"]),
    (r"kisan (maan|man|mann)[ -]?dhan|kisan pension|pm-?kmy|kisan mandhan|maandhan|manadhan", ["pm-kisan-maandhan", "pm-sym"]),
    (r"kisan samman|samman nidhi|pm[ -]?kisan(?! (maan|man|credit))|pmksn|kisan nidhi", ["pm-kisan"]),
    (r"kusum", ["pm-kusum"]),
    (r"solar pump", ["pm-kusum"]),
    (r"soil health|soil card|mitti (jaanch|parikshan)", []),
    (r"kalia", ["ms-kalia"]),
    (r"drip|sprinkler|micro irrigation|per drop", ["ms-pmksypdmc", "ms-fsr", "ms-mss", "ms-dsr"]),
    (r"agricultur\w* (machinery|equipment|implement)|farm machinery|krishi yantra|tractor|rotavator|thresher|power tiller|seed drill|smam", ["ms-smam", "ms-ky", "ms-afphfe", "ms-afmtptfm", "ms-agr50s-apt"]),
    (r"\bseed\b.*subsid|subsid\w* .*\bseed|beej", ["ms-ky-smsp"]),
]
labelled, rest = [], []
for c in sample:
    q = c["q"].lower()
    rel = next((r for p, r in RULES if re.search(p, q)), None)
    (labelled if rel else rest).append({**c, "rel": rel or [], "rule": bool(rel)})
(HERE / "sample400.json").write_text(json.dumps(labelled + rest, ensure_ascii=False, indent=1), "utf-8")
print("rule-labelled", len(labelled), "| to judge", len(rest))
