import { Gauge } from "lucide-react";
import Card from "../ui/Card";

// team[task].confidence is top-level on the ranking_result object, not
// on the candidate — see TeamCard.jsx for the full real shape.
export default function ConfidenceTable({ team }) {
  const entries = Object.entries(team || {});

  return (
    <Card title="Confidence breakdown" icon={<Gauge size={16} className="text-paper-mid" />}>
      {entries.length === 0 ? (
        <p className="text-[13px] text-paper-dim">No data yet.</p>
      ) : (
        <div className="space-y-3.5">
          {entries.map(([task, result]) => {
            const c = result?.confidence ?? 0;
            return (
              <div key={task}>
                <div className="flex items-center justify-between text-[12.5px] mb-1.5">
                  <span className="text-paper-mid truncate max-w-[70%]">{task}</span>
                  <span className="font-mono text-paper-hi">{c}%</span>
                </div>
                <div className="h-1.5 bg-ink-700 rounded-full overflow-hidden">
                  <div
                    className={`h-full rounded-full ${c >= 75 ? "bg-verified" : "bg-gate"}`}
                    style={{ width: `${c}%` }}
                  />
                </div>
              </div>
            );
          })}
        </div>
      )}
    </Card>
  );
}
