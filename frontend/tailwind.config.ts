import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: "class",
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}", "./lib/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        brand: {
          DEFAULT: "#0754B8",
          hover: "#06479D",
          active: "#063D8B",
          selected: "var(--brand-selected)",
          info: "var(--brand-info)",
        },
        canvas: "var(--canvas)",
        paper: "var(--paper)",
        surface: "var(--surface)",
        code: "var(--code)",
        tablehead: "var(--tablehead)",
        ink: {
          DEFAULT: "var(--ink)",
          body: "var(--ink-body)",
          secondary: "var(--ink-secondary)",
          muted: "var(--ink-muted)",
        },
        line: {
          DEFAULT: "var(--line)",
          subtle: "var(--line-subtle)",
          strong: "var(--line-strong)",
        },
        link: "var(--link)",
        warn: { bg: "#FFF2E7", text: "#A65D2D" },
        okay: { bg: "#EAF5EF", text: "#26734D" },
        bad: { bg: "#FDEDED", text: "#B43B3B" },
      },
      fontFamily: {
        sans: ["Inter", "Geist", "ui-sans-serif", "system-ui", "Arial", "sans-serif"],
        mono: ["JetBrains Mono", "Geist Mono", "ui-monospace", "SFMono-Regular", "monospace"],
      },
      boxShadow: {
        card: "0 1px 2px rgba(15,23,42,0.04)",
      },
      letterSpacing: {
        heading: "-0.025em",
      },
      borderRadius: {
        card: "10px",
      },
    },
  },
  plugins: [],
};
export default config;
