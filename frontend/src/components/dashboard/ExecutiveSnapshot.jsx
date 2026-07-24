import { TrendingUp } from "lucide-react";
import Card from "../ui/Card";

export default function ExecutiveSnapshot({ taskCount, teamCount, ticketCount, team }) {
  const entries = Object.entries(team);
  const avg = entries.length
    ? Math.round(entries.reduce((s, [, r]) => s + (r?.confidence || 0), 0) / entries.length)
    : 0;

  const items = [
    [taskCount, "Tasks extracted"],
    [teamCount, "Employees assigned"],
    [ticketCount, "Tickets drafted"],
    [`${avg}%`, "Average confidence"],
  ];

  return (
    <Card title="Executive summary" icon={<TrendingUp size={16} className="text-paper-mid" />}>
      <div className="grid grid-cols-2 gap-5">
        {items.map(([value, label]) => (
          <div key={label}>
            <div className="font-display text-[24px] font-semibold text-paper-hi">
              {value}
            </div>
            <div className="text-[11.5px] text-paper-dim mt-1">{label}</div>
          </div>
        ))}
      </div>
    </Card>
  );
}
