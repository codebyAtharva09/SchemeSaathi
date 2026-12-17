// Talks to the team's backend (server/app.py), which runs src/search.py. The browser never holds the API key.
// If the page is hosted without the server (static hosting), health() fails and the page shows saved results only.
// On GitHub Pages the server lives elsewhere (VITE_API_BASE, e.g. https://x.onrender.com/); locally it is the same origin.
const BASE = (import.meta.env.VITE_API_BASE || "").replace(/\/?$/, (m) => (import.meta.env.VITE_API_BASE ? "/" : ""));
export async function health() {
  try {
    const r = await fetch(BASE + "api/health", { cache: "no-store" });
    if (!r.ok) return null;
    const d = await r.json();
    return d && d.ok ? d : null;
  } catch { return null; }
}

// -> an item shaped like the entries of data.json, plus { mode, modelCall, stored }
export async function searchLive(q, state = "") {
  const r = await fetch(BASE + "api/search?" + new URLSearchParams({ q, state }), { cache: "no-store" });
  if (r.status === 429) throw new Error("rate");
  if (!r.ok) throw new Error("fail");
  return r.json();
}
