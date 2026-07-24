/** @type {import('tailwindcss').Config} */
// Every color below is a function reading a CSS custom property (defined
// for both the dark default and the `.light` override in index.css),
// using Tailwind's opacityValue pattern — this is what lets every
// existing `bg-ink-850`, `text-paper-mid`, `border-ink-line/40`, etc.
// class across the whole app automatically repaint for light mode
// without editing a single component file.
function themedColor(varName, defaultAlpha = 1) {
  return ({ opacityValue }) =>
    `rgba(var(${varName}), ${opacityValue ?? defaultAlpha})`;
}

module.exports = {
  content: ["./src/**/*.{js,jsx,ts,tsx}", "./public/index.html"],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        ink: {
          950: themedColor("--ink-950-rgb"),
          900: themedColor("--ink-900-rgb"),
          850: themedColor("--ink-850-rgb"),
          800: themedColor("--ink-800-rgb"),
          700: themedColor("--ink-700-rgb"),
          600: themedColor("--ink-600-rgb"),
          line: themedColor("--ink-line-rgb"),
          linesoft: themedColor("--ink-linesoft-rgb"),
        },
        gate: {
          DEFAULT: themedColor("--gate-rgb"),
          soft: themedColor("--gate-rgb", 0.14),
          hi: themedColor("--gate-hi-rgb"),
        },
        verified: {
          DEFAULT: themedColor("--verified-rgb"),
          soft: themedColor("--verified-rgb", 0.14),
        },
        signal: {
          red: themedColor("--signal-red-rgb"),
          redsoft: themedColor("--signal-red-rgb", 0.14),
          violet: themedColor("--signal-violet-rgb"),
          violetsoft: themedColor("--signal-violet-rgb", 0.14),
        },
        paper: {
          hi: themedColor("--paper-hi-rgb"),
          mid: themedColor("--paper-mid-rgb"),
          dim: themedColor("--paper-dim-rgb"),
        },
      },
      fontFamily: {
        display: ["'Space Grotesk'", "sans-serif"],
        body: ["'Inter'", "sans-serif"],
        mono: ["'IBM Plex Mono'", "monospace"],
      },
      boxShadow: {
        panel: "var(--shadow-panel)",
        gate: "var(--shadow-gate)",
        premium: "var(--shadow-premium)",
      },
      borderRadius: {
        xl2: "14px",
      },
      keyframes: {
        pulseGate: {
          "0%, 100%": { opacity: 1 },
          "50%": { opacity: 0.55 },
        },
        rise: {
          "0%": { opacity: 0, transform: "translateY(6px)" },
          "100%": { opacity: 1, transform: "translateY(0)" },
        },
      },
      animation: {
        pulseGate: "pulseGate 1.8s ease-in-out infinite",
        rise: "rise 0.35s ease-out both",
      },
    },
  },
  plugins: [],
};
