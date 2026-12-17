import Icon from "./Icon.jsx";

const LINKS = [["home", "#top"], ["find", "#results"], ["examples", "#examples"], ["how", "#evidence"], ["contact", "#team"]];

export default function Header({ T, lang, setLang, active }) {
  return (
    <>
      <a className="sr-only focus:not-sr-only focus:fixed focus:left-2 focus:top-2 focus:z-50 focus:bg-amber focus:text-on-amber focus:px-4 focus:py-2 focus:rounded-button font-label text-label-lg" href="#main">{T.skip}</a>

      {/* 1. top information bar: prototype notice + language switch */}
      <div className="bg-light-surface text-navy border-b border-light-outline-variant">
        <div className="max-w-7xl mx-auto px-4 md:px-6 py-1.5 flex items-center justify-between gap-3">
          <p className="font-body text-[13px] leading-5 font-normal tracking-normal text-navy">{T.topNote}</p>
          <div className="flex items-center gap-1 shrink-0" role="group" aria-label="Language">
            {[["en", "English"], ["hi", "हिन्दी"]].map(([code, label], i) => (
              <span key={code} className="flex items-center gap-1">
                {i > 0 && <span className="text-light-outline" aria-hidden="true">|</span>}
                <button type="button" lang={code} aria-pressed={lang === code} onClick={() => setLang(code)}
                  className={"font-label text-[13px] font-semibold tracking-normal px-2 py-1 rounded-button ring-focus cursor-pointer " + (lang === code ? "text-navy underline underline-offset-4" : "text-light-on-surface-variant hover:text-navy")}>
                  {label}
                </button>
              </span>
            ))}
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
