import { Mic, Sparkles, ListChecks, Users2, ShieldCheck } from "lucide-react";

const STEPS = [
  ["Whisper", Mic],
  ["Summary", Sparkles],
  ["Tasks", ListChecks],
  ["Team AI", Users2],
  ["Approval gate", ShieldCheck],
];

export default function ProcessingTimeline() {
  return (
    <div className="panel p-5 flex items-center justify-between overflow-x-auto gap-2">
      {STEPS.map(([label, Icon], i) => {
        const gate = label === "Approval gate";
        return (
          <div key={label} className="flex items-center gap-2 shrink-0">
            <div className="flex items-center gap-2.5">
              <div
                className={`w-9 h-9 rounded-full flex items-center justify-center border ${
                  gate
                    ? "bg-gate-soft border-gate text-gate"
                    : "bg-verified-soft border-verified/30 text-verified"
                }`}
              >
                <Icon size={16} />
              </div>
              <div>
                <div className="text-[12.5px] font-semibold text-paper-hi">
                  {label}
                </div>
                <div className="text-[11px] text-paper-dim">
                  {gate ? "Waiting on you" : "Completed"}
                </div>
              </div>
            </div>
            {i < STEPS.length - 1 && (
              <div className="w-10 h-px bg-ink-line mx-2" />
            )}
          </div>
        );
      })}
    </div>
  );
}
