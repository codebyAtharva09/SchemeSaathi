// Pure functions (no React) so they can be tested with `npm test`.

// The checks mirror the Streamlit app's rules: only fields the person gave are checked.
export function checks(r, p, lang = "en") {
  const hi = lang === "hi";
  const out = [];
  const ru = r.rules || {};
  const inr = (n) => n.toLocaleString("en-IN");
  if (p.state && r.state !== "ALL")
    out.push({ ok: r.state === p.state, label: (hi ? "राज्य: " : "State: ") + r.state, why: `only for ${r.state}` });
  if (ru.gender && p.gender)
    out.push({ ok: ru.gender.toLowerCase() === p.gender.toLowerCase(), label: (hi ? "लिंग: " : "Gender: ") + ru.gender, why: `for ${ru.gender} applicants` });
  if (p.age != null && ru.min_age != null)
    out.push({ ok: p.age >= ru.min_age, label: (hi ? "न्यूनतम उम्र " : "Min age ") + ru.min_age, why: `minimum age ${ru.min_age}` });
  if (p.age != null && ru.max_age != null)
    out.push({ ok: p.age <= ru.max_age, label: (hi ? "अधिकतम उम्र " : "Max age ") + ru.max_age, why: `maximum age ${ru.max_age}` });
  if (p.income != null && ru.max_income != null)
    out.push({ ok: p.income <= ru.max_income, label: (hi ? "आय सीमा ₹" : "Income limit ₹") + inr(ru.max_income), why: `income limit ₹${inr(ru.max_income)}` });
  if (ru.social && p.social)
    out.push({ ok: ru.social.includes(p.social), label: (hi ? "वर्ग: " : "Category: ") + ru.social.join("/"), why: "for " + ru.social.join("/") + " only" });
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
  return bad.length ? { kind: "maybe-not", reasons: bad.map((b) => b.why) } : { kind: "likely", reasons: [] };
}

// Text for "Send on WhatsApp": scheme name, what to bring, official link. Built in the browser; nothing is stored.
export function shareText(r, lang = "en") {
  const hi = lang === "hi";
  const docs = (r.documents || []).slice(0, 6).map((d) => "• " + d).join("\n");
  return [r.name, docs ? (hi ? "साथ ले जाएँ:\n" : "Bring:\n") + docs : "", r.url ? (hi ? "आधिकारिक वेबसाइट: " : "Official website: ") + r.url : "", hi ? "स्कीम साथी से" : "From Scheme Saathi"]
    .filter(Boolean)
    .join("\n\n");
}
export const whatsappUrl = (text) => "https://wa.me/?text=" + encodeURIComponent(text);

// Language codes used in the data → names shown to the person.
export const LANG_NAMES = { en: "English", hi: "Hindi", mr: "Marathi", ta: "Tamil", te: "Telugu", bn: "Bengali", gu: "Gujarati", kn: "Kannada", ml: "Malayalam", pa: "Punjabi", or: "Odia", as: "Assamese", ur: "Urdu" };
export const langName = (c) => LANG_NAMES[c] || c;
