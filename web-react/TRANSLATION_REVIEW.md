# Translation review sheet

Every row: the English source, then each language. All 10 languages are drafts written with an AI assistant at build time (fixed text in the source; no model translates anything while the page runs). **No native speaker has checked them yet.** A reviewer should tick or correct each row; `{n}` `{a}` `{b}` `{x}` are placeholders filled in by the page.

Generate again with `node scripts/review.mjs`.

## Hindi (hi)

| key | English | Hindi | OK? |
|---|---|---|---|
| topNote | Prototype for the BharatGen Embeddathon 2026 · Techfest, IIT Bombay. Not a government website. | BharatGen Embeddathon 2026 · Techfest, IIT Bombay के लिए प्रोटोटाइप। यह सरकारी वेबसाइट नहीं है। | |
| skip | Skip to the main content | मुख्य हिस्से पर जाएँ | |
| langLabel | Language | भाषा | |
| nav_home | Home | मुख्य पृष्ठ | |
| nav_find | Results | नतीजे | |
| nav_examples | Examples | उदाहरण | |
| nav_how | Evidence | प्रमाण | |
| nav_contact | Team | टीम | |
| heroTitle | Tell us what is happening in your life. | बताइए, आपके जीवन में क्या हो रहा है। | |
| heroSub | You do not need to know the name of any scheme. Write in your own language, the way you would tell a neighbour. We will find the government schemes that may help. | आपको किसी योजना का नाम जानने की ज़रूरत नहीं। अपनी भाषा में ऐसे लिखिए जैसे पड़ोसी को बताते हैं। हम वे सरकारी योजनाएँ ढूँढेंगे जो मदद कर सकती हैं। | |
| askLabel | Your situation | आपकी स्थिति | |
| askPh | For example: my husband passed away last year and I am 45… | जैसे: मेरे पति का पिछले साल देहांत हो गया और मेरी उम्र 45 है… | |
| askHelp | Start typing, or tap a saved question. | लिखना शुरू कीजिए, या कोई सेव किया सवाल चुनिए। | |
| findBtn | Find schemes | योजना खोजें | |
| searching | Searching… | खोज रहे हैं… | |
| askLive | Press “Find schemes” to search for exactly what you wrote. | आपने जो लिखा उसी को खोजने के लिए “योजना खोजें” दबाइए। | |
| savedLabel | Saved questions: | सेव किए सवाल: | |
| savedPh | Choose a suggested question… | कोई सुझाया सवाल चुनिए… | |
| heroCardsTitle | Try | आज़माएँ | |
| noSaved | We do not have that question saved. | यह सवाल हमारे पास सेव नहीं है। | |
| noSavedMore | This page shows saved results only. A new question needs the live app. | यह पेज सिर्फ़ सेव किए नतीजे दिखाता है। नए सवाल के लिए लाइव ऐप चाहिए। | |
| liveFail | The search server did not answer. Please try again, or pick a saved question. | खोज सर्वर ने जवाब नहीं दिया। फिर कोशिश कीजिए, या कोई सेव किया सवाल चुनिए। | |
| liveRate | Too many questions in a minute. Please wait a little and try again. | एक मिनट में बहुत सारे सवाल। थोड़ा रुककर फिर कोशिश कीजिए। | |
| resEyebrow | YOUR RESULTS | आपके नतीजे | |
| resTitle | Schemes that may help | जो योजनाएँ मदद कर सकती हैं | |
| flowQ | Your question | आपका सवाल | |
| askedAs | Searched as someone from | इस राज्य के व्यक्ति की तरह खोजा: | |
| searchedN | {n} schemes searched | {n} योजनाओं में खोजा | |
| fallbackTitle | Param 2 could not be used for this new question. | इस नए सवाल के लिए Param 2 इस्तेमाल नहीं हो सका। | |
| fallbackMore | Keyword search was used instead. It can miss schemes written in another language, so please do not rely on it. | इसके बदले शब्दों से खोज की गई। यह दूसरी भाषा में लिखी योजनाएँ छोड़ सकती है, इसलिए इस पर भरोसा न करें। | |
| notSure | We are not sure we found the right scheme. | हमें पक्का नहीं कि सही योजना मिली है। | |
| notSureMore | These are the closest we have, shown faded. A weak match can be wrong, so please do not rely on it. You can also ask at a Common Service Centre (CSC) or the department's own office. | ये हमारे पास सबसे नज़दीकी हैं, धुँधली दिखाई गई हैं। कमज़ोर मेल गलत हो सकता है, इसलिए इस पर भरोसा न करें। आप कॉमन सर्विस सेंटर (CSC) या विभाग के अपने दफ़्तर में भी पूछ सकते हैं। | |
| nothing | We could not match this to a scheme. | हम इसे किसी योजना से मिला नहीं पाए। | |
| nothingMore | That does not mean no help exists. Try describing it another way, or ask at a Common Service Centre (CSC). | इसका मतलब यह नहीं कि कोई मदद नहीं है। इसे दूसरे तरीक़े से लिखकर देखिए, या कॉमन सर्विस सेंटर (CSC) में पूछिए। | |
| match | match | मेल | |
| central | Central | केंद्र | |
| stateTag | State | राज्य | |
| viewDetails | Read more | और पढ़ें | |
| v_likely_title | You seem to qualify | आप पात्र लगते हैं | |
| v_likely_note | Every detail you gave fits this scheme's rules. Please confirm on the official website before you travel. | आपने जो बताया वह इस योजना के नियमों से मेल खाता है। जाने से पहले आधिकारिक वेबसाइट पर पक्का कर लीजिए। | |
| v_maybe_title | You may not qualify | शायद आप पात्र नहीं हैं | |
| v_unknown_title | Want to know if you qualify? | जानना चाहते हैं कि आप पात्र हैं या नहीं? | |
| v_unknown_note | Answer a few questions in “Do I qualify?” and we will check. | “क्या मैं पात्र हूँ?” में कुछ सवालों के जवाब दीजिए, हम जाँच लेंगे। | |
| hidden | {n} hidden because you probably do not qualify. | {n} छिपाई गईं क्योंकि आप शायद पात्र नहीं हैं। | |
| aboutYou | Do I qualify? | क्या मैं पात्र हूँ? | |
| aboutYouHelp | Optional. Answer only what you are comfortable with. Your age, income and category are checked in your browser and are never sent. Only the question you type, and the state if you choose one, is used to search. | वैकल्पिक। सिर्फ़ वही बताइए जो बताने में सहज हों। आपकी उम्र, आय और वर्ग की जाँच आपके ब्राउज़र में होती है और कहीं भेजी नहीं जाती। खोज के लिए सिर्फ़ आपका लिखा सवाल, और आपने राज्य चुना हो तो वह, इस्तेमाल होता है। | |
| clear | Clear my answers | मेरे जवाब मिटाएँ | |
| state | State | राज्य | |
| gender | Gender | लिंग | |
| any | Not sure / any | पता नहीं / कोई भी | |
| female | Woman | महिला | |
| male | Man | पुरुष | |
| other | Other | अन्य | |
| social | Social category | सामाजिक वर्ग | |
| general | General | सामान्य | |
| tellAge | I will tell my age | मैं अपनी उम्र बताऊँगा/बताऊँगी | |
| age | Age | उम्र | |
| tellIncome | I will tell my family income per year | मैं परिवार की सालाना आय बताऊँगा/बताऊँगी | |
| income | Family income per year (₹) | परिवार की सालाना आय (₹) | |
| hide | Hide schemes I probably do not qualify for | जिन योजनाओं के लिए शायद पात्र नहीं, उन्हें छिपाएँ | |
| back | Back to results | नतीजों पर वापस | |
| close | Close | बंद करें | |
| why | Why this scheme came up | यह योजना क्यों आई | |
| sec_overview | the scheme's summary | योजना का सार | |
| sec_benefits | the benefits section | लाभ वाला हिस्सा | |
| sec_eligibility | the eligibility section | पात्रता वाला हिस्सा | |
| sec_documents | the documents section | दस्तावेज़ वाला हिस्सा | |
| sec_application | the application section | आवेदन वाला हिस्सा | |
| youGet | What you get | आपको क्या मिलेगा | |
| whoCan | Who can apply | कौन आवेदन कर सकता है | |
| bring | What to carry | क्या साथ ले जाएँ | |
| bringHelp | Tick what you already have. | जो आपके पास है उस पर निशान लगाइए। | |
| ready | {a} of {b} ready | {b} में से {a} तैयार | |
| official | Official website | आधिकारिक वेबसाइट | |
| whatsapp | Send on WhatsApp | WhatsApp पर भेजें | |
| trust1 | Not a government website. A prototype built for the BharatGen Embeddathon. | यह सरकारी वेबसाइट नहीं है। BharatGen Embeddathon के लिए बना प्रोटोटाइप है। | |
| footLinks | Quick links | त्वरित लिंक | |
| footTeam | Team | टीम | |
| footHow | How do I… | मैं कैसे… | |
| footPh | Describe a situation | अपनी स्थिति लिखें | |
| rState | only for {x} | सिर्फ़ {x} के लिए | |
| rMin | minimum age {x} | न्यूनतम उम्र {x} | |
| rMax | maximum age {x} | अधिकतम उम्र {x} | |
| rIncome | income limit ₹{x} | आय सीमा ₹{x} | |
| rSocial | for {x} only | सिर्फ़ {x} के लिए | |
| rGenderF | for women only | सिर्फ़ महिलाओं के लिए | |
| rGenderM | for men only | सिर्फ़ पुरुषों के लिए | |
| shBring | Bring: | साथ ले जाएँ: | |
| shOfficial | Official website: | आधिकारिक वेबसाइट: | |
| shFrom | From Scheme Saathi | स्कीम साथी से | |

## Marathi (mr)

| key | English | Marathi | OK? |
|---|---|---|---|
| topNote | Prototype for the BharatGen Embeddathon 2026 · Techfest, IIT Bombay. Not a government website. | BharatGen Embeddathon 2026 · Techfest, IIT Bombay साठी प्रोटोटाइप. ही सरकारी वेबसाइट नाही. | |
| skip | Skip to the main content | मुख्य भागावर जा | |
| langLabel | Language | भाषा | |
| nav_home | Home | मुख्यपृष्ठ | |
| nav_find | Results | निकाल | |
| nav_examples | Examples | उदाहरणे | |
| nav_how | Evidence | पुरावा | |
| nav_contact | Team | टीम | |
| heroTitle | Tell us what is happening in your life. | तुमच्या आयुष्यात काय चालले आहे ते सांगा. | |
| heroSub | You do not need to know the name of any scheme. Write in your own language, the way you would tell a neighbour. We will find the government schemes that may help. | तुम्हाला कोणत्याही योजनेचे नाव माहीत असण्याची गरज नाही. शेजाऱ्याला सांगता तसे तुमच्या भाषेत लिहा. मदत करू शकतील अशा सरकारी योजना आम्ही शोधू. | |
| askLabel | Your situation | तुमची परिस्थिती | |
| askPh | For example: my husband passed away last year and I am 45… | उदाहरणार्थ: माझ्या पतींचे गेल्या वर्षी निधन झाले आणि मी ४५ वर्षांची आहे… | |
| askHelp | Start typing, or tap a saved question. | लिहायला सुरुवात करा, किंवा एखादा सेव्ह केलेला प्रश्न निवडा. | |
| findBtn | Find schemes | योजना शोधा | |
| searching | Searching… | शोधत आहोत… | |
| askLive | Press “Find schemes” to search for exactly what you wrote. | तुम्ही जे लिहिले तेच शोधण्यासाठी “योजना शोधा” दाबा. | |
| savedLabel | Saved questions: | सेव्ह केलेले प्रश्न: | |
| savedPh | Choose a suggested question… | सुचवलेला प्रश्न निवडा… | |
| heroCardsTitle | Try | करून पहा | |
| noSaved | We do not have that question saved. | हा प्रश्न आमच्याकडे सेव्ह केलेला नाही. | |
| noSavedMore | This page shows saved results only. A new question needs the live app. | हे पान फक्त सेव्ह केलेले निकाल दाखवते. नवीन प्रश्नासाठी लाइव्ह अॅप लागेल. | |
| liveFail | The search server did not answer. Please try again, or pick a saved question. | शोध सर्व्हरने उत्तर दिले नाही. पुन्हा प्रयत्न करा, किंवा सेव्ह केलेला प्रश्न निवडा. | |
| liveRate | Too many questions in a minute. Please wait a little and try again. | एका मिनिटात खूप प्रश्न झाले. थोडे थांबून पुन्हा प्रयत्न करा. | |
| resEyebrow | YOUR RESULTS | तुमचे निकाल | |
| resTitle | Schemes that may help | मदत करू शकतील अशा योजना | |
| flowQ | Your question | तुमचा प्रश्न | |
| askedAs | Searched as someone from | या राज्यातील व्यक्ती म्हणून शोधले: | |
| searchedN | {n} schemes searched | {n} योजनांमध्ये शोधले | |
| fallbackTitle | Param 2 could not be used for this new question. | या नवीन प्रश्नासाठी Param 2 वापरता आले नाही. | |
| fallbackMore | Keyword search was used instead. It can miss schemes written in another language, so please do not rely on it. | त्याऐवजी शब्दांवरून शोध घेतला. तो दुसऱ्या भाषेत लिहिलेल्या योजना चुकवू शकतो, म्हणून त्यावर विसंबून राहू नका. | |
| notSure | We are not sure we found the right scheme. | योग्य योजना मिळाली आहे याची आम्हाला खात्री नाही. | |
| notSureMore | These are the closest we have, shown faded. A weak match can be wrong, so please do not rely on it. You can also ask at a Common Service Centre (CSC) or the department's own office. | आमच्याकडे असलेल्यांपैकी या सर्वात जवळच्या आहेत, फिकट दाखवल्या आहेत. कमकुवत जुळणी चुकीची असू शकते, म्हणून त्यावर विसंबून राहू नका. तुम्ही कॉमन सर्व्हिस सेंटर (CSC) किंवा विभागाच्या कार्यालयातही विचारू शकता. | |
| nothing | We could not match this to a scheme. | हे आम्ही कोणत्याही योजनेशी जुळवू शकलो नाही. | |
| nothingMore | That does not mean no help exists. Try describing it another way, or ask at a Common Service Centre (CSC). | याचा अर्थ मदत उपलब्ध नाही असा नाही. ते दुसऱ्या प्रकारे लिहून पहा, किंवा कॉमन सर्व्हिस सेंटर (CSC) मध्ये विचारा. | |
| match | match | जुळणी | |
| central | Central | केंद्र | |
| stateTag | State | राज्य | |
| viewDetails | Read more | अधिक वाचा | |
| v_likely_title | You seem to qualify | तुम्ही पात्र असल्याचे दिसते | |
| v_likely_note | Every detail you gave fits this scheme's rules. Please confirm on the official website before you travel. | तुम्ही दिलेली प्रत्येक माहिती या योजनेच्या नियमांशी जुळते. प्रवास करण्यापूर्वी अधिकृत वेबसाइटवर खात्री करून घ्या. | |
| v_maybe_title | You may not qualify | तुम्ही कदाचित पात्र नसाल | |
| v_unknown_title | Want to know if you qualify? | तुम्ही पात्र आहात का ते जाणून घ्यायचे आहे? | |
| v_unknown_note | Answer a few questions in “Do I qualify?” and we will check. | “मी पात्र आहे का?” मधील काही प्रश्नांची उत्तरे द्या, आम्ही तपासू. | |
| hidden | {n} hidden because you probably do not qualify. | {n} लपवल्या आहेत कारण तुम्ही कदाचित पात्र नाही. | |
| aboutYou | Do I qualify? | मी पात्र आहे का? | |
| aboutYouHelp | Optional. Answer only what you are comfortable with. Your age, income and category are checked in your browser and are never sent. Only the question you type, and the state if you choose one, is used to search. | ऐच्छिक. तुम्हाला सोयीचे वाटेल तेवढेच सांगा. तुमचे वय, उत्पन्न आणि प्रवर्ग तुमच्या ब्राउझरमध्येच तपासले जातात आणि कुठेही पाठवले जात नाहीत. शोधासाठी फक्त तुम्ही लिहिलेला प्रश्न, आणि राज्य निवडले असल्यास ते, वापरले जाते. | |
| clear | Clear my answers | माझी उत्तरे पुसा | |
| state | State | राज्य | |
| gender | Gender | लिंग | |
| any | Not sure / any | माहीत नाही / कोणतेही | |
| female | Woman | महिला | |
| male | Man | पुरुष | |
| other | Other | इतर | |
| social | Social category | सामाजिक प्रवर्ग | |
| general | General | सर्वसाधारण | |
| tellAge | I will tell my age | मी माझे वय सांगेन | |
| age | Age | वय | |
| tellIncome | I will tell my family income per year | मी कुटुंबाचे वार्षिक उत्पन्न सांगेन | |
| income | Family income per year (₹) | कुटुंबाचे वार्षिक उत्पन्न (₹) | |
| hide | Hide schemes I probably do not qualify for | ज्या योजनांसाठी मी कदाचित पात्र नाही त्या लपवा | |
| back | Back to results | निकालांकडे परत | |
| close | Close | बंद करा | |
| why | Why this scheme came up | ही योजना का दिसली | |
| sec_overview | the scheme's summary | योजनेचा सारांश | |
| sec_benefits | the benefits section | लाभांचा भाग | |
| sec_eligibility | the eligibility section | पात्रतेचा भाग | |
| sec_documents | the documents section | कागदपत्रांचा भाग | |
| sec_application | the application section | अर्जाचा भाग | |
| youGet | What you get | तुम्हाला काय मिळते | |
| whoCan | Who can apply | कोण अर्ज करू शकतो | |
| bring | What to carry | सोबत काय न्यावे | |
| bringHelp | Tick what you already have. | तुमच्याकडे जे आहे त्यावर खूण करा. | |
| ready | {a} of {b} ready | {b} पैकी {a} तयार | |
| official | Official website | अधिकृत वेबसाइट | |
| whatsapp | Send on WhatsApp | WhatsApp वर पाठवा | |
| trust1 | Not a government website. A prototype built for the BharatGen Embeddathon. | ही सरकारी वेबसाइट नाही. BharatGen Embeddathon साठी बनवलेला प्रोटोटाइप आहे. | |
| footLinks | Quick links | जलद दुवे | |
| footTeam | Team | टीम | |
| footHow | How do I… | मी कसे… | |
| footPh | Describe a situation | तुमची परिस्थिती लिहा | |
| rState | only for {x} | फक्त {x} साठी | |
| rMin | minimum age {x} | किमान वय {x} | |
| rMax | maximum age {x} | कमाल वय {x} | |
| rIncome | income limit ₹{x} | उत्पन्न मर्यादा ₹{x} | |
| rSocial | for {x} only | फक्त {x} साठी | |
| rGenderF | for women only | फक्त महिलांसाठी | |
| rGenderM | for men only | फक्त पुरुषांसाठी | |
| shBring | Bring: | सोबत न्या: | |
| shOfficial | Official website: | अधिकृत वेबसाइट: | |
| shFrom | From Scheme Saathi | स्कीम साथी कडून | |

## Bengali (bn)

| key | English | Bengali | OK? |
|---|---|---|---|
| topNote | Prototype for the BharatGen Embeddathon 2026 · Techfest, IIT Bombay. Not a government website. | BharatGen Embeddathon 2026 · Techfest, IIT Bombay-এর জন্য প্রোটোটাইপ। এটি সরকারি ওয়েবসাইট নয়। | |
| skip | Skip to the main content | মূল অংশে যান | |
| langLabel | Language | ভাষা | |
| nav_home | Home | হোম | |
| nav_find | Results | ফলাফল | |
| nav_examples | Examples | উদাহরণ | |
| nav_how | Evidence | প্রমাণ | |
| nav_contact | Team | দল | |
| heroTitle | Tell us what is happening in your life. | আপনার জীবনে কী ঘটছে তা আমাদের বলুন। | |
| heroSub | You do not need to know the name of any scheme. Write in your own language, the way you would tell a neighbour. We will find the government schemes that may help. | আপনাকে কোনো প্রকল্পের নাম জানতে হবে না। প্রতিবেশীকে যেভাবে বলেন, সেভাবে নিজের ভাষায় লিখুন। যে সরকারি প্রকল্পগুলো সাহায্য করতে পারে, আমরা সেগুলো খুঁজে দেব। | |
| askLabel | Your situation | আপনার পরিস্থিতি | |
| askPh | For example: my husband passed away last year and I am 45… | যেমন: আমার স্বামী গত বছর মারা গেছেন এবং আমার বয়স ৪৫… | |
| askHelp | Start typing, or tap a saved question. | লেখা শুরু করুন, অথবা সংরক্ষিত একটি প্রশ্ন বেছে নিন। | |
| findBtn | Find schemes | প্রকল্প খুঁজুন | |
| searching | Searching… | খোঁজা হচ্ছে… | |
| askLive | Press “Find schemes” to search for exactly what you wrote. | আপনি যা লিখেছেন ঠিক তা খুঁজতে “প্রকল্প খুঁজুন” চাপুন। | |
| savedLabel | Saved questions: | সংরক্ষিত প্রশ্ন: | |
| savedPh | Choose a suggested question… | একটি প্রস্তাবিত প্রশ্ন বেছে নিন… | |
| heroCardsTitle | Try | চেষ্টা করুন | |
| noSaved | We do not have that question saved. | এই প্রশ্নটি আমাদের কাছে সংরক্ষিত নেই। | |
| noSavedMore | This page shows saved results only. A new question needs the live app. | এই পাতা শুধু সংরক্ষিত ফলাফল দেখায়। নতুন প্রশ্নের জন্য লাইভ অ্যাপ লাগবে। | |
| liveFail | The search server did not answer. Please try again, or pick a saved question. | সার্চ সার্ভার সাড়া দেয়নি। আবার চেষ্টা করুন, অথবা সংরক্ষিত একটি প্রশ্ন বেছে নিন। | |
| liveRate | Too many questions in a minute. Please wait a little and try again. | এক মিনিটে অনেক প্রশ্ন হয়ে গেছে। একটু অপেক্ষা করে আবার চেষ্টা করুন। | |
| resEyebrow | YOUR RESULTS | আপনার ফলাফল | |
| resTitle | Schemes that may help | যে প্রকল্পগুলো সাহায্য করতে পারে | |
| flowQ | Your question | আপনার প্রশ্ন | |
| askedAs | Searched as someone from | এই রাজ্যের একজন হিসেবে খোঁজা হয়েছে: | |
| searchedN | {n} schemes searched | {n}টি প্রকল্পে খোঁজা হয়েছে | |
| fallbackTitle | Param 2 could not be used for this new question. | এই নতুন প্রশ্নের জন্য Param 2 ব্যবহার করা যায়নি। | |
| fallbackMore | Keyword search was used instead. It can miss schemes written in another language, so please do not rely on it. | তার বদলে শব্দ মিলিয়ে খোঁজা হয়েছে। এতে অন্য ভাষায় লেখা প্রকল্প বাদ পড়তে পারে, তাই এর ওপর ভরসা করবেন না। | |
| notSure | We are not sure we found the right scheme. | সঠিক প্রকল্প পেয়েছি কি না, আমরা নিশ্চিত নই। | |
| notSureMore | These are the closest we have, shown faded. A weak match can be wrong, so please do not rely on it. You can also ask at a Common Service Centre (CSC) or the department's own office. | আমাদের কাছে যা আছে তার মধ্যে এগুলো সবচেয়ে কাছের, ফিকে করে দেখানো হয়েছে। দুর্বল মিল ভুল হতে পারে, তাই এর ওপর ভরসা করবেন না। আপনি কমন সার্ভিস সেন্টার (CSC) বা বিভাগের নিজস্ব অফিসেও জিজ্ঞেস করতে পারেন। | |
| nothing | We could not match this to a scheme. | আমরা এটিকে কোনো প্রকল্পের সঙ্গে মেলাতে পারিনি। | |
| nothingMore | That does not mean no help exists. Try describing it another way, or ask at a Common Service Centre (CSC). | এর মানে এই নয় যে কোনো সাহায্য নেই। অন্যভাবে লিখে দেখুন, অথবা কমন সার্ভিস সেন্টারে (CSC) জিজ্ঞেস করুন। | |
| match | match | মিল | |
| central | Central | কেন্দ্রীয় | |
| stateTag | State | রাজ্য | |
| viewDetails | Read more | আরও পড়ুন | |
| v_likely_title | You seem to qualify | আপনি যোগ্য বলে মনে হচ্ছে | |
| v_likely_note | Every detail you gave fits this scheme's rules. Please confirm on the official website before you travel. | আপনি যা জানিয়েছেন তার সবকিছু এই প্রকল্পের নিয়মের সঙ্গে মেলে। যাওয়ার আগে সরকারি ওয়েবসাইটে নিশ্চিত হয়ে নিন। | |
| v_maybe_title | You may not qualify | আপনি হয়তো যোগ্য নন | |
| v_unknown_title | Want to know if you qualify? | আপনি যোগ্য কি না জানতে চান? | |
| v_unknown_note | Answer a few questions in “Do I qualify?” and we will check. | “আমি কি যোগ্য?” অংশের কয়েকটি প্রশ্নের উত্তর দিন, আমরা দেখে নেব। | |
| hidden | {n} hidden because you probably do not qualify. | {n}টি লুকানো হয়েছে, কারণ আপনি হয়তো যোগ্য নন। | |
| aboutYou | Do I qualify? | আমি কি যোগ্য? | |
| aboutYouHelp | Optional. Answer only what you are comfortable with. Your age, income and category are checked in your browser and are never sent. Only the question you type, and the state if you choose one, is used to search. | ঐচ্ছিক। যতটুকু বলতে স্বচ্ছন্দ বোধ করেন, ততটুকুই বলুন। আপনার বয়স, আয় ও বর্গ আপনার ব্রাউজারেই যাচাই হয়, কোথাও পাঠানো হয় না। খোঁজার জন্য শুধু আপনার লেখা প্রশ্ন, আর রাজ্য বেছে থাকলে সেটি, ব্যবহার হয়। | |
| clear | Clear my answers | আমার উত্তর মুছুন | |
| state | State | রাজ্য | |
| gender | Gender | লিঙ্গ | |
| any | Not sure / any | জানি না / যেকোনো | |
| female | Woman | মহিলা | |
| male | Man | পুরুষ | |
| other | Other | অন্যান্য | |
| social | Social category | সামাজিক বর্গ | |
| general | General | সাধারণ | |
| tellAge | I will tell my age | আমি আমার বয়স বলব | |
| age | Age | বয়স | |
| tellIncome | I will tell my family income per year | আমি পরিবারের বার্ষিক আয় বলব | |
| income | Family income per year (₹) | পরিবারের বার্ষিক আয় (₹) | |
| hide | Hide schemes I probably do not qualify for | যেসব প্রকল্পের জন্য আমি হয়তো যোগ্য নই, সেগুলো লুকান | |
| back | Back to results | ফলাফলে ফিরে যান | |
| close | Close | বন্ধ করুন | |
| why | Why this scheme came up | এই প্রকল্পটি কেন এল | |
| sec_overview | the scheme's summary | প্রকল্পের সারসংক্ষেপ | |
| sec_benefits | the benefits section | সুবিধার অংশ | |
| sec_eligibility | the eligibility section | যোগ্যতার অংশ | |
| sec_documents | the documents section | নথির অংশ | |
| sec_application | the application section | আবেদনের অংশ | |
| youGet | What you get | আপনি কী পাবেন | |
| whoCan | Who can apply | কারা আবেদন করতে পারেন | |
| bring | What to carry | সঙ্গে কী নিয়ে যাবেন | |
| bringHelp | Tick what you already have. | যা আপনার কাছে আছে তাতে টিক দিন। | |
| ready | {a} of {b} ready | {b}টির মধ্যে {a}টি তৈরি | |
| official | Official website | সরকারি ওয়েবসাইট | |
| whatsapp | Send on WhatsApp | WhatsApp-এ পাঠান | |
| trust1 | Not a government website. A prototype built for the BharatGen Embeddathon. | এটি সরকারি ওয়েবসাইট নয়। BharatGen Embeddathon-এর জন্য তৈরি একটি প্রোটোটাইপ। | |
| footLinks | Quick links | দ্রুত লিঙ্ক | |
| footTeam | Team | দল | |
| footHow | How do I… | আমি কীভাবে… | |
| footPh | Describe a situation | আপনার পরিস্থিতি লিখুন | |
| rState | only for {x} | শুধু {x}-এর জন্য | |
| rMin | minimum age {x} | ন্যূনতম বয়স {x} | |
| rMax | maximum age {x} | সর্বোচ্চ বয়স {x} | |
| rIncome | income limit ₹{x} | আয়ের সীমা ₹{x} | |
| rSocial | for {x} only | শুধু {x}-এর জন্য | |
| rGenderF | for women only | শুধু মহিলাদের জন্য | |
| rGenderM | for men only | শুধু পুরুষদের জন্য | |
| shBring | Bring: | সঙ্গে নিন: | |
| shOfficial | Official website: | সরকারি ওয়েবসাইট: | |
| shFrom | From Scheme Saathi | স্কিম সাথী থেকে | |

## Tamil (ta)

| key | English | Tamil | OK? |
|---|---|---|---|
| topNote | Prototype for the BharatGen Embeddathon 2026 · Techfest, IIT Bombay. Not a government website. | BharatGen Embeddathon 2026 · Techfest, IIT Bombay-க்கான முன்மாதிரி. இது அரசு இணையதளம் அல்ல. | |
| skip | Skip to the main content | முக்கிய பகுதிக்குச் செல் | |
| langLabel | Language | மொழி | |
| nav_home | Home | முகப்பு | |
| nav_find | Results | முடிவுகள் | |
| nav_examples | Examples | எடுத்துக்காட்டுகள் | |
| nav_how | Evidence | ஆதாரம் | |
| nav_contact | Team | குழு | |
| heroTitle | Tell us what is happening in your life. | உங்கள் வாழ்க்கையில் என்ன நடக்கிறது என்று சொல்லுங்கள். | |
| heroSub | You do not need to know the name of any scheme. Write in your own language, the way you would tell a neighbour. We will find the government schemes that may help. | எந்தத் திட்டத்தின் பெயரையும் நீங்கள் தெரிந்திருக்க வேண்டியதில்லை. அண்டை வீட்டாரிடம் சொல்வது போல உங்கள் மொழியில் எழுதுங்கள். உதவக்கூடிய அரசுத் திட்டங்களை நாங்கள் தேடித் தருவோம். | |
| askLabel | Your situation | உங்கள் நிலைமை | |
| askPh | For example: my husband passed away last year and I am 45… | எடுத்துக்காட்டு: என் கணவர் கடந்த ஆண்டு காலமானார், எனக்கு 45 வயது… | |
| askHelp | Start typing, or tap a saved question. | தட்டச்சு செய்யத் தொடங்குங்கள், அல்லது சேமித்த கேள்வியைத் தேர்ந்தெடுங்கள். | |
| findBtn | Find schemes | திட்டங்களைத் தேடு | |
| searching | Searching… | தேடுகிறோம்… | |
| askLive | Press “Find schemes” to search for exactly what you wrote. | நீங்கள் எழுதியதையே தேட “திட்டங்களைத் தேடு” என்பதை அழுத்துங்கள். | |
| savedLabel | Saved questions: | சேமித்த கேள்விகள்: | |
| savedPh | Choose a suggested question… | பரிந்துரைக்கப்பட்ட கேள்வியைத் தேர்ந்தெடுங்கள்… | |
| heroCardsTitle | Try | முயன்று பாருங்கள் | |
| noSaved | We do not have that question saved. | அந்தக் கேள்வி எங்களிடம் சேமிக்கப்படவில்லை. | |
| noSavedMore | This page shows saved results only. A new question needs the live app. | இந்தப் பக்கம் சேமித்த முடிவுகளை மட்டுமே காட்டும். புதிய கேள்விக்கு நேரடி செயலி தேவை. | |
| liveFail | The search server did not answer. Please try again, or pick a saved question. | தேடல் சேவையகம் பதிலளிக்கவில்லை. மீண்டும் முயலுங்கள், அல்லது சேமித்த கேள்வியைத் தேர்ந்தெடுங்கள். | |
| liveRate | Too many questions in a minute. Please wait a little and try again. | ஒரு நிமிடத்தில் அதிகக் கேள்விகள். சற்றுக் காத்திருந்து மீண்டும் முயலுங்கள். | |
| resEyebrow | YOUR RESULTS | உங்கள் முடிவுகள் | |
| resTitle | Schemes that may help | உதவக்கூடிய திட்டங்கள் | |
| flowQ | Your question | உங்கள் கேள்வி | |
| askedAs | Searched as someone from | இந்த மாநிலத்தைச் சேர்ந்தவராகத் தேடப்பட்டது: | |
| searchedN | {n} schemes searched | {n} திட்டங்களில் தேடப்பட்டது | |
| fallbackTitle | Param 2 could not be used for this new question. | இந்தப் புதிய கேள்விக்கு Param 2-ஐப் பயன்படுத்த முடியவில்லை. | |
| fallbackMore | Keyword search was used instead. It can miss schemes written in another language, so please do not rely on it. | அதற்குப் பதிலாகச் சொல் தேடல் பயன்படுத்தப்பட்டது. வேறு மொழியில் எழுதப்பட்ட திட்டங்களை இது தவறவிடலாம்; எனவே இதை நம்பிவிட வேண்டாம். | |
| notSure | We are not sure we found the right scheme. | சரியான திட்டம் கிடைத்ததா என்று எங்களுக்குத் தெரியவில்லை. | |
| notSureMore | These are the closest we have, shown faded. A weak match can be wrong, so please do not rely on it. You can also ask at a Common Service Centre (CSC) or the department's own office. | எங்களிடம் உள்ளவற்றில் இவையே மிக நெருக்கமானவை, மங்கலாகக் காட்டப்பட்டுள்ளன. பலவீனமான பொருத்தம் தவறாக இருக்கலாம்; எனவே இதை நம்பிவிட வேண்டாம். பொது சேவை மையம் (CSC) அல்லது துறையின் சொந்த அலுவலகத்திலும் கேட்கலாம். | |
| nothing | We could not match this to a scheme. | இதை எந்தத் திட்டத்துடனும் பொருத்த முடியவில்லை. | |
| nothingMore | That does not mean no help exists. Try describing it another way, or ask at a Common Service Centre (CSC). | உதவி எதுவும் இல்லை என்று அர்த்தமல்ல. வேறு விதமாக எழுதிப் பாருங்கள், அல்லது பொது சேவை மையத்தில் (CSC) கேளுங்கள். | |
| match | match | பொருத்தம் | |
| central | Central | மத்திய | |
| stateTag | State | மாநில | |
| viewDetails | Read more | மேலும் படிக்க | |
| v_likely_title | You seem to qualify | நீங்கள் தகுதியுடையவராகத் தெரிகிறது | |
| v_likely_note | Every detail you gave fits this scheme's rules. Please confirm on the official website before you travel. | நீங்கள் கொடுத்த ஒவ்வொரு விவரமும் இந்தத் திட்டத்தின் விதிகளுடன் பொருந்துகிறது. பயணம் செய்வதற்கு முன் அதிகாரப்பூர்வ இணையதளத்தில் உறுதி செய்யுங்கள். | |
| v_maybe_title | You may not qualify | நீங்கள் தகுதி பெறாமல் இருக்கலாம் | |
| v_unknown_title | Want to know if you qualify? | நீங்கள் தகுதியுடையவரா என்று அறிய விரும்புகிறீர்களா? | |
| v_unknown_note | Answer a few questions in “Do I qualify?” and we will check. | “நான் தகுதியுடையவரா?” பகுதியில் சில கேள்விகளுக்குப் பதில் அளியுங்கள், நாங்கள் சரிபார்ப்போம். | |
| hidden | {n} hidden because you probably do not qualify. | {n} மறைக்கப்பட்டன, ஏனெனில் நீங்கள் தகுதி பெறாமல் இருக்கலாம். | |
| aboutYou | Do I qualify? | நான் தகுதியுடையவரா? | |
| aboutYouHelp | Optional. Answer only what you are comfortable with. Your age, income and category are checked in your browser and are never sent. Only the question you type, and the state if you choose one, is used to search. | விருப்பத்தின் பேரில். உங்களுக்குச் சொல்ல வசதியானதை மட்டும் சொல்லுங்கள். உங்கள் வயது, வருமானம், வகுப்பு ஆகியவை உங்கள் உலாவியிலேயே சரிபார்க்கப்படும், எங்கும் அனுப்பப்படாது. தேடலுக்கு நீங்கள் தட்டச்சு செய்த கேள்வி மட்டுமே, மாநிலத்தைத் தேர்ந்தெடுத்திருந்தால் அதுவும், பயன்படுத்தப்படும். | |
| clear | Clear my answers | என் பதில்களை அழி | |
| state | State | மாநிலம் | |
| gender | Gender | பாலினம் | |
| any | Not sure / any | தெரியாது / ஏதேனும் | |
| female | Woman | பெண் | |
| male | Man | ஆண் | |
| other | Other | பிற | |
| social | Social category | சமூகப் பிரிவு | |
| general | General | பொது | |
| tellAge | I will tell my age | என் வயதைச் சொல்கிறேன் | |
| age | Age | வயது | |
| tellIncome | I will tell my family income per year | குடும்பத்தின் ஆண்டு வருமானத்தைச் சொல்கிறேன் | |
| income | Family income per year (₹) | குடும்பத்தின் ஆண்டு வருமானம் (₹) | |
| hide | Hide schemes I probably do not qualify for | நான் தகுதி பெறாமல் இருக்கக்கூடிய திட்டங்களை மறை | |
| back | Back to results | முடிவுகளுக்குத் திரும்பு | |
| close | Close | மூடு | |
| why | Why this scheme came up | இந்தத் திட்டம் ஏன் வந்தது | |
| sec_overview | the scheme's summary | திட்டத்தின் சுருக்கம் | |
| sec_benefits | the benefits section | பலன்கள் பகுதி | |
| sec_eligibility | the eligibility section | தகுதிப் பகுதி | |
| sec_documents | the documents section | ஆவணங்கள் பகுதி | |
| sec_application | the application section | விண்ணப்பப் பகுதி | |
| youGet | What you get | உங்களுக்குக் கிடைப்பது | |
| whoCan | Who can apply | யார் விண்ணப்பிக்கலாம் | |
| bring | What to carry | என்ன எடுத்துச் செல்ல வேண்டும் | |
| bringHelp | Tick what you already have. | உங்களிடம் ஏற்கெனவே உள்ளவற்றில் குறியிடுங்கள். | |
| ready | {a} of {b} ready | {b}-இல் {a} தயார் | |
| official | Official website | அதிகாரப்பூர்வ இணையதளம் | |
| whatsapp | Send on WhatsApp | WhatsApp-இல் அனுப்பு | |
| trust1 | Not a government website. A prototype built for the BharatGen Embeddathon. | இது அரசு இணையதளம் அல்ல. BharatGen Embeddathon-க்காக உருவாக்கப்பட்ட முன்மாதிரி. | |
| footLinks | Quick links | விரைவு இணைப்புகள் | |
| footTeam | Team | குழு | |
| footHow | How do I… | நான் எப்படி… | |
| footPh | Describe a situation | உங்கள் நிலைமையை எழுதுங்கள் | |
| rState | only for {x} | {x} மாநிலத்தினருக்கு மட்டும் | |
| rMin | minimum age {x} | குறைந்தபட்ச வயது {x} | |
| rMax | maximum age {x} | அதிகபட்ச வயது {x} | |
| rIncome | income limit ₹{x} | வருமான வரம்பு ₹{x} | |
| rSocial | for {x} only | {x} பிரிவினருக்கு மட்டும் | |
| rGenderF | for women only | பெண்களுக்கு மட்டும் | |
| rGenderM | for men only | ஆண்களுக்கு மட்டும் | |
| shBring | Bring: | எடுத்துச் செல்ல: | |
| shOfficial | Official website: | அதிகாரப்பூர்வ இணையதளம்: | |
| shFrom | From Scheme Saathi | ஸ்கீம் சாத்தியிலிருந்து | |

## Telugu (te)

| key | English | Telugu | OK? |
|---|---|---|---|
| topNote | Prototype for the BharatGen Embeddathon 2026 · Techfest, IIT Bombay. Not a government website. | BharatGen Embeddathon 2026 · Techfest, IIT Bombay కోసం ప్రోటోటైప్. ఇది ప్రభుత్వ వెబ్‌సైట్ కాదు. | |
| skip | Skip to the main content | ప్రధాన భాగానికి వెళ్లండి | |
| langLabel | Language | భాష | |
| nav_home | Home | హోమ్ | |
| nav_find | Results | ఫలితాలు | |
| nav_examples | Examples | ఉదాహరణలు | |
| nav_how | Evidence | ఆధారాలు | |
| nav_contact | Team | బృందం | |
| heroTitle | Tell us what is happening in your life. | మీ జీవితంలో ఏం జరుగుతోందో మాకు చెప్పండి. | |
| heroSub | You do not need to know the name of any scheme. Write in your own language, the way you would tell a neighbour. We will find the government schemes that may help. | మీకు ఏ పథకం పేరూ తెలియాల్సిన అవసరం లేదు. పక్కింటివారికి చెప్పినట్టు మీ భాషలో రాయండి. సహాయపడగల ప్రభుత్వ పథకాలను మేము వెతికి చూపిస్తాం. | |
| askLabel | Your situation | మీ పరిస్థితి | |
| askPh | For example: my husband passed away last year and I am 45… | ఉదాహరణకు: నా భర్త గత సంవత్సరం మరణించారు, నాకు 45 ఏళ్లు… | |
| askHelp | Start typing, or tap a saved question. | టైప్ చేయడం ప్రారంభించండి, లేదా సేవ్ చేసిన ప్రశ్నను ఎంచుకోండి. | |
| findBtn | Find schemes | పథకాలను వెతకండి | |
| searching | Searching… | వెతుకుతున్నాం… | |
| askLive | Press “Find schemes” to search for exactly what you wrote. | మీరు రాసినదాన్నే వెతకడానికి “పథకాలను వెతకండి” నొక్కండి. | |
| savedLabel | Saved questions: | సేవ్ చేసిన ప్రశ్నలు: | |
| savedPh | Choose a suggested question… | సూచించిన ప్రశ్నను ఎంచుకోండి… | |
| heroCardsTitle | Try | ప్రయత్నించండి | |
| noSaved | We do not have that question saved. | ఆ ప్రశ్న మా వద్ద సేవ్ కాలేదు. | |
| noSavedMore | This page shows saved results only. A new question needs the live app. | ఈ పేజీ సేవ్ చేసిన ఫలితాలను మాత్రమే చూపుతుంది. కొత్త ప్రశ్నకు లైవ్ యాప్ కావాలి. | |
| liveFail | The search server did not answer. Please try again, or pick a saved question. | శోధన సర్వర్ స్పందించలేదు. మళ్లీ ప్రయత్నించండి, లేదా సేవ్ చేసిన ప్రశ్నను ఎంచుకోండి. | |
| liveRate | Too many questions in a minute. Please wait a little and try again. | ఒక నిమిషంలో చాలా ప్రశ్నలు వచ్చాయి. కాస్త ఆగి మళ్లీ ప్రయత్నించండి. | |
| resEyebrow | YOUR RESULTS | మీ ఫలితాలు | |
| resTitle | Schemes that may help | సహాయపడగల పథకాలు | |
| flowQ | Your question | మీ ప్రశ్న | |
| askedAs | Searched as someone from | ఈ రాష్ట్రానికి చెందినవారిగా వెతికాం: | |
| searchedN | {n} schemes searched | {n} పథకాలలో వెతికాం | |
| fallbackTitle | Param 2 could not be used for this new question. | ఈ కొత్త ప్రశ్నకు Param 2 ను ఉపయోగించలేకపోయాం. | |
| fallbackMore | Keyword search was used instead. It can miss schemes written in another language, so please do not rely on it. | దానికి బదులు పదాల ఆధారంగా వెతికాం. ఇది వేరే భాషలో రాసిన పథకాలను వదిలేయవచ్చు, కాబట్టి దీన్ని పూర్తిగా నమ్మకండి. | |
| notSure | We are not sure we found the right scheme. | సరైన పథకం దొరికిందో లేదో మాకు ఖచ్చితంగా తెలియదు. | |
| notSureMore | These are the closest we have, shown faded. A weak match can be wrong, so please do not rely on it. You can also ask at a Common Service Centre (CSC) or the department's own office. | మా వద్ద ఉన్నవాటిలో ఇవే అత్యంత దగ్గరివి, మసకగా చూపించాం. బలహీనమైన పోలిక తప్పు కావచ్చు, కాబట్టి దీన్ని పూర్తిగా నమ్మకండి. మీరు కామన్ సర్వీస్ సెంటర్ (CSC) లేదా శాఖ కార్యాలయంలో కూడా అడగవచ్చు. | |
| nothing | We could not match this to a scheme. | దీన్ని ఏ పథకంతోనూ సరిపోల్చలేకపోయాం. | |
| nothingMore | That does not mean no help exists. Try describing it another way, or ask at a Common Service Centre (CSC). | అంటే సహాయమే లేదని కాదు. మరో విధంగా రాసి చూడండి, లేదా కామన్ సర్వీస్ సెంటర్‌లో (CSC) అడగండి. | |
| match | match | పోలిక | |
| central | Central | కేంద్ర | |
| stateTag | State | రాష్ట్ర | |
| viewDetails | Read more | ఇంకా చదవండి | |
| v_likely_title | You seem to qualify | మీరు అర్హులుగా కనిపిస్తున్నారు | |
| v_likely_note | Every detail you gave fits this scheme's rules. Please confirm on the official website before you travel. | మీరు ఇచ్చిన ప్రతి వివరం ఈ పథకం నిబంధనలకు సరిపోతోంది. వెళ్లే ముందు అధికారిక వెబ్‌సైట్‌లో నిర్ధారించుకోండి. | |
| v_maybe_title | You may not qualify | మీరు అర్హులు కాకపోవచ్చు | |
| v_unknown_title | Want to know if you qualify? | మీరు అర్హులో కాదో తెలుసుకోవాలనుకుంటున్నారా? | |
| v_unknown_note | Answer a few questions in “Do I qualify?” and we will check. | “నేను అర్హుడినా?” లో కొన్ని ప్రశ్నలకు జవాబు ఇవ్వండి, మేము పరిశీలిస్తాం. | |
| hidden | {n} hidden because you probably do not qualify. | {n} దాచాం, ఎందుకంటే మీరు అర్హులు కాకపోవచ్చు. | |
| aboutYou | Do I qualify? | నేను అర్హుడినా? | |
| aboutYouHelp | Optional. Answer only what you are comfortable with. Your age, income and category are checked in your browser and are never sent. Only the question you type, and the state if you choose one, is used to search. | ఐచ్ఛికం. మీకు సౌకర్యంగా ఉన్నది మాత్రమే చెప్పండి. మీ వయసు, ఆదాయం, వర్గం మీ బ్రౌజర్‌లోనే తనిఖీ అవుతాయి, ఎక్కడికీ పంపబడవు. వెతకడానికి మీరు టైప్ చేసిన ప్రశ్న, రాష్ట్రాన్ని ఎంచుకుంటే అది మాత్రమే ఉపయోగిస్తాం. | |
| clear | Clear my answers | నా జవాబులను తొలగించు | |
| state | State | రాష్ట్రం | |
| gender | Gender | లింగం | |
| any | Not sure / any | తెలియదు / ఏదైనా | |
| female | Woman | మహిళ | |
| male | Man | పురుషుడు | |
| other | Other | ఇతర | |
| social | Social category | సామాజిక వర్గం | |
| general | General | సాధారణ | |
| tellAge | I will tell my age | నా వయసు చెబుతాను | |
| age | Age | వయసు | |
| tellIncome | I will tell my family income per year | కుటుంబ వార్షిక ఆదాయం చెబుతాను | |
| income | Family income per year (₹) | కుటుంబ వార్షిక ఆదాయం (₹) | |
| hide | Hide schemes I probably do not qualify for | నేను అర్హుడిని కాకపోవచ్చు అనిపించే పథకాలను దాచు | |
| back | Back to results | ఫలితాలకు తిరిగి వెళ్లు | |
| close | Close | మూసివేయి | |
| why | Why this scheme came up | ఈ పథకం ఎందుకు వచ్చింది | |
| sec_overview | the scheme's summary | పథకం సారాంశం | |
| sec_benefits | the benefits section | ప్రయోజనాల భాగం | |
| sec_eligibility | the eligibility section | అర్హత భాగం | |
| sec_documents | the documents section | పత్రాల భాగం | |
| sec_application | the application section | దరఖాస్తు భాగం | |
| youGet | What you get | మీకు ఏం లభిస్తుంది | |
| whoCan | Who can apply | ఎవరు దరఖాస్తు చేయవచ్చు | |
| bring | What to carry | ఏం తీసుకెళ్లాలి | |
| bringHelp | Tick what you already have. | మీ వద్ద ఇప్పటికే ఉన్నవాటికి టిక్ చేయండి. | |
| ready | {a} of {b} ready | {b} లో {a} సిద్ధం | |
| official | Official website | అధికారిక వెబ్‌సైట్ | |
| whatsapp | Send on WhatsApp | WhatsApp లో పంపండి | |
| trust1 | Not a government website. A prototype built for the BharatGen Embeddathon. | ఇది ప్రభుత్వ వెబ్‌సైట్ కాదు. BharatGen Embeddathon కోసం తయారు చేసిన ప్రోటోటైప్. | |
| footLinks | Quick links | త్వరిత లింకులు | |
| footTeam | Team | బృందం | |
| footHow | How do I… | నేను ఎలా… | |
| footPh | Describe a situation | మీ పరిస్థితిని రాయండి | |
| rState | only for {x} | {x} వారికి మాత్రమే | |
| rMin | minimum age {x} | కనీస వయసు {x} | |
| rMax | maximum age {x} | గరిష్ఠ వయసు {x} | |
| rIncome | income limit ₹{x} | ఆదాయ పరిమితి ₹{x} | |
| rSocial | for {x} only | {x} వారికి మాత్రమే | |
| rGenderF | for women only | మహిళలకు మాత్రమే | |
| rGenderM | for men only | పురుషులకు మాత్రమే | |
| shBring | Bring: | తీసుకెళ్లాల్సినవి: | |
| shOfficial | Official website: | అధికారిక వెబ్‌సైట్: | |
| shFrom | From Scheme Saathi | స్కీమ్ సాథీ నుంచి | |

## Kannada (kn)

| key | English | Kannada | OK? |
|---|---|---|---|
| topNote | Prototype for the BharatGen Embeddathon 2026 · Techfest, IIT Bombay. Not a government website. | BharatGen Embeddathon 2026 · Techfest, IIT Bombay ಗಾಗಿ ಮಾದರಿ. ಇದು ಸರ್ಕಾರಿ ವೆಬ್‌ಸೈಟ್ ಅಲ್ಲ. | |
| skip | Skip to the main content | ಮುಖ್ಯ ಭಾಗಕ್ಕೆ ಹೋಗಿ | |
| langLabel | Language | ಭಾಷೆ | |
| nav_home | Home | ಮುಖಪುಟ | |
| nav_find | Results | ಫಲಿತಾಂಶ | |
| nav_examples | Examples | ಉದಾಹರಣೆಗಳು | |
| nav_how | Evidence | ಆಧಾರ | |
| nav_contact | Team | ತಂಡ | |
| heroTitle | Tell us what is happening in your life. | ನಿಮ್ಮ ಜೀವನದಲ್ಲಿ ಏನಾಗುತ್ತಿದೆ ಎಂದು ನಮಗೆ ಹೇಳಿ. | |
| heroSub | You do not need to know the name of any scheme. Write in your own language, the way you would tell a neighbour. We will find the government schemes that may help. | ನಿಮಗೆ ಯಾವುದೇ ಯೋಜನೆಯ ಹೆಸರು ತಿಳಿದಿರಬೇಕಿಲ್ಲ. ನೆರೆಯವರಿಗೆ ಹೇಳುವಂತೆ ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ ಬರೆಯಿರಿ. ನೆರವಾಗಬಲ್ಲ ಸರ್ಕಾರಿ ಯೋಜನೆಗಳನ್ನು ನಾವು ಹುಡುಕಿ ತೋರಿಸುತ್ತೇವೆ. | |
| askLabel | Your situation | ನಿಮ್ಮ ಪರಿಸ್ಥಿತಿ | |
| askPh | For example: my husband passed away last year and I am 45… | ಉದಾಹರಣೆಗೆ: ನನ್ನ ಪತಿ ಕಳೆದ ವರ್ಷ ತೀರಿಕೊಂಡರು, ನನಗೆ 45 ವರ್ಷ… | |
| askHelp | Start typing, or tap a saved question. | ಟೈಪ್ ಮಾಡಲು ಆರಂಭಿಸಿ, ಅಥವಾ ಉಳಿಸಿದ ಪ್ರಶ್ನೆಯನ್ನು ಆರಿಸಿ. | |
| findBtn | Find schemes | ಯೋಜನೆಗಳನ್ನು ಹುಡುಕಿ | |
| searching | Searching… | ಹುಡುಕಲಾಗುತ್ತಿದೆ… | |
| askLive | Press “Find schemes” to search for exactly what you wrote. | ನೀವು ಬರೆದುದನ್ನೇ ಹುಡುಕಲು “ಯೋಜನೆಗಳನ್ನು ಹುಡುಕಿ” ಒತ್ತಿ. | |
| savedLabel | Saved questions: | ಉಳಿಸಿದ ಪ್ರಶ್ನೆಗಳು: | |
| savedPh | Choose a suggested question… | ಸೂಚಿಸಿದ ಪ್ರಶ್ನೆಯನ್ನು ಆರಿಸಿ… | |
| heroCardsTitle | Try | ಪ್ರಯತ್ನಿಸಿ | |
| noSaved | We do not have that question saved. | ಆ ಪ್ರಶ್ನೆ ನಮ್ಮಲ್ಲಿ ಉಳಿದಿಲ್ಲ. | |
| noSavedMore | This page shows saved results only. A new question needs the live app. | ಈ ಪುಟ ಉಳಿಸಿದ ಫಲಿತಾಂಶಗಳನ್ನು ಮಾತ್ರ ತೋರಿಸುತ್ತದೆ. ಹೊಸ ಪ್ರಶ್ನೆಗೆ ಲೈವ್ ಆ್ಯಪ್ ಬೇಕು. | |
| liveFail | The search server did not answer. Please try again, or pick a saved question. | ಹುಡುಕಾಟ ಸರ್ವರ್ ಉತ್ತರಿಸಲಿಲ್ಲ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ, ಅಥವಾ ಉಳಿಸಿದ ಪ್ರಶ್ನೆಯನ್ನು ಆರಿಸಿ. | |
| liveRate | Too many questions in a minute. Please wait a little and try again. | ಒಂದು ನಿಮಿಷದಲ್ಲಿ ತುಂಬಾ ಪ್ರಶ್ನೆಗಳಾದವು. ಸ್ವಲ್ಪ ಕಾದು ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ. | |
| resEyebrow | YOUR RESULTS | ನಿಮ್ಮ ಫಲಿತಾಂಶಗಳು | |
| resTitle | Schemes that may help | ನೆರವಾಗಬಲ್ಲ ಯೋಜನೆಗಳು | |
| flowQ | Your question | ನಿಮ್ಮ ಪ್ರಶ್ನೆ | |
| askedAs | Searched as someone from | ಈ ರಾಜ್ಯದವರಾಗಿ ಹುಡುಕಲಾಗಿದೆ: | |
| searchedN | {n} schemes searched | {n} ಯೋಜನೆಗಳಲ್ಲಿ ಹುಡುಕಲಾಗಿದೆ | |
| fallbackTitle | Param 2 could not be used for this new question. | ಈ ಹೊಸ ಪ್ರಶ್ನೆಗೆ Param 2 ಬಳಸಲು ಆಗಲಿಲ್ಲ. | |
| fallbackMore | Keyword search was used instead. It can miss schemes written in another language, so please do not rely on it. | ಅದರ ಬದಲು ಪದಗಳ ಆಧಾರದ ಹುಡುಕಾಟ ಬಳಸಲಾಗಿದೆ. ಇದು ಬೇರೆ ಭಾಷೆಯಲ್ಲಿ ಬರೆದ ಯೋಜನೆಗಳನ್ನು ಬಿಟ್ಟುಬಿಡಬಹುದು, ಆದ್ದರಿಂದ ಇದನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ನಂಬಬೇಡಿ. | |
| notSure | We are not sure we found the right scheme. | ಸರಿಯಾದ ಯೋಜನೆ ಸಿಕ್ಕಿದೆಯೇ ಎಂದು ನಮಗೆ ಖಚಿತವಿಲ್ಲ. | |
| notSureMore | These are the closest we have, shown faded. A weak match can be wrong, so please do not rely on it. You can also ask at a Common Service Centre (CSC) or the department's own office. | ನಮ್ಮಲ್ಲಿರುವವುಗಳಲ್ಲಿ ಇವೇ ಹೆಚ್ಚು ಹತ್ತಿರದವು, ಮಂಕಾಗಿ ತೋರಿಸಲಾಗಿದೆ. ದುರ್ಬಲ ಹೊಂದಾಣಿಕೆ ತಪ್ಪಾಗಿರಬಹುದು, ಆದ್ದರಿಂದ ಇದನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ನಂಬಬೇಡಿ. ನೀವು ಕಾಮನ್ ಸರ್ವಿಸ್ ಸೆಂಟರ್ (CSC) ಅಥವಾ ಇಲಾಖೆಯ ಕಚೇರಿಯಲ್ಲೂ ಕೇಳಬಹುದು. | |
| nothing | We could not match this to a scheme. | ಇದನ್ನು ಯಾವುದೇ ಯೋಜನೆಗೆ ಹೊಂದಿಸಲು ನಮಗೆ ಆಗಲಿಲ್ಲ. | |
| nothingMore | That does not mean no help exists. Try describing it another way, or ask at a Common Service Centre (CSC). | ಇದರರ್ಥ ಯಾವುದೇ ನೆರವು ಇಲ್ಲ ಎಂದಲ್ಲ. ಬೇರೆ ರೀತಿಯಲ್ಲಿ ಬರೆದು ನೋಡಿ, ಅಥವಾ ಕಾಮನ್ ಸರ್ವಿಸ್ ಸೆಂಟರ್‌ನಲ್ಲಿ (CSC) ಕೇಳಿ. | |
| match | match | ಹೊಂದಾಣಿಕೆ | |
| central | Central | ಕೇಂದ್ರ | |
| stateTag | State | ರಾಜ್ಯ | |
| viewDetails | Read more | ಇನ್ನಷ್ಟು ಓದಿ | |
| v_likely_title | You seem to qualify | ನೀವು ಅರ್ಹರಂತೆ ಕಾಣುತ್ತಿದೆ | |
| v_likely_note | Every detail you gave fits this scheme's rules. Please confirm on the official website before you travel. | ನೀವು ನೀಡಿದ ಪ್ರತಿಯೊಂದು ವಿವರವೂ ಈ ಯೋಜನೆಯ ನಿಯಮಗಳಿಗೆ ಹೊಂದುತ್ತದೆ. ಹೋಗುವ ಮೊದಲು ಅಧಿಕೃತ ವೆಬ್‌ಸೈಟ್‌ನಲ್ಲಿ ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ. | |
| v_maybe_title | You may not qualify | ನೀವು ಅರ್ಹರಾಗಿಲ್ಲದಿರಬಹುದು | |
| v_unknown_title | Want to know if you qualify? | ನೀವು ಅರ್ಹರೇ ಎಂದು ತಿಳಿಯಬೇಕೇ? | |
| v_unknown_note | Answer a few questions in “Do I qualify?” and we will check. | “ನಾನು ಅರ್ಹನೇ?” ವಿಭಾಗದ ಕೆಲವು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸಿ, ನಾವು ಪರಿಶೀಲಿಸುತ್ತೇವೆ. | |
| hidden | {n} hidden because you probably do not qualify. | {n} ಮರೆಮಾಡಲಾಗಿದೆ, ಏಕೆಂದರೆ ನೀವು ಅರ್ಹರಾಗಿಲ್ಲದಿರಬಹುದು. | |
| aboutYou | Do I qualify? | ನಾನು ಅರ್ಹನೇ? | |
| aboutYouHelp | Optional. Answer only what you are comfortable with. Your age, income and category are checked in your browser and are never sent. Only the question you type, and the state if you choose one, is used to search. | ಐಚ್ಛಿಕ. ನಿಮಗೆ ಹೇಳಲು ಸರಿ ಎನಿಸುವುದನ್ನು ಮಾತ್ರ ತಿಳಿಸಿ. ನಿಮ್ಮ ವಯಸ್ಸು, ಆದಾಯ ಮತ್ತು ವರ್ಗವನ್ನು ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನಲ್ಲೇ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ, ಎಲ್ಲಿಗೂ ಕಳುಹಿಸಲಾಗುವುದಿಲ್ಲ. ಹುಡುಕಾಟಕ್ಕೆ ನೀವು ಟೈಪ್ ಮಾಡಿದ ಪ್ರಶ್ನೆ, ಮತ್ತು ರಾಜ್ಯ ಆರಿಸಿದ್ದರೆ ಅದನ್ನು ಮಾತ್ರ ಬಳಸಲಾಗುತ್ತದೆ. | |
| clear | Clear my answers | ನನ್ನ ಉತ್ತರಗಳನ್ನು ಅಳಿಸಿ | |
| state | State | ರಾಜ್ಯ | |
| gender | Gender | ಲಿಂಗ | |
| any | Not sure / any | ಗೊತ್ತಿಲ್ಲ / ಯಾವುದೇ | |
| female | Woman | ಮಹಿಳೆ | |
| male | Man | ಪುರುಷ | |
| other | Other | ಇತರೆ | |
| social | Social category | ಸಾಮಾಜಿಕ ವರ್ಗ | |
| general | General | ಸಾಮಾನ್ಯ | |
| tellAge | I will tell my age | ನನ್ನ ವಯಸ್ಸನ್ನು ಹೇಳುತ್ತೇನೆ | |
| age | Age | ವಯಸ್ಸು | |
| tellIncome | I will tell my family income per year | ಕುಟುಂಬದ ವಾರ್ಷಿಕ ಆದಾಯವನ್ನು ಹೇಳುತ್ತೇನೆ | |
| income | Family income per year (₹) | ಕುಟುಂಬದ ವಾರ್ಷಿಕ ಆದಾಯ (₹) | |
| hide | Hide schemes I probably do not qualify for | ನಾನು ಅರ್ಹನಾಗಿಲ್ಲದಿರಬಹುದಾದ ಯೋಜನೆಗಳನ್ನು ಮರೆಮಾಡಿ | |
| back | Back to results | ಫಲಿತಾಂಶಗಳಿಗೆ ಹಿಂತಿರುಗಿ | |
| close | Close | ಮುಚ್ಚಿ | |
| why | Why this scheme came up | ಈ ಯೋಜನೆ ಏಕೆ ಬಂತು | |
| sec_overview | the scheme's summary | ಯೋಜನೆಯ ಸಾರಾಂಶ | |
| sec_benefits | the benefits section | ಪ್ರಯೋಜನಗಳ ಭಾಗ | |
| sec_eligibility | the eligibility section | ಅರ್ಹತೆಯ ಭಾಗ | |
| sec_documents | the documents section | ದಾಖಲೆಗಳ ಭಾಗ | |
| sec_application | the application section | ಅರ್ಜಿಯ ಭಾಗ | |
| youGet | What you get | ನಿಮಗೆ ಸಿಗುವುದು | |
| whoCan | Who can apply | ಯಾರು ಅರ್ಜಿ ಸಲ್ಲಿಸಬಹುದು | |
| bring | What to carry | ಏನನ್ನು ತೆಗೆದುಕೊಂಡು ಹೋಗಬೇಕು | |
| bringHelp | Tick what you already have. | ನಿಮ್ಮಲ್ಲಿ ಈಗಾಗಲೇ ಇರುವುದಕ್ಕೆ ಟಿಕ್ ಮಾಡಿ. | |
| ready | {a} of {b} ready | {b} ರಲ್ಲಿ {a} ಸಿದ್ಧ | |
| official | Official website | ಅಧಿಕೃತ ವೆಬ್‌ಸೈಟ್ | |
| whatsapp | Send on WhatsApp | WhatsApp ನಲ್ಲಿ ಕಳುಹಿಸಿ | |
| trust1 | Not a government website. A prototype built for the BharatGen Embeddathon. | ಇದು ಸರ್ಕಾರಿ ವೆಬ್‌ಸೈಟ್ ಅಲ್ಲ. BharatGen Embeddathon ಗಾಗಿ ಮಾಡಿದ ಮಾದರಿ. | |
| footLinks | Quick links | ತ್ವರಿತ ಕೊಂಡಿಗಳು | |
| footTeam | Team | ತಂಡ | |
| footHow | How do I… | ನಾನು ಹೇಗೆ… | |
| footPh | Describe a situation | ನಿಮ್ಮ ಪರಿಸ್ಥಿತಿಯನ್ನು ಬರೆಯಿರಿ | |
| rState | only for {x} | {x} ದವರಿಗೆ ಮಾತ್ರ | |
| rMin | minimum age {x} | ಕನಿಷ್ಠ ವಯಸ್ಸು {x} | |
| rMax | maximum age {x} | ಗರಿಷ್ಠ ವಯಸ್ಸು {x} | |
| rIncome | income limit ₹{x} | ಆದಾಯ ಮಿತಿ ₹{x} | |
| rSocial | for {x} only | {x} ವರ್ಗದವರಿಗೆ ಮಾತ್ರ | |
| rGenderF | for women only | ಮಹಿಳೆಯರಿಗೆ ಮಾತ್ರ | |
| rGenderM | for men only | ಪುರುಷರಿಗೆ ಮಾತ್ರ | |
| shBring | Bring: | ತೆಗೆದುಕೊಂಡು ಹೋಗಿ: | |
| shOfficial | Official website: | ಅಧಿಕೃತ ವೆಬ್‌ಸೈಟ್: | |
| shFrom | From Scheme Saathi | ಸ್ಕೀಮ್ ಸಾಥಿಯಿಂದ | |

## Malayalam (ml)

| key | English | Malayalam | OK? |
|---|---|---|---|
| topNote | Prototype for the BharatGen Embeddathon 2026 · Techfest, IIT Bombay. Not a government website. | BharatGen Embeddathon 2026 · Techfest, IIT Bombay-ക്കായുള്ള മാതൃക. ഇത് സർക്കാർ വെബ്സൈറ്റ് അല്ല. | |
| skip | Skip to the main content | പ്രധാന ഭാഗത്തേക്കു പോകുക | |
| langLabel | Language | ഭാഷ | |
| nav_home | Home | ഹോം | |
| nav_find | Results | ഫലങ്ങൾ | |
| nav_examples | Examples | ഉദാഹരണങ്ങൾ | |
| nav_how | Evidence | തെളിവ് | |
| nav_contact | Team | ടീം | |
| heroTitle | Tell us what is happening in your life. | നിങ്ങളുടെ ജീവിതത്തിൽ എന്താണ് സംഭവിക്കുന്നതെന്നു ഞങ്ങളോടു പറയൂ. | |
| heroSub | You do not need to know the name of any scheme. Write in your own language, the way you would tell a neighbour. We will find the government schemes that may help. | ഏതെങ്കിലും പദ്ധതിയുടെ പേര് നിങ്ങൾ അറിഞ്ഞിരിക്കേണ്ടതില്ല. അയൽക്കാരനോടു പറയുന്നതുപോലെ നിങ്ങളുടെ ഭാഷയിൽ എഴുതൂ. സഹായിക്കാവുന്ന സർക്കാർ പദ്ധതികൾ ഞങ്ങൾ കണ്ടെത്തിത്തരാം. | |
| askLabel | Your situation | നിങ്ങളുടെ സാഹചര്യം | |
| askPh | For example: my husband passed away last year and I am 45… | ഉദാഹരണം: എന്റെ ഭർത്താവ് കഴിഞ്ഞ വർഷം മരിച്ചു, എനിക്ക് 45 വയസ്സാണ്… | |
| askHelp | Start typing, or tap a saved question. | ടൈപ്പ് ചെയ്തു തുടങ്ങൂ, അല്ലെങ്കിൽ സേവ് ചെയ്ത ഒരു ചോദ്യം തിരഞ്ഞെടുക്കൂ. | |
| findBtn | Find schemes | പദ്ധതികൾ തിരയൂ | |
| searching | Searching… | തിരയുന്നു… | |
| askLive | Press “Find schemes” to search for exactly what you wrote. | നിങ്ങൾ എഴുതിയതുതന്നെ തിരയാൻ “പദ്ധതികൾ തിരയൂ” അമർത്തൂ. | |
| savedLabel | Saved questions: | സേവ് ചെയ്ത ചോദ്യങ്ങൾ: | |
| savedPh | Choose a suggested question… | നിർദ്ദേശിച്ച ഒരു ചോദ്യം തിരഞ്ഞെടുക്കൂ… | |
| heroCardsTitle | Try | പരീക്ഷിക്കൂ | |
| noSaved | We do not have that question saved. | ആ ചോദ്യം ഞങ്ങളുടെ പക്കൽ സേവ് ചെയ്തിട്ടില്ല. | |
| noSavedMore | This page shows saved results only. A new question needs the live app. | ഈ പേജ് സേവ് ചെയ്ത ഫലങ്ങൾ മാത്രമേ കാണിക്കൂ. പുതിയ ചോദ്യത്തിന് ലൈവ് ആപ്പ് വേണം. | |
| liveFail | The search server did not answer. Please try again, or pick a saved question. | തിരച്ചിൽ സെർവർ പ്രതികരിച്ചില്ല. വീണ്ടും ശ്രമിക്കൂ, അല്ലെങ്കിൽ സേവ് ചെയ്ത ഒരു ചോദ്യം തിരഞ്ഞെടുക്കൂ. | |
| liveRate | Too many questions in a minute. Please wait a little and try again. | ഒരു മിനിറ്റിൽ വളരെയധികം ചോദ്യങ്ങളായി. അൽപം കാത്തിരുന്ന് വീണ്ടും ശ്രമിക്കൂ. | |
| resEyebrow | YOUR RESULTS | നിങ്ങളുടെ ഫലങ്ങൾ | |
| resTitle | Schemes that may help | സഹായിക്കാവുന്ന പദ്ധതികൾ | |
| flowQ | Your question | നിങ്ങളുടെ ചോദ്യം | |
| askedAs | Searched as someone from | ഈ സംസ്ഥാനക്കാരനായി തിരഞ്ഞത്: | |
| searchedN | {n} schemes searched | {n} പദ്ധതികളിൽ തിരഞ്ഞു | |
| fallbackTitle | Param 2 could not be used for this new question. | ഈ പുതിയ ചോദ്യത്തിന് Param 2 ഉപയോഗിക്കാൻ കഴിഞ്ഞില്ല. | |
| fallbackMore | Keyword search was used instead. It can miss schemes written in another language, so please do not rely on it. | പകരം വാക്കുകൾ ഒത്തുനോക്കിയുള്ള തിരച്ചിലാണ് ഉപയോഗിച്ചത്. മറ്റൊരു ഭാഷയിൽ എഴുതിയ പദ്ധതികൾ ഇതു വിട്ടുപോയേക്കാം, അതിനാൽ ഇതിനെ പൂർണമായി ആശ്രയിക്കരുത്. | |
| notSure | We are not sure we found the right scheme. | ശരിയായ പദ്ധതിയാണു കിട്ടിയതെന്ന് ഞങ്ങൾക്ക് ഉറപ്പില്ല. | |
| notSureMore | These are the closest we have, shown faded. A weak match can be wrong, so please do not rely on it. You can also ask at a Common Service Centre (CSC) or the department's own office. | ഞങ്ങളുടെ പക്കലുള്ളവയിൽ ഏറ്റവും അടുത്തവയാണിത്, മങ്ങിച്ചാണു കാണിച്ചിരിക്കുന്നത്. ദുർബലമായ പൊരുത്തം തെറ്റായിരിക്കാം, അതിനാൽ ഇതിനെ പൂർണമായി ആശ്രയിക്കരുത്. കോമൺ സർവീസ് സെന്ററിലോ (CSC) വകുപ്പിന്റെ ഓഫീസിലോ നിങ്ങൾക്കു ചോദിക്കാം. | |
| nothing | We could not match this to a scheme. | ഇതിനെ ഒരു പദ്ധതിയുമായും പൊരുത്തപ്പെടുത്താൻ ഞങ്ങൾക്കു കഴിഞ്ഞില്ല. | |
| nothingMore | That does not mean no help exists. Try describing it another way, or ask at a Common Service Centre (CSC). | സഹായം ഒന്നുമില്ല എന്നല്ല ഇതിനർത്ഥം. മറ്റൊരു രീതിയിൽ എഴുതിനോക്കൂ, അല്ലെങ്കിൽ കോമൺ സർവീസ് സെന്ററിൽ (CSC) ചോദിക്കൂ. | |
| match | match | പൊരുത്തം | |
| central | Central | കേന്ദ്ര | |
| stateTag | State | സംസ്ഥാന | |
| viewDetails | Read more | കൂടുതൽ വായിക്കുക | |
| v_likely_title | You seem to qualify | നിങ്ങൾ അർഹരാണെന്നു തോന്നുന്നു | |
| v_likely_note | Every detail you gave fits this scheme's rules. Please confirm on the official website before you travel. | നിങ്ങൾ നൽകിയ എല്ലാ വിവരങ്ങളും ഈ പദ്ധതിയുടെ നിബന്ധനകളുമായി ഒത്തുപോകുന്നു. യാത്ര ചെയ്യുന്നതിനു മുമ്പ് ഔദ്യോഗിക വെബ്സൈറ്റിൽ ഉറപ്പാക്കുക. | |
| v_maybe_title | You may not qualify | നിങ്ങൾ അർഹരല്ലായിരിക്കാം | |
| v_unknown_title | Want to know if you qualify? | നിങ്ങൾ അർഹരാണോ എന്ന് അറിയണോ? | |
| v_unknown_note | Answer a few questions in “Do I qualify?” and we will check. | “ഞാൻ അർഹനാണോ?” എന്നതിലെ ചില ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകൂ, ഞങ്ങൾ പരിശോധിക്കാം. | |
| hidden | {n} hidden because you probably do not qualify. | {n} മറച്ചിരിക്കുന്നു, കാരണം നിങ്ങൾ അർഹരല്ലായിരിക്കാം. | |
| aboutYou | Do I qualify? | ഞാൻ അർഹനാണോ? | |
| aboutYouHelp | Optional. Answer only what you are comfortable with. Your age, income and category are checked in your browser and are never sent. Only the question you type, and the state if you choose one, is used to search. | ഐച്ഛികം. പറയാൻ സൗകര്യമുള്ളതു മാത്രം പറയൂ. നിങ്ങളുടെ വയസ്സ്, വരുമാനം, വിഭാഗം എന്നിവ നിങ്ങളുടെ ബ്രൗസറിൽത്തന്നെ പരിശോധിക്കുന്നു, എവിടേക്കും അയയ്ക്കുന്നില്ല. തിരയാൻ നിങ്ങൾ ടൈപ്പ് ചെയ്ത ചോദ്യവും, സംസ്ഥാനം തിരഞ്ഞെടുത്തെങ്കിൽ അതും മാത്രമേ ഉപയോഗിക്കൂ. | |
| clear | Clear my answers | എന്റെ ഉത്തരങ്ങൾ മായ്ക്കൂ | |
| state | State | സംസ്ഥാനം | |
| gender | Gender | ലിംഗം | |
| any | Not sure / any | അറിയില്ല / ഏതും | |
| female | Woman | സ്ത്രീ | |
| male | Man | പുരുഷൻ | |
| other | Other | മറ്റുള്ളവ | |
| social | Social category | സാമൂഹിക വിഭാഗം | |
| general | General | പൊതു | |
| tellAge | I will tell my age | ഞാൻ എന്റെ വയസ്സു പറയാം | |
| age | Age | വയസ്സ് | |
| tellIncome | I will tell my family income per year | ഞാൻ കുടുംബത്തിന്റെ വാർഷിക വരുമാനം പറയാം | |
| income | Family income per year (₹) | കുടുംബത്തിന്റെ വാർഷിക വരുമാനം (₹) | |
| hide | Hide schemes I probably do not qualify for | ഞാൻ അർഹനല്ലായിരിക്കാവുന്ന പദ്ധതികൾ മറയ്ക്കൂ | |
| back | Back to results | ഫലങ്ങളിലേക്കു മടങ്ങുക | |
| close | Close | അടയ്ക്കുക | |
| why | Why this scheme came up | ഈ പദ്ധതി എന്തുകൊണ്ടു വന്നു | |
| sec_overview | the scheme's summary | പദ്ധതിയുടെ സംഗ്രഹം | |
| sec_benefits | the benefits section | ആനുകൂല്യങ്ങളുടെ ഭാഗം | |
| sec_eligibility | the eligibility section | അർഹതയുടെ ഭാഗം | |
| sec_documents | the documents section | രേഖകളുടെ ഭാഗം | |
| sec_application | the application section | അപേക്ഷയുടെ ഭാഗം | |
| youGet | What you get | നിങ്ങൾക്കു ലഭിക്കുന്നത് | |
| whoCan | Who can apply | ആർക്ക് അപേക്ഷിക്കാം | |
| bring | What to carry | എന്തൊക്കെ കൊണ്ടുപോകണം | |
| bringHelp | Tick what you already have. | നിങ്ങളുടെ പക്കൽ ഇപ്പോഴുള്ളതിൽ ടിക്ക് ഇടൂ. | |
| ready | {a} of {b} ready | {b} ൽ {a} തയ്യാർ | |
| official | Official website | ഔദ്യോഗിക വെബ്സൈറ്റ് | |
| whatsapp | Send on WhatsApp | WhatsApp-ൽ അയയ്ക്കൂ | |
| trust1 | Not a government website. A prototype built for the BharatGen Embeddathon. | ഇത് സർക്കാർ വെബ്സൈറ്റ് അല്ല. BharatGen Embeddathon-നായി തയ്യാറാക്കിയ മാതൃകയാണ്. | |
| footLinks | Quick links | ദ്രുത ലിങ്കുകൾ | |
| footTeam | Team | ടീം | |
| footHow | How do I… | ഞാൻ എങ്ങനെ… | |
| footPh | Describe a situation | നിങ്ങളുടെ സാഹചര്യം എഴുതൂ | |
| rState | only for {x} | {x} സംസ്ഥാനക്കാർക്കു മാത്രം | |
| rMin | minimum age {x} | കുറഞ്ഞ പ്രായം {x} | |
| rMax | maximum age {x} | കൂടിയ പ്രായം {x} | |
| rIncome | income limit ₹{x} | വരുമാന പരിധി ₹{x} | |
| rSocial | for {x} only | {x} വിഭാഗത്തിനു മാത്രം | |
| rGenderF | for women only | സ്ത്രീകൾക്കു മാത്രം | |
| rGenderM | for men only | പുരുഷന്മാർക്കു മാത്രം | |
| shBring | Bring: | കൊണ്ടുപോകാൻ: | |
| shOfficial | Official website: | ഔദ്യോഗിക വെബ്സൈറ്റ്: | |
| shFrom | From Scheme Saathi | സ്കീം സാഥിയിൽ നിന്ന് | |

## Gujarati (gu)

| key | English | Gujarati | OK? |
|---|---|---|---|
| topNote | Prototype for the BharatGen Embeddathon 2026 · Techfest, IIT Bombay. Not a government website. | BharatGen Embeddathon 2026 · Techfest, IIT Bombay માટે પ્રોટોટાઇપ. આ સરકારી વેબસાઇટ નથી. | |
| skip | Skip to the main content | મુખ્ય ભાગ પર જાઓ | |
| langLabel | Language | ભાષા | |
| nav_home | Home | હોમ | |
| nav_find | Results | પરિણામ | |
| nav_examples | Examples | ઉદાહરણો | |
| nav_how | Evidence | પુરાવા | |
| nav_contact | Team | ટીમ | |
| heroTitle | Tell us what is happening in your life. | તમારા જીવનમાં શું ચાલી રહ્યું છે તે અમને કહો. | |
| heroSub | You do not need to know the name of any scheme. Write in your own language, the way you would tell a neighbour. We will find the government schemes that may help. | તમારે કોઈ યોજનાનું નામ જાણવાની જરૂર નથી. પડોશીને કહો તેમ તમારી ભાષામાં લખો. મદદ કરી શકે એવી સરકારી યોજનાઓ અમે શોધી આપીશું. | |
| askLabel | Your situation | તમારી પરિસ્થિતિ | |
| askPh | For example: my husband passed away last year and I am 45… | ઉદાહરણ તરીકે: મારા પતિનું ગયા વર્ષે અવસાન થયું અને મારી ઉંમર 45 વર્ષ છે… | |
| askHelp | Start typing, or tap a saved question. | લખવાનું શરૂ કરો, અથવા સાચવેલો પ્રશ્ન પસંદ કરો. | |
| findBtn | Find schemes | યોજનાઓ શોધો | |
| searching | Searching… | શોધી રહ્યા છીએ… | |
| askLive | Press “Find schemes” to search for exactly what you wrote. | તમે જે લખ્યું તે જ શોધવા માટે “યોજનાઓ શોધો” દબાવો. | |
| savedLabel | Saved questions: | સાચવેલા પ્રશ્નો: | |
| savedPh | Choose a suggested question… | સૂચવેલો પ્રશ્ન પસંદ કરો… | |
| heroCardsTitle | Try | અજમાવો | |
| noSaved | We do not have that question saved. | તે પ્રશ્ન અમારી પાસે સાચવેલો નથી. | |
| noSavedMore | This page shows saved results only. A new question needs the live app. | આ પાનું ફક્ત સાચવેલા પરિણામો બતાવે છે. નવા પ્રશ્ન માટે લાઇવ એપ જોઈએ. | |
| liveFail | The search server did not answer. Please try again, or pick a saved question. | શોધ સર્વરે જવાબ ન આપ્યો. ફરી પ્રયત્ન કરો, અથવા સાચવેલો પ્રશ્ન પસંદ કરો. | |
| liveRate | Too many questions in a minute. Please wait a little and try again. | એક મિનિટમાં ઘણા બધા પ્રશ્નો થયા. થોડી વાર રાહ જોઈને ફરી પ્રયત્ન કરો. | |
| resEyebrow | YOUR RESULTS | તમારા પરિણામો | |
| resTitle | Schemes that may help | મદદ કરી શકે એવી યોજનાઓ | |
| flowQ | Your question | તમારો પ્રશ્ન | |
| askedAs | Searched as someone from | આ રાજ્યના વ્યક્તિ તરીકે શોધ્યું: | |
| searchedN | {n} schemes searched | {n} યોજનાઓમાં શોધ્યું | |
| fallbackTitle | Param 2 could not be used for this new question. | આ નવા પ્રશ્ન માટે Param 2 વાપરી શકાયું નથી. | |
| fallbackMore | Keyword search was used instead. It can miss schemes written in another language, so please do not rely on it. | તેના બદલે શબ્દોના આધારે શોધ કરી. તે બીજી ભાષામાં લખેલી યોજનાઓ ચૂકી શકે છે, તેથી તેના પર પૂરો ભરોસો ન રાખો. | |
| notSure | We are not sure we found the right scheme. | સાચી યોજના મળી છે કે નહીં તેની અમને ખાતરી નથી. | |
| notSureMore | These are the closest we have, shown faded. A weak match can be wrong, so please do not rely on it. You can also ask at a Common Service Centre (CSC) or the department's own office. | અમારી પાસે જે છે તેમાં આ સૌથી નજીકની છે, ઝાંખી બતાવી છે. નબળી મેળ ખોટો હોઈ શકે, તેથી તેના પર પૂરો ભરોસો ન રાખો. તમે કોમન સર્વિસ સેન્ટર (CSC) અથવા વિભાગની ઓફિસમાં પણ પૂછી શકો છો. | |
| nothing | We could not match this to a scheme. | આને અમે કોઈ યોજના સાથે મેળવી શક્યા નથી. | |
| nothingMore | That does not mean no help exists. Try describing it another way, or ask at a Common Service Centre (CSC). | એનો અર્થ એવો નથી કે કોઈ મદદ નથી. બીજી રીતે લખીને જુઓ, અથવા કોમન સર્વિસ સેન્ટર (CSC) માં પૂછો. | |
| match | match | મેળ | |
| central | Central | કેન્દ્ર | |
| stateTag | State | રાજ્ય | |
| viewDetails | Read more | વધુ વાંચો | |
| v_likely_title | You seem to qualify | તમે પાત્ર લાગો છો | |
| v_likely_note | Every detail you gave fits this scheme's rules. Please confirm on the official website before you travel. | તમે આપેલી દરેક માહિતી આ યોજનાના નિયમો સાથે બંધબેસે છે. જતા પહેલાં સત્તાવાર વેબસાઇટ પર ખાતરી કરી લો. | |
| v_maybe_title | You may not qualify | તમે કદાચ પાત્ર નહીં હો | |
| v_unknown_title | Want to know if you qualify? | તમે પાત્ર છો કે નહીં તે જાણવું છે? | |
| v_unknown_note | Answer a few questions in “Do I qualify?” and we will check. | “શું હું પાત્ર છું?” માં થોડા પ્રશ્નોના જવાબ આપો, અમે તપાસીશું. | |
| hidden | {n} hidden because you probably do not qualify. | {n} છુપાવી છે, કારણ કે તમે કદાચ પાત્ર નથી. | |
| aboutYou | Do I qualify? | શું હું પાત્ર છું? | |
| aboutYouHelp | Optional. Answer only what you are comfortable with. Your age, income and category are checked in your browser and are never sent. Only the question you type, and the state if you choose one, is used to search. | વૈકલ્પિક. તમને જે કહેવામાં સહજ લાગે તે જ જણાવો. તમારી ઉંમર, આવક અને વર્ગ તમારા બ્રાઉઝરમાં જ તપાસાય છે અને ક્યાંય મોકલાતા નથી. શોધ માટે ફક્ત તમે લખેલો પ્રશ્ન, અને રાજ્ય પસંદ કર્યું હોય તો તે, વપરાય છે. | |
| clear | Clear my answers | મારા જવાબો ભૂંસો | |
| state | State | રાજ્ય | |
| gender | Gender | લિંગ | |
| any | Not sure / any | ખબર નથી / કોઈપણ | |
| female | Woman | મહિલા | |
| male | Man | પુરુષ | |
| other | Other | અન્ય | |
| social | Social category | સામાજિક વર્ગ | |
| general | General | સામાન્ય | |
| tellAge | I will tell my age | હું મારી ઉંમર જણાવીશ | |
| age | Age | ઉંમર | |
| tellIncome | I will tell my family income per year | હું પરિવારની વાર્ષિક આવક જણાવીશ | |
| income | Family income per year (₹) | પરિવારની વાર્ષિક આવક (₹) | |
| hide | Hide schemes I probably do not qualify for | જે યોજનાઓ માટે હું કદાચ પાત્ર નથી તે છુપાવો | |
| back | Back to results | પરિણામો પર પાછા જાઓ | |
| close | Close | બંધ કરો | |
| why | Why this scheme came up | આ યોજના કેમ આવી | |
| sec_overview | the scheme's summary | યોજનાનો સાર | |
| sec_benefits | the benefits section | લાભનો ભાગ | |
| sec_eligibility | the eligibility section | પાત્રતાનો ભાગ | |
| sec_documents | the documents section | દસ્તાવેજોનો ભાગ | |
| sec_application | the application section | અરજીનો ભાગ | |
| youGet | What you get | તમને શું મળશે | |
| whoCan | Who can apply | કોણ અરજી કરી શકે | |
| bring | What to carry | સાથે શું લઈ જવું | |
| bringHelp | Tick what you already have. | તમારી પાસે જે પહેલેથી છે તેના પર ટિક કરો. | |
| ready | {a} of {b} ready | {b} માંથી {a} તૈયાર | |
| official | Official website | સત્તાવાર વેબસાઇટ | |
| whatsapp | Send on WhatsApp | WhatsApp પર મોકલો | |
| trust1 | Not a government website. A prototype built for the BharatGen Embeddathon. | આ સરકારી વેબસાઇટ નથી. BharatGen Embeddathon માટે બનાવેલો પ્રોટોટાઇપ છે. | |
| footLinks | Quick links | ઝડપી લિંક | |
| footTeam | Team | ટીમ | |
| footHow | How do I… | હું કેવી રીતે… | |
| footPh | Describe a situation | તમારી પરિસ્થિતિ લખો | |
| rState | only for {x} | ફક્ત {x} માટે | |
| rMin | minimum age {x} | ઓછામાં ઓછી ઉંમર {x} | |
| rMax | maximum age {x} | વધુમાં વધુ ઉંમર {x} | |
| rIncome | income limit ₹{x} | આવક મર્યાદા ₹{x} | |
| rSocial | for {x} only | ફક્ત {x} માટે | |
| rGenderF | for women only | ફક્ત મહિલાઓ માટે | |
| rGenderM | for men only | ફક્ત પુરુષો માટે | |
| shBring | Bring: | સાથે લઈ જાઓ: | |
| shOfficial | Official website: | સત્તાવાર વેબસાઇટ: | |
| shFrom | From Scheme Saathi | સ્કીમ સાથી તરફથી | |

## Punjabi (pa)

| key | English | Punjabi | OK? |
|---|---|---|---|
| topNote | Prototype for the BharatGen Embeddathon 2026 · Techfest, IIT Bombay. Not a government website. | BharatGen Embeddathon 2026 · Techfest, IIT Bombay ਲਈ ਪ੍ਰੋਟੋਟਾਈਪ। ਇਹ ਸਰਕਾਰੀ ਵੈੱਬਸਾਈਟ ਨਹੀਂ ਹੈ। | |
| skip | Skip to the main content | ਮੁੱਖ ਹਿੱਸੇ ਤੇ ਜਾਓ | |
| langLabel | Language | ਭਾਸ਼ਾ | |
| nav_home | Home | ਮੁੱਖ ਪੰਨਾ | |
| nav_find | Results | ਨਤੀਜੇ | |
| nav_examples | Examples | ਉਦਾਹਰਣਾਂ | |
| nav_how | Evidence | ਸਬੂਤ | |
| nav_contact | Team | ਟੀਮ | |
| heroTitle | Tell us what is happening in your life. | ਸਾਨੂੰ ਦੱਸੋ ਤੁਹਾਡੀ ਜ਼ਿੰਦਗੀ ਵਿੱਚ ਕੀ ਹੋ ਰਿਹਾ ਹੈ। | |
| heroSub | You do not need to know the name of any scheme. Write in your own language, the way you would tell a neighbour. We will find the government schemes that may help. | ਤੁਹਾਨੂੰ ਕਿਸੇ ਵੀ ਯੋਜਨਾ ਦਾ ਨਾਂ ਜਾਣਨ ਦੀ ਲੋੜ ਨਹੀਂ। ਗੁਆਂਢੀ ਨੂੰ ਦੱਸਣ ਵਾਂਗ ਆਪਣੀ ਭਾਸ਼ਾ ਵਿੱਚ ਲਿਖੋ। ਜੋ ਸਰਕਾਰੀ ਯੋਜਨਾਵਾਂ ਮਦਦ ਕਰ ਸਕਦੀਆਂ ਹਨ, ਅਸੀਂ ਉਹ ਲੱਭ ਕੇ ਦੇਵਾਂਗੇ। | |
| askLabel | Your situation | ਤੁਹਾਡੀ ਸਥਿਤੀ | |
| askPh | For example: my husband passed away last year and I am 45… | ਜਿਵੇਂ: ਮੇਰੇ ਪਤੀ ਦਾ ਪਿਛਲੇ ਸਾਲ ਦੇਹਾਂਤ ਹੋ ਗਿਆ ਅਤੇ ਮੇਰੀ ਉਮਰ 45 ਸਾਲ ਹੈ… | |
| askHelp | Start typing, or tap a saved question. | ਲਿਖਣਾ ਸ਼ੁਰੂ ਕਰੋ, ਜਾਂ ਸੰਭਾਲਿਆ ਹੋਇਆ ਸਵਾਲ ਚੁਣੋ। | |
| findBtn | Find schemes | ਯੋਜਨਾਵਾਂ ਲੱਭੋ | |
| searching | Searching… | ਲੱਭ ਰਹੇ ਹਾਂ… | |
| askLive | Press “Find schemes” to search for exactly what you wrote. | ਜੋ ਤੁਸੀਂ ਲਿਖਿਆ ਉਹੀ ਲੱਭਣ ਲਈ “ਯੋਜਨਾਵਾਂ ਲੱਭੋ” ਦਬਾਓ। | |
| savedLabel | Saved questions: | ਸੰਭਾਲੇ ਹੋਏ ਸਵਾਲ: | |
| savedPh | Choose a suggested question… | ਸੁਝਾਇਆ ਹੋਇਆ ਸਵਾਲ ਚੁਣੋ… | |
| heroCardsTitle | Try | ਅਜ਼ਮਾਓ | |
| noSaved | We do not have that question saved. | ਇਹ ਸਵਾਲ ਸਾਡੇ ਕੋਲ ਸੰਭਾਲਿਆ ਹੋਇਆ ਨਹੀਂ ਹੈ। | |
| noSavedMore | This page shows saved results only. A new question needs the live app. | ਇਹ ਪੰਨਾ ਸਿਰਫ਼ ਸੰਭਾਲੇ ਹੋਏ ਨਤੀਜੇ ਦਿਖਾਉਂਦਾ ਹੈ। ਨਵੇਂ ਸਵਾਲ ਲਈ ਲਾਈਵ ਐਪ ਚਾਹੀਦੀ ਹੈ। | |
| liveFail | The search server did not answer. Please try again, or pick a saved question. | ਖੋਜ ਸਰਵਰ ਨੇ ਜਵਾਬ ਨਹੀਂ ਦਿੱਤਾ। ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ, ਜਾਂ ਸੰਭਾਲਿਆ ਹੋਇਆ ਸਵਾਲ ਚੁਣੋ। | |
| liveRate | Too many questions in a minute. Please wait a little and try again. | ਇੱਕ ਮਿੰਟ ਵਿੱਚ ਬਹੁਤ ਸਾਰੇ ਸਵਾਲ ਹੋ ਗਏ। ਥੋੜ੍ਹਾ ਰੁਕ ਕੇ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ। | |
| resEyebrow | YOUR RESULTS | ਤੁਹਾਡੇ ਨਤੀਜੇ | |
| resTitle | Schemes that may help | ਜੋ ਯੋਜਨਾਵਾਂ ਮਦਦ ਕਰ ਸਕਦੀਆਂ ਹਨ | |
| flowQ | Your question | ਤੁਹਾਡਾ ਸਵਾਲ | |
| askedAs | Searched as someone from | ਇਸ ਰਾਜ ਦੇ ਵਿਅਕਤੀ ਵਜੋਂ ਲੱਭਿਆ: | |
| searchedN | {n} schemes searched | {n} ਯੋਜਨਾਵਾਂ ਵਿੱਚ ਲੱਭਿਆ | |
| fallbackTitle | Param 2 could not be used for this new question. | ਇਸ ਨਵੇਂ ਸਵਾਲ ਲਈ Param 2 ਵਰਤਿਆ ਨਹੀਂ ਜਾ ਸਕਿਆ। | |
| fallbackMore | Keyword search was used instead. It can miss schemes written in another language, so please do not rely on it. | ਇਸ ਦੀ ਥਾਂ ਸ਼ਬਦਾਂ ਦੇ ਆਧਾਰ ਤੇ ਖੋਜ ਕੀਤੀ ਗਈ। ਇਹ ਦੂਜੀ ਭਾਸ਼ਾ ਵਿੱਚ ਲਿਖੀਆਂ ਯੋਜਨਾਵਾਂ ਖੁੰਝਾ ਸਕਦੀ ਹੈ, ਇਸ ਲਈ ਇਸ ਤੇ ਪੂਰਾ ਭਰੋਸਾ ਨਾ ਕਰੋ। | |
| notSure | We are not sure we found the right scheme. | ਸਾਨੂੰ ਪੱਕਾ ਨਹੀਂ ਕਿ ਸਹੀ ਯੋਜਨਾ ਮਿਲੀ ਹੈ। | |
| notSureMore | These are the closest we have, shown faded. A weak match can be wrong, so please do not rely on it. You can also ask at a Common Service Centre (CSC) or the department's own office. | ਸਾਡੇ ਕੋਲ ਜੋ ਹੈ ਉਸ ਵਿੱਚੋਂ ਇਹ ਸਭ ਤੋਂ ਨੇੜਲੀਆਂ ਹਨ, ਧੁੰਦਲੀਆਂ ਦਿਖਾਈਆਂ ਗਈਆਂ ਹਨ। ਕਮਜ਼ੋਰ ਮੇਲ ਗਲਤ ਹੋ ਸਕਦਾ ਹੈ, ਇਸ ਲਈ ਇਸ ਤੇ ਪੂਰਾ ਭਰੋਸਾ ਨਾ ਕਰੋ। ਤੁਸੀਂ ਕਾਮਨ ਸਰਵਿਸ ਸੈਂਟਰ (CSC) ਜਾਂ ਵਿਭਾਗ ਦੇ ਦਫ਼ਤਰ ਵਿੱਚ ਵੀ ਪੁੱਛ ਸਕਦੇ ਹੋ। | |
| nothing | We could not match this to a scheme. | ਅਸੀਂ ਇਸ ਨੂੰ ਕਿਸੇ ਯੋਜਨਾ ਨਾਲ ਮੇਲ ਨਹੀਂ ਸਕੇ। | |
| nothingMore | That does not mean no help exists. Try describing it another way, or ask at a Common Service Centre (CSC). | ਇਸ ਦਾ ਮਤਲਬ ਇਹ ਨਹੀਂ ਕਿ ਕੋਈ ਮਦਦ ਨਹੀਂ ਹੈ। ਇਸ ਨੂੰ ਹੋਰ ਤਰੀਕੇ ਨਾਲ ਲਿਖ ਕੇ ਦੇਖੋ, ਜਾਂ ਕਾਮਨ ਸਰਵਿਸ ਸੈਂਟਰ (CSC) ਵਿੱਚ ਪੁੱਛੋ। | |
| match | match | ਮੇਲ | |
| central | Central | ਕੇਂਦਰ | |
| stateTag | State | ਰਾਜ | |
| viewDetails | Read more | ਹੋਰ ਪੜ੍ਹੋ | |
| v_likely_title | You seem to qualify | ਤੁਸੀਂ ਯੋਗ ਲੱਗਦੇ ਹੋ | |
| v_likely_note | Every detail you gave fits this scheme's rules. Please confirm on the official website before you travel. | ਤੁਹਾਡੇ ਦੱਸੇ ਹਰ ਵੇਰਵੇ ਦਾ ਇਸ ਯੋਜਨਾ ਦੇ ਨਿਯਮਾਂ ਨਾਲ ਮੇਲ ਹੈ। ਜਾਣ ਤੋਂ ਪਹਿਲਾਂ ਸਰਕਾਰੀ ਵੈੱਬਸਾਈਟ ਤੇ ਪੱਕਾ ਕਰ ਲਓ। | |
| v_maybe_title | You may not qualify | ਹੋ ਸਕਦਾ ਹੈ ਤੁਸੀਂ ਯੋਗ ਨਾ ਹੋਵੋ | |
| v_unknown_title | Want to know if you qualify? | ਜਾਣਨਾ ਚਾਹੁੰਦੇ ਹੋ ਕਿ ਤੁਸੀਂ ਯੋਗ ਹੋ ਜਾਂ ਨਹੀਂ? | |
| v_unknown_note | Answer a few questions in “Do I qualify?” and we will check. | “ਕੀ ਮੈਂ ਯੋਗ ਹਾਂ?” ਵਿੱਚ ਕੁਝ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦਿਓ, ਅਸੀਂ ਜਾਂਚ ਕਰ ਲਵਾਂਗੇ। | |
| hidden | {n} hidden because you probably do not qualify. | {n} ਲੁਕਾਈਆਂ ਗਈਆਂ ਕਿਉਂਕਿ ਤੁਸੀਂ ਸ਼ਾਇਦ ਯੋਗ ਨਹੀਂ ਹੋ। | |
| aboutYou | Do I qualify? | ਕੀ ਮੈਂ ਯੋਗ ਹਾਂ? | |
| aboutYouHelp | Optional. Answer only what you are comfortable with. Your age, income and category are checked in your browser and are never sent. Only the question you type, and the state if you choose one, is used to search. | ਚੋਣਵਾਂ। ਸਿਰਫ਼ ਉਹੀ ਦੱਸੋ ਜੋ ਦੱਸਣ ਵਿੱਚ ਤੁਹਾਨੂੰ ਠੀਕ ਲੱਗੇ। ਤੁਹਾਡੀ ਉਮਰ, ਆਮਦਨ ਅਤੇ ਵਰਗ ਦੀ ਜਾਂਚ ਤੁਹਾਡੇ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਹੀ ਹੁੰਦੀ ਹੈ ਅਤੇ ਕਿਤੇ ਨਹੀਂ ਭੇਜੀ ਜਾਂਦੀ। ਖੋਜ ਲਈ ਸਿਰਫ਼ ਤੁਹਾਡਾ ਲਿਖਿਆ ਸਵਾਲ, ਅਤੇ ਰਾਜ ਚੁਣਿਆ ਹੋਵੇ ਤਾਂ ਉਹ, ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। | |
| clear | Clear my answers | ਮੇਰੇ ਜਵਾਬ ਮਿਟਾਓ | |
| state | State | ਰਾਜ | |
| gender | Gender | ਲਿੰਗ | |
| any | Not sure / any | ਪਤਾ ਨਹੀਂ / ਕੋਈ ਵੀ | |
| female | Woman | ਔਰਤ | |
| male | Man | ਮਰਦ | |
| other | Other | ਹੋਰ | |
| social | Social category | ਸਮਾਜਿਕ ਵਰਗ | |
| general | General | ਆਮ | |
| tellAge | I will tell my age | ਮੈਂ ਆਪਣੀ ਉਮਰ ਦੱਸਾਂਗਾ/ਦੱਸਾਂਗੀ | |
| age | Age | ਉਮਰ | |
| tellIncome | I will tell my family income per year | ਮੈਂ ਪਰਿਵਾਰ ਦੀ ਸਾਲਾਨਾ ਆਮਦਨ ਦੱਸਾਂਗਾ/ਦੱਸਾਂਗੀ | |
| income | Family income per year (₹) | ਪਰਿਵਾਰ ਦੀ ਸਾਲਾਨਾ ਆਮਦਨ (₹) | |
| hide | Hide schemes I probably do not qualify for | ਜਿਨ੍ਹਾਂ ਯੋਜਨਾਵਾਂ ਲਈ ਮੈਂ ਸ਼ਾਇਦ ਯੋਗ ਨਹੀਂ, ਉਹ ਲੁਕਾਓ | |
| back | Back to results | ਨਤੀਜਿਆਂ ਤੇ ਵਾਪਸ ਜਾਓ | |
| close | Close | ਬੰਦ ਕਰੋ | |
| why | Why this scheme came up | ਇਹ ਯੋਜਨਾ ਕਿਉਂ ਆਈ | |
| sec_overview | the scheme's summary | ਯੋਜਨਾ ਦਾ ਸਾਰ | |
| sec_benefits | the benefits section | ਲਾਭ ਵਾਲਾ ਹਿੱਸਾ | |
| sec_eligibility | the eligibility section | ਯੋਗਤਾ ਵਾਲਾ ਹਿੱਸਾ | |
| sec_documents | the documents section | ਦਸਤਾਵੇਜ਼ਾਂ ਵਾਲਾ ਹਿੱਸਾ | |
| sec_application | the application section | ਅਰਜ਼ੀ ਵਾਲਾ ਹਿੱਸਾ | |
| youGet | What you get | ਤੁਹਾਨੂੰ ਕੀ ਮਿਲੇਗਾ | |
| whoCan | Who can apply | ਕੌਣ ਅਰਜ਼ੀ ਦੇ ਸਕਦਾ ਹੈ | |
| bring | What to carry | ਨਾਲ ਕੀ ਲੈ ਕੇ ਜਾਣਾ ਹੈ | |
| bringHelp | Tick what you already have. | ਜੋ ਤੁਹਾਡੇ ਕੋਲ ਪਹਿਲਾਂ ਤੋਂ ਹੈ ਉਸ ਤੇ ਨਿਸ਼ਾਨ ਲਾਓ। | |
| ready | {a} of {b} ready | {b} ਵਿੱਚੋਂ {a} ਤਿਆਰ | |
| official | Official website | ਸਰਕਾਰੀ ਵੈੱਬਸਾਈਟ | |
| whatsapp | Send on WhatsApp | WhatsApp ਤੇ ਭੇਜੋ | |
| trust1 | Not a government website. A prototype built for the BharatGen Embeddathon. | ਇਹ ਸਰਕਾਰੀ ਵੈੱਬਸਾਈਟ ਨਹੀਂ ਹੈ। BharatGen Embeddathon ਲਈ ਬਣਾਇਆ ਪ੍ਰੋਟੋਟਾਈਪ ਹੈ। | |
| footLinks | Quick links | ਤੇਜ਼ ਲਿੰਕ | |
| footTeam | Team | ਟੀਮ | |
| footHow | How do I… | ਮੈਂ ਕਿਵੇਂ… | |
| footPh | Describe a situation | ਆਪਣੀ ਸਥਿਤੀ ਲਿਖੋ | |
| rState | only for {x} | ਸਿਰਫ਼ {x} ਲਈ | |
| rMin | minimum age {x} | ਘੱਟੋ-ਘੱਟ ਉਮਰ {x} | |
| rMax | maximum age {x} | ਵੱਧ ਤੋਂ ਵੱਧ ਉਮਰ {x} | |
| rIncome | income limit ₹{x} | ਆਮਦਨ ਦੀ ਹੱਦ ₹{x} | |
| rSocial | for {x} only | ਸਿਰਫ਼ {x} ਲਈ | |
| rGenderF | for women only | ਸਿਰਫ਼ ਔਰਤਾਂ ਲਈ | |
| rGenderM | for men only | ਸਿਰਫ਼ ਮਰਦਾਂ ਲਈ | |
| shBring | Bring: | ਨਾਲ ਲੈ ਜਾਓ: | |
| shOfficial | Official website: | ਸਰਕਾਰੀ ਵੈੱਬਸਾਈਟ: | |
| shFrom | From Scheme Saathi | ਸਕੀਮ ਸਾਥੀ ਵੱਲੋਂ | |

## Odia (or)

| key | English | Odia | OK? |
|---|---|---|---|
| topNote | Prototype for the BharatGen Embeddathon 2026 · Techfest, IIT Bombay. Not a government website. | BharatGen Embeddathon 2026 · Techfest, IIT Bombay ପାଇଁ ପ୍ରୋଟୋଟାଇପ୍। ଏହା ସରକାରୀ ୱେବସାଇଟ୍ ନୁହେଁ। | |
| skip | Skip to the main content | ମୁଖ୍ୟ ଅଂଶକୁ ଯାଆନ୍ତୁ | |
| langLabel | Language | ଭାଷା | |
| nav_home | Home | ମୁଖ୍ୟ ପୃଷ୍ଠା | |
| nav_find | Results | ଫଳାଫଳ | |
| nav_examples | Examples | ଉଦାହରଣ | |
| nav_how | Evidence | ପ୍ରମାଣ | |
| nav_contact | Team | ଦଳ | |
| heroTitle | Tell us what is happening in your life. | ଆପଣଙ୍କ ଜୀବନରେ କଣ ଘଟୁଛି ଆମକୁ କୁହନ୍ତୁ। | |
| heroSub | You do not need to know the name of any scheme. Write in your own language, the way you would tell a neighbour. We will find the government schemes that may help. | ଆପଣଙ୍କୁ କୌଣସି ଯୋଜନାର ନାମ ଜାଣିବା ଦରକାର ନାହିଁ। ପଡ଼ୋଶୀଙ୍କୁ କହିଲା ଭଳି ନିଜ ଭାଷାରେ ଲେଖନ୍ତୁ। ସାହାଯ୍ୟ କରିପାରୁଥିବା ସରକାରୀ ଯୋଜନାଗୁଡ଼ିକୁ ଆମେ ଖୋଜି ଦେବୁ। | |
| askLabel | Your situation | ଆପଣଙ୍କ ପରିସ୍ଥିତି | |
| askPh | For example: my husband passed away last year and I am 45… | ଯେପରି: ମୋ ସ୍ୱାମୀ ଗତ ବର୍ଷ ମୃତ୍ୟୁବରଣ କରିଛନ୍ତି ଏବଂ ମୋ ବୟସ 45… | |
| askHelp | Start typing, or tap a saved question. | ଲେଖିବା ଆରମ୍ଭ କରନ୍ତୁ, କିମ୍ବା ସେଭ୍ କରାଯାଇଥିବା ପ୍ରଶ୍ନ ବାଛନ୍ତୁ। | |
| findBtn | Find schemes | ଯୋଜନା ଖୋଜନ୍ତୁ | |
| searching | Searching… | ଖୋଜାଯାଉଛି… | |
| askLive | Press “Find schemes” to search for exactly what you wrote. | ଆପଣ ଯାହା ଲେଖିଛନ୍ତି ତାହା ହିଁ ଖୋଜିବାକୁ “ଯୋଜନା ଖୋଜନ୍ତୁ” ଦବାନ୍ତୁ। | |
| savedLabel | Saved questions: | ସେଭ୍ କରାଯାଇଥିବା ପ୍ରଶ୍ନ: | |
| savedPh | Choose a suggested question… | ପ୍ରସ୍ତାବିତ ପ୍ରଶ୍ନ ବାଛନ୍ତୁ… | |
| heroCardsTitle | Try | ଚେଷ୍ଟା କରନ୍ତୁ | |
| noSaved | We do not have that question saved. | ସେହି ପ୍ରଶ୍ନ ଆମ ପାଖରେ ସେଭ୍ ହୋଇନାହିଁ। | |
| noSavedMore | This page shows saved results only. A new question needs the live app. | ଏହି ପୃଷ୍ଠା କେବଳ ସେଭ୍ କରାଯାଇଥିବା ଫଳାଫଳ ଦେଖାଏ। ନୂଆ ପ୍ରଶ୍ନ ପାଇଁ ଲାଇଭ୍ ଆପ୍ ଦରକାର। | |
| liveFail | The search server did not answer. Please try again, or pick a saved question. | ସର୍ଚ୍ଚ ସର୍ଭର ଉତ୍ତର ଦେଲା ନାହିଁ। ପୁଣି ଚେଷ୍ଟା କରନ୍ତୁ, କିମ୍ବା ସେଭ୍ କରାଯାଇଥିବା ପ୍ରଶ୍ନ ବାଛନ୍ତୁ। | |
| liveRate | Too many questions in a minute. Please wait a little and try again. | ଏକ ମିନିଟ୍‌ରେ ବହୁତ ପ୍ରଶ୍ନ ହୋଇଗଲା। ଟିକିଏ ଅପେକ୍ଷା କରି ପୁଣି ଚେଷ୍ଟା କରନ୍ତୁ। | |
| resEyebrow | YOUR RESULTS | ଆପଣଙ୍କ ଫଳାଫଳ | |
| resTitle | Schemes that may help | ସାହାଯ୍ୟ କରିପାରୁଥିବା ଯୋଜନା | |
| flowQ | Your question | ଆପଣଙ୍କ ପ୍ରଶ୍ନ | |
| askedAs | Searched as someone from | ଏହି ରାଜ୍ୟର ବ୍ୟକ୍ତି ଭାବରେ ଖୋଜାଗଲା: | |
| searchedN | {n} schemes searched | {n}ଟି ଯୋଜନାରେ ଖୋଜାଗଲା | |
| fallbackTitle | Param 2 could not be used for this new question. | ଏହି ନୂଆ ପ୍ରଶ୍ନ ପାଇଁ Param 2 ବ୍ୟବହାର କରିହେଲା ନାହିଁ। | |
| fallbackMore | Keyword search was used instead. It can miss schemes written in another language, so please do not rely on it. | ତା’ ବଦଳରେ ଶବ୍ଦ ମିଳାଇ ଖୋଜା ଯାଇଛି। ଏହା ଅନ୍ୟ ଭାଷାରେ ଲେଖାଥିବା ଯୋଜନା ଛାଡ଼ିଦେଇପାରେ, ତେଣୁ ଏହା ଉପରେ ପୂରା ଭରସା କରନ୍ତୁ ନାହିଁ। | |
| notSure | We are not sure we found the right scheme. | ସଠିକ୍ ଯୋଜନା ମିଳିଛି କି ନାହିଁ ଆମେ ନିଶ୍ଚିତ ନୁହଁ। | |
| notSureMore | These are the closest we have, shown faded. A weak match can be wrong, so please do not rely on it. You can also ask at a Common Service Centre (CSC) or the department's own office. | ଆମ ପାଖରେ ଥିବା ମଧ୍ୟରୁ ଏଗୁଡ଼ିକ ସବୁଠାରୁ ନିକଟତର, ଝାପସା ଭାବରେ ଦେଖାଯାଇଛି। ଦୁର୍ବଳ ମେଳ ଭୁଲ୍ ହୋଇପାରେ, ତେଣୁ ଏହା ଉପରେ ପୂରା ଭରସା କରନ୍ତୁ ନାହିଁ। ଆପଣ କମନ୍ ସର୍ଭିସ୍ ସେଣ୍ଟର (CSC) କିମ୍ବା ବିଭାଗର କାର୍ଯ୍ୟାଳୟରେ ମଧ୍ୟ ପଚାରିପାରିବେ। | |
| nothing | We could not match this to a scheme. | ଆମେ ଏହାକୁ କୌଣସି ଯୋଜନା ସହ ମିଳାଇପାରିଲୁ ନାହିଁ। | |
| nothingMore | That does not mean no help exists. Try describing it another way, or ask at a Common Service Centre (CSC). | ଏହାର ଅର୍ଥ ଏପରି ନୁହେଁ ଯେ କୌଣସି ସାହାଯ୍ୟ ନାହିଁ। ଅନ୍ୟ ଭାବରେ ଲେଖି ଦେଖନ୍ତୁ, କିମ୍ବା କମନ୍ ସର୍ଭିସ୍ ସେଣ୍ଟରରେ (CSC) ପଚାରନ୍ତୁ। | |
| match | match | ମେଳ | |
| central | Central | କେନ୍ଦ୍ର | |
| stateTag | State | ରାଜ୍ୟ | |
| viewDetails | Read more | ଅଧିକ ପଢ଼ନ୍ତୁ | |
| v_likely_title | You seem to qualify | ଆପଣ ଯୋଗ୍ୟ ବୋଲି ଲାଗୁଛି | |
| v_likely_note | Every detail you gave fits this scheme's rules. Please confirm on the official website before you travel. | ଆପଣ ଦେଇଥିବା ପ୍ରତ୍ୟେକ ତଥ୍ୟ ଏହି ଯୋଜନାର ନିୟମ ସହ ମେଳ ଖାଉଛି। ଯିବା ପୂର୍ବରୁ ସରକାରୀ ୱେବସାଇଟ୍‌ରେ ନିଶ୍ଚିତ କରନ୍ତୁ। | |
| v_maybe_title | You may not qualify | ଆପଣ ହୁଏତ ଯୋଗ୍ୟ ନୁହନ୍ତି | |
| v_unknown_title | Want to know if you qualify? | ଆପଣ ଯୋଗ୍ୟ କି ନାହିଁ ଜାଣିବାକୁ ଚାହାଁନ୍ତି? | |
| v_unknown_note | Answer a few questions in “Do I qualify?” and we will check. | “ମୁଁ ଯୋଗ୍ୟ କି?” ରେ କିଛି ପ୍ରଶ୍ନର ଉତ୍ତର ଦିଅନ୍ତୁ, ଆମେ ଯାଞ୍ଚ କରିବୁ। | |
| hidden | {n} hidden because you probably do not qualify. | {n}ଟି ଲୁଚାଯାଇଛି, କାରଣ ଆପଣ ହୁଏତ ଯୋଗ୍ୟ ନୁହନ୍ତି। | |
| aboutYou | Do I qualify? | ମୁଁ ଯୋଗ୍ୟ କି? | |
| aboutYouHelp | Optional. Answer only what you are comfortable with. Your age, income and category are checked in your browser and are never sent. Only the question you type, and the state if you choose one, is used to search. | ଇଚ୍ଛାଧୀନ। ଆପଣ ଯେତିକି କହିବାକୁ ସହଜ ଅନୁଭବ କରନ୍ତି କେବଳ ସେତିକି କହନ୍ତୁ। ଆପଣଙ୍କ ବୟସ, ଆୟ ଓ ବର୍ଗ ଆପଣଙ୍କ ବ୍ରାଉଜରରେ ହିଁ ଯାଞ୍ଚ ହୁଏ ଏବଂ କୁଆଡ଼େ ପଠାଯାଏ ନାହିଁ। ଖୋଜିବା ପାଇଁ କେବଳ ଆପଣ ଲେଖିଥିବା ପ୍ରଶ୍ନ, ଏବଂ ରାଜ୍ୟ ବାଛିଥିଲେ ତାହା, ବ୍ୟବହୃତ ହୁଏ। | |
| clear | Clear my answers | ମୋ ଉତ୍ତର ଲିଭାନ୍ତୁ | |
| state | State | ରାଜ୍ୟ | |
| gender | Gender | ଲିଙ୍ଗ | |
| any | Not sure / any | ଜାଣିନାହିଁ / ଯେକୌଣସି | |
| female | Woman | ମହିଳା | |
| male | Man | ପୁରୁଷ | |
| other | Other | ଅନ୍ୟ | |
| social | Social category | ସାମାଜିକ ବର୍ଗ | |
| general | General | ସାଧାରଣ | |
| tellAge | I will tell my age | ମୁଁ ମୋ ବୟସ କହିବି | |
| age | Age | ବୟସ | |
| tellIncome | I will tell my family income per year | ମୁଁ ପରିବାରର ବାର୍ଷିକ ଆୟ କହିବି | |
| income | Family income per year (₹) | ପରିବାରର ବାର୍ଷିକ ଆୟ (₹) | |
| hide | Hide schemes I probably do not qualify for | ଯେଉଁ ଯୋଜନାପାଇଁ ମୁଁ ହୁଏତ ଯୋଗ୍ୟ ନୁହେଁ ସେଗୁଡ଼ିକ ଲୁଚାନ୍ତୁ | |
| back | Back to results | ଫଳାଫଳକୁ ଫେରନ୍ତୁ | |
| close | Close | ବନ୍ଦ କରନ୍ତୁ | |
| why | Why this scheme came up | ଏହି ଯୋଜନା କାହିଁକି ଆସିଲା | |
| sec_overview | the scheme's summary | ଯୋଜନାର ସାରାଂଶ | |
| sec_benefits | the benefits section | ସୁବିଧା ଅଂଶ | |
| sec_eligibility | the eligibility section | ଯୋଗ୍ୟତା ଅଂଶ | |
| sec_documents | the documents section | ଦଲିଲ ଅଂଶ | |
| sec_application | the application section | ଆବେଦନ ଅଂଶ | |
| youGet | What you get | ଆପଣ କଣ ପାଇବେ | |
| whoCan | Who can apply | କିଏ ଆବେଦନ କରିପାରିବ | |
| bring | What to carry | ସାଙ୍ଗରେ କଣ ନେବେ | |
| bringHelp | Tick what you already have. | ଆପଣଙ୍କ ପାଖରେ ଯାହା ଅଛି ତାହା ଉପରେ ଟିକ୍ କରନ୍ତୁ। | |
| ready | {a} of {b} ready | {b}ରୁ {a} ପ୍ରସ୍ତୁତ | |
| official | Official website | ସରକାରୀ ୱେବସାଇଟ୍ | |
| whatsapp | Send on WhatsApp | WhatsApp ରେ ପଠାନ୍ତୁ | |
| trust1 | Not a government website. A prototype built for the BharatGen Embeddathon. | ଏହା ସରକାରୀ ୱେବସାଇଟ୍ ନୁହେଁ। BharatGen Embeddathon ପାଇଁ ପ୍ରସ୍ତୁତ ଏକ ପ୍ରୋଟୋଟାଇପ୍। | |
| footLinks | Quick links | ଦ୍ରୁତ ଲିଙ୍କ | |
| footTeam | Team | ଦଳ | |
| footHow | How do I… | ମୁଁ କିପରି… | |
| footPh | Describe a situation | ଆପଣଙ୍କ ପରିସ୍ଥିତି ଲେଖନ୍ତୁ | |
| rState | only for {x} | କେବଳ {x} ପାଇଁ | |
| rMin | minimum age {x} | ସର୍ବନିମ୍ନ ବୟସ {x} | |
| rMax | maximum age {x} | ସର୍ବାଧିକ ବୟସ {x} | |
| rIncome | income limit ₹{x} | ଆୟ ସୀମା ₹{x} | |
| rSocial | for {x} only | କେବଳ {x} ପାଇଁ | |
| rGenderF | for women only | କେବଳ ମହିଳାଙ୍କ ପାଇଁ | |
| rGenderM | for men only | କେବଳ ପୁରୁଷଙ୍କ ପାଇଁ | |
| shBring | Bring: | ସାଙ୍ଗରେ ନିଅନ୍ତୁ: | |
| shOfficial | Official website: | ସରକାରୀ ୱେବସାଇଟ୍: | |
| shFrom | From Scheme Saathi | ସ୍କିମ୍ ସାଥୀରୁ | |
