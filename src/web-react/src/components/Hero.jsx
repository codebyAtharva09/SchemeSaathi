import { useMemo } from "react";
import Icon from "./Icon.jsx";
import { filterItems, closestItems } from "../logic.js";
import { langByCode, matchesLanguage } from "../languages.js";
import { hasUI } from "../i18n.js";

const LIVE_URL = import.meta.env.VITE_LIVE_APP_URL || "";
const shadow = "[text-shadow:0_2px_12px_rgba(0,0,0,0.75),0_1px_3px_rgba(0,0,0,0.85)]";

export default function Hero({ T, choice, items, draft, setDraft, onPick, live, onAsk, busy, askErr }) {
  const hits = useMemo(() => (draft.trim() ? filterItems(items, { text: draft }).slice(0, 6) : []), [items, draft]);
  // no saved question contains the text: offer the saved questions sharing the most words, but never pick one on Enter
  const near = useMemo(() => (draft.trim() && !hits.length && !live ? closestItems(items, draft) : []), [items, draft, hits, live]);
  const typed = hits.length ? hits : near;
  const examples = useMemo(() => items.filter((i) => i.src === "example"), [items]);
  // the "saved questions" menu follows the chosen language: only questions really written in it
  const L = langByCode(choice);
  const inLang = useMemo(() => (choice === "en" ? examples : items.filter((i) => matchesLanguage(i, choice))), [items, examples, choice]);
  const note = !L || choice === "en" ? "" : hasUI(choice) ? T.trNote : inLang.length ? T.langNoteSome(L.en, inLang.length) : T.langNoteNone(L.en);
  const empty = !draft.trim();
  const none = !empty && hits.length === 0 && !live;   // with the server running, any question can be searched
  const submit = (e) => {
    e.preventDefault();
    const exact = items.find((i) => i.q.trim().toLowerCase() === draft.trim().toLowerCase());
    if (exact) return onPick(exact);                    // already stored: show it at once
    if (live) return onAsk(draft);
    if (hits[0]) onPick(hits[0]);
  };

  return (
    <section className="relative overflow-hidden bg-navy text-on-navy" id="main" aria-labelledby="heroH">
      <picture>
        <source media="(max-width: 767px)" srcSet="hero-mobile.jpg" />
        <img src="hero.jpg" alt="" className="absolute inset-0 w-full h-full object-cover object-center" fetchpriority="high" onError={(e) => e.currentTarget.remove()} />
      </picture>
      {/* keeps the white text readable over the sky */}
      <div className="absolute inset-0 bg-gradient-to-b from-navy/55 via-navy/20 to-navy/45 md:bg-gradient-to-r md:from-navy/50 md:via-navy/15 md:to-transparent" aria-hidden="true" />

      <div className="relative max-w-7xl mx-auto px-4 md:px-6 pt-8 md:pt-14 pb-14 md:pb-28 grid grid-cols-1 lg:grid-cols-12 gap-8 items-end">
        <div className="lg:col-span-8 flex flex-col gap-4 md:gap-5">
          <p className="font-label text-label-sm uppercase tracking-widest text-amber [text-shadow:0_2px_8px_rgba(0,0,0,0.85)]">{T.eyebrow}</p>
          <div className={shadow}>
            <h1 id="heroH" className="font-display italic text-display-lg-mobile md:text-display-lg text-on-navy text-balance">{T.brand}</h1>
            <p className="font-body text-title-lg md:text-headline-md text-on-navy mt-1">{T.brandSub}</p>
          </div>
          <h2 className={"font-headline text-headline-lg-mobile md:text-headline-lg text-on-navy text-balance max-w-2xl " + shadow}>{T.heroTitle}</h2>
          <p className="font-body text-body-md md:text-body-lg text-on-navy max-w-prose text-pretty shadow-text">{T.heroSub}</p>

          <form onSubmit={submit} role="search" aria-label="Ask" noValidate
            className="bg-light-surface rounded-card p-2 shadow-2xl flex flex-col sm:flex-row sm:items-center gap-2 max-w-3xl">
            <label htmlFor="q" className="sr-only">{T.askLabel}</label>
            <div className="flex items-center gap-2 flex-1 min-w-0 px-2 sm:pl-3 text-royal-blue">
              <Icon name="search" size={22} />
              <input id="q" type="search" autoComplete="off" value={draft} onChange={(e) => setDraft(e.target.value)} placeholder={T.askPh} aria-describedby="askhelp"
                className="bare w-full min-h-[44px] sm:min-h-[48px] bg-transparent text-body-md text-light-on-surface placeholder:text-light-on-surface-variant focus:ring-0" />
            </div>
            <button type="submit" disabled={busy}
              className="disabled:opacity-60 min-h-[44px] sm:min-h-[48px] px-6 py-2.5 rounded-button bg-warm-red hover:bg-warm-red-hover text-on-navy font-label text-label-lg shrink-0 transition-colors duration-state-change ring-focus cursor-pointer">
              {busy ? T.searching : T.findBtn}
            </button>
          </form>

          {/* typing shows matching saved questions */}
          {typed.length > 0 && (
            <ul className="bg-light-surface text-light-on-surface rounded-card shadow-2xl max-w-3xl divide-y divide-light-outline-variant overflow-hidden" aria-label={T.savedLabel}>
              {typed.map((i) => (
                <li key={i.q}>
                  <button type="button" onClick={() => onPick(i)} className="w-full text-left min-h-[44px] px-4 py-2.5 flex items-center gap-2.5 font-body text-body-md hover:bg-light-surface-variant ring-focus cursor-pointer">
                    <span className="text-royal-blue shrink-0"><Icon name="arrow" size={16} /></span><span>{i.label || i.q}</span>
                  </button>
                </li>
              ))}
            </ul>
          )}
          {live && !empty && !busy && <p className="font-body text-body-md text-on-navy shadow-text">{T.askLive}</p>}
          {askErr && <p role="alert" className="bg-caution-red-bg text-caution-red px-4 py-3 rounded-card font-label text-label-lg max-w-3xl">{askErr}</p>}
          {none && (
            <p role="status" className="bg-caution-red-bg text-caution-red px-4 py-3 rounded-card font-body text-body-md max-w-3xl">
              <b className="font-label text-label-lg">{T.noSaved}</b> {T.noSavedMore}{" "}
              {LIVE_URL && <a className="underline font-semibold" href={LIVE_URL}>{T.liveApp}</a>}
            </p>
          )}

          {note && <p className="font-body text-body-md text-on-navy shadow-text max-w-3xl" role="status">{note}</p>}
          <div className="flex flex-wrap items-center gap-x-4 gap-y-2">
            <p id="askhelp" className="font-body text-body-md text-on-navy shadow-text">{T.askHelp}</p>
            {inLang.length > 0 && (
              <div className="flex items-center gap-2">
                <label htmlFor="saved" className="font-label text-label-sm text-on-navy shadow-text">{T.savedLabel}</label>
                <select id="saved" value="" onChange={(e) => { const i = items.find((x) => x.q === e.target.value); if (i) onPick(i); }}
                  className="min-h-[44px] max-w-[240px] rounded-input border border-on-navy/30 bg-navy-deep text-on-navy font-body text-label-lg px-3 py-1.5 focus:ring-4 focus:ring-amber focus:border-on-navy/30">
                  <option value="">{T.savedPh}</option>
                  {inLang.map((i) => <option key={i.q} value={i.q} lang={choice}>{i.label || i.q}</option>)}
                </select>
              </div>
            )}
          </div>
        </div>

        {/* two example cards, bottom right (desktop only) */}
        <div className="hidden lg:flex lg:col-span-4 flex-col gap-3 items-end">
          {examples.slice(0, 2).map((i) => (
            <button key={i.q} type="button" onClick={() => onPick(i)}
              className="w-full max-w-xs text-left bg-light-surface text-light-on-surface rounded-card shadow-xl p-4 flex flex-col gap-1.5 hover:shadow-2xl transition-shadow duration-state-change ring-focus cursor-pointer">
              <span className="font-title text-title-md">{i.label}</span>
              <span className="font-label text-label-lg text-warm-red-hover">{T.heroCardsTitle} →</span>
            </button>
          ))}
        </div>
      </div>

      {/* white curve into the next section */}
      <div className="relative w-full overflow-hidden leading-none" aria-hidden="true">
        <svg viewBox="0 0 1440 64" fill="none" className="w-full h-8 md:h-16 block" preserveAspectRatio="none"><path d="M0 32C360 72 1080 -8 1440 32V64H0V32Z" fill="#FFFFFF" /></svg>
      </div>
    </section>
  );
}
