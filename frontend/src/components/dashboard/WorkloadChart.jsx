import { BarChart2 } from "lucide-react";
import Card from "../ui/Card";

const COLORS = [
  "#2DD4BF", "#8B7CF6", "#F5A623", "#F4574B",
  "#60A5FA", "#34D399", "#F472B6", "#FB923C",
];

export default function WorkloadChart({ team }) {
  const counts = {};
  Object.values(team || {}).forEach((result) => {
    const top = result?.recommended;
    if (top) counts[top.Employee] = (counts[top.Employee] || 0) + 1;
  });
  const max = Math.max(...Object.values(counts), 1);
  const entries = Object.entries(counts);

  return (
    <Card title="Workload distribution" icon={<BarChart2 size={16} className="text-paper-mid" />}>
      {entries.length === 0 ? (
        <p className="text-[13px] text-paper-dim">No assignments yet.</p>
      ) : (
        <div className="space-y-3.5">
          {entries.map(([name, count], i) => (
            <div key={name} className="flex items-center gap-3">
              <div className="w-28 shrink-0 text-[12.5px] text-paper-mid truncate">
                {name}
              </div>
              <div className="flex-1 h-2 bg-ink-700 rounded-full overflow-hidden">
                <div
                  className="h-full rounded-full"
                  style={{
                    width: `${(count / max) * 100}%`,
                    background: COLORS[i % COLORS.length],
                  }}
                />
              </div>
              <div className="w-6 text-right text-[12.5px] text-paper-dim">{count}</div>
            </div>
          ))}
        </div>
      )}
    </Card>
  );
}
