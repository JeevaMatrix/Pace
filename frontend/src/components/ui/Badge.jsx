const TONES = {
  amber: "bg-gate-soft text-gate-hi",
  teal: "bg-verified-soft text-verified",
  red: "bg-signal-redsoft text-signal-red",
  violet: "bg-signal-violetsoft text-signal-violet",
  neutral: "bg-ink-700 text-paper-mid",
};

export default function Badge({ tone = "neutral", children, className = "" }) {
  return (
    <span
      className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-[11px] font-semibold ${TONES[tone] || TONES.neutral} ${className}`}
    >
      {children}
    </span>
  );
}
