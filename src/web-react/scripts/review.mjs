import fs from "node:fs";
import EN from "../src/translations/en.js";
import { TR } from "../src/translations/index.js";
const names = { hi: "Hindi", mr: "Marathi", bn: "Bengali", ta: "Tamil", te: "Telugu", kn: "Kannada", ml: "Malayalam", gu: "Gujarati", pa: "Punjabi", or: "Odia" };
let md = "# Translation review sheet\n\nEvery row: the English source, then each language. All 10 languages are drafts written with an AI assistant at build time (fixed text in the source; no model translates anything while the page runs). **No native speaker has checked them yet.** A reviewer should tick or correct each row; `{n}` `{a}` `{b}` `{x}` are placeholders filled in by the page.\n\nGenerate again with `node scripts/review.mjs`.\n";
for (const [c, n] of Object.entries(names)) {
  md += `\n## ${n} (${c})\n\n| key | English | ${n} | OK? |\n|---|---|---|---|\n`;
  for (const k of Object.keys(EN)) { if (!EN[k]) continue; const e = (s) => s.replace(/\|/g, "\\|"); md += `| ${k} | ${e(EN[k])} | ${e(TR[c][k])} | |\n`; }
}
fs.writeFileSync("TRANSLATION_REVIEW.md", md);
console.log("rows per language:", Object.keys(EN).filter((k) => EN[k]).length);
