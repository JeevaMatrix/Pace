import { BrainCircuit } from "lucide-react";
import Card from "../ui/Card";

// top.Reasoning is a LIST of short reason strings (added by
// recommendation/reasoning_engine.py), not a single sentence — render
// as a bullet list instead of one paragraph.
export default function ReasoningCard({ team }) {
  const entries = Object.entries(team || {});

  return (
    <Card title="Recommendation reasoning" icon={<BrainCircuit size={16} className="text-paper-mid" />}>
      {entries.length === 0 ? (
        <p className="text-[13px] text-paper-dim">No reasoning available yet.</p>
      ) : (
        <div className="space-y-4">
          {entries.map(([task, result]) => {
            const reasons = result?.recommended?.Reasoning || [];
            return (
              <div key={task}>
                <div className="text-[12.5px] font-semibold text-paper-hi mb-1.5">{task}</div>
                {reasons.length > 0 ? (
                  <ul className="space-y-1">
                    {reasons.map((r, i) => (
                      <li key={i} className="text-[12.5px] text-paper-mid leading-relaxed">
                        · {r}
                      </li>
                    ))}
                  </ul>
                ) : (
                  <p className="text-[12.5px] text-paper-mid leading-relaxed">
                    Matched on skill overlap and current workload.
                  </p>
                )}
              </div>
            );
          })}
        </div>
      )}
    </Card>
  );
}
