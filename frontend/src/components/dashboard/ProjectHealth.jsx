import { Activity, ShieldCheck, CircleAlert } from "lucide-react";
import Card from "../ui/Card";

export default function ProjectHealth({ team }) {
  const entries = Object.entries(team);
  const avg = entries.length
    ? Math.round(entries.reduce((s, [, r]) => s + (r?.confidence || 0), 0) / entries.length)
    : 0;
  const healthy = avg >= 75;

  return (
    <Card title="Project health" icon={<Activity size={16} className="text-paper-mid" />}>
      <div className="flex flex-col items-center text-center py-4">
        <div
          className={`w-16 h-16 rounded-full flex items-center justify-center mb-4 ${
            healthy ? "bg-verified-soft text-verified" : "bg-gate-soft text-gate"
          }`}
        >
          {healthy ? <ShieldCheck size={30} /> : <CircleAlert size={30} />}
        </div>
        <div className="font-display text-[16px] font-semibold text-paper-hi">
          {healthy ? "Healthy sprint" : "Needs attention"}
        </div>
        <p className="text-[12.5px] text-paper-dim mt-2 max-w-xs">
          Based on workload, skills, availability, confidence, and ticket
          readiness across this meeting's output.
        </p>
      </div>
    </Card>
  );
}
