const VARIANTS = {
  primary:
    "bg-gate text-ink-950 hover:bg-gate-hi shadow-[0_0_0_1px_rgba(245,166,35,0.4)]",
  ghost:
    "bg-transparent text-paper-mid border border-ink-line hover:border-paper-mid hover:text-paper-hi",
  success: "bg-verified text-ink-950 hover:brightness-110",
  danger: "bg-signal-redsoft text-signal-red border border-signal-red/30 hover:bg-signal-red/20",
};

export default function Button({
  variant = "primary",
  className = "",
  children,
  ...props
}) {
  return (
    <button
      className={`inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-lg text-[13px] font-semibold transition disabled:opacity-40 disabled:cursor-not-allowed ${VARIANTS[variant]} ${className}`}
      {...props}
    >
      {children}
    </button>
  );
}
