import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Content-Security-Policy only in the production build (the dev server needs inline scripts for hot reload).
// The page loads only its own files: no third-party scripts, fonts or trackers.
const csp = {
  name: "csp",
  apply: "build",
  transformIndexHtml: () => [{
    tag: "meta",
    attrs: {
      "http-equiv": "Content-Security-Policy",
      content: "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'" + (process.env.VITE_API_BASE ? " " + new URL(process.env.VITE_API_BASE).origin : "") + "; object-src 'none'; base-uri 'none'; form-action 'none'",
    },
    injectTo: "head-prepend",
  }],
};

// base "./" so the built folder works from any sub-path (GitHub Pages, Netlify, a folder on a server)
// in `npm run dev` the page asks /api/* of the Python server (python ../server/app.py, port 8000)
export default defineConfig({ base: "./", plugins: [react(), csp], build: { sourcemap: false }, server: { proxy: { "/api": "http://127.0.0.1:8000" } } });
