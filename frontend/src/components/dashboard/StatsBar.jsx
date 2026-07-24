import { CheckSquare, Users, Ticket, CalendarClock } from "lucide-react";

export default function StatsBar({ taskCount, teamCount, ticketCount }) {
  const stats = [
    { title: "Tasks", value: taskCount, sub: "Extracted", icon: CheckSquare, tone: "teal" },
    { title: "Team", value: teamCount, sub: "Recommended", icon: Users, tone: "violet" },
    { title: "Tickets", value: ticketCount, sub: "Ready for review", icon: Ticket, tone: "amber" },
    { title: "Sprint", value: "4W", sub: "Estimated", icon: CalendarClock, tone: "neutral" },
  ];
  const iconTone = {
    teal: "bg-verified-soft text-verified",
    violet: "bg-signal-violetsoft text-signal-violet",
    amber: "bg-gate-soft text-gate",
    neutral: "bg-ink-700 text-paper-mid",
  };

  return (
    <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
      {stats.map((s) => (
        <div key={s.title} className="panel p-5">
          <div className="flex items-center gap-3">
            <div className={`w-9 h-9 rounded-lg flex items-center justify-center ${iconTone[s.tone]}`}>
              <s.icon size={17} />
            </div>
            <div>
              <div className="text-[13px] font-semibold text-paper-hi">{s.title}</div>
              <div className="text-[11px] text-paper-dim">{s.sub}</div>
            </div>
          </div>
          <div className="font-display text-[28px] font-semibold text-paper-hi mt-4">
            {s.value}
          </div>
        </div>
      ))}
    </div>
  );
}
