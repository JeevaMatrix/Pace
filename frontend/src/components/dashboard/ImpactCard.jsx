import { Activity, TrendingUp } from "lucide-react";
import Card from "../ui/Card";
import Badge from "../ui/Badge";

const TONE = { High: "red", Medium: "amber", Low: "teal" };

export default function ImpactCard({ impact }) {
  if (!impact || Object.keys(impact).length === 0) return null;

  return (
    <Card
      title="Project impact"
      icon={<Activity size={16} className="text-paper-mid" />}
      action={<Badge tone={TONE[impact.impact_level] || "neutral"}>{impact.impact_level}</Badge>}
    >
      <div className="grid grid-cols-2 gap-5 mb-5">
        <div>
          <div className="font-display text-[22px] font-semibold text-paper-hi">
            {impact.impact_score}
          </div>
          <div className="text-[11.5px] text-paper-dim mt-1">Impact score</div>
        </div>
        <div>
          <div className="font-display text-[22px] font-semibold text-paper-hi">
            {impact.impacts?.length || 0}
          </div>
          <div className="text-[11.5px] text-paper-dim mt-1">Factors</div>
        </div>
      </div>
      <div className="space-y-2">
        {impact.impacts?.map((item, i) => (
          <div key={i} className="flex items-start gap-2 text-[12.5px] text-paper-mid">
            <TrendingUp size={14} className="text-paper-dim shrink-0 mt-0.5" />
            {item}
          </div>
        ))}
      </div>
    </Card>
  );
}
