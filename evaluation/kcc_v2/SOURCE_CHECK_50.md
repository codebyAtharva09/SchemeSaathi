# Source check of 50 random labels (not a human check)

The 50 questions in `human_check_50.csv` (drawn at random, seed 50) were checked against the official scheme text
in our catalogue, which comes from myScheme (myscheme.gov.in, Government of India) and the schemes' own portals
(pmkisan.gov.in, pmfby.gov.in, pmkusum.mnre.gov.in, maandhan.in). The check was done by Claude, the AI assistant
used to build the project, so it is a second look at the labels against official sources, not an independent
human check. The human columns of the CSV are left blank for a person to fill in.

**Result: 48 of 50 labels agree with the official text (96%). 1 is wrong, 1 is incomplete.**

| # | Question | Finding |
|---|---|---|
| 4 | ".for fasal bima yojna application information" (Bihar) | **Wrong.** Bihar left PM Fasal Bima Yojana in 2018 and runs its own **Bihar Rajya Fasal Sahayata Yojana**, which is in our catalogue (`ms-brfsy`) but was not in the label. |
| 22 | "registration of market information" (Madhya Pradesh) | **Incomplete.** "Registration for Crop Procurement" fits, but "Procurement of Food Grains From Farmers at Support Price" (`ms-pfgfsp`) also answers it. |

Also confirmed:
- Rows 27 (Bihar diesel subsidy) and 33 (MP Mukhyamantri Kisan Kalyan Yojana) are real gaps: no such scheme in the catalogue.
- Row 1 (MP tractor) also lists Rajasthan and Gujarat tractor schemes. Scoring filters by the caller's state, so only Sub-Mission on Agricultural Mechanization counts for this caller, and it does cover tractors.
- The 16 "not a scheme question" rows are registration errors, weather, seeds, pests, melas and requests for "government schemes" or "subsidy" in general, with no particular scheme named or implied.

The locked labels are **not** changed: correcting them after the results were seen would be tuning the test.
Both findings are listed here instead, so readers can judge their effect (at most 2 of 239 answerable questions, under 1 point).
