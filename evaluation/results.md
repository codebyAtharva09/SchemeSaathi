Corpus: 4706 schemes (14 of our hand-written state schemes are stored only in their own language), 14118 chunks (62 written by us, 4644 from the public myScheme dataset). A query counts as right only if the exact scheme comes first, or the same scheme as run by a state or in a newer phase (`equivalents.json`). Queries: 44 dev + 40 held-out in 14 languages/scripts, plus 10 + 8 off-topic queries.

### 1. Keyword search vs Param 2 Embedding

| Method / query set | Queries | Hit@1 | Hit@3 | Recall@5 | MRR |
|---|---|---|---|---|---|
| BM25 keywords (no model) — held-out, all | 40 | 0.33 | 0.35 | 0.30 | 0.36 |
| BM25 keywords (no model) — held-out, cross-lingual only | 17 | 0.06 | 0.12 | 0.12 | 0.13 |
| Param 2 Embedding alone — held-out, all | 40 | 0.55 | 0.70 | 0.65 | 0.66 |
| Param 2 Embedding alone — held-out, cross-lingual only | 17 | 0.53 | 0.71 | 0.69 | 0.64 |
| **Scheme Saathi: Param 2 + state/central rule** — held-out, all | 40 | 0.80 | 0.90 | 0.89 | 0.86 |
| **Scheme Saathi: Param 2 + state/central rule** — held-out, cross-lingual only | 17 | 0.82 | 0.94 | 0.95 | 0.88 |
| Hybrid Param 2 + BM25 — held-out, all | 40 | 0.55 | 0.68 | 0.66 | 0.64 |
| Hybrid Param 2 + BM25 — held-out, cross-lingual only | 17 | 0.53 | 0.82 | 0.86 | 0.68 |
| BM25 keywords (no model) — catalogue, all | 47 | 0.26 | 0.28 | 0.32 | 0.28 |
| BM25 keywords (no model) — catalogue, cross-lingual only | 27 | 0.04 | 0.04 | 0.04 | 0.05 |
| Param 2 Embedding alone — catalogue, all | 47 | 0.57 | 0.70 | 0.77 | 0.66 |
| Param 2 Embedding alone — catalogue, cross-lingual only | 27 | 0.48 | 0.59 | 0.70 | 0.57 |
| **Scheme Saathi: Param 2 + state/central rule** — catalogue, all | 47 | 0.60 | 0.74 | 0.79 | 0.69 |
| **Scheme Saathi: Param 2 + state/central rule** — catalogue, cross-lingual only | 27 | 0.48 | 0.67 | 0.70 | 0.59 |
| Hybrid Param 2 + BM25 — catalogue, all | 47 | 0.34 | 0.43 | 0.48 | 0.43 |
| Hybrid Param 2 + BM25 — catalogue, cross-lingual only | 27 | 0.15 | 0.19 | 0.24 | 0.23 |
| BM25 keywords (no model) — KCC real farmers, all | 44 | 0.50 | 0.61 | 0.61 | 0.57 |
| BM25 keywords (no model) — KCC real farmers, cross-lingual only | 0 | – | – | – | – |
| Param 2 Embedding alone — KCC real farmers, all | 44 | 0.64 | 0.75 | 0.86 | 0.72 |
| Param 2 Embedding alone — KCC real farmers, cross-lingual only | 0 | – | – | – | – |
| **Scheme Saathi: Param 2 + state/central rule** — KCC real farmers, all | 44 | 0.73 | 0.80 | 0.88 | 0.79 |
| **Scheme Saathi: Param 2 + state/central rule** — KCC real farmers, cross-lingual only | 0 | – | – | – | – |
| Hybrid Param 2 + BM25 — KCC real farmers, all | 44 | 0.64 | 0.77 | 0.78 | 0.71 |
| Hybrid Param 2 + BM25 — KCC real farmers, cross-lingual only | 0 | – | – | – | – |
| BM25 keywords (no model) — KCC common named schemes, all | 84 | 0.61 | 0.77 | 0.70 | 0.71 |
| BM25 keywords (no model) — KCC common named schemes, cross-lingual only | 0 | – | – | – | – |
| Param 2 Embedding alone — KCC common named schemes, all | 84 | 0.71 | 0.93 | 0.83 | 0.82 |
| Param 2 Embedding alone — KCC common named schemes, cross-lingual only | 0 | – | – | – | – |
| **Scheme Saathi: Param 2 + state/central rule** — KCC common named schemes, all | 84 | 0.88 | 0.94 | 0.80 | 0.91 |
| **Scheme Saathi: Param 2 + state/central rule** — KCC common named schemes, cross-lingual only | 0 | – | – | – | – |
| Hybrid Param 2 + BM25 — KCC common named schemes, all | 84 | 0.83 | 0.93 | 0.82 | 0.89 |
| Hybrid Param 2 + BM25 — KCC common named schemes, cross-lingual only | 0 | – | – | – | – |
| BM25 keywords (no model) — dev, all | 44 | 0.27 | 0.36 | 0.33 | 0.34 |
| BM25 keywords (no model) — dev, cross-lingual only | 27 | 0.04 | 0.07 | 0.07 | 0.10 |
| Param 2 Embedding alone — dev, all | 44 | 0.70 | 0.91 | 0.84 | 0.81 |
| Param 2 Embedding alone — dev, cross-lingual only | 27 | 0.78 | 0.93 | 0.89 | 0.86 |
| **Scheme Saathi: Param 2 + state/central rule** — dev, all | 44 | 0.93 | 1.00 | 0.93 | 0.96 |
| **Scheme Saathi: Param 2 + state/central rule** — dev, cross-lingual only | 27 | 0.93 | 1.00 | 0.96 | 0.96 |
| Hybrid Param 2 + BM25 — dev, all | 44 | 0.64 | 0.80 | 0.77 | 0.73 |
| Hybrid Param 2 + BM25 — dev, cross-lingual only | 27 | 0.56 | 0.78 | 0.76 | 0.67 |

The state/central rule (plain Python, `search.apply_priors`): a central scheme gets +0.06 when no state is named, because it applies to everyone; if the query or the sidebar names a state, that state's schemes get +0.02 (central ones +0). The three numbers were picked by a grid search on the **dev** queries only; held-out was scored once afterwards. A third rule: if the question names a scheme (its acronym in the official name, or a short list of common spellings such as "kisan maan dhan", "fasal bima", "kalia"), that scheme gets +0.05. This list was written after reading the Kisan Call Centre questions, so treat the KCC numbers as partly tuned; it leaves dev, held-out and catalogue first-place and top-5 results unchanged (held-out top-3: 0.93 to 0.90). Caveat: most correct answers in our test sets are central schemes, so this rule suits our labels; a state scheme that fits as well as a central one now ranks just below it.

### 2. Scheme Saathi by query language (dev + held-out)

| Query language | Queries | Hit@1 | Hit@3 | Recall@5 | MRR |
|---|---|---|---|---|---|
| bn | 4 | 1.00 | 1.00 | 0.92 | 1.00 |
| bn-roman | 1 | 0.00 | 0.00 | 0.00 | 0.04 |
| en | 41 | 0.90 | 0.98 | 0.93 | 0.94 |
| gu | 1 | 1.00 | 1.00 | 1.00 | 1.00 |
| hi | 17 | 0.88 | 1.00 | 1.00 | 0.93 |
| hinglish | 4 | 0.75 | 1.00 | 0.75 | 0.88 |
| kn | 2 | 0.50 | 0.50 | 0.50 | 0.53 |
| ml | 1 | 1.00 | 1.00 | 0.50 | 1.00 |
| mr | 2 | 0.50 | 0.50 | 0.75 | 0.60 |
| or | 1 | 1.00 | 1.00 | 1.00 | 1.00 |
| pa | 1 | 1.00 | 1.00 | 1.00 | 1.00 |
| ta | 6 | 0.83 | 1.00 | 1.00 | 0.92 |
| te | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| te-roman | 1 | 1.00 | 1.00 | 1.00 | 1.00 |

### 3. Smaller vectors (Matryoshka; first N numbers of the same vector). The product uses all 2048.

| Dimensions | Index size | Held-out Hit@1 | Held-out Hit@3 | Held-out MRR |
|---|---|---|---|---|
| 2048 | 55.1 MB | 0.80 | 0.90 | 0.86 |
| 1024 | 27.6 MB | 0.75 | 0.93 | 0.84 |
| 512 | 13.8 MB | 0.72 | 0.82 | 0.80 |
| 256 | 6.9 MB | 0.72 | 0.82 | 0.79 |

### 4. Query instruction (chosen on dev)

| Instruction | Dev Hit@1 | Dev MRR | Held-out Hit@1 | Held-out MRR |
|---|---|---|---|---|
| Ours: “Retrieve government welfare schemes that match the citizen's described need” | 0.93 | 0.96 | 0.80 | 0.86 |
| Generic: “Retrieve text based on user query.” | 0.84 | 0.90 | 0.78 | 0.83 |
| None | 0.70 | 0.81 | 0.80 | 0.83 |

### 5. “No matching scheme” guard (a similarity threshold, no model)

Threshold 0.721 = midpoint between the lowest real dev query (0.750) and the highest off-topic dev query (0.692).

| Set | Off-topic correctly refused | Real queries wrongly refused |
|---|---|---|
| Dev (used to set it) | 10/10 | 0/44 |
| **Held-out** | **8/8** | **0/40** |

Search time once the query is embedded: 109.39 ms per query (laptop CPU, NumPy).

### 7. Is the gain over keyword search real? (95% paired bootstrap intervals, 2,000 resamples)

| Test set | Questions | Gain in 'right first' | Gain in 'right in top 5' |
|---|---|---|---|
| Real farmers, specific (KCC) | 44 | +23 pts (+7 to +41) | +25 pts (+14 to +39) |
| Real farmers, scheme named (KCC) | 84 | +27 pts (+15 to +38) | +12 pts (+5 to +20) |
| Held-out | 40 | +48 pts (+28 to +65) | +57 pts (+40 to +72) |
| Catalogue | 47 | +34 pts (+19 to +49) | +47 pts (+32 to +62) |
An interval that stays above 0 means the gain is very unlikely to be luck of the question sample.

### 6. Every query where the top result was not a correct scheme (42)

- `hi` “मेरे पति की मृत्यु हो गई, घर में कमाने वाला कोई नहीं बचा, एकमुश्त मदद चाहिए” → expected ['nfbs', 'ignwps']; correct at rank 2; top 3: ['ms-rpsy', 'ignwps', 'nfbs']
- `mr` “मी बांधकाम मजूर आहे, सरकारकडे नोंदणी कशी करू” → expected ['eshram', 'pm-sym']; correct at rank 5; top 3: ['ms-lws-h', 'ms-mnskbhncsy', 'ms-msasy']
- `en` “scholarship for OBC student from a low income family” → expected ['pm-yasasvi']; correct at rank 4; top 3: ['ms-csspremsobcsi', 'ms-dacssiselosobcebc', 'ms-csspostmsossi']
- `hi` “बेटी के जन्म पर गुजरात सरकार की मदद” → expected ['gj-vahali-dikri']; correct at rank 3; top 3: ['ms-masglwb', 'ms-vmyg', 'gj-vahali-dikri']
- `kn` “ಮಹಿಳೆಯರಿಗೆ ಮಾಸಿಕ ಹಣಕಾಸು ನೆರವು” → expected ['ka-gruha-lakshmi', 'mh-ladki-bahin', 'tn-kmut', 'wb-lakshmir-bhandar', 'mp-ladli-behna', 'jh-maiyan-samman', 'od-subhadra']; correct at rank 18; top 3: ['ms-nssw', 'ms-cbssc-msy', 'ms-issspwd']
- `en` “potter needs a new wheel and training” → expected ['pm-vishwakarma']; correct at rank 2; top 3: ['ms-taspa', 'pm-vishwakarma', 'ms-atpm']
- `bn-roman` “Bengal e meyeder porashonar jonno taka” → expected ['wb-kanyashree']; correct at rank 25; top 3: ['ms-bay', 'ms-dpwb', 'ms-wpwb']
- `en` “hearing aid for my grandmother” → expected ['adip']; correct at rank 3; top 3: ['ms-faaadp', 'ms-sapwdpfaa', 'adip']
- `ta-roman` “Puducherry la velai illai, sontha thozhil thodanga udhavi” → expected ['ms-mupssee']; correct at rank 51; top 3: ['ms-fc-giapswb', 'ms-fssdpp', 'ms-aillam']
- `hi` “मैं दिल्ली में निर्माण मजदूर हूं, बुढ़ापे में पेंशन चाहिए” → expected ['ms-pbcw']; correct at rank 8; top 3: ['pm-sym', 'ms-oaa', 'ms-mnsdsy']
- `hi` “मध्य प्रदेश में निर्माण मजदूर महिला हूं, डिलीवरी के लिए पैसे” → expected ['ms-mssmpbocwwb']; correct at rank 24; top 3: ['ms-vsylwbmp', 'ms-mnsvy', 'ms-fawwwwmwmhlwb']
- `or` “ଓଡ଼ିଶାରେ ମୁଁ ଦଶମ ପାସ କରିଛି ଭଲ ମାର୍କ ସହ, ଏକାଦଶ ପାଇଁ ବୃତ୍ତି” → expected ['ms-jms-11and12']; correct at rank 26; top 3: ['ms-gssy', 'ms-smstomsssfc', 'ms-psmts']
- `hi` “मध्य प्रदेश में गरीब परिवार की बेटी की शादी के लिए सरकारी मदद” → expected ['ms-mmkvymp']; correct at rank 2; top 3: ['ms-vsylwbmp', 'ms-mmkvymp', 'ms-nfasmp']
- `en` “Meghalaya potato farmer needs good seeds at subsidy” → expected ['ms-tcptc']; correct at rank 2; top 3: ['ms-maws', 'ms-tcptc', 'ms-sfs']
- `en` “low interest loan for SC self help group from the central government” → expected ['ms-visvas']; correct at rank 4; top 3: ['ms-sasscdc', 'ms-mcfnsfdc', 'ms-cbssc-tl']
- `hi` “मध्य प्रदेश में छोटा व्यवसाय शुरू करने के लिए ब्याज अनुदान वाला लोन” → expected ['ms-maky']; correct at rank 52; top 3: ['mudra', 'ms-cmrpvls', 'ms-msggvn']
- `gu` “ગુજરાતમાં દિવ્યાંગ વ્યક્તિ માટે મરઘાં એકમ સબસિડી” → expected ['ms-sse40rbudp']; correct at rank 3; top 3: ['ms-spspwdpf', 'ms-sspftdp', 'ms-sse40rbudp']
- `en` “Gujarat, small business loan for a poor family” → expected ['ms-sesnvmly']; correct at rank 8; top 3: ['ms-msggvn', 'ms-sbsggvn', 'ms-sbsdaadc']
- `hi` “उत्तराखंड में किसान को केंचुआ खाद यूनिट लगाने के लिए मदद” → expected ['ms-evcu']; correct at rank 4; top 3: ['ms-fsf', 'ms-pkvyuk', 'ms-ngy-uk']
- `gu` “ગુજરાતમાં ધોરણ 9ની છોકરીઓને મફત સાઇકલ” → expected ['ms-ssyseb']; correct at rank 2; top 3: ['ms-ssyebc', 'ms-ssyseb', 'ms-vsyg']
- `hi` “राजस्थान में किसान, सब्जी उगाने के लिए शेडनेट हाउस पर सब्सिडी” → expected ['ms-sh']; correct at rank 16; top 3: ['ms-kky', 'ms-spfasae', 'ms-spatsp']
- `hi` “हरियाणा में खारी जमीन पर मछली तालाब बनाना है” → expected ['ms-scnpsaahr']; correct at rank 3; top 3: ['ms-sfiocir', 'ms-ifpcsiha', 'ms-scnpsaahr']
- `ta` “தமிழ்நாட்டில் எண்ணெய் வித்து விவசாயிகளுக்கு ஜிப்சம் மானியம்” → expected ['ms-dogos']; correct at rank 9; top 3: ['pm-kisan', 'pmmsy', 'ms-ky-smsp']
- `en` “ICMR fellowship for PhD in medical research” → expected ['ms-icmr-jrf']; correct at rank 2; top 3: ['ms-icmr-pdf', 'ms-icmr-jrf', 'ms-ltfhrdphr']
- `bn` “পশ্চিমবঙ্গে নির্মাণ শ্রমিক, যন্ত্রপাতি কেনার টাকা” → expected ['ms-tpgftcw']; correct at rank 2; top 3: ['ms-wbafbsgics', 'ms-tpgftcw', 'ms-cmbaocwump']
- `mr` “महाराष्ट्रातील रस्त्याच्या कडेला बसणारे चर्मकार, स्टॉल मिळवण्यासाठी मदत” → expected ['ms-lgss']; correct at rank 18; top 3: ['ms-mgsvry', 'pm-svanidhi', 'ms-ptstgk']
- `en` “Goa ST student in class 11-12, fee scholarship” → expected ['ms-bbmlsy']; correct at rank 48; top 3: ['ms-fasts-gbsy', 'ms-fwsscstsphe', 'ms-ptascsss1112ss']
- `en-kcc` “ASKED ABOUT TO SUBSIDY OF POWER TILLER” → expected ['ms-ky', 'ms-smam']; correct at rank 6; top 3: ['ms-nsatsy', 'ms-apafale', 'ms-jh']
- `en-kcc` “--ASKED ABOUT TO SUBSIDY OF BARBED WIRE FANCING ?” → expected ['ms-kkt']; correct at rank 4; top 3: ['ms-abn', 'ms-vsbgks', 'ms-wit']
- `en-kcc` “query about seed subsidy” → expected ['ms-ky-smsp']; correct at rank 5; top 3: ['ms-mbyb', 'ms-bmky', 'ms-fvy']
- `en-kcc` “query about mukhymantri Sukhkad Rahat Yojana” → expected ['ms-cmdrs']; correct at rank 23; top 3: ['ms-mmssyj', 'ms-majgvy', 'ms-massy']
- `en-kcc` “TELL ME ABOUT SUBSIDY OF AONLA” → expected ['ms-nfbks']; correct at rank 173; top 3: ['ms-cmdrsr', 'ms-rpsy', 'ms-asr']
- `en-kcc` “Gehu ke beez ki subsidy ki jankari ...?” → expected ['ms-ky-smsp']; correct at rank 50; top 3: ['pmgkay', 'ms-jpsky', 'ms-rpsy']
- `en-kcc` “TELL ME ABOUT SUBSIDY ON POLY HOUSE ?” → expected ['ms-gh']; correct at rank 5; top 3: ['pmay-u', 'pmay-g', 'ms-cmdrsr']
- `en-kcc` “Agricultural Input Grant Scheme (2019-20)” → expected ['ms-kiay']; correct at rank 2; top 3: ['ms-cmbky', 'ms-kiay', 'ms-mvyb']
- `en-kcc` “ask about krushi sahay package” → expected ['ms-mksy', 'ms-cisfnc']; correct at rank 3; top 3: ['ms-spfasae', 'ms-sefavc', 'ms-mksy']
- `en-kcc` “asked about pantpradhan rojgar nirmiti karyakram scheme” → expected ['pmegp']; correct at rank 4; top 3: ['ms-pmvbry', 'pmay-g', 'ms-pmjvk']
- `en-kcc` “Laser Land Leveler ki jankari..?” → expected ['ms-smam']; correct at rank 8; top 3: ['ms-pmsy', 'ms-lcildie', 'ms-rkvyshfvlstl']
- `en-kcc` “Fasal wale khet me baadh aa gai hai,fasal nasht ho gai hai?” → expected ['pmfby']; correct at rank 2; top 3: ['ms-kdky', 'pmfby', 'ms-rad']
- `en` “I am a small farmer and want money support for seeds and fertiliser” → expected ['pm-kisan', 'kcc']; correct at rank 3; top 3: ['ms-ky-smsp', 'ms-smam', 'kcc']
- `ta` “மேற்கு வங்காளத்தில் பெண்களுக்கு மாதாந்திர உதவித் தொகை” → expected ['wb-lakshmir-bhandar']; correct at rank 2; top 3: ['ms-wpwb', 'wb-lakshmir-bhandar', 'ms-aywb']
- `hinglish` “budhape mein pension kaise milegi” → expected ['apy', 'pmvvy', 'ignoaps', 'pm-sym']; correct at rank 2; top 3: ['ms-vpby', 'pmvvy', 'pm-sym']

Per-query outputs (top 3 for every query, both sets): `evaluation/results.json`.