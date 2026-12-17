# Scheme Saathi: submission kit (Team Regnum Carya)

## Form answers (draft, edit before pasting)

**Project name:** Scheme Saathi

**Use case:** A widow in rural Karnataka types, in Kannada, that she has no income and two school-going children. Today she would have to know scheme names and read portals written mostly in English or Hindi. Scheme Saathi shows her the schemes that fit, including ones whose official text is in another language, with what she gets, who can apply and the documents to carry.

**What it does:** You describe your situation in your own words and language. Param 2 Embedding finds the schemes that match its meaning, even across languages. Rule-based filters (state, age, gender, income, category) say whether you may qualify and why not. Every line shown is the scheme's own text; nothing is generated.

**Who it's for:** Citizens who don't know scheme names or don't read English: farmers, women heads of households, elderly people, street vendors, artisans, students. Also CSC operators, ASHA workers and NGO volunteers who help them apply.

**Future plans:** Load the full myScheme catalogue (1,000+ schemes) and state portals in their own languages. Add a WhatsApp and IVR front end for people who can't type. Let CSC operators save a family profile and get alerts when a new scheme fits. Track which schemes people search for but can't find, to show gaps to departments.

**Languages tested on:** English, Hindi, Hinglish (Roman script), Tamil, Telugu, Kannada, Bengali, Marathi, Gujarati.

## 5 slides

1. **The problem.** India has 1,000+ welfare schemes. People who need them most don't know the names, and the documents are often in a language they don't read.
2. **The product.** Screenshot: a Hindi query finding a Tamil-language scheme, with "why it matched" and the "you may not qualify because…" warning.
3. **How it works.** Query → Param 2 Embedding (with a task instruction) → nearest scheme sections → eligibility rules → scheme's own text. One model, every call listed.
4. **Results.** Keyword search vs Param 2 on cross-language queries (the big gap), results by language, the vector-size test, and the off-topic guard.
5. **Next.** Full catalogue, WhatsApp/IVR, CSC operator mode.

## 60-second demo video script

- 0–10 s: "Find a government scheme by describing your life, in your language." Show the empty search box.
- 10–25 s: Click the Hindi farmer example. Show the crop-insurance result and "why it matched".
- 25–40 s: Type a Tamil query about monthly help for women in Maharashtra. Show the Marathi-language Ladki Bahin scheme at the top, labelled "Written in: मराठी".
- 40–50 s: Set gender = Male in the sidebar. Show the women's schemes disappear, or flag "You may not qualify: for female applicants".
- 50–60 s: Type "IPL cricket score". Show "We could not find a scheme". End on the results table in the README.
