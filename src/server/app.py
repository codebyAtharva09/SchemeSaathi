"""Scheme Saathi web server: connects the React front end (web-react/) to the team's search backend (src/search.py).

    python src/server/app.py             # http://127.0.0.1:8000  (serves src/web-react/dist and /api/*)

It adds NO model call of its own. A new question is embedded by embed_client.embed_texts(), the one function that talks to
Param 2 Embedding, exactly as in the Streamlit app. The API key is read from .env on the server and never sent to the browser.
Standard library only (no new dependencies).

  GET /api/health                -> {ok, live, schemes, sections, threshold}
  GET /api/search?q=...&state=.. -> the same item shape as web-react/public/data.json, plus {mode, modelCall, stored}
"""
import argparse, html, json, mimetypes, re, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

SRC = Path(__file__).resolve().parent.parent   # src/
sys.path.insert(0, str(SRC))
import embed_client as E          # noqa: E402
import search as S                # noqa: E402

# Do not write citizens' questions into the tracked vector cache: keep new vectors in memory only.
E._save_cache = lambda: None

DIST = SRC / "web-react" / "dist"
MAX_Q = 400
LOCK = threading.Lock()            # the search code shares one in-memory cache: one search at a time
STATES = {s["state"] for s in S.SCHEMES} - {"ALL"}


def clean(t):
    """Display-only tidy (same as web/build_data.py): HTML entities, markdown stars, list markers. Wording untouched."""
    t = html.unescape(t or "").replace("**", "")
    t = re.sub(r"#{1,6}\s*", "", t)
    t = re.sub(r"(?<!\w)\*(?=\S)|(?<=\S)\*(?!\w)", "", t)
    t = re.sub(r"(^|\s)-\s+(?=[A-Z0-9(])", r"\1• ", t)
    return " ".join(t.split()).replace("• •", "•").lstrip("• ").strip()


def cut(t, n):
    t = clean(t)
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


def card(r):
    s = r["scheme"]; tx = s["text"]
    return {"id": s["id"], "name": s["name"], "level": s["level"], "state": s["state"], "category": s.get("category", ""),
            "url": s.get("url", ""), "score": round(float(r["score"]), 3), "matched": r["matched_section"],
            "matched_text": cut(r["matched_text"], 320), "lang": s.get("lang", "en"),
            "overview": cut(tx.get("overview", ""), 260), "benefits": cut(tx.get("benefits", ""), 320),
            "eligibility": cut(tx.get("eligibility", ""), 320), "documents": [cut(d, 70) for d in (s.get("documents") or [])[:6]],
            "rules": s.get("rules") or {}}


def run_search(q, state):
    nq = S.normalize_query(q)
    stored = E.is_cached(nq)                       # a vector for these exact words is already stored
    model_call = E.api_available() and not stored  # this search will send the question to Param 2 Embedding
    out = S.search(q, {"state": state} if state else {}, top_k=5, hide_ineligible=False)
    mode = out["mode"]
    return {"q": q, "label": "", "lang": "", "state": state, "src": "live", "mode": mode,
            "modelCall": bool(model_call and mode == "dense"), "stored": bool(stored),
            "confident": bool(out["confident"]), "top_score": round(float(out["top_score"]), 3),
            "results": [card(r) for r in out["results"]]}


# A new question can cost one model call on the team's key, so cap how fast one address can ask.
HITS, WINDOW, LIMIT = {}, 60.0, 20
def too_fast(ip):
    now = time.time(); h = [t for t in HITS.get(ip, []) if now - t < WINDOW]
    h.append(now); HITS[ip] = h
    return len(h) > LIMIT


class Handler(BaseHTTPRequestHandler):
    server_version = "SchemeSaathi"

    def log_message(self, fmt, *a):                 # never log the question text (citizens' words)
        sys.stderr.write("%s %s\n" % (self.address_string(), (self.requestline or "").split("?")[0]))

    def _send(self, code, body, ctype="application/json; charset=utf-8", extra=None):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(data)))
        if ctype.startswith("application/json"):    # the GitHub Pages copy of the page may ask this server (read-only GETs)
            self.send_header("Access-Control-Allow-Origin", "https://codebyatharva09.github.io")
        self.send_header("X-Content-Type-Options", "nosniff"); self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-store" if ctype.startswith("application/json") else "no-cache")
        for k, v in (extra or {}).items(): self.send_header(k, v)
        self.end_headers(); self.wfile.write(data)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/api/health":
            return self._send(200, {"ok": True, "live": E.api_available(), "schemes": len(S.SCHEMES), "sections": len(S.CHUNKS),
                                    "threshold": S.config().get("dense_threshold")})
        if u.path == "/api/search":
            qs = parse_qs(u.query); q = " ".join((qs.get("q") or [""])[0].split())
            state = (qs.get("state") or [""])[0]
            if not q: return self._send(400, {"error": "empty question"})
            if len(q) > MAX_Q: return self._send(400, {"error": f"question longer than {MAX_Q} characters"})
            if state not in STATES: state = ""
            if too_fast(self.client_address[0]): return self._send(429, {"error": "too many questions, wait a minute"})
            try:
                with LOCK: item = run_search(q, state)
            except Exception as e:                  # never show internals (or anything near the key) to the browser
                sys.stderr.write(f"search failed: {type(e).__name__}\n")
                return self._send(500, {"error": "search failed"})
            return self._send(200, item)
        return self._static(u.path)

    def _static(self, path):
        if not DIST.exists(): return self._send(404, {"error": "build the front end first: cd web-react && npm run build"})
        rel = unquote(path).lstrip("/") or "index.html"
        f = (DIST / rel).resolve()
        if DIST.resolve() not in f.parents and f != DIST.resolve(): return self._send(403, {"error": "forbidden"})
        if f.is_dir(): f = f / "index.html"
        if not f.is_file(): return self._send(404, {"error": "not found"})
        ctype = mimetypes.guess_type(f.name)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype in ("application/javascript", "application/json"): ctype += "; charset=utf-8"
        self._send(200, f.read_bytes(), ctype)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="127.0.0.1", help="use 0.0.0.0 only if you mean to share it on your network")
    ap.add_argument("--port", type=int, default=8000)
    a = ap.parse_args()
    print(f"{len(S.SCHEMES):,} schemes, {len(S.CHUNKS):,} sections. Param 2 API configured: {E.api_available()} "
          f"({'new questions go to Param 2' if E.api_available() else 'no key: stored vectors for known questions, keyword search for new ones'})")
    print(f"http://{a.host}:{a.port}/")
    ThreadingHTTPServer((a.host, a.port), Handler).serve_forever()
