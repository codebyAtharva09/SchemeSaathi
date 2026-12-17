# External question sets considered for benchmark v2

| Source | Questions | Licence | Use |
|---|---|---|---|
| Kisan Call Centre logs (data.gov.in, via Hugging Face mirror Omegaindebt/Kisan_Call_Centre_Transcripts) | 1,299 specific "Government Schemes" questions from a new random sample of 4,000 records (`../kcc_v2/candidates.json`) | Government Open Data License – India | Main real-user set; vectors stored |
| IndicRAG (github.com/pandey0/indicrag), `data/gold/dev.jsonl` | 100 (57 English, 43 Hindi) | MIT | External set; drafted by an LLM and reviewed by its authors, mostly naming the scheme (easy); vectors stored |
| IndicRAG-QA (github.com/Nishant-Devlal/IndicRAG-QA) | 325 (English, Hindi, Hinglish) | No licence (all rights reserved) | Not used |
| AgriGov (arXiv 2606.08272) | Farmer-scheme QA in English, Hindi, Marathi | Check release | To check |
| Hybrid Retrieval for Government Scheme Search in English and Marathi (arXiv 2611.26514) | Manually curated bilingual queries | Check release | To check; a published baseline to compare against (best MRR 0.879) |
