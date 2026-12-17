"""The ONLY place in this project that calls an AI model.

Model: Param 2 Embedding (BharatGen), event API, OpenAI-style POST /v1/embeddings.
Request body: {"model", "input": [...], "instruction"?: str, "dimensions"?: int}.
Per the model card: queries carry a task instruction, documents carry none; vectors are
L2-normalised and compared by dot product; the 2048-d vector can be truncated (Matryoshka).
Every model call in the product goes through `embed_texts()` below.
"""
import hashlib
import json
import os
import time
from pathlib import Path

import httpx
import numpy as np
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

ROOT = Path(__file__).parent
CACHE_FILE = ROOT / "cache" / "embeddings_cache.json"

API_URL = os.getenv("EMBED_API_URL", "")          # e.g. https://<host>/v1/embeddings
API_KEY = os.getenv("BHARATGEN_API_KEY") or os.getenv("EMBED_API_KEY", "")
MODEL = os.getenv("EMBED_MODEL", "param2-embedding")
AUTH_HEADER = os.getenv("EMBED_AUTH_HEADER", "Authorization")
AUTH_SCHEME = os.getenv("EMBED_AUTH_SCHEME", "Bearer")
BATCH = int(os.getenv("EMBED_BATCH", "16"))

# Task instruction for queries (documents get none). Ablated in evaluate.py.
QUERY_INSTRUCTION = os.getenv(
    "EMBED_QUERY_INSTRUCTION",
    "Retrieve government welfare schemes that match the citizen's described need")
GENERIC_INSTRUCTION = "Retrieve text based on user query."

_cache = None
_instruction_mode = "field"   # "field" = API instruction field; "inline" = "<instruction>: text" fallback


class EmbeddingUnavailable(RuntimeError):
    pass


def api_available():
    return bool(API_URL and API_KEY)


def _load_cache():
    global _cache
    if _cache is None:
        _cache = json.loads(CACHE_FILE.read_text("utf-8")) if CACHE_FILE.exists() else {}
    return _cache


def _save_cache():
    CACHE_FILE.parent.mkdir(exist_ok=True)
    tmp = CACHE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(_cache), "utf-8")
    tmp.replace(CACHE_FILE)


def _key(text, instruction):
    return hashlib.sha1(f"{MODEL}|{instruction or ''}|{text}".encode("utf-8")).hexdigest()


def _post(body):
    headers = {"Content-Type": "application/json", AUTH_HEADER: f"{AUTH_SCHEME} {API_KEY}".strip()}
    return httpx.post(API_URL, headers=headers, json=body, timeout=90)


CALL_LOG = ROOT / "cache" / "model_calls.jsonl"


def _log_call(n_texts, instruction, usage):
    """Audit log: one line per call to Param 2 Embedding (the product's only model call).
    Records when, which model, how many texts, query or document, and tokens; never the text itself."""
    import datetime
    rec = {"time": datetime.datetime.now().isoformat(timespec="seconds"), "endpoint": "/v1/embeddings", "model": MODEL,
           "texts": n_texts, "kind": "query" if instruction else "document", "tokens": usage.get("total_tokens")}
    try:
        with open(CALL_LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
    except OSError:
        pass


def _call_api(batch, instruction):
    global _instruction_mode
    if not api_available():
        raise EmbeddingUnavailable("Param 2 Embedding API not configured (EMBED_API_URL / EMBED_API_KEY).")
    last = None
    for attempt in range(4):
        try:
            body = {"model": MODEL, "input": batch}
            if instruction and _instruction_mode == "field":
                body["instruction"] = instruction
            elif instruction:
                body["input"] = [f"{instruction}: {t}" for t in batch]
            r = _post(body)
            if r.status_code in (400, 422) and instruction and _instruction_mode == "field":
                _instruction_mode = "inline"   # gateway rejects the field: use the card's inline format
                continue
            r.raise_for_status()
            js = r.json()
            _log_call(len(batch), instruction, js.get("usage", {}))
            data = sorted(js["data"], key=lambda d: d.get("index", 0))
            return [d["embedding"] for d in data]
        except httpx.HTTPStatusError as e:
            last = e
            if e.response.status_code in (401, 403):
                break
            time.sleep(1.5 * (attempt + 1))
        except Exception as e:
            last = e
            time.sleep(1.5 * (attempt + 1))
    raise EmbeddingUnavailable(f"Param 2 Embedding API call failed: {last}")


def embed_texts(texts, kind="query", instruction="default", dims=None):
    """Return an (n, d) L2-normalised float32 array.

    kind='doc'  -> no instruction (model card).
    kind='query'-> QUERY_INSTRUCTION unless `instruction` is given (None = no instruction).
    dims        -> Matryoshka truncation (first `dims` values, re-normalised). Done locally,
                   so one 2048-d API call serves every dimension.
    """
    if kind == "doc":
        instruction = None
    elif instruction == "default":
        instruction = QUERY_INSTRUCTION
    cache = _load_cache()
    missing = [t for t in dict.fromkeys(texts) if _key(t, instruction) not in cache]
    try:
        for i in range(0, len(missing), BATCH):
            chunk = missing[i:i + BATCH]
            for t, v in zip(chunk, _call_api(chunk, instruction)):
                cache[_key(t, instruction)] = v
    finally:
        if missing:
            _save_cache()
    arr = np.array([cache[_key(t, instruction)] for t in texts], dtype=np.float32)
    if dims:
        arr = arr[:, :dims]
    arr /= np.linalg.norm(arr, axis=1, keepdims=True) + 1e-12
    return arr


def is_cached(text, kind="query", instruction="default"):
    if kind == "doc":
        instruction = None
    elif instruction == "default":
        instruction = QUERY_INSTRUCTION
    return _key(text, instruction) in _load_cache()


def embed_docs(texts, workers=6, batch=32, dims=1024, progress=None):
    """Embed many documents (no instruction) without the JSON cache. Returns float16 (n, dims), L2-normalised."""
    from concurrent.futures import ThreadPoolExecutor
    batches = [texts[i:i + batch] for i in range(0, len(texts), batch)]
    out = [None] * len(batches)

    def work(i):
        v = np.array(_call_api(batches[i], None), dtype=np.float32)[:, :dims]
        v /= np.linalg.norm(v, axis=1, keepdims=True) + 1e-12
        return i, v.astype(np.float16)

    with ThreadPoolExecutor(workers) as ex:
        for n, (i, v) in enumerate(ex.map(work, range(len(batches))), 1):
            out[i] = v
            if progress and n % 20 == 0:
                progress(n, len(batches))
    return np.concatenate(out)
