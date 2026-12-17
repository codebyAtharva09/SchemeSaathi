"""Streamlit UI. Run: streamlit run app.py"""
import json
from pathlib import Path

import streamlit as st

import embed_client as E
import search as S

ROOT = Path(__file__).parent
LANGS = {"en": "English", "hi": "हिन्दी", "ta": "தமிழ்", "te": "తెలుగు", "kn": "ಕನ್ನಡ", "bn": "বাংলা", "mr": "मराठी", "gu": "ગુજરાતી"}
STATES = sorted({s["state"] for s in S.SCHEMES if s["state"] != "ALL"})

# Fixed interface text (hand-written, no model). Scheme text is always shown as written in the source.
UI = {
    "English": {"ask": "What do you need help with? Write in any Indian language.", "get": "What you get", "who": "Who can apply",
                "docs": "Documents usually needed", "why": "Why it matched — closest section of the scheme document",
                "none": "We could not find a scheme that clearly matches. Try describing your situation in more detail (who you are, what help you need).",
                "official": "Official website", "examples": "Try an example", "also": "Similar schemes",
                "about": "About you (optional)", "about_note": "Used only to filter results on this page. Nothing is stored.",
                "state": "State", "gender": "Gender", "tell_age": "Tell my age", "age": "Age", "tell_income": "Tell my family income",
                "income": "Family income per year (₹)", "social": "Social category", "hide": "Hide schemes I don't qualify for", "results": "Results",
                "elig": "Your eligibility", "maynot": "You may not qualify"},
    "हिन्दी": {"ask": "आपको किस चीज़ में मदद चाहिए? किसी भी भारतीय भाषा में लिखें।", "get": "क्या मिलेगा", "who": "कौन आवेदन कर सकता है",
              "docs": "आम तौर पर ज़रूरी दस्तावेज़", "why": "यह योजना क्यों दिखी — दस्तावेज़ का सबसे मिलता-जुलता हिस्सा",
              "none": "कोई योजना साफ़ तौर पर मेल नहीं खाई। अपनी स्थिति थोड़ा और विस्तार से लिखें (आप कौन हैं, क्या मदद चाहिए)।",
              "official": "आधिकारिक वेबसाइट", "examples": "उदाहरण आज़माएँ", "also": "मिलती-जुलती योजनाएँ",
              "about": "आपके बारे में (वैकल्पिक)", "about_note": "सिर्फ़ इस पेज पर नतीजे छाँटने के लिए। कुछ भी सेव नहीं होता।",
              "state": "राज्य", "gender": "लिंग", "tell_age": "अपनी उम्र बताएँ", "age": "उम्र", "tell_income": "परिवार की आय बताएँ",
              "income": "परिवार की सालाना आय (₹)", "social": "सामाजिक वर्ग", "hide": "जिन योजनाओं के लिए पात्र नहीं, उन्हें छिपाएँ", "results": "नतीजे",
              "elig": "आपकी पात्रता", "maynot": "शायद आप पात्र नहीं हैं"},
}
def short(x, n=400):
    x = " ".join(x.split())
    return x if len(x) <= n else x[:n].rsplit(" ", 1)[0] + " …"


PERSONAL = __import__("re").compile(r"status|instal|kist|किस्त|किश्त|kyc|otp|payment|paisa (nahi|nhi) mila|पैसा नहीं|registration (no|number)", __import__("re").I)

SECTION = {"overview": "About", "eligibility": "Who can apply", "benefits": "What you get"}

st.set_page_config(page_title="Scheme Saathi", page_icon="🇮🇳", layout="wide")

with st.sidebar:
    ui_lang = st.radio("Interface language / इंटरफ़ेस भाषा", list(UI), horizontal=True)
    T = UI[ui_lang]
    st.header(T["about"])
    st.caption(T["about_note"])
    state = st.selectbox(T["state"], ["Any"] + STATES)
    gender = st.selectbox(T["gender"], ["Any", "Female", "Male", "Other"])
    age = st.number_input(T["age"], 0, 110, 30) if st.checkbox(T["tell_age"]) else None
    income = st.number_input(T["income"], 0, 10_000_000, 200_000, step=10_000) if st.checkbox(T["tell_income"]) else None
    social = st.selectbox(T["social"], ["Any", "SC", "ST", "OBC", "General"])
    hide = st.toggle(T["hide"], value=True)
    top_k = st.slider(T["results"], 3, 10, 5)
    with st.expander("Advanced"):
        mode = st.radio("Search method", ["dense", "hybrid", "bm25"], format_func={"dense": "Param 2 Embedding (default)", "hybrid": "Param 2 + keywords", "bm25": "Keywords only (baseline)"}.get)
        dims = st.select_slider("Vector size", [256, 512, 1024, 2048], value=2048)

st.title("Scheme Saathi · योजना साथी")
st.caption("Describe your situation in your own words and language. Scheme Saathi finds the government schemes that fit by *meaning*, even when the scheme is written in another Indian language, and checks your eligibility. The only AI model inside: Param 2 Embedding (BharatGen).")
m1, m2, m3, m4 = st.columns(4)
m1.metric("Schemes searched", f"{len(S.SCHEMES):,}", help="Central and state schemes: the public myScheme dataset plus 62 we wrote, with state schemes in their own language.")
m2.metric("Languages tested", "12", help="English, Hindi, Hinglish, Marathi, Gujarati, Bengali, Tamil, Telugu, Kannada, Malayalam, Punjabi, Odia.")
m3.metric("Real farmer questions", "89% in top 5", "+25 pts vs keyword search", help="44 specific scheme questions from Kisan Call Centre logs (95% on 84 more that name a scheme). See 'How well it works'.")
m4.metric("Cross-language questions", "100% in top 5", "+88 pts vs keyword search", help="Held-out questions whose answer is written in another language.")

profile = {"state": None if state == "Any" else state,
           "gender": {"Female": "female", "Male": "male"}.get(gender), "age": age, "income": income,
           "social": None if social == "Any" else social}

tab_search, tab_eval, tab_calls = st.tabs(["🔎 Search", "📊 How well it works", "🧾 Model calls"])
with tab_eval:
    res = ROOT.parent / "evaluation" / "results.md"
    st.markdown(res.read_text("utf-8") if res.exists() else "Run `python evaluate.py` first.")
with tab_calls:
    st.markdown(f"""**The only AI model in this product is Param 2 Embedding.** Every call goes through `embed_texts()` in `src/embed_client.py`:
`POST {E.API_URL or "<EMBED_API_URL>"}` with `model = {E.MODEL}`.

| When | What is embedded | Instruction |
|---|---|---|
| Once, when the index is built | each scheme section (about / who can apply / what you get) | none |
| Each new search | your query | `{E.QUERY_INSTRUCTION}` |

No LLM, no other embedding model, no re-ranker, no translation or speech model. Similarity, keyword search, eligibility rules and the "no match" threshold are plain Python.""")
    st.write("**Model calls made in this browser session:**", st.session_state.get("calls", 0))

examples = json.loads((ROOT / "data" / "examples.json").read_text("utf-8"))
if "query" not in st.session_state:
    st.session_state.query = st.query_params.get("q", "")
with tab_search:
    st.write(f"**{T['examples']}:**")
    cols = st.columns(3)
    for i, e in enumerate(examples):
        if cols[i % 3].button(e["label"], key=f"ex{i}", use_container_width=True):
            st.session_state.query = e["q"]
    query = st.text_area(T["ask"], key="query", height=90, placeholder="मेरी बेटी की पढ़ाई के लिए योजना  ·  my mother is 65 and needs a pension  ·  விவசாயிகளுக்கு கடன்")

    if query.strip():
        q = query.strip()
        st.query_params["q"] = q
        new_call = mode != "bm25" and E.api_available() and not E.is_cached(S.normalize_query(q))
        if mode != "bm25" and not E.api_available() and not E.is_cached(S.normalize_query(q)):
            st.info("The Param 2 Embedding event API is offline, so this new query uses keyword search. The example queries above use stored Param 2 vectors.")
        if PERSONAL.search(q):
            st.info("ℹ️ Questions about **your own** application (payment status, instalment, KYC, registration number) can only be answered by the official portal or a helpline, for example the scheme's website or the Kisan Call Centre, **1800-180-1551** (toll-free). Below are the schemes your question is about.")
        out = S.search(q, profile, top_k=top_k, hide_ineligible=hide, mode=mode, dims=None if dims == 2048 else dims)
        if new_call and out["mode"] != "bm25-fallback":
            st.session_state.calls = st.session_state.get("calls", 0) + 1
        st.caption(("1 call to Param 2 Embedding for this search" if new_call else "0 model calls: this query's Param 2 vector was already stored")
                   + f" · method: {out['mode']} · share this search: add ?q=… to the page address")
        if out["mode"] == "bm25-fallback":
            st.caption("Search method: keyword fallback (Param 2 API unavailable for this new query).")
        if not out["confident"]:
            st.warning(T["none"])
        elif not out["results"]:
            st.warning("No schemes match these filters. Try turning off 'Hide schemes I don't qualify for'.")
        for rank, r in enumerate(out["results"] if out["confident"] else [], 1):
            s = r["scheme"]
            with st.container(border=True):
                c1, c2 = st.columns([6, 1])
                c1.subheader(f"{rank}. {s['name']}")
                if out["mode"] == "dense":
                    c2.metric("Similarity", f"{r['score']:.2f}")
                st.caption(("Source: myScheme data (CC-BY-4.0)  |  " if s.get("source") else "") + "  |  ".join([s["level"] + (f" · {s['state']}" if s["state"] != "ALL" else ""), s["category"], f"Written in: {LANGS.get(s['lang'], s['lang'])}"]))
                checks = S.eligibility_checks(s, profile)
                if checks:
                    st.markdown(f"**{T['elig']}:** " + " · ".join(("✅ " if ok else "❌ ") + label for label, ok in checks))
                if not r["eligible"]:
                    st.warning(f"{T['maynot']}: " + ", ".join(r["why_not"]))
                st.markdown(f"**{T['get']}:** {short(s['text']['benefits'])}")
                st.markdown(f"**{T['who']}:** {short(s['text']['eligibility'])}")
                if len(s['text']['benefits']) > 400 or len(s['text']['eligibility']) > 400:
                    with st.expander("Full text"):
                        st.markdown(f"**{T['get']}:**\n\n{s['text']['benefits']}\n\n**{T['who']}:**\n\n{s['text']['eligibility']}")
                st.markdown(f"**{T['docs']}:** {', '.join(s['documents'])}")
                st.info(f"🔎 **{T['why']}** ({SECTION[r['matched_section']]}):\n\n> {short(r['matched_text'], 300)}")
                st.caption(f"{T['also']}: " + " · ".join(x["name"] for x, _ in S.similar_schemes(s["id"], 3)))
                st.link_button(T["official"], s["url"])
        if out["mode"] != "bm25" and out["confident"]:
            with st.expander("Compare: what plain keyword search would show for the same words"):
                kw = S.search(q, profile, top_k=top_k, hide_ineligible=hide, mode="bm25")["results"]
                hits = [r for r in kw if r["score"] > 0]
                if not hits:
                    st.write("Keyword search finds **nothing**: your words do not appear in any scheme text (different language or script, or different words).")
                for i, r in enumerate(hits, 1):
                    st.write(f"{i}. {r['scheme']['name']}  (keyword score {r['score']:.1f})")

st.divider()
st.caption("A guide, not legal advice. Confirm amounts and eligibility on the official website before applying. Scheme text is shown exactly as written in its source language; nothing is machine-generated.")
