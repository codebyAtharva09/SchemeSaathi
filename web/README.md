# Scheme Saathi web page

A standalone front end. It shows **saved** Param 2 Embedding searches, so it makes no model call, holds no API key and keeps working after the event API closes.

- `index.html` is the whole page (HTML, CSS and JS, no build step, no libraries).
- `data.js` / `data.json` hold 259 saved questions with their top 5 schemes. Made by `build_data.py`.
- Open `index.html` by double-click, or host the folder anywhere static (GitHub Pages, Netlify drop, Cloudflare Pages).

## Rebuild the data

```
python build_data.py     # reads src/cache and evaluation/; writes data.js and data.json
```

It calls `search.search()` only for questions whose vectors are already in `src/cache/embeddings_cache.json`, so it needs no key. Display-only tidy of the dataset text (HTML codes, markdown stars): wording is unchanged.

## What the page does

- Pick a saved question (examples, real Kisan Call Centre questions, held-out, catalogue, dev) or type to filter them.
- Each result: scheme name, central/state, match score, **why it matched** (the matched section of the scheme's own text), benefits, eligibility text, documents, official link.
- Sidebar: state, gender, age, income, category. Ticks ✅/❌ for each rule the person answered, hides schemes they don't qualify for (switch off to see them).
- English / Hindi interface (fixed strings, no translation model), large-text switch, works on phones.
- A question with no confident match is shown dimmed with a warning, as in the app.

## Limits

- It cannot answer a **new** question: that needs the live app, which embeds the text with the Param 2 API.
- Rules are the dataset's automatically parsed fields, so a filter can hide a scheme you qualify for.
- The “Development set” questions were used to choose settings, so their results are optimistic (the page says so).
