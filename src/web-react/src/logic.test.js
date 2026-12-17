import test from "node:test";
import assert from "node:assert/strict";
import { checks, filterItems, scorePct, toProfile, statesOf } from "./logic.js";

const none = { state: "", gender: "", age: null, income: null, social: "" };

test("nothing is checked when the person told us nothing", () => {
  assert.deepEqual(checks({ rules: { gender: "female", min_age: 40 }, state: "ALL" }, none), []);
});
test("gender and age mismatch give two ❌", () => {
  const c = checks({ rules: { gender: "female", min_age: 40 }, state: "ALL" }, { ...none, gender: "Male", age: 30 });
  assert.equal(c.length, 2);
  assert.ok(c.every((x) => !x.ok));
});
test("state scheme for another state fails, central scheme is never state-checked", () => {
  assert.equal(checks({ rules: {}, state: "Kerala" }, { ...none, state: "Goa" })[0].ok, false);
  assert.deepEqual(checks({ rules: {}, state: "ALL" }, { ...none, state: "Goa" }), []);
});
test("income and category", () => {
  const c = checks({ rules: { max_income: 100000, social: ["SC", "ST"] }, state: "ALL" }, { ...none, income: 300000, social: "OBC" });
  assert.deepEqual(c.map((x) => x.ok), [false, false]);
  const d = checks({ rules: { max_income: 100000, social: ["SC", "ST"] }, state: "ALL" }, { ...none, income: 50000, social: "SC" });
  assert.deepEqual(d.map((x) => x.ok), [true, true]);
});
test("age/income only count when their box is ticked", () => {
  assert.equal(toProfile({ state: "", gender: "", social: "", useAge: false, age: 30, useIncome: false, income: 1 }).age, null);
  assert.equal(toProfile({ state: "", gender: "", social: "", useAge: true, age: "30", useIncome: true, income: "5" }).income, 5);
});
test("filterItems", () => {
  const items = [
    { q: "widow pension", label: "", src: "example", lang: "en", results: [] },
    { q: "ਪੈਨਸ਼ਨ", label: "Punjabi pension", src: "held-out", lang: "pa", results: [] },
  ];
  assert.equal(filterItems(items, { text: "PENSION" }).length, 2);
  assert.equal(filterItems(items, { src: "held-out" }).length, 1);
  assert.equal(filterItems(items, { lang: "pa" })[0].lang, "pa");
});
test("scorePct stays in 0..100", () => {
  assert.equal(scorePct(0.2), 0);
  assert.equal(scorePct(1.2), 100);
  assert.ok(scorePct(0.75) > 0 && scorePct(0.75) < 100);
});
test("statesOf drops ALL and sorts", () => {
  assert.deepEqual(statesOf([{ state: "Goa", results: [{ state: "ALL" }, { state: "Bihar" }] }]), ["Bihar", "Goa"]);
});

import { verdict, shareText, whatsappUrl } from "./logic.js";
test("verdict: unknown, likely, maybe-not", () => {
  assert.equal(verdict([]).kind, "unknown");
  assert.equal(verdict([{ ok: true, why: "" }]).kind, "likely");
  const v = verdict([{ ok: true, why: "" }, { ok: false, why: "minimum age 40" }]);
  assert.equal(v.kind, "maybe-not");
  assert.deepEqual(v.reasons, ["minimum age 40"]);
});
test("shareText lists documents and the official link; whatsapp url is encoded", () => {
  const t = shareText({ name: "Widow Pension", documents: ["Aadhaar", "BPL card"], url: "https://nsap.nic.in" });
  assert.match(t, /Widow Pension/);
  assert.match(t, /• Aadhaar/);
  assert.match(t, /nsap\.nic\.in/);
  assert.ok(whatsappUrl("a b").startsWith("https://wa.me/?text=a%20b"));
});

import { detectLanguage, questionLanguage, sameLanguage, languageName } from "./detect.js";
test("detectLanguage by script", () => {
  assert.equal(detectLanguage("ಮಹಿಳೆಯರಿಗೆ ಮಾಸಿಕ ಹಣಕಾಸು ನೆರವು"), "Kannada");
  assert.equal(detectLanguage("மகாராஷ்டிராவில் பெண்களுக்கு"), "Tamil");
  assert.equal(detectLanguage("my husband passed away"), "English");
  assert.equal(detectLanguage("12345"), "");
});
test("evaluation code wins over detection; same-language logic", () => {
  assert.equal(questionLanguage({ q: "ghar mein toilet", lang: "hinglish" }), "Hinglish");
  assert.equal(languageName("ta-roman"), "Tamil (romanised)");
  assert.equal(sameLanguage("Hindi / Marathi", "Marathi"), true);
  assert.equal(sameLanguage("Kannada", "English"), false);
});

import { LANGUAGES, matchesLanguage } from "./languages.js";
test("22 scheduled languages plus English, each once", () => {
  assert.equal(LANGUAGES.length, 23);
  assert.equal(new Set(LANGUAGES.map((l) => l.code)).size, 23);
});
test("saved questions are matched to a language by its code or script, never guessed", () => {
  assert.equal(matchesLanguage({ lang: "hi", q: "x" }, "hi"), true);
  assert.equal(matchesLanguage({ lang: "en-kcc", q: "x" }, "en"), true);
  assert.equal(matchesLanguage({ lang: "", q: "ಮಹಿಳೆಯರಿಗೆ ಮಾಸಿಕ" }, "kn"), true);
  assert.equal(matchesLanguage({ lang: "", q: "मछली पालन" }, "ne"), false);   // Devanagari is not assumed to be Nepali
  assert.equal(matchesLanguage({ lang: "hinglish", q: "ghar mein toilet" }, "hi"), false);
  assert.equal(matchesLanguage({ lang: "bn-roman", q: "ami" }, "bn"), false);
});

test("closestItems suggests saved questions sharing typed words", async () => {
  const { closestItems } = await import("./logic.js");
  const items = [
    { q: "subsidy on sprinkler irrigation", label: "" },
    { q: "pension for old farmers", label: "" },
    { q: "ਪੈਨਸ਼ਨ ਸਕੀਮ", label: "" },
  ];
  assert.equal(closestItems(items, "old age pension please")[0].q, "pension for old farmers");
  assert.equal(closestItems(items, "ਪੈਨਸ਼ਨ")[0].q, "ਪੈਨਸ਼ਨ ਸਕੀਮ");
  assert.equal(closestItems(items, "zz").length, 0);
});
