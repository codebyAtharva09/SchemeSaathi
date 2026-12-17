# Benchmark v2 (after submission, local branch `benchmark-v2`, not pushed)

**System under test:** frozen at commit `176617a`, the submitted version. No code changes until every v2 number below has been measured once.

## Sets
1. **Real Kisan Call Centre questions, large.** About 4,000 random "Government Schemes" records, filtered to specific, answerable questions (`kcc_v2/candidates.json`). Vectors stored while the event API still answers.
2. **Outsiders' questions.** 100+ situations written by people outside the team (friends and family, several languages), without seeing the scheme list. Target: at least 30 per language for Hindi, Marathi, Tamil, Telugu, Kannada, Bengali and Hinglish.
3. **The existing sets** (dev, held-out, catalogue, KCC v1), for continuity.

## Labels
- Pool the top 10 from Scheme Saathi and from keyword search for each question.
- **Two people** independently mark every pooled scheme as 2 = answers it, 1 = related, 0 = no. Report their agreement (Cohen's kappa) and settle disagreements together.
- Questions with no answer in the catalogue are kept and reported as a data gap, not dropped silently.

## Lock before looking
- Write the labels file, record its SHA-256 here, commit it, and only then run the evaluation once.
- Any later change to the system is measured on a **new** set, never on this one.

## Report
- Top 1, 3, 5 and 10 hit rates, MRR and nDCG@5, each with 95% bootstrap intervals; Scheme Saathi against keyword search.
- Results per language (only where n ≥ 30) and per error type: wrong state, similar scheme, romanised text, no answer in catalogue.

## Labels file hash
`evaluation/kcc_v2/sample400_labelled.json` SHA-256: 33324757058dd657b080ede9204010c2796fe815d028efd9695e0a2bef712483 (recorded before the first run)
