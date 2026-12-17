"""Embed every scheme chunk and every example/evaluation query with Param 2 Embedding, once.
Vectors are cached in cache/, so the demo and evaluate.py work after the event API closes."""
import json
from pathlib import Path

import embed_client as E
from search import build_index

ROOT = Path(__file__).parent


def load(p):
    return json.loads((ROOT / p).read_text("utf-8"))


if __name__ == "__main__":
    print(f"indexed {build_index()} scheme chunks (documents: no instruction)")
    from update_index import write_meta
    write_meta()   # fingerprints, so update_index.py can later re-embed only what changed
    from search import normalize_query
    evalq = [normalize_query(q["q"]) for f in ("queries", "out_of_scope", "heldout_queries", "heldout_out_of_scope",
                                               "catalogue_queries", "kcc/kcc_questions") for q in load(f"../evaluation/{f}.json")]
    demo = [normalize_query(e["q"]) for e in load("data/examples.json")]
    E.embed_texts(evalq + demo, kind="query")                              # product instruction
    E.embed_texts(evalq, kind="query", instruction=E.GENERIC_INSTRUCTION)  # ablation: model card's generic one
    E.embed_texts(evalq, kind="query", instruction=None)                   # ablation: no instruction
    print(f"cached {len(set(evalq + demo))} queries x 3 instruction variants (demo: 1)")
