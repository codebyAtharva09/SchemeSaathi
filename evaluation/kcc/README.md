# Real farmer questions from the Kisan Call Centre

**Source:** Kisan Call Centre (KCC) query logs, published by the Government of India on data.gov.in under the Government Open Data License – India. We read them through the Hugging Face mirror [Omegaindebt/Kisan_Call_Centre_Transcripts](https://huggingface.co/datasets/Omegaindebt/Kisan_Call_Centre_Transcripts), which has 1,000,000 records. 106,066 of those records are filed under `QueryType = "Government Schemes"`. That is how often farmers call a helpline just to ask about schemes.

**How the questions were picked** (`select.py`):
1. We took 1,200 random records from the "Government Schemes" query type: 12 random pages of 100 from the dataset viewer (seed 5). They are saved in `kcc_gov_scheme_sample_raw.json`.
2. We dropped exact repeats, and we dropped requests about a farmer's own account (payment status, instalment, registration number, KYC, OTP, Aadhaar seeding). No search can answer those; the official portal must. We also dropped one-line generic logs ("query about government scheme") and kept at most 4 PM-KISAN questions, because they dominate the logs. That left 424 questions.
3. We read the 424 and picked 64 specific, answerable ones: subsidies for a tiller, sprinklers or a farm pond, crop insurance, pensions, KALIA, KUSUM and so on. They are in `kcc_questions.json`.
4. For each question we pooled the top 5 from Scheme Saathi and from keyword search. Claude, the AI assistant used to build this project, judged which catalogue schemes answer the question in the caller's state or nationally, and searched the catalogue by name for answers that neither method found. This judging is **not part of the product**, and the labels are open in `kcc_questions.json` for anyone to check.
5. 20 of the 64 questions have **no answering scheme in our catalogue**, so they are not scored. They are listed with `"no_answer_in_catalogue": true`. Examples are Bihar's diesel subsidy, MP's Jai Kisan loan waiver, Bangla Shasya Bima and Annadatha Sukhibhava. That is a data gap, and it is reported as one.

6. **A second batch (`"set": "kcc-2"`, 84 questions)** takes the rest of the specific questions from the same 424, which are mostly common ones that name a well-known scheme ("Asked about kisan credit card", "PMFBY scheme", "Pradhan Mantri Kisan Maan-Dhan Yojana"). They were labelled by topic rules (credit card → KCC, fasal bima → PMFBY…), and every label was then read and checked. These are easier, because the scheme is named, so they are reported **separately** from the 44 specific-need questions.

**How it is scored:** each question is searched with the caller's state from the KCC record, as if the farmer had picked it in the sidebar. A question is right if an answering scheme comes first, or is in the top 5.

**Caveats:**
- KCC questions are short notes written by call-centre staff, mostly in English and often in CAPITALS. They are real farmers' needs, but not the farmer's own words.
- CAPITALS hurt the model badly (for example "ASKED ABOUT TO SUBSIDY OF POWER TILLER"), so the product now lower-cases text that is mostly capitals before searching. This is a plain text rule, `search.normalize_query`, and it was found while reading these results.
