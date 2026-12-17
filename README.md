# Scheme Saathi — find government schemes by describing your life, in your language

**Team Regnum Carya · BharatGen Embeddathon 2026 (Techfest, IIT Bombay) · Sample problem: Government schemes finder**

A citizen describes their situation in their own words and language: *"my husband passed away last year and I am 45"*, *"मछली पालन के लिए तालाब बनाने में सब्सिडी"*, *"ಮಹಿಳೆಯರಿಗೆ ಮಾಸಿಕ ಹಣಕಾಸು ನೆರವು"*. Scheme Saathi shows the government schemes that fit, **even when the scheme's own text is written in a different Indian language**, with what you get, who can apply, the documents to carry, a link to the official site, and, if you tell it your age, state or income, *why you may not qualify*.

The only AI model inside is **Param 2 Embedding**. Nothing is generated: every sentence on screen is the scheme's own text.

## Who it is for
People who need welfare schemes most and are least able to find them: farmers, widows, elderly people, women heads of households, street vendors, artisans, daily-wage workers, students from poor families. They rarely know scheme names, and the official text is often in a language they don't read. It is also for the people who help them: CSC operators, ASHA and anganwadi workers, NGO volunteers.

## Results (held-out queries, never used to tune anything, searched against all 4,714 schemes)

![Right scheme ranked first: keyword search vs Scheme Saathi](extra/results_chart.png)

| Method | Right scheme first | Right scheme in top 3 | MRR | Cross-language: right first |
|---|---|---|---|---|
| Keyword search (BM25, no model) | 33% | 35% | 0.36 | 6% |
| Param 2 Embedding alone | 55% | 70% | 0.65 | 59% |
| **Scheme Saathi (Param 2 + state/central rule)** | **75%** | **90%** | **0.83** | **82%** |

40 held-out queries describing situations, not scheme names, in 12 languages and 2 romanised scripts; 17 are cross-lingual (for example a Punjabi question answered by an English scheme, or a Kannada question answered by Marathi, Tamil and Bengali schemes). Each query is scored against **4,714 schemes**, and only the exact scheme (or the same scheme run by a state, listed in `evaluation/equivalents.json`) counts as right, even when another listed scheme would also help. The "no matching scheme" guard refused **8/8** held-out off-topic queries and **0/40** real ones. Full results, every query's output and every miss: [evaluation/results.md](evaluation/results.md).

**Languages tested:** English, Hindi, Hinglish (Roman script), Marathi, Gujarati, Bengali (and romanised Bengali), Tamil, Telugu (and romanised Telugu), Kannada, Malayalam, Punjabi, Odia.

## How it works
1. **Data: 4,714 central and state schemes from 36 states and UTs.**
   - 4,652 come from a public dataset of myScheme.gov.in records ([smartduketech/indian-government-schemes-2025](https://huggingface.co/datasets/smartduketech/indian-government-schemes-2025), CC-BY-4.0), cleaned by `src/prepare_dataset.py` (plain text cleaning, no model). Its parsed eligibility fields (age, gender, caste, income, state) feed our eligibility check.
   - 62 we wrote ourselves (`src/data/schemes.json`). Each of their 14 state schemes is stored **only in its own state's language** (Tamil Nadu in Tamil, Karnataka in Kannada, West Bengal in Bengali, Maharashtra in Marathi, Kerala in Malayalam…), as many official state documents are. Where the dataset had the same scheme, we kept ours and dropped the duplicate (41 rows).
2. **Index.** Each scheme is split into three sections (about, who can apply, what you get), the scheme name is put in front of each, and the 14,142 sections are embedded once **without an instruction**, as the model card says for documents, and stored as 1,024 numbers each (our test showed 1,024 scores the same as 2,048, at half the memory).
3. **Query.** The user's text is embedded **with a task instruction**, `Retrieve government welfare schemes that match the citizen's described need`, and compared with every section by dot product. A scheme scores by its best section, and that section is shown as "why it matched".
4. **State/central rule.** Without knowing where you live, a central scheme (open to everyone) gets a small bonus (+0.04 similarity). If your question or the sidebar names a state ("Gujarat", "तमिलनाडु", "ಕರ್ನಾಟಕ"…, matched by a plain list of names in several scripts), that state's schemes get +0.02 and other states' −0.02. The three numbers were chosen on the dev queries only.
5. **"No matching scheme".** If even the best match is below a similarity threshold, the app says so instead of showing an unrelated scheme.
6. **Eligibility.** Optional state, gender, age, income and social category are checked against rules stored with each scheme (plain Python). Schemes you clearly don't qualify for are hidden, or flagged with the reason. A missing answer never hides a scheme.
7. **After the event API closes.** All example and test queries are stored as vectors in `src/cache/`, so the demo and the evaluation run without the API. A new query typed after the API closes falls back to keyword search, and the app says so on screen.

## Every model call this product makes

All calls are `POST https://api-3cf4b59f.bharatgen.com/v1/embeddings` with `"model": "param2-embedding"`, made **only** from `embed_texts()` in [src/embed_client.py](src/embed_client.py).

| # | Called from | Text embedded | `instruction` field | When |
|---|---|---|---|---|
| 1 | `search.build_index()`, run by `src/build_index.py` | 14,142 scheme sections (4,714 schemes × 3) | none | once |
| 2 | `search.rank()`, used by `src/app.py` | the user's query | `Retrieve government welfare schemes that match the citizen's described need` | once per new query, then cached |
| 3 | `src/build_index.py` | 6 example queries, 84 test queries, 18 off-topic queries | ours; for the test queries also the model card's generic one and none (instruction comparison) | once |

**No LLM, no other embedding model, no re-ranker** (the gateway's `/v1/rerank` and `/v1/score` are not used), and no translation, speech or OCR model.

Not model calls, all plain Python in [src/search.py](src/search.py): dot products (NumPy), cutting vectors to 1024/512/256 numbers, BM25 keyword scoring (the baseline and the offline fallback), rank fusion (tested, not used by default), the eligibility rules, the similarity threshold, and "similar schemes" from stored vectors.

## Run it
```
pip install -r requirements.txt
copy .env.example .env          # set EMBED_API_URL and BHARATGEN_API_KEY
cd src
python prepare_dataset.py       # only if you re-download data/raw/Schemes.csv (already done: data/myscheme.json)
python build_index.py           # embeds schemes and test queries (needs the API; vectors are already in src/cache/)
python evaluate.py              # writes evaluation/results.md and results.json
streamlit run app.py            # opens the app in the browser
```
The repository includes the stored vectors in `src/cache/` (numbers only, no key), so `evaluate.py` and the app's example queries work without an API key.

## Evaluation
Folder [evaluation/](evaluation/):
- `queries.json`: 44 **dev** queries in 9 languages, written first, used to pick the instruction and the threshold.
- `heldout_queries.json`: 40 **held-out** queries, written afterwards, harder (situations, not scheme names), 12 languages plus romanised Bengali and Telugu, and 18 new schemes added as close distractors (widow vs old-age pension, PMAY urban vs rural, Kerala's KASP vs Ayushman Bharat). Never used to choose anything.
- `out_of_scope.json`, `heldout_out_of_scope.json`: off-topic queries ("IPL score", "petrol price today") that should get "no matching scheme".
- `results.md`: all tables. `results.json`: the top 3 schemes the product returned for every query.

What we found:
- **Scale changes everything.** On our first 62 schemes, Param 2 put the right scheme first 93% of the time. Among 4,714 schemes it is 55%, because hundreds of state schemes look alike (a widow-pension question now finds widow pensions from several states first). Param 2 still beats keyword search by a wide margin, and by far more across languages (59% vs 6%).
- **Knowing *where* fixes most of it.** A simple rule (prefer central schemes unless a state is named; prefer the named state) lifts held-out first-place hits from 55% to 75% and top-3 from 70% to 90%.
- **The task instruction helps on dev, not clearly on held-out:** with the state rule, our instruction scores 86% vs 73% without one on dev, but 75% vs 78% on held-out. We keep it because the model card recommends a query instruction and it wins on dev, where we chose it; held-out says the gain is not reliable.
- **Smaller vectors cost accuracy at this scale:** 1,024 numbers give 75% first-place hits, 512 give 70%, 256 give 68%.
- **Mixing in keyword search does not help** first place (55% both) because keyword scores are near zero across scripts. It is kept only as the fallback when the API is unavailable.
- **Misses** are listed in `evaluation/results.md`. The biggest: romanised Bengali ("Bengal e meyeder porashonar jonno taka") and a Marathi construction worker asking how to register, where several state welfare-board schemes outrank e-Shram.

## Limitations (honest)
- The dataset's eligibility fields were parsed automatically by its authors, so a filter can occasionally hide a scheme you qualify for; the app says why it hid something and lets you turn hiding off.
- Dataset texts are in English; only our 62 hand-written entries are in regional languages.
- Scheme summaries were written by our team from public government information and link to official sites. Amounts change: always check the official site.
- Both query sets were written by our team. Held-out queries were written after the settings were fixed, but they are still not real users' words. Several languages have 1–2 queries.
- Eligibility rules cover only state, gender, age, income and social category; the rest is shown as text.
- No personal data is stored or sent anywhere except the query text to the embedding API.

## Credits
Param 2 Embedding by BharatGen ([model card](https://huggingface.co/bharatgenai/Param2-Embedding-1.4B)). Scheme records: [Indian Government Schemes 2025](https://huggingface.co/datasets/smartduketech/indian-government-schemes-2025) by SmartDuke Technologies, CC-BY-4.0, built from myScheme.gov.in (National e-Governance Division). Our 62 hand-written entries link to their official portals. Libraries: Streamlit, NumPy, httpx, python-dotenv.
