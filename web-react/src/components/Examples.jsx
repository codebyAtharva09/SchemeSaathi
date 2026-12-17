import Icon from "./Icon.jsx";

// one tile per saved example; colours and icons follow the Stitch design
const TILES = [
  ["from-royal-blue to-navy", "users"], ["from-teal-accent to-navy", "leaf"], ["from-purple-accent to-navy", "heart"],
  ["from-orange-accent to-navy-deep", "home"], ["from-royal-blue to-navy-deep", "rupee"], ["from-teal-accent to-navy-deep", "pin"],
];
export default function Examples({ T, items, onPick }) {
  const ex = items.filter((i) => i.src === "example");
  return (
    <section id="examples" aria-labelledby="exH" className="relative bg-light-surface-variant py-12 md:py-16 overflow-hidden">
      <div className="max-w-7xl mx-auto px-4 md:px-6 flex flex-col gap-6 md:gap-8">
        <div className="relative flex items-end justify-between gap-4">
          <div>
            <p className="font-label text-label-sm uppercase tracking-widest text-royal-blue mb-1">{T.exEyebrow}</p>
            <h2 id="exH" className="font-headline text-headline-lg-mobile md:text-headline-lg uppercase text-navy">{T.exTitle}</h2>
          </div>
          <p aria-hidden="true" className="hidden sm:block pointer-events-none select-none font-headline text-[72px] md:text-[96px] leading-none uppercase text-light-outline-variant/60">ASK</p>
        </div>
        <ul className="grid grid-cols-2 lg:grid-cols-3 xl:grid-cols-6 gap-3 md:gap-4">
          {ex.map((i, n) => {
            const [g, ic] = TILES[n % TILES.length];
            return (
              <li key={i.q} className="flex">
                <button type="button" onClick={() => onPick(i)}
                  className={"w-full bg-gradient-to-b text-on-navy rounded-card p-5 md:p-6 min-h-[160px] md:min-h-[220px] flex flex-col justify-between text-left shadow-md hover:shadow-xl transition-shadow duration-state-change ring-focus cursor-pointer " + g}>
                  <span className="w-12 h-12 rounded-full bg-light-surface/20 inline-flex items-center justify-center"><Icon name={ic} size={24} /></span>
                  <span className="flex flex-col gap-2">
                    <span className="font-body text-body-md font-semibold break-words">{i.label}</span>
                    <span className="font-label text-label-lg text-amber">{T.askThis} →</span>
                  </span>
                </button>
              </li>
            );
          })}
        </ul>
      </div>
    </section>
  );
}
