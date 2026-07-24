import { Mic, Sparkles, ListChecks, Users2, ShieldCheck, ArrowRight } from "lucide-react";

const STAGES = [
  { label: "Transcribe", icon: Mic },
  { label: "Summarize", icon: Sparkles },
  { label: "Extract tasks", icon: ListChecks },
  { label: "Recommend team", icon: Users2 },
  { label: "Human approval", icon: ShieldCheck, gate: true },
];

export default function AuthSidePanel() {
  return (
    <div className="hidden lg:flex flex-col justify-between w-[46%] bg-ink-900 border-r border-ink-line px-14 py-14 relative overflow-hidden">
      <div
        className="absolute inset-0 opacity-[0.05]"
        style={{
          backgroundImage:
            "linear-gradient(#22304A 1px, transparent 1px), linear-gradient(90deg, #22304A 1px, transparent 1px)",
          backgroundSize: "34px 34px",
        }}
      />

      <div className="relative">
        <div className="flex items-center gap-2.5">
          <div className="w-9 h-9 rounded-lg bg-gate-soft border border-gate/30 flex items-center justify-center">
            <ShieldCheck size={18} className="text-gate" />
          </div>
          <span className="font-display font-semibold text-[16px] text-paper-hi">
            PACE
          </span>
        </div>

        <h1 className="font-display text-[34px] leading-[1.15] font-semibold text-paper-hi mt-12 max-w-md">
          Every ticket earns its way to Jira.
        </h1>
        <p className="text-[14.5px] text-paper-mid mt-4 max-w-sm leading-relaxed">
          PACE listens to the meeting, drafts the tickets, and stops at a
          gate that only a person can open. Nothing gets written to your
          project tools without that sign-off.
        </p>
      </div>

      <div className="relative">
        <div className="eyebrow mb-4">The pipeline</div>
        <div className="space-y-0">
          {STAGES.map(({ label, icon: Icon, gate }, i) => (
            <div key={label} className="flex items-start gap-3.5">
              <div className="flex flex-col items-center">
                <div
                  className={`w-8 h-8 rounded-full flex items-center justify-center border ${
                    gate
                      ? "bg-gate-soft border-gate text-gate shadow-gate"
                      : "bg-ink-800 border-ink-line text-paper-mid"
                  }`}
                >
                  <Icon size={14} />
                </div>
                {i < STAGES.length - 1 && (
                  <div className="w-px h-8 bg-ink-line" />
                )}
              </div>
              <div className={`pt-1.5 pb-6 text-[13px] ${gate ? "text-gate-hi font-semibold" : "text-paper-mid"}`}>
                {label}
                {gate && (
                  <div className="text-[11.5px] text-paper-dim font-normal mt-0.5 flex items-center gap-1">
                    Nothing passes without a click <ArrowRight size={11} />
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
