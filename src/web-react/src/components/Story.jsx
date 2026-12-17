import Icon from "./Icon.jsx";

export default function Story({ T, count }) {
  const stats = [[count.toLocaleString("en-IN") + "+", T.stat[0]], ["12", T.stat[1]], ["89%", T.stat[2]]];
  return (
    <section className="relative bg-light-surface text-light-on-surface py-12 md:py-20 overflow-hidden" aria-labelledby="storyH">
      <p aria-hidden="true" className="pointer-events-none select-none font-headline text-[64px] sm:text-[110px] lg:text-[150px] leading-none uppercase text-light-surface-variant tracking-widest text-center mb-4">SCHEMES</p>
      <div className="relative max-w-7xl mx-auto px-4 md:px-6 -mt-8 md:-mt-16 grid grid-cols-1 lg:grid-cols-12 gap-8 lg:gap-12 items-center">
        <div className="lg:col-span-5 relative pb-6 md:pb-10 lg:pr-8" aria-hidden="true">
          <div className="w-full h-40 md:h-72 rounded-card bg-teal-accent shadow-lg" />
          <div className="relative -mt-24 md:-mt-48 mx-4 md:ml-12 bg-light-surface rounded-card shadow-2xl p-4 md:p-6 border border-light-outline-variant flex flex-col gap-4">
            <div className="w-14 h-14 md:w-16 md:h-16 rounded-card bg-gradient-to-br from-amber to-warm-red text-on-amber inline-flex items-center justify-center"><Icon name="lang" size={32} /></div>
            <p className="font-title text-title-lg text-navy">{T.overlay}</p>
          </div>
        </div>
        <div className="lg:col-span-7 flex flex-col gap-4 md:gap-5">
          <span className="w-12 h-12 rounded-full bg-light-primary-container text-navy inline-flex items-center justify-center"><Icon name="heart" size={24} /></span>
          <p className="font-label text-label-sm uppercase tracking-widest text-royal-blue">{T.storyEyebrow}</p>
          <h2 id="storyH" className="font-headline text-headline-lg-mobile md:text-headline-lg uppercase text-navy text-balance">{T.storyTitle}</h2>
          <p className="font-body text-body-lg text-light-on-surface-variant max-w-prose text-pretty">{T.storyBody}</p>
          <div><a href="#evidence" className="inline-flex items-center min-h-[44px] font-label text-label-lg text-warm-red-hover hover:text-navy underline underline-offset-4 ring-focus">{T.readMore} →</a></div>
          <dl className="grid grid-cols-3 gap-4 md:gap-6 pt-6 border-t border-light-outline-variant">
            {stats.map(([n, l], i) => (
              <div key={l} className={i < 2 ? "pr-3 md:pr-4 border-r border-light-outline-variant" : ""}>
                <dt className="sr-only">{l}</dt>
                <dd className="font-headline text-headline-md md:text-headline-lg text-navy tabular-nums" aria-hidden="true">{n}</dd>
                <dd className="font-body text-label-sm md:text-body-md text-light-on-surface-variant mt-1">{l}</dd>
              </div>
            ))}
          </dl>
        </div>
      </div>
    </section>
  );
}
