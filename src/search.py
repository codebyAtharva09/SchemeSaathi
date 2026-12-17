"""Scheme search: Param 2 Embedding (dense), a keyword BM25 baseline (no model), and their fusion.
Eligibility filtering is plain Python rules. The only model call is embed_client.embed_texts."""
import json
import math
import re
from collections import Counter
from pathlib import Path

import numpy as np

import embed_client as E

ROOT = Path(__file__).parent
CURATED = json.loads((ROOT / "data" / "schemes.json").read_text("utf-8"))
_ms = ROOT / "data" / "myscheme.json"
SCHEMES = CURATED + (json.loads(_ms.read_text("utf-8")) if _ms.exists() else [])
DOC_DIMS = 2048  # full size: at 4,714 schemes it beat 1024 on the dev queries (see evaluation)
BY_ID = {s["id"]: s for s in SCHEMES}
INDEX_FILE = ROOT / "cache" / "index.npy"
CONFIG_FILE = ROOT / "cache" / "config.json"
CHUNK_KINDS = ["overview", "eligibility", "benefits"]
DEFAULT_MODE = "dense"


def chunk_list():
    return [{"scheme": s["id"], "kind": k, "text": f'{s["name"]}. {s["text"][k]}'}
            for s in SCHEMES for k in CHUNK_KINDS]


CHUNKS = chunk_list()


# ---------- dense (Param 2 Embedding) ----------
def build_index():
    vecs = E.embed_docs([c["text"] for c in CHUNKS], dims=DOC_DIMS,
                        progress=lambda n, t: print(f"  {n}/{t} batches", flush=True))
    np.save(INDEX_FILE.with_suffix(".npy"), vecs)
    return len(CHUNKS)


_vecs = None


def doc_vecs(dims=None):
    global _vecs
    if _vecs is None:
        _vecs = np.load(INDEX_FILE).astype(np.float32)
        assert len(_vecs) == len(CHUNKS), "index is stale: run python build_index.py"
    v = _vecs[:, :dims] if dims else _vecs
    return v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-12)


def dense_chunk_scores(query, dims=None, instruction="default", qvec=None):
    if qvec is None:
        qvec = E.embed_texts([query], kind="query", instruction=instruction, dims=dims or DOC_DIMS)[0]
    return doc_vecs(dims) @ qvec


# ---------- BM25 keyword baseline (no model) ----------
_TOK = re.compile(r"\w+", re.UNICODE)


def tokenize(t):
    return [w for w in _TOK.findall(t.lower()) if len(w) > 1]


class BM25:
    def __init__(self, docs, k1=1.5, b=0.75):
        self.docs = [Counter(tokenize(d)) for d in docs]
        self.len = [sum(d.values()) for d in self.docs]
        self.avg = sum(self.len) / len(self.len)
        df = Counter(w for d in self.docs for w in d)
        n = len(docs)
        self.idf = {w: math.log(1 + (n - f + 0.5) / (f + 0.5)) for w, f in df.items()}
        self.k1, self.b = k1, b

    def scores(self, q):
        qt = tokenize(q)
        out = np.zeros(len(self.docs), dtype=np.float32)
        for i, (d, L) in enumerate(zip(self.docs, self.len)):
            s = 0.0
            for w in qt:
                f = d.get(w)
                if f:
                    s += self.idf[w] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * L / self.avg))
            out[i] = s
        return out


_bm25 = BM25([c["text"] for c in CHUNKS])


# ---------- scheme-level ranking ----------
def _best_per_scheme(chunk_scores):
    best = {}
    for sc, c in zip(chunk_scores, CHUNKS):
        if c["scheme"] not in best or sc > best[c["scheme"]][0]:
            best[c["scheme"]] = (float(sc), c["kind"])
    return best


# State names as people write them (English, Hindi and the state's own script). Plain string matching, no model.
STATE_NAMES = {
    "Maharashtra": ["maharashtra", "महाराष्ट्र", "மகாராஷ்டிர"], "Tamil Nadu": ["tamil nadu", "tamilnadu", "तमिलनाडु", "தமிழ்நாடு", "தமிழகம்"],
    "Karnataka": ["karnataka", "कर्नाटक", "ಕರ್ನಾಟಕ"], "West Bengal": ["west bengal", "bengal", "बंगाल", "পশ্চিমবঙ্গ", "বাংলা", "மேற்கு வங்க"],
    "Telangana": ["telangana", "तेलंगाना", "తెలంగాణ"], "Andhra Pradesh": ["andhra", "आंध्र", "ఆంధ్ర"],
    "Gujarat": ["gujarat", "गुजरात", "ગુજરાત"], "Madhya Pradesh": ["madhya pradesh", "मध्य प्रदेश", "मध्यप्रदेश", "মধ্যপ্রদেশ"],
    "Jharkhand": ["jharkhand", "झारखंड"], "Odisha": ["odisha", "orissa", "ओडिशा", "ଓଡ଼ିଶା"], "Kerala": ["kerala", "केरल", "കേരള"],
    "Uttar Pradesh": ["uttar pradesh", "उत्तर प्रदेश"], "Bihar": ["bihar", "बिहार"], "Rajasthan": ["rajasthan", "राजस्थान"],
    "Punjab": ["punjab", "पंजाब", "ਪੰਜਾਬ"], "Haryana": ["haryana", "हरियाणा"], "Uttarakhand": ["uttarakhand", "उत्तराखंड"],
    "Assam": ["assam", "असम", "অসম"], "Goa": ["goa", "गोवा"], "Delhi": ["delhi", "दिल्ली"], "Chhattisgarh": ["chhattisgarh", "छत्तीसगढ़"],
    "Himachal Pradesh": ["himachal", "हिमाचल"], "Puducherry": ["puducherry", "pondicherry", "புதுச்சேரி"],
}


def states_in(query):
    q = query.lower()
    return {s for s, names in STATE_NAMES.items() if any(n in q for n in names)}


# Ranking priors, chosen on the dev queries only (see evaluate.py): a central scheme applies to everyone, a state
# scheme only to that state's residents. If the query or sidebar names a state, central schemes and that state's schemes
# are both open to the person: that state's get a small bonus, other states' a penalty, central ones nothing.
CENTRAL_BONUS = 0.06
STATE_BONUS = 0.02
OTHER_STATE_PENALTY = 0.0


# Scheme names people actually say or type (plain string matching, no model). When a question names a scheme,
# that scheme should not lose to a similar-sounding one (e.g. "Kisan Maan-Dhan" vs "PM-KISAN").
NAME_BONUS = 0.05
EXTRA_ALIASES = {
    "pm-kisan-maandhan": ["kisan maandhan", "kisan maan dhan", "kisan man dhan", "kisan mandhan", "pm-kmy", "pmkmy", "kisan pension"],
    "pm-sym": ["shram yogi", "shramyogi", "pmsym", "pm-sym", "shram maan dhan", "shram maandhan"],
    "pmfby": ["fasal bima", "fasal bhima", "fasal beema", "pmfby"], "kcc": ["kisan credit card", "kcc"],
    "ms-kalia": ["kalia"], "pm-kisan": ["kisan samman nidhi", "pm-kisan", "pm kisan"], "pm-kusum": ["kusum"],
    "pmuy": ["ujjwala"], "pmjay": ["ayushman"], "mgnrega": ["mgnrega", "nrega", "manrega"], "pmay-g": ["awas yojana gramin"],
}


def _squash(x):
    return re.sub(r"[^a-z0-9\u0900-\u0DFF]+", "", x.lower())


def _aliases():
    out = {}
    for s in SCHEMES:
        names = [m.strip() for m in re.findall(r"\(([^)]{3,15})\)", s["name"]) if re.search(r"[A-Z]{3,}", m)]
        names += EXTRA_ALIASES.get(s["id"], [])
        out[s["id"]] = {_squash(n) for n in names if len(_squash(n)) >= 3}
    return out


ALIASES = _aliases()


def named_schemes(query):
    q = _squash(query)
    return {sid for sid, al in ALIASES.items() if any(a in q for a in al)}


def apply_priors(best, query, profile_state=None):
    named = states_in(query) | ({profile_state} if profile_state else set())
    called = named_schemes(query)
    out = {}
    for sid, (sc, k) in best.items():
        if sid in called:
            sc += NAME_BONUS
        st = BY_ID[sid]["state"]
        if not named:
            sc += CENTRAL_BONUS if st == "ALL" else 0.0
        elif st in named:
            sc += STATE_BONUS
        elif st != "ALL":
            sc -= OTHER_STATE_PENALTY
        out[sid] = (sc, k)
    return out


def normalize_query(q):
    """Plain text clean-up, no model: helpline logs and SMS are often typed in CAPITALS, which the model reads badly."""
    q = " ".join(q.split()).strip(" -–—.?!")
    letters = [c for c in q if c.isascii() and c.isalpha()]
    if letters and sum(c.isupper() for c in letters) / len(letters) > 0.6:
        q = q.lower()
    return q


def rank(query, mode=DEFAULT_MODE, dims=None, instruction="default", qvec=None, priors=True, profile_state=None):
    """Return [(scheme_id, score, matched_kind)] best first, plus the mode actually used."""
    query = normalize_query(query)
    if mode in ("dense", "hybrid"):
        try:
            dense = _best_per_scheme(dense_chunk_scores(query, dims, instruction, qvec))
        except E.EmbeddingUnavailable:
            dense, mode = None, "bm25-fallback"
    # keyword scores are only needed for keyword, hybrid and fallback modes (skipping them saves ~80 ms per dense query)
    bm = _best_per_scheme(_bm25.scores(query)) if mode != "dense" else None
    if mode == "dense":
        best = apply_priors(dense, query, profile_state) if priors else dense
    elif mode == "hybrid":   # reciprocal rank fusion, k=60
        rd = {s: i for i, (s, _) in enumerate(sorted(dense.items(), key=lambda kv: -kv[1][0]))}
        rb = {s: i for i, (s, _) in enumerate(sorted(bm.items(), key=lambda kv: -kv[1][0]))}
        best = {s: (1 / (60 + rd[s]) + 1 / (60 + rb[s]), dense[s][1]) for s in dense}
    else:
        best = bm
    ordered = sorted(best.items(), key=lambda kv: -kv[1][0])
    return [(s, sc, k) for s, (sc, k) in ordered], mode


def eligible(s, profile):
    """(ok, reasons). Unknown profile fields never exclude a scheme."""
    r, why = s.get("rules", {}), []
    st = profile.get("state")
    if st and s["state"] not in ("ALL", st):
        why.append(f'only for {s["state"]}')
    g = profile.get("gender")
    if g and r.get("gender") and r["gender"] != g:
        why.append(f'for {r["gender"]} applicants')
    a = profile.get("age")
    if a is not None:
        if r.get("min_age") is not None and a < r["min_age"]:
            why.append(f'minimum age {r["min_age"]}')
        if r.get("max_age") is not None and a > r["max_age"]:
            why.append(f'maximum age {r["max_age"]}')
    inc = profile.get("income")
    if inc is not None and r.get("max_income") is not None and inc > r["max_income"]:
        why.append(f'income limit ₹{r["max_income"]:,}')
    soc = profile.get("social")
    if soc and r.get("social") and soc not in r["social"]:
        why.append("for " + "/".join(r["social"]) + " only")
    return (not why, why)


def eligibility_checks(s, profile):
    """[(label, passed)] for each rule the scheme has AND the user answered. Plain comparisons, no model."""
    r, out = s.get("rules", {}), []
    if profile.get("state") and s["state"] != "ALL":
        out.append((f"lives in {s['state']}", profile["state"] == s["state"]))
    if profile.get("gender") and r.get("gender"):
        out.append((f"{r['gender']}", profile["gender"] == r["gender"]))
    a = profile.get("age")
    if a is not None and (r.get("min_age") is not None or r.get("max_age") is not None):
        lo, hi = r.get("min_age", 0), r.get("max_age", 200)
        out.append((f"age {lo}–{hi}" if hi < 200 else f"age {lo}+", lo <= a <= hi))
    if profile.get("income") is not None and r.get("max_income"):
        out.append((f"income ≤ ₹{r['max_income']:,}", profile["income"] <= r["max_income"]))
    if profile.get("social") and r.get("social"):
        out.append(("/".join(r["social"]), profile["social"] in r["social"]))
    return out


def config():
    return json.loads(CONFIG_FILE.read_text("utf-8")) if CONFIG_FILE.exists() else {}


def search(query, profile=None, top_k=5, hide_ineligible=True, mode=DEFAULT_MODE, dims=None):
    profile = profile or {}
    ranked, used = rank(query, mode, dims, profile_state=profile.get("state"))
    results = []
    for sid, sc, kind in ranked:
        s = BY_ID[sid]
        ok, why = eligible(s, profile)
        if hide_ineligible and not ok:
            continue
        results.append({"scheme": s, "score": sc, "matched_section": kind,
                        "matched_text": s["text"][kind], "eligible": ok, "why_not": why})
        if len(results) >= top_k:
            break
    top = ranked[0][1] if ranked else 0.0
    thr = config().get("dense_threshold")
    confident = True if (used != "dense" or thr is None) else top >= thr
    return {"results": results, "mode": used, "confident": confident, "top_score": top}


def similar_schemes(scheme_id, top_k=3):
    """Nearest schemes by stored overview vectors (no API call)."""
    v = doc_vecs()
    idx = {c["scheme"]: i for i, c in enumerate(CHUNKS) if c["kind"] == "overview"}
    q = v[idx[scheme_id]]
    sims = sorted(((float(v[i] @ q), sid) for sid, i in idx.items() if sid != scheme_id), reverse=True)
    return [(BY_ID[sid], sim) for sim, sid in sims[:top_k]]
