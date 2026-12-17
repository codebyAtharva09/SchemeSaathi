import { questionLanguage, languageName, sameLanguage } from "../detect.js";

// "Kannada → English": the question's language and the language the scheme text is written in.
export default function LangFlow({ T, item, schemeLang }) {
  const q = questionLanguage(item);
  const s = languageName(schemeLang || "en");
  const same = sameLanguage(q, s);
  return (
    <span title={`${T.flowQ}: ${q} · ${T.flowS}: ${s}`}>
      {same ? s : <>{q || "?"} <span aria-hidden="true">→</span><span className="sr-only"> to </span> {s}</>}
    </span>
  );
}
