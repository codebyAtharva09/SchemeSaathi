import Icon from "./Icon.jsx";

const lnk = "font-body text-body-md text-light-primary-container hover:text-on-navy-deep rounded ring-focus w-fit";
export default function Footer({ T, onAsk }) {
  const submit = (e) => { e.preventDefault(); const v = new FormData(e.currentTarget).get("how"); if (String(v).trim()) { onAsk(String(v)); e.currentTarget.reset(); } };
  return (
    <footer id="team" className="bg-navy-deep text-on-navy-deep">
      <div className="max-w-7xl mx-auto px-4 md:px-6 py-10 md:py-14 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
        <div className="flex flex-col gap-3">
          <div className="flex items-center gap-2.5">
            <span className="w-9 h-9 rounded-full bg-light-surface text-navy inline-flex items-center justify-center"><Icon name="book" size={20} /></span>
            <span className="font-label text-label-lg uppercase tracking-wider">SCHEME SAATHI</span>
          </div>
          <p className="font-body text-body-md text-light-primary-container">{T.footAbout}</p>
          <p className="font-body text-label-sm text-amber">{T.trust1}</p>
        </div>
        <div className="flex flex-col gap-2.5">
          <h3 className="font-label text-label-lg uppercase tracking-wider mb-1">{T.footLinks}</h3>
          <a href="#top" className={lnk}>{T.nav.home}</a>
          <a href="#results" className={lnk}>{T.nav.find}</a>
          <a href="#examples" className={lnk}>{T.nav.examples}</a>
          <a href="#evidence" className={lnk}>{T.nav.how}</a>
        </div>
        <div className="flex flex-col gap-2.5">
          <h3 className="font-label text-label-lg uppercase tracking-wider mb-1">{T.footTeam}</h3>
          <p className="font-body text-body-md text-light-primary-container">Team Regnum Carya<br />BharatGen Embeddathon 2026<br />Techfest, IIT Bombay</p>
          <p className="font-body text-label-sm text-light-primary-container">{T.footCredit}</p>
        </div>
        <div className="flex flex-col gap-3">
          <h3 className="font-label text-label-lg uppercase tracking-wider">{T.footHow}</h3>
          <form onSubmit={submit} role="search" className="flex items-center bg-light-surface rounded-full p-1 pl-4 shadow-md">
            <label htmlFor="how" className="sr-only">{T.footPh}</label>
            <input id="how" name="how" type="search" autoComplete="off" placeholder={T.footPh} className="bare w-full bg-transparent p-0 text-body-md text-light-on-surface placeholder:text-light-on-surface-variant focus:ring-0" />
            <button type="submit" aria-label={T.findBtn} className="w-11 h-11 rounded-full bg-warm-red hover:bg-warm-red-hover text-on-navy inline-flex items-center justify-center shrink-0 ring-focus cursor-pointer"><Icon name="search" size={18} /></button>
          </form>
        </div>
      </div>
      <div className="bg-light-on-surface text-light-primary-container py-4 border-t border-on-navy/10">
        <div className="max-w-7xl mx-auto px-4 md:px-6 flex flex-col md:flex-row md:items-center md:justify-between gap-1">
          <p className="font-body text-label-sm">{T.topNote}</p>
          <p className="font-body text-label-sm">{T.credit}</p>
        </div>
      </div>
    </footer>
  );
}
