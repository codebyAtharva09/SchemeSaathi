Corpus: 4714 schemes (14 of our hand-written state schemes are stored only in their own language), 14142 chunks (62 written by us, 4652 from the public myScheme dataset). A query counts as right only if the exact scheme comes first, or the same scheme as run by a state or in a newer phase (`equivalents.json`). Queries: 44 dev + 40 held-out in 14 languages/scripts, plus 10 + 8 off-topic queries.

### 1. Keyword search vs Param 2 Embedding

| Method / query set | Queries | Hit@1 | Hit@3 | Recall@5 | MRR |
|---|---|---|---|---|---|
| BM25 keywords (no model) — held-out, all | 40 | 0.33 | 0.35 | 0.30 | 0.36 |
| BM25 keywords (no model) — held-out, cross-lingual only | 17 | 0.06 | 0.12 | 0.12 | 0.13 |
| Param 2 Embedding alone — held-out, all | 40 | 0.55 | 0.70 | 0.65 | 0.65 |
| Param 2 Embedding alone — held-out, cross-lingual only | 17 | 0.59 | 0.76 | 0.72 | 0.70 |
| **Scheme Saathi: Param 2 + state/central rule** — held-out, all | 40 | 0.75 | 0.90 | 0.88 | 0.83 |
| **Scheme Saathi: Param 2 + state/central rule** — held-out, cross-lingual only | 17 | 0.82 | 0.94 | 0.92 | 0.89 |
| Hybrid Param 2 + BM25 — held-out, all | 40 | 0.55 | 0.72 | 0.69 | 0.65 |
| Hybrid Param 2 + BM25 — held-out, cross-lingual only | 17 | 0.59 | 0.88 | 0.89 | 0.73 |
| BM25 keywords (no model) — dev, all | 44 | 0.27 | 0.36 | 0.33 | 0.34 |
| BM25 keywords (no model) — dev, cross-lingual only | 27 | 0.04 | 0.07 | 0.07 | 0.10 |
| Param 2 Embedding alone — dev, all | 44 | 0.66 | 0.91 | 0.84 | 0.78 |
| Param 2 Embedding alone — dev, cross-lingual only | 27 | 0.67 | 0.93 | 0.89 | 0.79 |
| **Scheme Saathi: Param 2 + state/central rule** — dev, all | 44 | 0.86 | 0.98 | 0.93 | 0.91 |
| **Scheme Saathi: Param 2 + state/central rule** — dev, cross-lingual only | 27 | 0.81 | 1.00 | 0.97 | 0.90 |
| Hybrid Param 2 + BM25 — dev, all | 44 | 0.61 | 0.77 | 0.77 | 0.71 |
| Hybrid Param 2 + BM25 — dev, cross-lingual only | 27 | 0.56 | 0.74 | 0.76 | 0.66 |

The state/central rule (plain Python, `search.apply_priors`): a central scheme gets +0.04 because it applies to everyone; if the query or the sidebar names a state, that state's schemes get +0.02 and other states' schemes −0.02. The three numbers were picked by a grid search on the **dev** queries only; held-out was scored once afterwards. Caveat: most correct answers in our test sets are central schemes, so this rule suits our labels; a state scheme that fits as well as a central one now ranks just below it.

### 2. Scheme Saathi by query language (dev + held-out)

| Query language | Queries | Hit@1 | Hit@3 | Recall@5 | MRR |
|---|---|---|---|---|---|
| bn | 4 | 0.50 | 1.00 | 0.92 | 0.75 |
| bn-roman | 1 | 0.00 | 0.00 | 0.00 | 0.03 |
| en | 41 | 0.85 | 0.95 | 0.91 | 0.90 |
| gu | 1 | 1.00 | 1.00 | 1.00 | 1.00 |
| hi | 17 | 0.82 | 1.00 | 1.00 | 0.90 |
| hinglish | 4 | 0.75 | 1.00 | 0.81 | 0.83 |
| kn | 2 | 0.50 | 0.50 | 0.50 | 0.52 |
| ml | 1 | 1.00 | 1.00 | 1.00 | 1.00 |
| mr | 2 | 0.50 | 0.50 | 0.50 | 0.56 |
| or | 1 | 1.00 | 1.00 | 1.00 | 1.00 |
| pa | 1 | 1.00 | 1.00 | 1.00 | 1.00 |
| ta | 6 | 0.83 | 1.00 | 1.00 | 0.92 |
| te | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| te-roman | 1 | 1.00 | 1.00 | 1.00 | 1.00 |

### 3. Smaller vectors (Matryoshka; first N numbers of the same vector). The product stores 1024.

| Dimensions | Index size | Held-out Hit@1 | Held-out Hit@3 | Held-out MRR |
|---|---|---|---|---|
| 1024 | 27.6 MB | 0.75 | 0.90 | 0.83 |
| 512 | 13.8 MB | 0.70 | 0.80 | 0.77 |
| 256 | 6.9 MB | 0.68 | 0.80 | 0.75 |

### 4. Query instruction (chosen on dev)

| Instruction | Dev Hit@1 | Dev MRR | Held-out Hit@1 | Held-out MRR |
|---|---|---|---|---|
| Ours: “Retrieve government welfare schemes that match the citizen's described need” | 0.86 | 0.91 | 0.75 | 0.83 |
| Generic: “Retrieve text based on user query.” | 0.80 | 0.86 | 0.72 | 0.79 |
| None | 0.73 | 0.81 | 0.78 | 0.82 |

### 5. “No matching scheme” guard (a similarity threshold, no model)

Threshold 0.712 = midpoint between the lowest real dev query (0.729) and the highest off-topic dev query (0.695).

| Set | Off-topic correctly refused | Real queries wrongly refused |
|---|---|---|
| Dev (used to set it) | 10/10 | 0/44 |
| **Held-out** | **8/8** | **0/40** |

Search time once the query is embedded: 61.54 ms per query (laptop CPU, NumPy).

### 6. Every query where the top result was not a correct scheme (16)

- `en` “my husband passed away last year and I am 45, is there any monthly pension for me” → expected ['ignwps']; correct at rank 2; top 3: ['ms-eps', 'ignwps', 'ms-nps-tsep']
- `mr` “मी बांधकाम मजूर आहे, सरकारकडे नोंदणी कशी करू” → expected ['eshram', 'pm-sym']; correct at rank 8; top 3: ['ms-mnskbhncsy', 'ms-lws-h', 'ms-suvesfwpbocwwb']
- `bn` “আমার মেয়ে অষ্টম শ্রেণির পরীক্ষায় ভালো করেছে, মেধা বৃত্তি পাওয়া যাবে” → expected ['nmmss']; correct at rank 2; top 3: ['ms-nsigse', 'nmmss', 'ms-csss-cus']
- `en` “scholarship for OBC student from a low income family” → expected ['pm-yasasvi']; correct at rank 3; top 3: ['ms-csspostmsossi', 'ms-csspremsobcsi', 'pm-yasasvi']
- `hi` “बेटी के जन्म पर गुजरात सरकार की मदद” → expected ['gj-vahali-dikri']; correct at rank 2; top 3: ['ms-masglwb', 'gj-vahali-dikri', 'ms-vmyg']
- `kn` “ಮಹಿಳೆಯರಿಗೆ ಮಾಸಿಕ ಹಣಕಾಸು ನೆರವು” → expected ['ka-gruha-lakshmi', 'mh-ladki-bahin', 'tn-kmut', 'wb-lakshmir-bhandar', 'mp-ladli-behna', 'jh-maiyan-samman', 'od-subhadra']; correct at rank 29; top 3: ['ms-nssw', 'ms-issspwd', 'ms-wses']
- `en` “potter needs a new wheel and training” → expected ['pm-vishwakarma']; correct at rank 3; top 3: ['ms-taspa', 'ms-atpm', 'pm-vishwakarma']
- `bn-roman` “Bengal e meyeder porashonar jonno taka” → expected ['wb-kanyashree']; correct at rank 31; top 3: ['ms-dpwb', 'ms-bay', 'ms-wpwb']
- `en` “I am a 30 year old farmer and want a pension in old age” → expected ['pm-kisan-maandhan', 'apy']; correct at rank 2; top 3: ['pm-sym', 'pm-kisan-maandhan', 'ms-oapsucmupt']
- `en` “hearing aid for my grandmother” → expected ['adip']; correct at rank 4; top 3: ['ms-sapwdpfaa', 'ms-faaadp', 'ms-btehabwodap']
- `en` “I am a small farmer and want money support for seeds and fertiliser” → expected ['pm-kisan', 'kcc']; correct at rank 16; top 3: ['ms-ky-smsp', 'ms-sp', 'ms-spfasae']
- `hi` “विकलांग व्यक्ति के लिए व्हीलचेयर और श्रवण यंत्र” → expected ['adip']; correct at rank 3; top 3: ['ms-sapwdpfaa', 'ms-faaadp', 'adip']
- `hi` “कर्नाटक में महिला मुखिया को हर महीने 2000 रुपये” → expected ['ka-gruha-lakshmi']; correct at rank 2; top 3: ['ms-gls', 'ka-gruha-lakshmi', 'ms-ssws']
- `ta` “மேற்கு வங்காளத்தில் பெண்களுக்கு மாதாந்திர உதவித் தொகை” → expected ['wb-lakshmir-bhandar']; correct at rank 2; top 3: ['ms-wpwb', 'wb-lakshmir-bhandar', 'ms-aywb']
- `bn` “মধ্যপ্রদেশে মহিলাদের মাসিক ভাতা” → expected ['mp-ladli-behna']; correct at rank 2; top 3: ['ms-maps', 'mp-ladli-behna', 'pmmvy']
- `hinglish` “budhape mein pension kaise milegi” → expected ['apy', 'pmvvy', 'ignoaps', 'pm-sym']; correct at rank 3; top 3: ['ms-vpby', 'ms-oapspbocwwb', 'pmvvy']

Per-query outputs (top 3 for every query, both sets): `evaluation/results.json`.