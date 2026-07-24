import { useEffect, useState } from "react";
import { ShieldCheck, Check, ArrowRight } from "lucide-react";

// The hero's signature element. It doesn't illustrate the product —
// it performs the product's one non-negotiable rule: a drafted ticket
// sits amber ("gate") until a person acts on it, then turns teal
// ("verified") and lands in the real tracker. Same two accent colors
// the actual dashboard uses for the same two states (see Sidebar.jsx,
// tailwind.config.js) — this is not a new palette, it's the existing
// one doing its job on the marketing page too.

const TICKETS = [
  {
    id: "PACE-014",
    title: "Fix token refresh bug",
    owner: "Aria K.",
    sprint: "Fits current sprint",
    tracker: "Jira",
  },
  {
    id: "PACE-021",
    title: "Add retry to transcript job",
    owner: "Owner suggested → Dev R.",
    sprint: "Pushed to next sprint",
    tracker: "Plane",
  },
  {
    id: "PACE-027",
    title: "Draft owner-workload scoring",
    owner: "Owner suggested → Mira S.",
    sprint: "Fits current sprint",
    tracker: "Jira",
  },
];

export default function ApprovalGateCard() {
  const [index, setIndex] = useState(0);
  const [approved, setApproved] = useState(false);
  const [reduced, setReduced] = useState(false);

  useEffect(() => {
    const mq = window.matchMedia("(prefers-reduced-motion: reduce)");
    setReduced(mq.matches);
  }, []);

  useEffect(() => {
    if (reduced) return undefined;

    const toApprove = setTimeout(() => setApproved(true), 2000);
    const toNext = setTimeout(() => {
      setApproved(false);
      setIndex((i) => (i + 1) % TICKETS.length);
    }, 3600);

    return () => {
      clearTimeout(toApprove);
      clearTimeout(toNext);
    };
  }, [index, reduced]);

  const ticket = TICKETS[index];
  const state = reduced ? "approved" : approved ? "approved" : "pending";

  return (
    <div
      className={`w-full max-w-[380px] rounded-xl2 border bg-ink-850 shadow-premium overflow-hidden transition-colors duration-500 ${
        state === "approved" ? "border-verified/40" : "border-gate/40"
      }`}
    >
      {/* State strip */}
      <div
        className={`h-[3px] w-full transition-colors duration-500 ${
          state === "approved" ? "bg-verified" : "bg-gate"
        }`}
      />

      <div className="p-5">
        <div className="flex items-center justify-between">
          <span className="font-mono text-[11.5px] text-paper-dim tracking-wide">
            {ticket.id}
          </span>
          <span
            className={`flex items-center gap-1.5 text-[10.5px] font-semibold uppercase tracking-[0.08em] px-2 py-1 rounded-full transition-colors duration-500 ${
              state === "approved"
                ? "bg-verified-soft text-verified"
                : "bg-gate-soft text-gate"
            }`}
          >
            <span
              className={`w-1.5 h-1.5 rounded-full ${
                state === "approved" ? "bg-verified" : "bg-gate motion-safe:animate-pulseGate"
              }`}
            />
            {state === "approved" ? "Approved" : "Awaiting approval"}
          </span>
        </div>

        <h4 className="font-display text-[16px] font-semibold text-paper-hi mt-3">
          {ticket.title}
        </h4>

        <dl className="mt-3.5 space-y-1.5 text-[12.5px]">
          <div className="flex items-center justify-between">
            <dt className="text-paper-dim">Owner</dt>
            <dd className="text-paper-mid font-medium">{ticket.owner}</dd>
          </div>
          <div className="flex items-center justify-between">
            <dt className="text-paper-dim">Sprint fit</dt>
            <dd className="text-paper-mid font-medium">{ticket.sprint}</dd>
          </div>
        </dl>

        <div className="hairline-gradient my-4" />

        {state === "approved" ? (
          <div className="flex items-center gap-2 text-[12.5px] font-semibold text-verified">
            <Check size={15} />
            Created in {ticket.tracker}
          </div>
        ) : (
          <div className="flex items-center gap-2 text-[12.5px] font-semibold text-gate">
            <ShieldCheck size={15} />
            Waiting on a person to click Approve
          </div>
        )}
      </div>

      <div className="px-5 py-3 bg-ink-900 border-t border-ink-line flex items-center justify-between">
        <span className="text-[11px] text-paper-dim">
          Nothing reaches {ticket.tracker} on its own
        </span>
        <ArrowRight size={13} className="text-paper-dim" />
      </div>
    </div>
  );
}