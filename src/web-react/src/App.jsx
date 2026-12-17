import { useEffect, useMemo, useState } from "react";
import { t, hasUI } from "./i18n.js";
import { statesOf } from "./logic.js";
import { health, searchLive } from "./api.js";
import Header from "./components/Header.jsx";
import Hero from "./components/Hero.jsx";
import ResultsBand from "./components/ResultsBand.jsx";
import Story from "./components/Story.jsx";
import Examples from "./components/Examples.jsx";
import Evidence from "./components/Evidence.jsx";
import Footer from "./components/Footer.jsx";

const EMPTY = { state: "", gender: "", useAge: false, age: 30, useIncome: false, income: 200000, social: "", hide: true, touched: false };
const fromHash = () => { try { return decodeURIComponent((location.hash.match(/#q=([^&]*)/) || [])[1] || ""); } catch { return ""; } };

export default function App() {
  const [data, setData] = useState(null);
  const [err, setErr] = useState(false);
  const [choice, setChoice] = useState("en");   // one of the 22 scheduled languages or English
  const lang = choice === "hi" ? "hi" : "en";  // legacy flag for the few strings that are not in src/translations
  const [item, setItem] = useState(null);
  const [form, setForm] = useState(EMPTY);
  const [draft, setDraft] = useState("");
  const [active, setActive] = useState("home");
  const [backend, setBackend] = useState(null);   // the Python server, when the page is served by it
  const [busy, setBusy] = useState(false);
  const [askErr, setAskErr] = useState("");
  const T = t(choice);

  useEffect(() => { fetch("data.json").then((r) => { if (!r.ok) throw 0; return r.json(); }).then(setData).catch(() => setErr(true)); }, []);
  useEffect(() => { document.documentElement.lang = hasUI(choice) ? choice : "en"; }, [choice]);
  useEffect(() => { health().then(setBackend); }, []);

  const items = useMemo(() => data?.items ?? [], [data]);
  const states = useMemo(() => statesOf(items), [items]);

  useEffect(() => {
    if (!items.length || item) return;
    const q = fromHash();
    setItem(items.find((i) => i.q === q) || items.find((i) => i.src === "example" && /husband|विधवा/i.test(i.q)) || items[0]);
  }, [items, item]);

  // highlight the menu item of the section being read
  useEffect(() => {
    const ids = [["home", "top"], ["find", "results"], ["examples", "examples"], ["how", "evidence"], ["contact", "team"]];
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) setActive(ids.find((x) => x[1] === e.target.id)?.[0] || "home"); }), { rootMargin: "-40% 0px -55% 0px" });
    ids.forEach(([, id]) => { const el = document.getElementById(id); if (el) io.observe(el); });
    return () => io.disconnect();
  }, [data]);

  const pick = (i) => {
    setItem(i); setDraft("");
    history.replaceState(null, "", "#q=" + encodeURIComponent(i.q));
    setForm((f) => (i.state && !f.touched && states.includes(i.state) ? { ...f, state: i.state } : f)); // farmer-call questions were searched with the caller's state
    setTimeout(() => document.getElementById("results")?.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" }), 60);
  };
  const scrollToResults = () => setTimeout(() => document.getElementById("results")?.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" }), 60);
  // search exactly what was typed, through the team's backend (Param 2 Embedding + the plain-code rules)
  const askLive = async (text) => {
    const q = text.trim(); if (!q || busy) return;
    setBusy(true); setAskErr("");
    try {
      const it = await searchLive(q, form.state);
      setItem(it); setDraft("");
      history.replaceState(null, "", "#q=" + encodeURIComponent(q));
      scrollToResults();
    } catch (e) { setAskErr(e.message === "rate" ? T.liveRate : T.liveFail); }
    finally { setBusy(false); }
  };
  const askFromFooter = (text) => { setDraft(text); window.scrollTo({ top: 0 }); setTimeout(() => document.getElementById("q")?.focus(), 80); };

  return (
    <>
      <Header T={T} choice={choice} setChoice={setChoice} active={active} />
      <main id="top">
        <Hero T={T} choice={choice} items={items} draft={draft} setDraft={setDraft} onPick={pick} live={!!backend} onAsk={askLive} busy={busy} askErr={askErr} />
        <ResultsBand T={T} lang={lang} item={item} form={form} setForm={setForm} states={states} count={data?.schemes} loading={!data && !err} error={err} />
        {data && (
          <>
            <Story T={T} count={data.schemes} />
            <Examples T={T} items={items} onPick={pick} />
            <Evidence T={T} count={data.schemes} saved={items.length} />
          </>
        )}
      </main>
      <Footer T={T} onAsk={askFromFooter} />
    </>
  );
}
