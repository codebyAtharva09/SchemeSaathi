import Icon from "./Icon.jsx";
import { LANGUAGES } from "../languages.js";
import { hasUI } from "../i18n.js";

// only languages whose page text really changes are offered
const MENU = LANGUAGES.filter((l) => hasUI(l.code));

const LINKS = [["home", "#top"], ["find", "#results"], ["examples", "#examples"], ["how", "#evidence"], ["contact", "#team"]];

export default function Header({ T, choice, setChoice, active }) {
  return (
    <>
      <a className="sr-only focus:not-sr-only focus:fixed focus:left-2 focus:top-2 focus:z-50 focus:bg-amber focus:text-on-amber focus:px-4 focus:py-2 focus:rounded-button font-label text-label-lg" href="#main">{T.skip}</a>

      {/* 1. top information bar: prototype notice + language switch */}
      <div className="bg-light-surface text-navy border-b border-light-outline-variant">
        <div className="max-w-7xl mx-auto px-4 md:px-6 py-1.5 flex items-center justify-between gap-3">
          <p className="font-body text-[13px] leading-5 font-normal tracking-normal text-navy">{T.topNote}</p>
          <div className="flex items-center gap-2 shrink-0">
            <label htmlFor="langsel" className="sr-only">{T.langLabel}</label>
            <select id="langsel" value={choice} onChange={(e) => setChoice(e.target.value)}
              className="min-h-[36px] max-w-[190px] rounded-input border border-light-outline-variant bg-light-surface text-navy font-body text-[13px] font-semibold py-1 pl-2 pr-8 focus:ring-4 focus:ring-amber focus:border-light-outline">
              {MENU.map((l) => <option key={l.code} value={l.code} lang={l.code}>{l.native}{l.native !== l.en ? " · " + l.en : ""}</option>)}
            </select>
          </div>
        </div>
      </div>

      {/* 2. sticky header + navigation (scrolls sideways on a phone) */}
      <header className="sticky top-0 z-40 bg-royal-blue text-on-royal-blue shadow-md">
        <div className="max-w-7xl mx-auto px-4 md:px-6 md:min-h-[72px] pt-2.5 md:pt-0 pb-1.5 md:pb-0 flex flex-col md:flex-row md:items-center md:justify-between gap-1 md:gap-6">
          <a href="#top" className="flex items-center gap-2.5 md:gap-3 rounded-button p-1 ring-focus w-fit" aria-label="Scheme Saathi, home">
            <span className="w-9 h-9 md:w-10 md:h-10 rounded-full bg-light-surface text-navy inline-flex items-center justify-center shrink-0"><Icon name="book" size={20} /></span>
            <span className="flex flex-col">
              <span className="font-label text-label-lg tracking-wider uppercase">SCHEME SAATHI</span>
              <span className="font-body text-label-sm text-light-primary-container">योजना साथी</span>
            </span>
          </a>
          <nav aria-label="Main" className="overflow-x-auto -mx-4 px-4 md:mx-0 md:px-0 border-t border-on-royal-blue/15 md:border-0">
            <ul className="flex items-center gap-5 md:gap-6">
              {LINKS.map(([k, href]) => (
                <li key={k} className="shrink-0">
                  <a href={href} aria-current={active === k ? "true" : undefined}
                    className={"min-h-[44px] inline-flex items-center font-label uppercase text-label-sm md:text-label-lg px-1 ring-focus " + (active === k ? "text-on-royal-blue border-b-2 border-light-surface" : "text-light-primary-container hover:text-on-royal-blue")}>
                    {T.nav[k]}
                  </a>
                </li>
              ))}
            </ul>
          </nav>
        </div>
      </header>
    </>
  );
}
