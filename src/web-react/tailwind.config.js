import forms from "@tailwindcss/forms";

// Design tokens come from the Stitch export (scheme_saathi_design_system.md).
/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        "royal-blue": "#0B5EA8", "on-royal-blue": "#FFFFFF",
        navy: "#060640", "on-navy": "#FFFFFF",
        "navy-deep": "#04042E", "on-navy-deep": "#FFFFFF",
        "warm-red": "#C81E4E", "warm-red-hover": "#A6163F",
        amber: "#F5A800", "on-amber": "#111116",
        "qualify-green": "#166534", "qualify-green-bg": "#DCFCE7",
        "caution-red": "#991B1B", "caution-red-bg": "#FEE2E2",
        "teal-accent": "#0F766E", "purple-accent": "#4338CA", "orange-accent": "#C2410C",
        "light-primary-container": "#D6EEFF",
        "light-surface": "#FFFFFF", "light-on-surface": "#060640",
        "light-surface-variant": "#ECF9FF", "light-on-surface-variant": "#333333",
        "light-outline": "#64748B", "light-outline-variant": "#CBD5E1",
      },
      borderRadius: { card: "4px", button: "6px", input: "6px" },
      fontFamily: {
        display: ['"Libre Baskerville"', '"Noto Sans Devanagari"', "Georgia", "serif"],
        headline: ['"Libre Baskerville"', '"Noto Sans Devanagari"', "Georgia", "serif"],
        title: ['"Libre Baskerville"', '"Noto Sans Devanagari"', "Georgia", "serif"],
        body: ['"Noto Sans"', '"Noto Sans Devanagari"', "system-ui", "sans-serif"],
        label: ['"Noto Sans"', '"Noto Sans Devanagari"', "system-ui", "sans-serif"],
        mono: ['"Spline Sans Mono"', "ui-monospace", "monospace"],
      },
      fontSize: {
        "display-lg": ["56px", { lineHeight: "64px", letterSpacing: "-0.5px", fontWeight: "700" }],
        "display-lg-mobile": ["32px", { lineHeight: "40px", letterSpacing: "-0.25px", fontWeight: "700" }],
        "headline-lg": ["36px", { lineHeight: "44px", letterSpacing: "0.5px", fontWeight: "700" }],
        "headline-lg-mobile": ["26px", { lineHeight: "34px", letterSpacing: "0.25px", fontWeight: "700" }],
        "headline-md": ["24px", { lineHeight: "32px", letterSpacing: "0px", fontWeight: "700" }],
        "title-lg": ["20px", { lineHeight: "28px", letterSpacing: "0px", fontWeight: "700" }],
        "title-md": ["18px", { lineHeight: "26px", letterSpacing: "0px", fontWeight: "600" }],
        "body-lg": ["17px", { lineHeight: "27px", letterSpacing: "0px", fontWeight: "400" }],
        "body-md": ["15px", { lineHeight: "23px", letterSpacing: "0px", fontWeight: "400" }],
        "label-lg": ["14px", { lineHeight: "20px", letterSpacing: "0.3px", fontWeight: "700" }],
        "label-sm": ["12px", { lineHeight: "16px", letterSpacing: "0.8px", fontWeight: "700" }],
        "mono-sm": ["12px", { lineHeight: "16px", letterSpacing: "0px", fontWeight: "500" }],
      },
      transitionDuration: { "state-change": "150ms", "surface-enter": "220ms" },
    },
  },
  plugins: [forms],
};
