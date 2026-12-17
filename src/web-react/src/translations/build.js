import EN from "./en.js";

const fill = (s, v) => s.replace(/\{(\w+)\}/g, (_, k) => (v[k] ?? `{${k}}`));

// flat translation -> the nested object the components read (T.nav.home, T.verdict.likely.title, T.ready(a, b) ...)
export function build(f) {
  const o = {};
  const put = (k, v) => { if (v !== undefined && v !== "") o[k] = v; };
  for (const k of ["topNote", "skip", "langLabel", "heroTitle", "heroSub", "askLabel", "askPh", "askHelp", "findBtn", "searching", "askLive", "savedLabel", "savedPh",
    "heroCardsTitle", "noSaved", "noSavedMore", "liveFail", "liveRate", "resEyebrow", "resTitle", "flowQ", "askedAs", "fallbackTitle", "fallbackMore", "notSure", "notSureMore",
    "nothing", "nothingMore", "match", "central", "stateTag", "viewDetails", "aboutYou", "aboutYouHelp", "clear", "state", "gender", "any", "female", "male", "other", "social",
    "general", "tellAge", "age", "tellIncome", "income", "hide", "back", "close", "why", "youGet", "whoCan", "bring", "bringHelp", "official", "whatsapp", "trust1",
    "footLinks", "footTeam", "footHow", "footPh", "rState", "rMin", "rMax", "rIncome", "rSocial", "rGenderF", "rGenderM", "shBring", "shOfficial", "shFrom", "trNote"]) put(k, f[k]);
  o.nav = { home: f.nav_home, find: f.nav_find, examples: f.nav_examples, how: f.nav_how, contact: f.nav_contact };
  o.verdict = { likely: { title: f.v_likely_title, note: f.v_likely_note }, "maybe-not": { title: f.v_maybe_title, note: "" }, unknown: { title: f.v_unknown_title, note: f.v_unknown_note } };
  o.section = { overview: f.sec_overview, benefits: f.sec_benefits, eligibility: f.sec_eligibility, documents: f.sec_documents, application: f.sec_application };
  o.searchedN = (n) => (n ? fill(f.searchedN, { n: n.toLocaleString("en-IN") }) : "");
  o.hidden = (n) => fill(f.hidden, { n });
  o.ready = (a, b) => fill(f.ready, { a, b });
  return o;
}
export const EN_BUILT = build(EN);
export const KEYS = Object.keys(EN);
