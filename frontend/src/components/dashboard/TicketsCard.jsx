import { Ticket } from "lucide-react";
import Card from "../ui/Card";
import Badge from "../ui/Badge";

const PRI_TONE = { urgent: "red", high: "amber", medium: "teal", low: "neutral" };

export default function TicketsCard({ tickets }) {
  return (
    <Card
      title="All drafted tickets"
      icon={<Ticket size={16} className="text-paper-mid" />}
      action={<Badge tone="violet">{tickets?.length || 0} total</Badge>}
    >
      {!tickets || tickets.length === 0 ? (
        <p className="text-[13px] text-paper-dim">No tickets drafted yet.</p>
      ) : (
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="text-[11px] uppercase tracking-wide text-paper-dim border-b border-ink-line">
                <th className="pb-3 font-medium">Task</th>
                <th className="pb-3 font-medium">Assignee</th>
                <th className="pb-3 font-medium">Priority</th>
                <th className="pb-3 font-medium">Story pts</th>
              </tr>
            </thead>
            <tbody>
              {tickets.map((t, i) => (
                <tr key={i} className="border-b border-ink-linesoft last:border-0">
                  <td className="py-3 text-[13px] font-medium text-paper-hi">{t.summary}</td>
                  <td className="py-3 text-[13px] text-paper-mid">{t.assignee || "Unassigned"}</td>
                  <td className="py-3">
                    <Badge tone={PRI_TONE[t.priority] || "teal"}>{t.priority}</Badge>
                  </td>
                  <td className="py-3 text-[13px] font-mono text-paper-mid">
                    {t.story_points ?? "—"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </Card>
  );
}
