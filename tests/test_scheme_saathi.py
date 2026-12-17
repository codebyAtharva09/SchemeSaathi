"""Run from the repo root: python -m pytest -q tests   (offline: uses the stored vectors, no API key needed)."""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
os.environ.pop("EMBED_API_URL", None)

import search as S  # noqa: E402
import embed_client as E  # noqa: E402

E.API_URL = ""  # force offline: only stored vectors may be used


def test_catalogue_and_index_line_up():
    assert len(S.SCHEMES) > 4000
    assert len(S.CHUNKS) == 3 * len(S.SCHEMES)
    assert S.doc_vecs().shape == (len(S.CHUNKS), S.DOC_DIMS)
    assert len(S.BY_ID) == len(S.SCHEMES), "scheme ids must be unique"


def test_capitals_are_normalised():
    assert S.normalize_query("--ASKED ABOUT SUBSIDY ON POWER TILLER ?") == "asked about subsidy on power tiller"
    assert S.normalize_query("मछली पालन") == "मछली पालन"


def test_state_names_in_several_scripts():
    assert S.states_in("तमिलनाडु में गृहिणी") == {"Tamil Nadu"}
    assert S.states_in("ಕರ್ನಾಟಕದಲ್ಲಿ ಮಹಿಳೆ") == {"Karnataka"}
    assert S.states_in("help for farmers") == set()


def test_named_schemes():
    assert "pm-kisan-maandhan" in S.named_schemes("ASKED ABOUT PRADHAN MANTRI KISAN MAAN DHAN YOJANA")
    assert "pmfby" in S.named_schemes("PMFBY scheme")


def test_eligibility_rules():
    s = S.BY_ID["mh-ladki-bahin"]
    ok, why = S.eligible(s, {"state": "Maharashtra", "gender": "female", "age": 30, "income": 100000})
    assert ok and not why
    ok, why = S.eligible(s, {"gender": "male", "age": 70})
    assert not ok and len(why) == 2
    assert S.eligible(s, {})[0], "unknown answers must never exclude a scheme"
    assert ("lives in Maharashtra", False) in S.eligibility_checks(s, {"state": "Gujarat"})


def test_offline_search_uses_stored_param2_vectors():
    out = S.search("मछली पालन के लिए तालाब बनाने में सब्सिडी", {})
    assert out["mode"] == "dense" and out["confident"]
    assert out["results"][0]["scheme"]["id"] == "pmmsy"


def test_cross_language_example():
    out = S.search("ಮಹಿಳೆಯರಿಗೆ ಮಾಸಿಕ ಹಣಕಾಸು ನೆರವು", {"state": "Karnataka"})
    assert out["results"][0]["scheme"]["state"] == "Karnataka"


def test_off_topic_is_refused():
    assert not S.search("IPL cricket score today", {})["confident"]


def test_new_question_without_api_falls_back_to_keywords():
    out = S.search("a question nobody has asked before about tractors", {})
    assert out["mode"] == "bm25-fallback"


def test_every_test_label_exists():
    for f in ["queries", "heldout_queries", "catalogue_queries", "kcc/kcc_questions"]:
        for q in json.loads((ROOT / "evaluation" / f"{f}.json").read_text("utf-8")):
            for sid in q["rel"]:
                assert sid in S.BY_ID, (f, sid)


def test_incremental_update_sees_no_change():
    import update_index
    meta = json.loads(update_index.META.read_text("utf-8"))
    assert meta == update_index.current_meta()


def test_one_model_rule():
    """No LLM, other embedding model, re-ranker, translation or speech library may appear in the product,
    and only embed_client.py may talk to a model API."""
    banned = ["openai", "anthropic", "transformers", "sentence_transformers", "torch", "tensorflow", "google.generativeai",
              "cohere", "ollama", "langchain", "googletrans", "deep_translator", "whisper", "speech_recognition", "/v1/rerank", "/v1/score"]
    import re
    for f in (ROOT / "src").glob("*.py"):
        code = f.read_text("utf-8").lower()
        imports = " ".join(re.findall(r"^\s*(?:import|from)\s+([\w.]+)", code, re.M))
        for b in banned:
            if b.startswith("/"):
                assert b not in code, f"{f.name} calls {b}"
            else:
                assert b not in imports, f"{f.name} imports {b}"
        if f.name != "embed_client.py":
            assert "httpx.post" not in code and "requests.post" not in code, f"{f.name} calls an API directly"
