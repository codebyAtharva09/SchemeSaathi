// Which script/language is a question written in? Unicode ranges only: no language-detection model.
const RANGES = [
  ["Devanagari", /[\u0900-\u097F]/g, "Hindi / Marathi"],
  ["Bengali", /[\u0980-\u09FF]/g, "Bengali"],
  ["Gurmukhi", /[\u0A00-\u0A7F]/g, "Punjabi"],
  ["Gujarati", /[\u0A80-\u0AFF]/g, "Gujarati"],
  ["Odia", /[\u0B00-\u0B7F]/g, "Odia"],
  ["Tamil", /[\u0B80-\u0BFF]/g, "Tamil"],
  ["Telugu", /[\u0C00-\u0C7F]/g, "Telugu"],
  ["Kannada", /[\u0C80-\u0CFF]/g, "Kannada"],
  ["Malayalam", /[\u0D00-\u0D7F]/g, "Malayalam"],
  ["Arabic", /[\u0600-\u06FF]/g, "Urdu"],
];

export function detectLanguage(text) {
  let best = null, bestN = 0;
  for (const [, re, name] of RANGES) {
    const n = (text.match(re) || []).length;
    if (n > bestN) { best = name; bestN = n; }
  }
  if (best) return best;
  return /[A-Za-z]/.test(text) ? "English" : "";
}

// Codes used in the evaluation data.
const CODES = { en: "English", "en-kcc": "English", hi: "Hindi", mr: "Marathi", ta: "Tamil", te: "Telugu", bn: "Bengali", gu: "Gujarati", kn: "Kannada", ml: "Malayalam", pa: "Punjabi", or: "Odia", as: "Assamese", ur: "Urdu",
  hinglish: "Hinglish", "te-roman": "Telugu (romanised)", "bn-roman": "Bengali (romanised)", "ta-roman": "Tamil (romanised)" };
export const languageName = (code) => CODES[code] || code;

export const questionLanguage = (item) => (item.lang && CODES[item.lang] ? CODES[item.lang] : detectLanguage(item.q));
export const sameLanguage = (a, b) => !!a && !!b && (a === b || (a.startsWith("Hindi") && b === "Hindi") || (a === "Hindi / Marathi" && (b === "Hindi" || b === "Marathi")));
