# Scheme Saathi: React front end

Built from `docs/BRD.md` and `docs/PRD.md`. It shows **saved** Param 2 Embedding searches (`public/data.json`, 660 questions), so it makes no model call, holds no API key and works after the event API closes.

```
npm install
npm run dev        # http://localhost:5173
npm test           # 12 tests for the eligibility, verdict and filter logic
npm run build      # static folder dist/ for GitHub Pages / Netlify / Cloudflare Pages
```

`dist/` must be served over http (not opened by double-click). 

Optional: `VITE_LIVE_APP_URL=https://… npm run build` adds an "Open the live app" link to the "we do not have that question saved" message.

## Design

Ported from the Google Stitch export `stitch_scheme_saathi_welfare_portal` (design system: royal blue / navy, warm-red calls to action, amber focus rings, Libre Baskerville + Noto Sans). Tailwind CSS 3 is installed locally and the fonts come from `@fontsource`, so the built page makes **no** CDN or third-party request. The Stitch screens were mock-ups with placeholder numbers and demo buttons; every number and state here comes from the real saved data.

The hero picture (`public/hero.jpg`, `public/hero-mobile.jpg`) is an **AI-generated illustration**, not a photograph of real people; the footer says so. The page does not imitate any government crest or branding and says on every screen that it is not a government website.

| Section | What it does |
|---|---|
| Info bar + menu | Prototype notice, English / हिन्दी switch, section links that highlight as you scroll (sideways scroll on a phone) |
| Hero | Question box with live suggestions from the saved questions, a "saved questions" menu, two quick example cards |
| Results band | Five scheme cards: rank, central/state, category, **question language → scheme language**, match score, ✅ verdict, short matching passage, "Read more". Loading skeleton, amber "not sure" banner, and "no matching scheme" panel are driven by the real data |
| Detail view (native `<dialog>`) | A modal on desktop and a full-screen page with "Back to results" on a phone: why it matched, benefits, who can apply, documents to carry (tick list), official site, WhatsApp share |
| "Do I qualify?" strip | Optional answers (state, gender, category, age, income). Stays in the page |
| Story, Examples | Why it exists + three numbers; tiles for the six example questions |
| Evidence | Pipeline, every model call, results table, limits, data credit (tabs, arrow-key navigation) |
| Footer | Team, links, "How do I…" search |

Deep link: `index.html#q=<question>&open=1` opens that question with the first scheme's details.

## Connected to the backend

`../server/app.py` (standard library only) serves this page and two JSON routes, and calls the team's own `src/search.py`:

```
cd src/web-react && npm run build    # once
cd .. && python server/app.py        # http://127.0.0.1:8000  (run from src/)
```

- `GET /api/search?q=…&state=…` runs the real pipeline (Param 2 query vector → dot product over 14,205 sections → state/central/name rules → "no match" threshold) and returns five schemes in the same shape as `data.json`.
- A question whose vector is already stored makes **0 model calls**. A new question makes **1 call** through `embed_client.embed_texts()`, the one place that talks to Param 2, and only if `.env` holds the event key. The server adds no model call of its own, and the key never reaches the browser.
- Without a key, new questions fall back to keyword search. The page says so in an amber banner and does not pretend otherwise.
- The server keeps new vectors in memory only (it does not write citizens' questions into the tracked `src/cache/`), caps a question at 400 characters, allows 20 searches a minute per address, and listens on 127.0.0.1 unless started with `--host`.
- Hosted as plain files (Netlify, GitHub Pages) there is no server: `/api/health` fails and the page shows the 660 saved questions only (and, for a question that is not saved, the saved ones sharing the most words).
- `npm run dev` proxies `/api` to port 8000, so run the server in a second terminal.

## Languages

The language menu lists only the languages whose page text really changes: **English plus 10 languages:** Hindi, Marathi, Bengali, Tamil, Telugu, Kannada, Malayalam, Gujarati, Punjabi, Odia (`src/translations/`). Translated: the header, search box, results, "Do I qualify?" form, scheme detail, WhatsApp text and footer links. **Still English in every language:** the "why it exists" story, the examples band, and the Evidence section for the jury (it describes model calls, so it stays exactly as written).

The other 12 scheduled languages (Assamese, Bodo, Dogri, Kashmiri, Konkani, Maithili, Manipuri, Nepali, Sanskrit, Santali, Sindhi, Urdu) are not in the menu because their page text is not translated yet. Wrong text about benefits can mislead people, so we did not fill them in with guesses. You can still type a question in any of them: Param 2 Embedding reads it.

How the text was made, for the README model-call rule: the translations are fixed strings in the source, written at build time with an AI coding assistant. **No model translates anything while the product runs**, and the only model call is still Param 2 Embedding. **No native speaker has reviewed these 10 drafts yet.** Each translated page says so in its own language and tells the person to confirm on the official website. `TRANSLATION_REVIEW.md` (English next to each language, one row per string) is made for reviewers; regenerate it with `node scripts/review.mjs`. `npm test` checks that every language has all keys, keeps the `{n}` `{a}` `{b}` `{x}` placeholders, and is written in its own script. It cannot check that the meaning is right.

## Production notes

- Static build, about 206 kB JS (65 kB gzip) and 37 kB CSS, plus the bundled font files. No third-party requests.
- Content-Security-Policy meta tag is added to the production build only (`vite.config.js`).
- Accessibility: skip link, landmarks, labelled fields, 44 px tap targets, visible amber focus ring, keyboard-operable dialog (Esc closes, focus moves to the title), `prefers-reduced-motion` respected. Not audited with a screen reader yet.
- Fonts: Latin and Devanagari are bundled. Other Indian scripts (Kannada, Tamil, Punjabi…) use the device's own font.
- Error boundary with a bilingual reload message; load and error states for the data file.
- `npm test`: 12 tests (eligibility rules, verdicts, filtering, script detection, share text).

## Who it is built for (from the PRD)

| User | What the page does for them |
|---|---|
| **Meena**, widow, Hindi speaker | Plain words, "You seem to qualify", what to carry with tick boxes, one next step, WhatsApp share |
| **Ravi**, farmer, cheap phone | Phone layout, big tap targets, his state chosen for farmer-call questions |
| **Sunita**, CSC operator | Verdict on every card, answers kept while she tries other questions, print-friendly results |
| **Jury** | Evidence section: pipeline, every model call, results, limits |

## Data

`public/data.json` comes from `scripts/build_data.py` (`python scripts/build_data.py`; it reads the repo's own cache, needs no key and makes no model call). Re-run it after the index changes.

## Limits

- A question that is not saved cannot be answered here: that needs the live app.
- Hindi covers the main flow; the Evidence section is mostly English.
- Eligibility uses fields parsed automatically from myScheme, so hiding can be switched off.
