import { useRef, useState } from "react";
import Icon from "./Icon.jsx";

const TABS = [["pipeline", "tree"], ["calls", "hub"], ["results", "chart"], ["honest", "shield"], ["data", "database"]];
const card = "rounded-card border border-on-navy/20 bg-royal-blue/30";

export default function Evidence({ T, count, saved }) {
  const [tab, setTab] = useState("pipeline");
  const refs = useRef({});
  // arrow keys move between tabs (WAI-ARIA tabs pattern)
  const onKey = (e) => {
    const i = TABS.findIndex(([k]) => k === tab);
    const n = e.key === "ArrowRight" ? (i + 1) % TABS.length : e.key === "ArrowLeft" ? (i + TABS.length - 1) % TABS.length : e.key === "Home" ? 0 : e.key === "End" ? TABS.length - 1 : -1;
    if (n < 0) return;
    e.preventDefault(); setTab(TABS[n][0]); refs.current[TABS[n][0]]?.focus();
  };
  const Table = ({ head, rows, right = true }) => (
    <div className={card + " overflow-x-auto bg-royal-blue/25"}>
      <table className="w-full text-left border-collapse">
        <thead><tr className="border-b border-on-navy/25 bg-royal-blue/40">
          {head.map((h, i) => <th key={h} scope="col" className={"px-4 md:px-5 py-3.5 font-label text-label-sm uppercase tracking-wider text-amber " + (right && i > 0 ? "text-right" : "")}>{h}</th>)}
        </tr></thead>
        <tbody className="divide-y divide-on-navy/15">
          {rows.map((row, ri) => (
            <tr key={ri} className={ri % 2 ? "bg-on-navy/10" : "bg-on-navy/5"}>
              {row.map((c, i) => <td key={i} className={i === 0 ? "px-4 md:px-5 py-4 font-body text-body-md" : "px-4 md:px-5 py-4 font-mono text-mono-sm tabular-nums " + (right ? "text-right" : "font-body")}>{c}</td>)}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
  return (
    <section id="evidence" aria-labelledby="evH" className="bg-navy text-on-navy pb-14 md:pb-20">
      <div className="w-full overflow-hidden leading-none" aria-hidden="true">
        <svg viewBox="0 0 1440 64" fill="none" className="w-full h-8 md:h-16 block" preserveAspectRatio="none"><path d="M0 0H1440V32C1080 72 360 -8 0 32V0Z" fill="#ECF9FF" /></svg>
      </div>
      <div className="max-w-7xl mx-auto px-4 md:px-6 pt-6 md:pt-8 flex flex-col gap-6 md:gap-8">
        <div>
          <p className="font-label text-label-sm uppercase tracking-widest text-amber mb-1">{T.evEyebrow}</p>
          <h2 id="evH" className="font-headline text-headline-lg-mobile md:text-headline-lg uppercase">{T.evTitle}</h2>
          <p className="font-body text-body-md md:text-body-lg text-light-primary-container max-w-prose mt-2">{T.aboutLead}</p>
        </div>

        <div role="tablist" aria-label={T.evTitle} onKeyDown={onKey} className="flex flex-wrap items-end gap-4 md:gap-8">
          {TABS.map(([k, ic]) => {
            const on = tab === k;
            return (
              <button key={k} ref={(el) => (refs.current[k] = el)} role="tab" id={"t-" + k} type="button" aria-selected={on} aria-controls="evpanel" tabIndex={on ? 0 : -1} onClick={() => setTab(k)}
                className="flex flex-col items-center gap-2 rounded-card p-1 ring-focus cursor-pointer">
                <span className={"px-3 py-1 rounded-card font-label text-label-sm " + (on ? "bg-light-surface text-navy" : "text-light-primary-container")}>{T.evTabs[k]}</span>
                <span className={"w-14 h-14 rounded-full inline-flex items-center justify-center " + (on ? "bg-light-surface text-warm-red shadow-lg" : "border border-on-navy/40 bg-royal-blue/40 text-on-navy")}><Icon name={ic} size={24} /></span>
              </button>
            );
          })}
        </div>

        <div id="evpanel" role="tabpanel" aria-labelledby={"t-" + tab} tabIndex={0} className="focus-visible:outline-none">
          {tab === "pipeline" && (
            <ol className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {T.pipe.map(([n, h, d]) => (
                <li key={n} className={card + " p-5 flex flex-col gap-2"}>
                  <span className="font-mono text-mono-sm text-amber">{T.step} {n}</span>
                  <h3 className="font-title text-title-md">{h}</h3>
                  <p className="font-body text-body-md text-light-primary-container">{d}</p>
                </li>
              ))}
            </ol>
          )}
          {tab === "calls" && (
            <div className="flex flex-col gap-4">
              <Table head={T.callsHead} rows={T.calls} right={false} />
              <p className={card + " p-5 font-body text-body-md text-light-primary-container"}>{T.callsNote}</p>
            </div>
          )}
          {tab === "results" && (
            <div className="flex flex-col gap-4">
              <Table head={T.resHead} rows={T.res} />
              <p className="font-mono text-mono-sm text-light-primary-container">{count.toLocaleString("en-IN")} schemes · {saved} {T.savedQs}</p>
            </div>
          )}
          {tab === "honest" && (
            <div className={card + " p-5 md:p-6"}>
              <h3 className="font-title text-title-lg mb-3">{T.honestTitle}</h3>
              <ul className="flex flex-col gap-3 list-disc pl-5 font-body text-body-md text-light-primary-container">{T.honest.map((h) => <li key={h}>{h}</li>)}</ul>
            </div>
          )}
          {tab === "data" && (
            <div className={card + " p-5 md:p-6"}>
              <h3 className="font-title text-title-lg mb-2">{T.dataTitle}</h3>
              <p className="font-body text-body-md text-light-primary-container">{T.data}</p>
            </div>
          )}
        </div>
      </div>
    </section>
  );
}
