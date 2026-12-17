// Pure functions (no React) so they can be tested with `npm test`.

// The checks mirror the Streamlit app's rules: only fields the person gave are checked.
export function checks(r, p, lang = "en") {
  const hi = lang === "hi";
  const out = [];
  const ru = r.rules || {};
  const inr = (n) => n.toLocaleString("en-IN");
  if (p.state && r.state !== "ALL")
    out.push({ ok: r.state === p.state, label: (hi ? "राज्य: " : "State: ") + r.state, why: `only for ${r.state}`, k: "state", v: r.state });
  if (ru.gender && p.gender)
    out.push({ ok: ru.gender.toLowerCase() === p.gender.toLowerCase(), label: (hi ? "लिंग: " : "Gender: ") + ru.gender, why: `for ${ru.gender} applicants`, k: "gender", v: ru.gender.toLowerCase() });
  if (p.age != null && ru.min_age != null)
    out.push({ ok: p.age >= ru.min_age, label: (hi ? "न्यूनतम उम्र " : "Min age ") + ru.min_age, why: `minimum age ${ru.min_age}`, k: "min", v: ru.min_age });
  if (p.age != null && ru.max_age != null)
    out.push({ ok: p.age <= ru.max_age, label: (hi ? "अधिकतम उम्र " : "Max age ") + ru.max_age, why: `maximum age ${ru.max_age}`, k: "max", v: ru.max_age });
  if (p.income != null && ru.max_income != null)
    out.push({ ok: p.income <= ru.max_income, label: (hi ? "आय सीमा ₹" : "Income limit ₹") + inr(ru.max_income), why: `income limit ₹${inr(ru.max_income)}`, k: "income", v: inr(ru.max_income) });
  if (ru.social && p.social)
    out.push({ ok: ru.social.includes(p.social), label: (hi ? "वर्ग: " : "Category: ") + ru.social.join("/"), why: "for " + ru.social.join("/") + " only", k: "social", v: ru.social.join("/") });
  return out;
}

// The person's profile as the checks want it: age/income are null unless the box was ticked.
export function toProfile(f) {
  return { state: f.state, gender: f.gender, social: f.social, age: f.useAge ? Number(f.age) : null, income: f.useIncome ? Number(f.income) : null };
}

export function filterItems(items, { text = "", src = "", lang = "" }) {
  const q = text.trim().toLowerCase();
  return items.filter(
    (i) => (!src || i.src === src) && (!lang || (i.lang || "") === lang) && (!q || (i.q + " " + i.label).toLowerCase().includes(q))
  );
}

// When no saved question contains the typed text, rank saved questions by the typed words they share, rare words
// counting more (IDF), so "घर" outweighs "मुझे". Plain word overlap in the browser: no model call. Only suggests saved searches.
const wordsOf = (t) => new Set(t.toLowerCase().split(/[^\p{L}\p{M}\p{N}]+/u).filter((w) => w.length > 1));
export function closestItems(items, text, n = 6) {
  const qw = wordsOf(text);
  if (!qw.size) return [];
  const sets = items.map((i) => wordsOf(i.q + " " + (i.label || "")));
  const df = {};
  for (const w of qw) df[w] = sets.reduce((c, s) => c + (s.has(w) ? 1 : 0), 0);
  return items
    .map((i, k) => { let sc = 0; for (const w of qw) if (sets[k].has(w)) sc += Math.log(1 + items.length / df[w]); return [sc / Math.sqrt(sets[k].size || 1), sc, i]; })
    .filter(([, sc]) => sc > 0)
    .sort((x, y) => y[0] - x[0])
    .slice(0, n)
    .map(([, , i]) => i);
}

export const scorePct = (score) => Math.max(0, Math.min(100, Math.round(((score - 0.4) / 0.5) * 100)));

export function statesOf(items) {
  const s = new Set();
  for (const i of items) {
    if (i.state) s.add(i.state);
    for (const r of i.results) s.add(r.state);
  }
  s.delete("ALL");
  s.delete("");
  return [...s].sort();
}

// A plain-language verdict for one scheme, from the ✅/❌ checks.
// "likely"  = every rule the person answered passes; "maybe-not" = at least one fails; "unknown" = nothing answered yet.
export function verdict(cs) {
  if (!cs.length) return { kind: "unknown", reasons: [] };
  const bad = cs.filter((c) => !c.ok);
  return bad.length ? { kind: "maybe-not", reasons: bad.map((b) => b.why), bad } : { kind: "likely", reasons: [], bad: [] };
}

// Text for "Send on WhatsApp": scheme name, what to bring, official link. Built in the browser; nothing is stored.
export function shareText(r, lang = "en", T = null) {
  const hi = lang === "hi";
  if (T && T.shBring) {
    const docs = (r.documents || []).slice(0, 6).map((d) => "• " + d).join("\n");
    return [r.name, docs ? T.shBring + "\n" + docs : "", r.url ? T.shOfficial + " " + r.url : "", T.shFrom].filter(Boolean).join("\n\n");
  }
  const docs = (r.documents || []).slice(0, 6).map((d) => "• " + d).join("\n");
  return [r.name, docs ? (hi ? "साथ ले जाएँ:\n" : "Bring:\n") + docs : "", r.url ? (hi ? "आधिकारिक वेबसाइट: " : "Official website: ") + r.url : "", hi ? "स्कीम साथी से" : "From Scheme Saathi"]
    .filter(Boolean)
    .join("\n\n");
}
export const whatsappUrl = (text) => "https://wa.me/?text=" + encodeURIComponent(text);

// Language codes used in the data → names shown to the person.
export const LANG_NAMES = { en: "English", hi: "Hindi", mr: "Marathi", ta: "Tamil", te: "Telugu", bn: "Bengali", gu: "Gujarati", kn: "Kannada", ml: "Malayalam", pa: "Punjabi", or: "Odia", as: "Assamese", ur: "Urdu" };
export const langName = (c) => LANG_NAMES[c] || c;

// The reasons a scheme may not fit, written in the page language (templates live in src/translations, {x} is the value).
export function reasonText(T, b) {
  const g = b.k === "gender" ? (b.v === "female" ? T.rGenderF : b.v === "male" ? T.rGenderM : null) : null;
  const tpl = { state: T.rState, min: T.rMin, max: T.rMax, income: T.rIncome, social: T.rSocial }[b.k];
  return g || (tpl ? tpl.replace("{x}", b.v) : b.why);
}
