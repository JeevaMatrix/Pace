import { Users } from "lucide-react";
import Card from "../ui/Card";
import Badge from "../ui/Badge";

// Real shape from backend/recommendation/recommendation_engine.py:
//   team[task] = { recommended: {Employee, Skills, FinalScore, Reasoning, ...},
//                   ranking: [...top 3 candidates], confidence: <number>, statistics: {...} }
// NOT an array — team[task] is one ranking_result object per task. The
// top candidate is .recommended, and "confidence" lives at the TOP
// level of that object, not on the candidate itself. Previous version
// assumed team[task] was an array (`recs[0].Confidence`), which meant
// this always rendered empty since arrays don't have a top-level
// "Confidence" property.
export default function TeamCard({ team }) {
  const entries = Object.entries(team || {});

  return (
    <Card
      title="Team recommendations"
      icon={<Users size={16} className="text-paper-mid" />}
      action={<Badge tone="violet">{entries.length} tasks</Badge>}
    >
      {entries.length === 0 ? (
        <p className="text-[13px] text-paper-dim">No recommendations yet.</p>
      ) : (
        <div className="space-y-4">
          {entries.map(([task, result]) => {
            const top = result?.recommended;
            if (!top) return null;
            return (
              <div
                key={task}
                className="rounded-xl2 border border-ink-line bg-ink-900/40 p-4"
              >
                <div className="text-[13.5px] font-semibold text-paper-hi">{task}</div>
                <div className="flex items-center justify-between mt-3">
                  <div className="flex items-center gap-2.5">
                    <div className="w-8 h-8 rounded-full bg-signal-violetsoft text-signal-violet flex items-center justify-center text-[11px] font-bold">
                      {top.Employee?.slice(0, 2).toUpperCase()}
                    </div>
                    <div>
                      <div className="text-[13px] font-medium text-paper-hi">
                        {top.Employee}
                      </div>
                      <div className="text-[11.5px] text-paper-dim">
                        {top.Skills || "Recommended"}
                      </div>
                    </div>
                  </div>
                  <Badge tone={(result.confidence ?? 0) >= 75 ? "teal" : "amber"}>
                    {result.confidence ?? 0}% confidence
                  </Badge>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </Card>
  );
}
