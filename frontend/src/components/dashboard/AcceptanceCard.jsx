import { ListChecks } from "lucide-react";
import Card from "../ui/Card";

export default function AcceptanceCard({ acceptanceCriteria }) {
  return (
    <Card title="Acceptance criteria" icon={<ListChecks size={16} className="text-paper-mid" />}>
      {!acceptanceCriteria || acceptanceCriteria.length === 0 ? (
        <p className="text-[13px] text-paper-dim">No acceptance criteria generated yet.</p>
      ) : (
        <div className="space-y-4">
          {acceptanceCriteria.map((item, i) => (
            <div key={i}>
              <div className="text-[13px] font-semibold text-paper-hi">{item.task}</div>
              <ul className="mt-2 space-y-1.5">
                {(item.criteria || []).map((c, j) => (
                  <li key={j} className="flex items-start gap-2 text-[12.5px] text-paper-mid">
                    <span className="w-1.5 h-1.5 rounded-full bg-verified mt-1.5 shrink-0" />
                    {c}
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      )}
    </Card>
  );
}
