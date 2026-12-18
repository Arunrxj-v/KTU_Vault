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
          selected: "#E5EDFC",
          info: "#EDF1FC",
        },
        canvas: "#F6F7FC",
        surface: "#F1F3FA",
        code: "#EDF0FA",
        tablehead: "#EFF2FA",
        ink: {
          DEFAULT: "#172033",
          body: "#303849",
          secondary: "#626C80",
          muted: "#7A8497",
        },
        line: {
          DEFAULT: "#DFE3EC",
          subtle: "#E8EBF2",
          strong: "#D5DAE6",
        },
        link: "#2453A5",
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
