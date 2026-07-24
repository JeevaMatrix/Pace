import { Gavel, ChevronRight } from "lucide-react";
import Card from "../ui/Card";
import Badge from "../ui/Badge";

const TONE_BY_LEVEL = { High: "red", Medium: "amber", Normal: "teal" };

// Real shape from backend/executive/executive_service.py:
//   { decision, priority, confidence, reasons: [...],
//     summary: {Decision, Priority, Confidence},  <- nested object, NOT text
//     reasoning: [...] }                           <- business-friendly string list
// Previous version fell back to `executive.summary` as if it might be a
// plain-text rationale — it's actually that nested object, which is why
// rendering it directly threw "Objects are not valid as a React child".
export default function ExecutiveDecisionCard({ executive }) {
  if (!executive || Object.keys(executive).length === 0) return null;

  const decision = executive.decision;
  const points = executive.reasoning || executive.reasons || [];

  return (
    <Card
      title="Executive decision"
      icon={<Gavel size={16} className="text-paper-mid" />}
      action={
        executive.priority && (
          <Badge tone={TONE_BY_LEVEL[executive.priority] || "neutral"}>
            {executive.priority}
          </Badge>
        )
      }
    >
      {decision && (
        <div className="font-display text-[16px] font-semibold text-paper-hi mb-2">
          {decision}
        </div>
      )}
      {typeof executive.confidence !== "undefined" && (
        <div className="mt-1 flex items-center gap-2 text-[12.5px] text-paper-dim">
          Confidence
          <div className="flex-1 h-1.5 bg-ink-700 rounded-full overflow-hidden max-w-[140px]">
            <div
              className="h-full bg-gate rounded-full"
              style={{ width: `${executive.confidence}%` }}
            />
          </div>
          <span className="text-paper-mid font-medium">{executive.confidence}%</span>
        </div>
      )}
      {Array.isArray(points) && points.length > 0 && (
        <div className="mt-5 space-y-2">
          {points.map((r, i) => (
            <div key={i} className="flex items-start gap-2 text-[12.5px] text-paper-mid">
              <ChevronRight size={14} className="text-paper-dim shrink-0 mt-0.5" />
              {typeof r === "string" ? r : JSON.stringify(r)}
            </div>
          ))}
        </div>
      )}
    </Card>
  );
}
