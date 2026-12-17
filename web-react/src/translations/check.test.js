import test from "node:test";
import assert from "node:assert/strict";
import EN from "./en.js";
import { TR } from "./index.js";

const ph = (s) => (s.match(/\{\w+\}/g) || []).sort().join(",");
// Unicode script blocks each language must be written in
const SCRIPT = { hi: /[\u0900-\u097F]/, mr: /[\u0900-\u097F]/, bn: /[\u0980-\u09FF]/, ta: /[\u0B80-\u0BFF]/, te: /[\u0C00-\u0C7F]/, kn: /[\u0C80-\u0CFF]/, ml: /[\u0D00-\u0D7F]/, gu: /[\u0A80-\u0AFF]/, pa: /[\u0A00-\u0A7F]/, or: /[\u0B00-\u0B7F]/ };
const KEEP = new Set(["topNote", "trust1", "askPh", "footTeam", "footLinks"]); // may contain English product names

for (const [code, f] of Object.entries(TR)) {
  test(`${code}: same keys as English, no empty values`, () => {
    assert.deepEqual(Object.keys(f).sort(), Object.keys(EN).sort());
    for (const [k, v] of Object.entries(f)) assert.ok(typeof v === "string" && v.trim(), `${code}.${k} is empty`);
  });
  test(`${code}: placeholders {n} {a} {b} {x} are kept exactly`, () => {
    for (const k of Object.keys(EN)) assert.equal(ph(f[k]), ph(EN[k]), `${code}.${k}`);
  });
  test(`${code}: written in its own script, not copied from English`, () => {
    for (const k of Object.keys(EN)) {
      if (k === "trNote" || EN[k] === "") continue;
      assert.ok(SCRIPT[code].test(f[k]), `${code}.${k} has no ${code} letters: ${f[k]}`);
      if (!KEEP.has(k) && /[A-Za-z]{4,}/.test(f[k].replace(/Param 2|WhatsApp|BharatGen|Embeddathon|Techfest|IIT Bombay|CSC|Tech/g, ""))) assert.fail(`${code}.${k} has leftover English: ${f[k]}`);
    }
  });
  test(`${code}: has the "not checked by a native speaker" note`, () => assert.ok(f.trNote.length > 40));
}

import { hasUI } from "../i18n.js";
import { LANGUAGES } from "../languages.js";
test("the language menu offers only languages with translated page text", () => {
  const menu = LANGUAGES.filter((l) => hasUI(l.code)).map((l) => l.code).sort();
  assert.deepEqual(menu, ["en", ...Object.keys(TR)].sort());
});
