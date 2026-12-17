# Benchmark v2: 400 random real Kisan Call Centre questions (after submission, not part of it)

System tested: the submitted version (commit 176617a), unchanged. Labels locked before the run
(SHA-256 33324757…2483, see BENCHMARK_V2_PLAN.md). Searched with the caller's state, against all 4,735 schemes.

**What the 400 real questions were:** 239 answerable from the catalogue, 144 not scheme questions
(registration fixes, weather, pests, helpline numbers, "tell me schemes"), 17 real scheme needs with no
scheme in the catalogue (Bihar diesel subsidy, MP Kisan Kalyan, Bhavantar, Bangla Shasya Bima, AP Rythu Bharosa, FPOs…).

| 239 answerable questions | Top 1 | Top 3 | Top 5 | Top 10 | MRR |
|---|---|---|---|---|---|
| **Scheme Saathi** | **81.6%** | **91.2%** | **94.6%** | **96.7%** | **0.871** |
| Keyword search (BM25) | 65.3% | 79.5% | 81.2% | 82.8% | 0.733 |

Gain over keyword search, 95% paired bootstrap: top 1 +16.3 points (+10.4 to +22.2), top 5 +13.4 points (+8.8 to +18.4).

| Split | n | Scheme Saathi top 1 / top 5 | Keyword top 1 / top 5 |
|---|---|---|---|
| Questions naming a well-known scheme (labelled by topic rules) | 164 | 93.9% / 98.2% | 77.4% / 92.1% |
| Harder questions (judged one by one) | 75 | 54.7% / 86.7% | 38.7% / 57.3% |

"No matching scheme" guard: refused 89 of the 144 non-scheme questions (62%).

## Caveats (read before quoting)
- Labels were made by Claude, the AI assistant used to build the project; a human check of a sample is still pending.
- For the 75 harder questions, the judged candidates were pooled from both systems' top 5, which tends to favour the systems that were pooled. Treat that row as optimistic.
- Kisan Call Centre questions are notes written by call-centre staff, mostly in English and often naming the scheme.
