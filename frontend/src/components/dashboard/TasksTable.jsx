import { CheckSquare } from "lucide-react";
import Card from "../ui/Card";
import Badge from "../ui/Badge";

export default function TasksTable({ tasks }) {
  const rows = (tasks || "").split("\n").filter((r) => r.includes("Task:"));

  return (
    <Card
      title="Extracted tasks"
      icon={<CheckSquare size={16} className="text-paper-mid" />}
      action={<Badge tone="teal">{rows.length} tasks</Badge>}
    >
      <div className="overflow-x-auto">
        <table className="w-full text-left border-collapse">
          <thead>
            <tr className="text-[11px] uppercase tracking-wide text-paper-dim border-b border-ink-line">
              <th className="pb-3 font-medium w-16">#</th>
              <th className="pb-3 font-medium">Task</th>
              <th className="pb-3 font-medium">Owner</th>
              <th className="pb-3 font-medium w-24">Status</th>
            </tr>
          </thead>
          <tbody>
            {rows.map((row, i) => {
              const parts = row.split("|");
              const task = parts[0].replace("Task:", "").trim();
              const owner = parts[1]?.replace("Owner:", "").trim();
              return (
                <tr key={i} className="border-b border-ink-linesoft last:border-0">
                  <td className="py-3 font-mono text-[11.5px] text-paper-dim">T-{i + 1}</td>
                  <td className="py-3 text-[13px] font-medium text-paper-hi">{task}</td>
                  <td className="py-3 text-[13px] text-paper-mid">{owner || "—"}</td>
                  <td className="py-3"><Badge tone="amber">Open</Badge></td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </Card>
  );
}
