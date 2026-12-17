import { detectLanguage } from "./detect.js";

// The 22 scheduled languages of India plus English (the languages Param 2 Embedding covers), with their own names.
// Interface text exists for English and 10 languages (src/translations, drafts not yet checked by native speakers). The others keep English text
// and only change which saved questions are offered.
export const LANGUAGES = [
  { code: "en", native: "English", en: "English", ui: true },
  { code: "hi", native: "हिन्दी", en: "Hindi", ui: true },
  { code: "as", native: "অসমীয়া", en: "Assamese" },
  { code: "bn", native: "বাংলা", en: "Bengali" },
  { code: "brx", native: "बड़ो", en: "Bodo" },
  { code: "doi", native: "डोगरी", en: "Dogri" },
  { code: "gu", native: "ગુજરાતી", en: "Gujarati" },
  { code: "kn", native: "ಕನ್ನಡ", en: "Kannada" },
  { code: "ks", native: "کٲشُر", en: "Kashmiri" },
  { code: "kok", native: "कोंकणी", en: "Konkani" },
  { code: "mai", native: "मैथिली", en: "Maithili" },
  { code: "ml", native: "മലയാളം", en: "Malayalam" },
  { code: "mni", native: "ꯃꯩꯇꯩꯂꯣꯟ", en: "Manipuri (Meitei)" },
  { code: "mr", native: "मराठी", en: "Marathi" },
  { code: "ne", native: "नेपाली", en: "Nepali" },
  { code: "or", native: "ଓଡ଼ିଆ", en: "Odia" },
  { code: "pa", native: "ਪੰਜਾਬੀ", en: "Punjabi" },
  { code: "sa", native: "संस्कृतम्", en: "Sanskrit" },
  { code: "sat", native: "ᱥᱟᱱᱛᱟᱲᱤ", en: "Santali" },
  { code: "sd", native: "سنڌي", en: "Sindhi" },
  { code: "ta", native: "தமிழ்", en: "Tamil" },
  { code: "te", native: "తెలుగు", en: "Telugu" },
  { code: "ur", native: "اردو", en: "Urdu" },
];
export const langByCode = (c) => LANGUAGES.find((l) => l.code === c);

// Script name (from detect.js, Unicode ranges only) -> language codes we are sure of. Shared scripts (Devanagari, Bengali, Arabic) are
// only matched to the language the saved questions use, never guessed for the others.
const BY_SCRIPT = { "Hindi / Marathi": ["hi", "mr"], Bengali: ["bn"], Punjabi: ["pa"], Gujarati: ["gu"], Odia: ["or"], Tamil: ["ta"], Telugu: ["te"], Kannada: ["kn"], Malayalam: ["ml"], Urdu: ["ur"], English: ["en"] };

// Is this saved question written in the chosen language? Uses the dataset's language code when it has one, else the script.
export function matchesLanguage(item, code) {
  if (!code) return true;
  const l = (item.lang || "").replace(/-kcc$/, "");
  if (l && !l.includes("-") && l !== "hinglish") return l === code;
  if (l === "hinglish" || l.endsWith("-roman")) return false;       // romanised text is not in the language's own script
  return (BY_SCRIPT[detectLanguage(item.q)] || []).includes(code);
}
