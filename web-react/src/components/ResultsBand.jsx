import { useEffect, useMemo, useRef, useState } from "react";
import Icon from "./Icon.jsx";
import LangFlow from "./LangFlow.jsx";
import { checks, toProfile, verdict, shareText, whatsappUrl, reasonText } from "../logic.js";

const cut = (s, n) => (s.length <= n ? s : s.slice(0, n).replace(/\s+\S*$/, "") + "…");
const GRADS = ["from-royal-blue to-navy", "from-teal-accent to-navy", "from-purple-accent to-navy", "from-orange-accent to-navy-deep", "from-royal-blue to-navy-deep"];
// A picture for the top of each card, by scheme category. Stand-in photos (CC0 / public domain, see public/cards/CREDITS.txt), not photos of the schemes.
const PIC = [[/agri/i, "agri"], [/health|disab/i, "health"], [/bank|financ|business|insur|pension/i, "money"], [/educ|scien|sport/i, "edu"],
  [/women|child/i, "weave"], [/skill|employ/i, "sew"], [/food/i, "rice"]];
// different crops so cards that share a picture do not look identical
const CROPS = ["15% 50%", "85% 30%", "50% 85%", "30% 10%", "75% 70%"];
const picFor = (cat) => (PIC.find(([re]) => re.test(cat || "")) || [0, "village"])[1];
const tag = (T, r) => (r.level === "Central" ? T.central : T.stateTag) + (r.state && r.state !== "ALL" ? " · " + r.state : "");

/* ---------- "Do I qualify?" strip: optional answers, checked in the browser, never sent anywhere ---------- */
const selectCls = "min-h-[44px] rounded-input border border-on-navy/30 bg-navy-deep text-on-navy font-body text-body-md px-3 focus:outline-none focus:ring-4 focus:ring-amber focus:border-on-navy/30";
const boxBase = "min-h-[44px] justify-center gap-2 px-3 py-2 rounded-input bg-navy-deep/60 border border-on-navy/20";
const boxCls = "flex flex-col " + boxBase;
const numCls = "min-h-[40px] w-full rounded-input border border-on-navy/30 bg-navy-deep text-on-navy font-body text-body-md px-3 focus:ring-4 focus:ring-amber focus:border-on-navy/30";

function Strip({ T, form, setForm, states }) {
  const set = (k) => (e) => setForm({ ...form, [k]: e.target.type === "checkbox" ? e.target.checked : e.target.value, touched: k === "state" ? true : form.touched });
  return (
    <section className="bg-navy text-on-navy py-8 border-t border-on-navy/15" id="check" aria-labelledby="stripH">
      <div className="max-w-7xl mx-auto px-4 md:px-6 flex flex-col gap-4 md:gap-5">
        <div className="flex items-center gap-4">
          <h2 id="stripH" className="font-label text-label-lg uppercase tracking-widest text-amber shrink-0">{T.aboutYou}</h2>
          <div className="h-px bg-on-navy/25 flex-1" aria-hidden="true" />
          <button type="button" onClick={() => setForm({ ...form, state: "", gender: "", useAge: false, useIncome: false, social: "", touched: false })}
            className="min-h-[44px] px-2 font-label text-label-lg text-light-primary-container hover:text-on-navy underline underline-offset-4 ring-focus cursor-pointer">{T.clear}</button>
        </div>
        <p className="font-body text-body-md text-light-primary-container">{T.aboutYouHelp}</p>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-6 gap-3 md:gap-4 items-end">
          <label className="flex flex-col gap-1.5"><span className="font-label text-label-sm text-light-primary-container">{T.state}</span>
            <select className={selectCls} value={form.state} onChange={set("state")}><option value="">{T.any}</option>{states.map((s) => <option key={s}>{s}</option>)}</select></label>
          <label className="flex flex-col gap-1.5"><span className="font-label text-label-sm text-light-primary-container">{T.gender}</span>
            <select className={selectCls} value={form.gender} onChange={set("gender")}><option value="">{T.any}</option><option value="Female">{T.female}</option><option value="Male">{T.male}</option><option value="Other">{T.other}</option></select></label>
          <label className="flex flex-col gap-1.5"><span className="font-label text-label-sm text-light-primary-container">{T.social}</span>
            <select className={selectCls} value={form.social} onChange={set("social")}><option value="">{T.any}</option><option>SC</option><option>ST</option><option>OBC</option><option value="General">{T.general}</option></select></label>
          <div className={boxCls}>
            <label className="flex items-center gap-2.5 cursor-pointer"><input type="checkbox" className="w-5 h-5 rounded text-amber focus:ring-4 focus:ring-amber" checked={form.useAge} onChange={set("useAge")} /><span className="font-body text-body-md">{T.tellAge}</span></label>
            {form.useAge && <input aria-label={T.age} type="number" inputMode="numeric" min="0" max="110" className={numCls} value={form.age} onChange={set("age")} />}
          </div>
          <div className={boxCls}>
            <label className="flex items-center gap-2.5 cursor-pointer"><input type="checkbox" className="w-5 h-5 rounded text-amber focus:ring-4 focus:ring-amber" checked={form.useIncome} onChange={set("useIncome")} /><span className="font-body text-body-md">{T.tellIncome}</span></label>
            {form.useIncome && <input aria-label={T.income} type="number" inputMode="numeric" min="0" step="10000" className={numCls} value={form.income} onChange={set("income")} />}
          </div>
          <label className={"flex items-center cursor-pointer " + boxBase}><input type="checkbox" className="w-5 h-5 rounded text-amber focus:ring-4 focus:ring-amber" checked={form.hide} onChange={set("hide")} /><span className="font-body text-body-md">{T.hide}</span></label>
        </div>
      </div>
    </section>
  );
}

/* ---------- full detail: a modal on desktop, a full screen page on a phone ---------- */
function Detail({ T, lang, item, j, onClose }) {
  const ref = useRef(null);
  const titleRef = useRef(null);
  const [have, setHave] = useState(() => new Set());
  useEffect(() => { const d = ref.current; if (d && !d.open) { d.showModal(); titleRef.current?.focus(); } }, []); // focus the title so a screen reader starts reading there
  if (!j) return null;
  const { r, v } = j;
  const docs = r.documents || [];
  const toggle = (d) => setHave((s) => { const n = new Set(s); n.has(d) ? n.delete(d) : n.add(d); return n; });
  const close = () => ref.current?.close();
  const h = "font-label text-label-lg uppercase tracking-wider text-navy mb-1";
  return (
    <dialog ref={ref} aria-labelledby="dH" onClose={onClose} onClick={(e) => { if (e.target === ref.current) close(); }}
      className="m-auto w-full max-w-2xl max-h-[90vh] max-sm:max-w-none max-sm:max-h-none max-sm:h-full max-sm:rounded-none overflow-y-auto rounded-card bg-light-surface text-light-on-surface p-0 shadow-2xl border border-light-outline-variant backdrop:bg-navy-deep/70">
      <div className="flex flex-col sm:p-6 sm:gap-5 min-h-full">
        <div className="sm:hidden sticky top-0 z-10 bg-royal-blue text-on-royal-blue px-4 py-3 flex items-center justify-between gap-3 shadow-md">
          <button type="button" onClick={close} className="min-h-[44px] inline-flex items-center gap-1.5 font-label text-label-lg rounded ring-focus cursor-pointer"><Icon name="back" size={20} /> {T.back}</button>
          <button type="button" onClick={close} aria-label={T.close} className="w-11 h-11 rounded-full bg-navy/50 inline-flex items-center justify-center ring-focus cursor-pointer"><Icon name="close" size={20} /></button>
        </div>

        <div className="relative p-4 pb-0 sm:p-0 sm:pb-4 sm:border-b border-light-outline-variant">
          <button type="button" onClick={close} aria-label={T.close} className="hidden sm:inline-flex absolute right-0 top-0 w-11 h-11 rounded-full bg-light-surface-variant hover:bg-light-outline-variant items-center justify-center ring-focus cursor-pointer"><Icon name="close" size={20} /></button>
          <div className="flex flex-wrap items-center gap-2 mb-1 sm:pr-14">
            <span className="font-label text-label-sm uppercase text-royal-blue">{tag(T, r)}{r.category ? " · " + r.category : ""}</span>
            <span className="px-2 py-0.5 rounded-full bg-light-surface-variant text-light-on-surface-variant font-mono text-mono-sm"><LangFlow T={T} item={item} schemeLang={r.lang || "en"} /></span>
          </div>
          <h2 id="dH" ref={titleRef} tabIndex={-1} className="focus:shadow-none font-headline text-headline-lg-mobile sm:text-headline-md sm:pr-14">{r.name}</h2>
        </div>

        <div className="p-4 sm:p-0 flex flex-col gap-5">
          {v.kind === "likely" && (
            <div className="bg-qualify-green-bg text-qualify-green rounded-card p-4 flex items-start gap-3"><span className="shrink-0 mt-0.5"><Icon name="check" size={22} /></span>
              <p className="font-body text-body-md"><b>{T.verdict.likely.title}.</b> {T.verdict.likely.note}</p></div>
          )}
          {v.kind === "maybe-not" && (
            <div className="bg-caution-red-bg text-caution-red rounded-card p-4 flex items-start gap-3"><span className="shrink-0 mt-0.5"><Icon name="warning" size={22} /></span>
              <p className="font-body text-body-md"><b>{T.verdict["maybe-not"].title}:</b> {v.bad.map((b) => reasonText(T, b)).join(", ")}.</p></div>
          )}
          {v.kind === "unknown" && <p className="bg-light-surface-variant rounded-card p-4 font-body text-body-md"><b>{T.verdict.unknown.title}</b> {T.verdict.unknown.note}</p>}

          <div className="bg-light-surface-variant border-l-4 border-amber rounded-card p-4">
            <p className="font-label text-label-sm uppercase text-navy mb-1">{T.why}</p>
            <p className="font-body text-body-md">{T.section[r.matched] ? <i>{T.section[r.matched]}: </i> : null}{r.matched_text}</p>
          </div>
          {r.benefits && <div><h3 className={h}>{T.youGet}</h3><p className="font-body text-body-md text-light-on-surface-variant">{r.benefits}</p></div>}
          {r.eligibility && <div><h3 className={h}>{T.whoCan}</h3><p className="font-body text-body-md text-light-on-surface-variant">{r.eligibility}</p></div>}
          {docs.length > 0 && (
            <div>
              <div className="flex items-center justify-between mb-2 gap-3">
                <h3 className={h + " !mb-0"}>{T.bring}</h3>
                <span className="font-mono text-mono-sm text-royal-blue tabular-nums" aria-live="polite">{T.ready(have.size, docs.length)}</span>
              </div>
              <p className="font-body text-body-md text-light-on-surface-variant mb-2">{T.bringHelp}</p>
              <ul className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                {docs.map((d) => (
                  <li key={d}><label className="min-h-[44px] flex items-center gap-2.5 p-2.5 rounded-card border border-light-outline-variant cursor-pointer hover:bg-light-surface-variant">
                    <input type="checkbox" className="w-5 h-5 rounded text-qualify-green focus:ring-4 focus:ring-amber shrink-0" checked={have.has(d)} onChange={() => toggle(d)} />
                    <span className="font-body text-body-md">{d}</span></label></li>
                ))}
              </ul>
            </div>
          )}
          <div className="flex flex-col sm:flex-row sm:flex-wrap items-stretch sm:items-center gap-3 pt-4 border-t border-light-outline-variant">
            {r.url && <a className="min-h-[48px] sm:min-h-[44px] px-5 py-2.5 rounded-button bg-warm-red hover:bg-warm-red-hover text-on-navy font-label text-label-lg inline-flex items-center justify-center gap-2 ring-focus" href={r.url} target="_blank" rel="noopener noreferrer">{T.official} →</a>}
            <a className="min-h-[48px] sm:min-h-[44px] px-5 py-2.5 rounded-button bg-qualify-green text-on-navy font-label text-label-lg inline-flex items-center justify-center gap-2 ring-focus" href={whatsappUrl(shareText(r, lang, T))} target="_blank" rel="noopener noreferrer"><Icon name="share" size={18} /> {T.whatsapp}</a>
          </div>
        </div>
      </div>
    </dialog>
  );
}

function Skeleton() {
  return (
    <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-3 md:gap-4" role="status" aria-label="Loading">
      {[0, 1, 2, 3, 4].map((n) => (
        <div key={n} className="bg-light-surface border border-light-outline-variant rounded-card p-5 h-72 flex flex-col justify-between animate-pulse">
          <div className="h-24 bg-light-surface-variant rounded-card" /><div className="h-5 bg-light-surface-variant rounded-card w-3/4" />
          <div className="h-4 bg-light-surface-variant rounded-card w-full" /><div className="h-11 bg-light-surface-variant rounded-button w-full" />
        </div>
      ))}
    </div>
  );
}

export default function ResultsBand({ T, lang, item, form, setForm, states, count, loading, error }) {
  const [sel, setSel] = useState(null);
  const judged = useMemo(() => {
    if (!item) return [];
    const p = toProfile(form);
    return item.results.map((r) => ({ r, v: verdict(checks(r, p, lang)) }));
  }, [item, form, lang]);
  useEffect(() => { setSel(null); }, [item]);
  // a link ending in &open=1 opens the first scheme's details (handy for sharing and for testing)
  useEffect(() => { if (/[&#]open=1/.test(location.hash) && judged[0]) setSel(judged[0].r.id); }, [item]); // eslint-disable-line react-hooks/exhaustive-deps
  const shown = judged.filter((j) => !(form.hide && j.v.kind === "maybe-not"));
  const hidden = judged.length - shown.length;
  const noAnswers = judged.length > 0 && judged.every((j) => j.v.kind === "unknown");
  const open = judged.find((j) => j.r.id === sel);
  const uncertain = item && judged.length > 0 && !item.confident;
  const fallback = item?.mode === "bm25-fallback";
  const badge = !item ? "" : item.src !== "live" ? T.badgeSaved : item.modelCall ? T.badgeLive : fallback ? "" : T.badgeStored;

  return (
    <>
      <section id="results" aria-labelledby="resH" className="bg-light-surface text-light-on-surface py-10 md:py-12">
        <div className="max-w-7xl mx-auto px-4 md:px-6 flex flex-col gap-5 md:gap-8">
          <div>
            <p className="font-label text-label-sm uppercase tracking-widest text-royal-blue mb-1">{T.resEyebrow}</p>
            <h2 id="resH" className="font-headline text-headline-lg-mobile md:text-headline-lg uppercase text-navy">{T.resTitle}</h2>
          </div>

          {error && <p role="alert" className="bg-caution-red-bg text-caution-red rounded-card p-4 font-label text-label-lg">{T.loadErr}</p>}
          {loading && <Skeleton />}

          {item && (
            <blockquote className="bg-light-surface-variant border-l-4 border-amber rounded-card px-4 md:px-6 py-4 flex flex-wrap items-center justify-between gap-x-4 gap-y-1" aria-live="polite">
              <div className="min-w-0">
                <p className="font-label text-label-sm uppercase text-royal-blue mb-1">{T.flowQ}</p>
                <p className="font-body text-body-md md:text-body-lg text-navy break-words">“{item.q}”</p>
                {item.state && <p className="font-body text-label-sm text-light-on-surface-variant mt-1">{T.askedAs} {item.state}</p>}
              </div>
              <span className="font-mono text-mono-sm text-light-on-surface-variant shrink-0">{T.searchedN(count)}</span>
            </blockquote>
          )}

          {badge && <p className="font-mono text-mono-sm text-royal-blue -mt-3" role="status">{badge}</p>}
          {fallback && (
            <div className="bg-amber text-on-amber rounded-card p-5 flex items-start gap-3 shadow-md" role="status">
              <span className="shrink-0 mt-0.5"><Icon name="warning" size={24} /></span>
              <div><h3 className="font-title text-title-md">{T.fallbackTitle}</h3><p className="font-body text-body-md mt-1">{T.fallbackMore}</p></div>
            </div>
          )}
          {uncertain && !fallback && (
            <div className="bg-amber text-on-amber rounded-card p-5 flex items-start gap-3 shadow-md" role="status">
              <span className="shrink-0 mt-0.5"><Icon name="warning" size={24} /></span>
              <div><h3 className="font-title text-title-md">{T.notSure}</h3><p className="font-body text-body-md mt-1">{T.notSureMore}</p></div>
            </div>
          )}
          {item && judged.length === 0 && (
            <div className="bg-light-surface-variant rounded-card p-6 md:p-8 border border-light-outline-variant flex items-start gap-4 md:gap-5">
              <span className="w-12 h-12 rounded-full bg-light-primary-container text-navy inline-flex items-center justify-center shrink-0"><Icon name="headset" size={24} /></span>
              <div className="flex flex-col gap-2"><h3 className="font-headline text-headline-md text-navy">{T.nothing}</h3><p className="font-body text-body-md text-light-on-surface-variant max-w-prose">{T.nothingMore}</p></div>
            </div>
          )}

          {item && (
            <ol className={"grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-3 md:gap-4 items-stretch transition-opacity " + (uncertain ? "opacity-65" : "")}>
              {shown.map(({ r, v }, i) => (
                <li key={r.id} className="flex">
                  <article className="bg-light-surface rounded-card shadow-lg border border-light-outline-variant/60 overflow-hidden flex flex-col justify-between w-full">
                    <div>
                      <div className="relative overflow-hidden bg-navy text-on-navy p-3 md:p-4 flex items-start justify-between gap-2 min-h-[96px] md:min-h-[128px]">
                        <img src={"cards/" + picFor(r.category) + ".jpg"} alt="" loading="lazy" width="640" height="260" className="absolute inset-0 w-full h-full object-cover scale-150" style={{ objectPosition: CROPS[i % CROPS.length] }} onError={(e) => e.currentTarget.remove()} />
                        <div className={"absolute inset-0 bg-gradient-to-br opacity-35 " + GRADS[i % GRADS.length]} aria-hidden="true" />
                        <div className="absolute inset-x-0 top-0 h-3/5 bg-gradient-to-b from-navy/55 to-transparent" aria-hidden="true" />
                        <div className="relative flex flex-wrap gap-1.5 min-w-0">
                          <span className="max-w-full truncate px-2 py-0.5 rounded-full bg-navy-deep/50 font-label text-label-sm" title={tag(T, r)}>{tag(T, r)}</span>
                          {r.category && <span className="hidden md:inline max-w-full truncate px-2 py-0.5 rounded-full bg-navy-deep/50 font-label text-label-sm" title={r.category}>{r.category}</span>}
                        </div>
                        <span className="relative font-headline text-headline-md md:text-headline-lg text-on-navy [text-shadow:0_2px_8px_rgba(0,0,0,0.8)]" aria-hidden="true">{i + 1}</span>
                      </div>
                      <div className="p-3 md:p-4 flex flex-col gap-2 md:gap-2.5">
                        <div className="flex flex-wrap items-center justify-between gap-1">
                          <span className="px-2 py-0.5 rounded-full bg-light-surface-variant text-light-on-surface-variant font-mono text-mono-sm"><LangFlow T={T} item={item} schemeLang={r.lang || "en"} /></span>
                          <span className="font-mono text-mono-sm text-royal-blue">{T.match} {r.score.toFixed(2)}</span>
                        </div>
                        <h3 className="font-title text-title-md md:text-title-lg break-words hyphens-auto">{r.name}</h3>
                        {v.kind === "likely" && <div><span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-qualify-green-bg text-qualify-green font-label text-label-sm"><Icon name="check" size={14} /> {T.verdict.likely.title}</span></div>}
                        {v.kind === "maybe-not" && <div><span className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-light-surface-variant text-light-on-surface-variant font-label text-label-sm"><Icon name="warning" size={14} /> {T.verdict["maybe-not"].title}</span></div>}
                        <p className="font-body text-body-md text-light-on-surface-variant line-clamp-3 md:line-clamp-2 break-words">{cut(r.matched_text, 150)}</p>
                      </div>
                    </div>
                    <footer className="px-3 md:px-4 pb-3 md:pb-4">
                      <button type="button" onClick={() => setSel(r.id)} aria-haspopup="dialog"
                        className="w-full min-h-[44px] px-3 md:px-4 py-2 rounded-button bg-warm-red hover:bg-warm-red-hover text-on-navy font-label text-label-sm md:text-label-lg transition-colors duration-state-change ring-focus cursor-pointer">{T.viewDetails} →</button>
                    </footer>
                  </article>
                </li>
              ))}
            </ol>
          )}
          {hidden > 0 && <p className="font-body text-body-md text-light-on-surface-variant" role="status">{T.hidden(hidden)}</p>}
          {noAnswers && <p className="font-body text-body-md text-light-on-surface-variant">{T.verdict.unknown.title} {T.verdict.unknown.note}</p>}
        </div>
      </section>

      <Strip T={T} form={form} setForm={setForm} states={states} />
      {open && <Detail key={open.r.id} T={T} lang={lang} item={item} j={open} onClose={() => setSel(null)} />}
    </>
  );
}
