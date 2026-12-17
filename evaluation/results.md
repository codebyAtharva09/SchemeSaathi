Corpus: 62 schemes (14 state schemes written only in their own language), 186 chunks. Queries: 44 dev + 40 held-out in 14 languages/scripts, plus 10 + 8 off-topic queries.

### 1. Keyword search vs Param 2 Embedding

| Method / query set | Queries | Hit@1 | Hit@3 | Recall@5 | MRR |
|---|---|---|---|---|---|
| BM25 keywords (no model) — held-out, all | 40 | 0.47 | 0.60 | 0.57 | 0.56 |
| BM25 keywords (no model) — held-out, cross-lingual only | 17 | 0.12 | 0.24 | 0.29 | 0.22 |
| **Param 2 Embedding** — held-out, all | 40 | 0.93 | 1.00 | 0.97 | 0.96 |
| **Param 2 Embedding** — held-out, cross-lingual only | 17 | 0.94 | 1.00 | 0.98 | 0.97 |
| Hybrid Param 2 + BM25 — held-out, all | 40 | 0.62 | 0.72 | 0.82 | 0.72 |
| Hybrid Param 2 + BM25 — held-out, cross-lingual only | 17 | 0.35 | 0.41 | 0.63 | 0.47 |
| BM25 keywords (no model) — dev, all | 44 | 0.45 | 0.55 | 0.51 | 0.53 |
| BM25 keywords (no model) — dev, cross-lingual only | 27 | 0.15 | 0.26 | 0.28 | 0.25 |
| **Param 2 Embedding** — dev, all | 44 | 1.00 | 1.00 | 0.98 | 1.00 |
| **Param 2 Embedding** — dev, cross-lingual only | 27 | 1.00 | 1.00 | 1.00 | 1.00 |
| Hybrid Param 2 + BM25 — dev, all | 44 | 0.55 | 0.70 | 0.75 | 0.67 |
| Hybrid Param 2 + BM25 — dev, cross-lingual only | 27 | 0.26 | 0.52 | 0.65 | 0.47 |

### 2. Param 2 Embedding by query language (dev + held-out)

| Query language | Queries | Hit@1 | Hit@3 | Recall@5 | MRR |
|---|---|---|---|---|---|
| bn | 4 | 0.75 | 1.00 | 0.92 | 0.88 |
| bn-roman | 1 | 0.00 | 1.00 | 1.00 | 0.50 |
| en | 41 | 0.98 | 1.00 | 0.96 | 0.99 |
| gu | 1 | 1.00 | 1.00 | 1.00 | 1.00 |
| hi | 17 | 1.00 | 1.00 | 1.00 | 1.00 |
| hinglish | 4 | 1.00 | 1.00 | 1.00 | 1.00 |
| kn | 2 | 1.00 | 1.00 | 0.79 | 1.00 |
| ml | 1 | 1.00 | 1.00 | 1.00 | 1.00 |
| mr | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| or | 1 | 1.00 | 1.00 | 1.00 | 1.00 |
| pa | 1 | 1.00 | 1.00 | 1.00 | 1.00 |
| ta | 6 | 1.00 | 1.00 | 1.00 | 1.00 |
| te | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| te-roman | 1 | 1.00 | 1.00 | 1.00 | 1.00 |

### 3. Smaller vectors (Matryoshka; first N numbers of the same 2048-d vector)

| Dimensions | Index size | Held-out Hit@1 | Held-out Hit@3 | Held-out MRR |
|---|---|---|---|---|
| 2048 | 1488 KB | 0.93 | 1.00 | 0.96 |
| 1024 | 744 KB | 0.93 | 1.00 | 0.96 |
| 512 | 372 KB | 0.88 | 1.00 | 0.94 |
| 256 | 186 KB | 0.88 | 0.97 | 0.93 |

### 4. Query instruction (chosen on dev)

| Instruction | Dev Hit@1 | Dev MRR | Held-out Hit@1 | Held-out MRR |
|---|---|---|---|---|
| Ours: “Retrieve government welfare schemes that match the citizen's described need” | 1.00 | 1.00 | 0.93 | 0.96 |
| Generic: “Retrieve text based on user query.” | 0.95 | 0.98 | 0.93 | 0.96 |
| None | 0.86 | 0.93 | 0.90 | 0.95 |

### 5. “No matching scheme” guard (a similarity threshold, no model)

Threshold 0.629 = midpoint between the lowest real dev query (0.690) and the highest off-topic dev query (0.568).

| Set | Off-topic correctly refused | Real queries wrongly refused |
|---|---|---|
| Dev (used to set it) | 10/10 | 0/44 |
| **Held-out** | **5/8** | **0/40** |
- Misjudged: “petrol price today” (top score 0.644)
- Misjudged: “मोबाइल रिचार्ज का सबसे सस्ता प्लान” (top score 0.641)
- Misjudged: “best engineering college in Pune” (top score 0.631)

Search time once the query is embedded: 3.51 ms per query (laptop CPU, NumPy).

### 6. Every query where the top result was not a correct scheme (3)

- `bn` “আমার মেয়ে অষ্টম শ্রেণির পরীক্ষায় ভালো করেছে, মেধা বৃত্তি পাওয়া যাবে” → expected ['nmmss']; correct at rank 2; top 3: ['tn-pudhumai-penn', 'nmmss', 'pm-vidyalaxmi']
- `en` “my father is 72 and needs free hospital treatment” → expected ['pmjay']; correct at rank 2; top 3: ['kl-kasp', 'pmjay', 'pmsby']
- `bn-roman` “Bengal e meyeder porashonar jonno taka” → expected ['wb-kanyashree']; correct at rank 2; top 3: ['wb-lakshmir-bhandar', 'wb-kanyashree', 'jh-maiyan-samman']

Per-query outputs (top 3 for every query, both sets): `evaluation/results.json`.