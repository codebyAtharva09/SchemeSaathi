# Scheme Saathi — find government schemes by describing your life, in your language

**Live demo:** https://codebyatharva09.github.io/SchemeSaathi/ (works in any browser, no install, no key; **type any question in any language and it is searched live with Param 2**. The free server may take 30–60 s to wake on the first question) · **Slides:** [extra/Team_Regnum_Carya_SchemeSaathi_deck.pptx](extra/Team_Regnum_Carya_SchemeSaathi_deck.pptx)

[![tests](https://github.com/codebyAtharva09/SchemeSaathi/actions/workflows/tests.yml/badge.svg)](https://github.com/codebyAtharva09/SchemeSaathi/actions/workflows/tests.yml) — 12 backend tests and 55 front-end tests run on a fresh checkout on every push, so the repo works as cloned.

**Team Regnum Carya · BharatGen Embeddathon 2026 (Techfest, IIT Bombay) · Sample problem: Government schemes finder**

### For judges: the four criteria in 60 seconds
| Criterion | Evidence you can check |
|---|---|
| **Useful, serves India** | 4,735 central and state schemes (essentially the whole myScheme catalogue); questions in 12 Indian languages; 106,066 of 1,000,000 public Kisan Call Centre calls are about schemes |
| **Works end to end** | [Live demo](https://codebyatharva09.github.io/SchemeSaathi/) with no install or key: **type any question and it is searched live with Param 2** (search server hosted on Render from this repo's `Dockerfile`; the key stays on the server); also the Streamlit app and `src/server/app.py` locally; 67 automated tests; audit log of every model call |
| **Quality of results** | Right scheme in the top 5: **94.6% on 239 real Kisan Call Centre questions from a random draw of 400, labelled and locked before a single run** (keyword search 81%; [details](evaluation/kcc_v2/RESULTS_V2.md)), 95% on held-out questions (38%), 100% across languages (12%), 79% on schemes drawn at random from the catalogue (32%), all with 95% confidence intervals ([results](evaluation/results.md)) |
| **Clearly explained** | Every model call listed below, every test question and output in `evaluation/`, every miss and limit published |

**Slides (interactive, open in PowerPoint):** [extra/Team_Regnum_Carya_SchemeSaathi_deck.pptx](extra/Team_Regnum_Carya_SchemeSaathi_deck.pptx) · **Results:** [evaluation/results.md](evaluation/results.md) · **Real-farmer test:** [evaluation/kcc/](evaluation/kcc/)

A citizen describes their situation in their own words and language: *"my husband passed away last year and I am 45"*, *"मछली पालन के लिए तालाब बनाने में सब्सिडी"*, *"ಮಹಿಳೆಯರಿಗೆ ಮಾಸಿಕ ಹಣಕಾಸು ನೆರವು"*. Scheme Saathi shows the government schemes that fit, **even when the scheme's own text is written in a different Indian language**, with what you get, who can apply, the documents to carry, a link to the official site, and, if you tell it your age, state or income, *why you may not qualify*.

The only AI model inside is **Param 2 Embedding**. Nothing is generated: every sentence on screen is the scheme's own text.

## What it looks like
Screens from the [live demo](https://codebyatharva09.github.io/SchemeSaathi/).

| Home: tell us what is happening in your life | A widow's question → widow pension first, out of 4,735 schemes |
|---|---|
| ![Home](extra/screen_home.jpg) | ![Widow pension results](extra/screen_widow_results.jpg) |
| **A Kannada question → Gruha Lakshmi (Kannada) first, plus schemes written in English, Marathi and Tamil** | **"Do I qualify?": optional answers, checked in the browser, nothing sent** |
| ![Kannada results](extra/screen_kannada_results.jpg) | ![Do I qualify](extra/screen_do_i_qualify.jpg) |

**Evidence section for the jury** (pipeline, every model call, results, limits):

![Evidence](extra/screen_evidence.jpg)

## Who it is for
People who need welfare schemes most and are least able to find them: farmers, widows, elderly people, women heads of households, street vendors, artisans, daily-wage workers, students from poor families. They rarely know scheme names, and the official text is often in a language they don't read. It is also for the people who help them: CSC operators, ASHA and anganwadi workers, NGO volunteers.

## Results: three test sets never used to tune anything, each question searched against all 4,735 schemes

![Right scheme ranked first: keyword search vs Scheme Saathi](extra/results_chart.png)

| Test set | Keyword search (BM25): right first / in top 5 | **Scheme Saathi: right first / in top 5** |
|---|---|---|
| **Real farmers:** 44 specific scheme questions from India's Kisan Call Centre logs ("subsidy on sprinkler", "KALIA scheme"), searched with the caller's state | 50% / 64% | **73% / 89%** |
| **Real farmers, common:** 84 more KCC questions that name a well-known scheme ("kisan credit card", "PMFBY") | 61% / 83% | **88% / 95%** |
| **Held-out:** 40 situations ("my husband passed away last year and I am 45…") in 12 languages and 2 romanised scripts | 32% / 38% | **80% / 95%** |
| **Catalogue:** 47 schemes drawn at random from the catalogue, one question each, mostly in Indian languages | 26% / 32% | **60% / 79%** |
| Cross-language questions only (held-out) | 6% / 12% | **82% / 100%** |
| **Real farmers, large random test (added after the freeze):** 239 answerable questions from a random draw of 400 KCC questions, labels locked before one run | 65% / 81% | **82% / 95%** |

**Is the gain real?** Paired bootstrap, 95% intervals, 2,000 resamples of the questions. Every interval stays above zero:

| Test set | Gain over keyword search: right first | Right in top 5 |
|---|---|---|
| Real farmers, specific (44) | +23 pts (+7 to +41) | +25 pts (+14 to +39) |
| Real farmers, scheme named (84) | +27 pts (+15 to +38) | +12 pts (+5 to +20) |
| Held-out situations (40) | +48 pts (+28 to +65) | +57 pts (+40 to +72) |
| Random catalogue schemes (47) | +34 pts (+19 to +49) | +47 pts (+32 to +62) |

- **Real questions.** Farmers call the Kisan Call Centre about government schemes all the time: 106,066 of 1,000,000 logged calls in the public KCC data. From a random sample we kept 148 specific questions. 128 have an answering scheme in our catalogue and are scored above; the 20 without one are listed as a data gap. Method and caveats: [evaluation/kcc/README.md](evaluation/kcc/README.md).
- **Larger random test (added after the build was frozen).** 400 more Kisan Call Centre questions drawn at random, labelled and locked (SHA-256 in [the plan](evaluation/BENCHMARK_V2_PLAN.md)) before one run of the unchanged system. Of the 400, 239 have an answering scheme. On those, Scheme Saathi gets **81.6% right first / 94.6% in the top 5** and keyword search gets 65.3% / 81.2%. Gain in the top 1: +16.3 points (+10.4 to +22.2). On the 75 harder questions it gets 54.7% / 86.7% and keyword search gets 38.7% / 57.3%. Labels were drafted with an AI assistant and a human check is pending. Caveats: [evaluation/kcc_v2/RESULTS_V2.md](evaluation/kcc_v2/RESULTS_V2.md).
- **Strict scoring.** Only the scheme(s) we labelled count, even when another listed scheme would also help.
- **"No matching scheme" guard.** It refused **8/8** held-out off-topic queries and **0/40** real ones.
- **Full results.** Tables, every question's top 3 and every miss: [evaluation/results.md](evaluation/results.md).

**Languages tested:** English, Hindi, Hinglish (Roman script), Marathi, Gujarati, Bengali (and romanised Bengali), Tamil (and romanised Tamil), Telugu (and romanised Telugu), Kannada, Malayalam, Punjabi, Odia.

## How it works
1. **Data: 4,735 central and state schemes from 36 states and UTs.**
   - 4,673 come from a public dataset of myScheme.gov.in records ([smartduketech/indian-government-schemes-2025](https://huggingface.co/datasets/smartduketech/indian-government-schemes-2025), CC-BY-4.0), cleaned by `src/prepare_dataset.py` (plain text cleaning, no model). Its parsed eligibility fields (age, gender, caste, income, state) feed our eligibility check.
   - 62 we wrote ourselves (`src/data/schemes.json`). Each of their 14 state schemes is stored **only in its own state's language** (Tamil Nadu in Tamil, Karnataka in Kannada, West Bengal in Bengali, Maharashtra in Marathi, Kerala in Malayalam…), as many official state documents are. Where the dataset had the same scheme, we kept ours and dropped the duplicate (49 rows).
   - 29 more schemes come from the newer [Indian Government Schemes Data – September 2026](https://www.kaggle.com/datasets/suyashbaoney/indian-government-schemes-data-september-2026) (Kaggle, Apache-2.0): the ones the first dataset lacked. Adding them re-embedded only their 87 sections (`update_index.py`), not all 14,205.
2. **Index.** Each scheme is split into three sections (about, who can apply, what you get), the scheme name is put in front of each, and the 14,205 sections are embedded once **without an instruction**, as the model card says for documents, and stored at the full 2,048 numbers each (half-size vectors lost accuracy at this scale).
3. **Query.** The user's text is embedded **with a task instruction**, `Retrieve government welfare schemes that match the citizen's described need`, and compared with every section by dot product. A scheme scores by its best section, and that section is shown as "why it matched".
4. **State/central rule.** If no state is known, a central scheme (open to everyone) gets a small bonus (+0.06 similarity). If your question or the sidebar names a state ("Gujarat", "तमिलनाडु", "ಕರ್ನಾಟಕ"…, matched by a plain list of names in several scripts), that state's schemes get +0.02, so they compete equally with central ones. Both numbers were chosen by a grid search on the dev queries only.
5. **"No matching scheme".** If even the best match is below a similarity threshold, the app says so instead of showing an unrelated scheme.
6. **Eligibility.** Optional state, gender, age, income and social category are checked against rules stored with each scheme (plain Python). Schemes you clearly don't qualify for are hidden, or flagged with the reason. A missing answer never hides a scheme.
7. **After the event API closes.** All example and test queries are stored as vectors in `src/cache/`, so the demo and the evaluation run without the API. A new query typed after the API closes falls back to keyword search, and the app says so on screen.

## Every model call this product makes

All calls are `POST https://api-3cf4b59f.bharatgen.com/v1/embeddings` with `"model": "param2-embedding"`, made **only** from `embed_texts()` in [src/embed_client.py](src/embed_client.py).

| # | Called from | Text embedded | `instruction` field | When |
|---|---|---|---|---|
| 1 | `search.build_index()`, run by `src/build_index.py` | 14,205 scheme sections (4,735 schemes × 3) | none | once |
| 2 | `search.rank()`, used by `src/app.py` | the user's query | `Retrieve government welfare schemes that match the citizen's described need` | once per new query, then cached |
| 3 | `src/build_index.py` | 6 example queries, 279 test queries (incl. 148 Kisan Call Centre questions), 18 off-topic queries | ours; for the test queries also the model card's generic one and none (instruction comparison) | once |

| 4 | `src/update_index.py` (manual or the refresh workflow) | only new or changed scheme sections | none | when the data changes |

**Audit log:** every call is also appended to `src/cache/model_calls.jsonl` (time, endpoint, model, number of texts, query or document, tokens; never the question text), so the list above can be checked against what actually ran.

**No LLM, no other embedding model, no re-ranker** (the gateway's `/v1/rerank` and `/v1/score` are not used), and no translation, speech or OCR model.

Not model calls, all plain Python in [src/search.py](src/search.py): dot products (NumPy), cutting vectors to 1024/512/256 numbers, BM25 keyword scoring (the baseline and the offline fallback), rank fusion (tested, not used by default), the eligibility rules, the similarity threshold, and "similar schemes" from stored vectors.

## Run it
```
pip install -r requirements.txt
copy .env.example .env          # set EMBED_API_URL and BHARATGEN_API_KEY
cd src
python prepare_dataset.py       # only if you re-download data/raw/Schemes.csv (already done: data/myscheme.json)
python build_index.py           # embeds schemes and test queries (needs the API; vectors are already in src/cache/)
python update_index.py          # after new data: re-embeds only new or changed schemes
cd .. && python -m pytest -q tests   # 12 offline tests: search, rules, eligibility, guard, fallback, labels
python evaluate.py              # writes evaluation/results.md and results.json
streamlit run app.py            # opens the app in the browser
```
The repository includes the stored vectors in `src/cache/` (numbers only, no key), so `evaluate.py` and the app's example queries work without an API key.

## Two front ends, one search backend
Both live in `src/` and call the same `src/search.py`.
- **React web page** (`src/web-react/`, designed in Google Stitch): **live demo at https://codebyatharva09.github.io/SchemeSaathi/**. Built and published by `.github/workflows/pages.yml`. **Any typed question is searched live:** the page sends it to our search server on Render (`src/server/app.py`, built from the `Dockerfile`, address set by the repo variable `API_BASE`), which holds the API key and makes the Param 2 call; a ping every 10 minutes (`.github/workflows/keep-awake.yml`) keeps the free server awake. The page also holds 660 saved Param 2 searches (examples, the held-out and catalogue questions, and 528 real Kisan Call Centre questions); if no saved question contains what you type, it suggests the saved questions that share the most words, which open instantly, need no server and keep working after the event API closes. Page text in English and 10 Indian languages (Hindi, Marathi, Bengali, Tamil, Telugu, Kannada, Malayalam, Gujarati, Punjabi, Odia; fixed drafts written while building, not yet checked by native speakers, and no model translates anything at run time), a "Do I qualify?" strip (state, gender, category, age, income), a detail view with documents to carry and a WhatsApp share, and an "Evidence" section with every model call, results and limits. If the server is asleep or down, the page falls back to the saved searches.
- **Live search** with the Param 2 API: the **Streamlit app** (`cd src && streamlit run app.py`), or the React page served by `src/server/app.py` (standard library only): `cd src/web-react && npm install && npm run build`, then `python src/server/app.py` and open http://127.0.0.1:8000. The server adds **no model call of its own**, never sends the API key to the browser, keeps new questions out of the stored cache, and limits each address to 20 searches a minute.
- `src/web-react/scripts/build_data.py` creates the saved-search data for the React page (no key, no model call). 55 front-end tests (eligibility, verdicts, filters, script detection, translations) run with `npm test` inside `src/web-react/`.

## Evaluation
Folder [evaluation/](evaluation/):
- `queries.json`: 44 **dev** queries in 9 languages, written first, used to pick the instruction, the vector size, the rule weights and the threshold.
- `heldout_queries.json`: 40 **held-out** queries, written afterwards, harder (situations, not scheme names), 12 languages plus romanised Bengali and Telugu, and 18 new schemes added as close distractors (widow vs old-age pension, PMAY urban vs rural, Kerala's KASP vs Ayushman Bharat). Never used to choose anything.
- `catalogue_queries.json`: 47 queries for 47 schemes drawn at random from the dataset, written after the settings were fixed.
- `kcc/`: 148 **real farmer questions** about schemes from Kisan Call Centre logs, how they were sampled, judged and scored ([kcc/README.md](evaluation/kcc/README.md)).
- `equivalents.json`: the same scheme as run by a state, or in a newer phase, which also counts as correct.
- `out_of_scope.json`, `heldout_out_of_scope.json`: off-topic queries ("IPL score", "petrol price today") that should get "no matching scheme".
- `results.md`: all tables. `results.json`: the top 3 schemes the product returned for every query.

What we found:
- **Scale is the real test.** On our first 62 schemes, Param 2 put the right scheme first 93% of the time. Among 4,735 it is 55%, because hundreds of state schemes look alike (a widow-pension question now finds widow pensions from several states). Param 2 still beats keyword search by far, and most across languages: in the top 5, 76% vs 12% for held-out cross-lingual queries.
- **Knowing *where* fixes most of it.** The state/central rule lifts held-out first-place hits from 55% to 80% and top-5 hits from 75% to 95%. On the random catalogue set, where most answers are state schemes and the question names the state, it helps less (57% → 60%).
- **Full-size vectors win at this scale:** first-place hits are 80% at 2,048 numbers, 75% at 1,024, 72% at 512 and 70% at 256 (held-out). The cost is 55 MB in memory.
- **Our query instruction helps on dev** (93% vs 70% without one), **and ties on held-out** (80% both). We keep it because the model card recommends a query instruction.
- **Mixing in keyword search hurts** (held-out 80% → 55% first-place hits; catalogue 60% → 32%), because keyword scores are near zero across scripts. It is used only as the fallback when the API is unavailable.
- **Named schemes must win.** Real callers often name the scheme ("Kisan Maan-Dhan") and Param 2 sometimes put a similar one (PM-KISAN) first. A plain name-matching rule (+0.05 when the question names a scheme, `search.named_schemes`) fixed this: KCC first-place hits 64% → 73% and 70% → 88%. It was written after reading the KCC questions, so those two rows are partly tuned; on the other test sets it leaves first-place and top-5 results unchanged (held-out top-3 moves from 93% to 90%).
- **CAPITALS break the model.** Helpline logs are often written in CAPITALS ("ASKED ABOUT TO SUBSIDY OF POWER TILLER"), which returned unrelated schemes. A plain rule now lower-cases text that is mostly capitals before searching (`search.normalize_query`).
- **Hardest cases** (all in `evaluation/results.md`): romanised Indian-language text, a Goa ST student's fee scholarship (dozens of near-identical ST scholarships), and a Marathi construction worker asking how to register, where state welfare-board schemes outrank e-Shram.

## Viability and scalability

**Is it viable?** It needs no GPU and no LLM: one embedding call per new question, then plain NumPy. A phone-sized request path, a 58 MB index, and an offline mode that keeps working when the API is down.

| Question | Measured answer |
|---|---|
| Cost to embed the whole catalogue | about 1.7 million tokens ≈ **173 credits** at the event rate (0.10 credits per 1,000 tokens), once |
| Cost of one new scheme | 3 sections ≈ **0.1 credit**; `update_index.py` embeds only new or changed sections (29 schemes → 87 sections, 14,118 reused) |
| Cost of one search | 1 embedding call (≈25 tokens ≈ 0.0025 credit, measured), cached afterwards |
| Search speed on a laptop CPU | dot product over 14,205 sections: **2 ms**; whole ranking with rules: about **80 ms** |
| Memory | 58 MB index at 2,048 numbers (float16); 7 MB at 256 numbers, which loses accuracy (70% vs 80% right-first on held-out) |
| Without the API | stored vectors keep example and test questions working; new questions fall back to keyword search and the app says so |

**Does it scale?** Brute-force search grows linearly: 10× more schemes (47,000) would mean about 20 ms for the dot product and 580 MB of vectors, still fine for one server. Beyond that, the same stored vectors can go into an approximate-nearest-neighbour index (HNSW) with no change to the model or the data. Truncating to 1,024 numbers halves memory for a small accuracy cost (75% vs 80%, measured).

**What is not yet production-ready (honest):** the refresh workflow runs manually and needs a live API key, the app is a single Streamlit process, and eligibility fields come from a third-party dataset. The path to launch (WhatsApp/IVR access, helpline and CSC-operator mode, nightly refresh) is under "Next" in the slides.

## Keeping the data fresh (no retraining, no LLM)
A new scheme becomes searchable by embedding its three sections with Param 2 and adding the vectors. `src/update_index.py` compares a SHA-1 fingerprint of every section with the stored index, sends **only new or changed sections** to Param 2, drops removed schemes, and keeps the previous index for rollback. One new scheme costs 3 API calls, not 14,000. `.github/workflows/refresh-schemes.yml` chains the steps (fetch the latest data → clean → compare and embed → publish). It runs manually for now, one line turns it into a nightly job, and it needs a live API key as a repository secret.

## Limitations (honest)
- The dataset's eligibility fields were parsed automatically by its authors, so a filter can occasionally hide a scheme you qualify for; the app says why it hid something and lets you turn hiding off.
- Dataset texts are in English; only our 62 hand-written entries are in regional languages.
- Scheme summaries were written by our team from public government information and link to official sites. Amounts change: always check the official site.
- Both query sets were written by our team. Held-out queries were written after the settings were fixed, but they are still not real users' words. Several languages have 1–2 queries.
- Eligibility rules cover only state, gender, age, income and social category; the rest is shown as text.
- No personal data is stored or sent anywhere except the query text to the embedding API.

## Credits
Param 2 Embedding by BharatGen ([model card](https://huggingface.co/bharatgenai/Param2-Embedding-1.4B)). Scheme records: [Indian Government Schemes Data – September 2026](https://www.kaggle.com/datasets/suyashbaoney/indian-government-schemes-data-september-2026) by Suyash Baoney, Apache-2.0 (29 schemes); [Indian Government Schemes 2025](https://huggingface.co/datasets/smartduketech/indian-government-schemes-2025) by SmartDuke Technologies, CC-BY-4.0, built from myScheme.gov.in (National e-Governance Division). Our 62 hand-written entries link to their official portals. Libraries: Streamlit, NumPy, httpx, python-dotenv.
