import { GitBranch, Link2 } from "lucide-react";
import Card from "../ui/Card";
import Badge from "../ui/Badge";

// Real shape from backend/planning/dependency_service.py's generate():
//   { "<ticket summary>": { task, affected_tasks: [...], affected_count, reasoning }, ... }
// One entry per ticket, not a single flat analysis — same root pattern
// as the sprint_plan and executive_decision shape bugs found earlier.
// Previous version assumed dependency.task / dependency.affected_tasks
// existed at the top level; they never did, so this rendered blank.
export default function DependencyCard({ dependency }) {
  const entries = Object.entries(dependency || {});
  if (entries.length === 0) return null;

  const totalAffected = entries.reduce(
    (sum, [, a]) => sum + (a.affected_count || 0),
    0
  );

  return (
    <Card
      title="Dependency analysis"
      icon={<GitBranch size={16} className="text-paper-mid" />}
      action={<Badge tone="violet">{totalAffected} linked</Badge>}
    >
      <div className="space-y-4">
        {entries.map(([title, analysis]) => (
          <div key={title}>
            <div className="text-[13px] font-semibold text-paper-hi">{title}</div>
            {(analysis.affected_tasks || []).length === 0 ? (
              <p className="text-[12px] text-paper-dim mt-1">No downstream dependencies.</p>
            ) : (
              <div className="mt-1.5 space-y-1">
                {analysis.affected_tasks.map((task, i) => (
                  <div key={i} className="flex items-center gap-2 text-[12px] text-paper-mid">
                    <Link2 size={13} className="text-paper-dim" />
                    {task}
                  </div>
                ))}
              </div>
            )}
          </div>
        ))}
      </div>
    </Card>
  );
}
