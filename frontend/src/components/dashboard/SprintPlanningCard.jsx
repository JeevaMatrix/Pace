import { CalendarClock, CheckCircle2, AlertTriangle } from "lucide-react";
import Card from "../ui/Card";
import Badge from "../ui/Badge";

// Real shape from backend/services/sprint_service.py:
//   { "<ticket title>": { recommended_sprint, decision, reasoning: [...] }, ... }
// Not a single flat plan — one entry per ticket. Previous version assumed
// a flat shape (sprint.capacity.remaining, sprint.risk.risk_level, etc.)
// that never existed on the real payload, same root confusion that broke
// planning/impact_engine.py and executive/executive_engine.py on the
// backend side.
export default function SprintPlanningCard({ sprint }) {
  const entries = Object.entries(sprint || {});
  if (entries.length === 0) return null;

  const pushedCount = entries.filter(([, p]) => p.decision === "Next Sprint").length;

  return (
    <Card
      title="Sprint planning"
      icon={<CalendarClock size={16} className="text-paper-mid" />}
      action={
        <Badge tone={pushedCount > 0 ? "amber" : "teal"}>
          {pushedCount > 0 ? `${pushedCount} pushed to next sprint` : "All fit current sprint"}
        </Badge>
      }
    >
      <div className="space-y-4">
        {entries.map(([title, plan]) => {
          const fits = plan.decision !== "Next Sprint";
          return (
            <div key={title}>
              <div className="flex items-center justify-between gap-3">
                <span className="text-[13px] font-medium text-paper-hi truncate">
                  {title}
                </span>
                <span className="flex items-center gap-1.5 text-[11.5px] text-paper-dim shrink-0">
                  {fits ? (
                    <CheckCircle2 size={13} className="text-verified" />
                  ) : (
                    <AlertTriangle size={13} className="text-gate" />
                  )}
                  {plan.recommended_sprint}
                </span>
              </div>
              {Array.isArray(plan.reasoning) && plan.reasoning.length > 0 && (
                <p className="text-[11.5px] text-paper-dim mt-1">
                  {plan.reasoning[0]}
                </p>
              )}
            </div>
          );
        })}
      </div>
    </Card>
  );
}
