import { MonitorPlay, Clock } from "lucide-react";
import Card from "../ui/Card";
import Badge from "../ui/Badge";

/**
 * Expected shape from the backend (spec for the video/vision phase):
 *
 *   screen_insights: [
 *     {
 *       timestamp_seconds: 142,
 *       label: "Code editor — auth_service.py",
 *       description: "Screen showed a JWT validation function mid-review.",
 *       tags: ["code", "auth"],
 *       linked_task: "Fix token refresh bug"   // optional, ties back to a task
 *     },
 *     ...
 *   ]
 *
 * Pipeline it comes from: download the Teams recording video via Graph API
 * (same call already used for the transcript) -> sample one frame every
 * N seconds or on scene-change -> run each frame through a vision model
 * (Azure OpenAI GPT-4o vision, since we're already on Azure OpenAI for
 * everything else) -> merge results on the shared meeting timeline next
 * to the Whisper transcript segments.
 */

function formatTime(sec) {
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return `${m}:${s.toString().padStart(2, "0")}`;
}

export default function ScreenInsightsCard({ screenInsights = [] }) {
  return (
    <Card
      title="What was on screen"
      icon={<MonitorPlay size={16} className="text-paper-mid" />}
      action={<Badge tone="violet">{screenInsights.length} moments</Badge>}
    >
      {screenInsights.length === 0 ? (
        <div className="text-[13px] text-paper-dim leading-relaxed">
          No screen data yet. This fills in once the backend pulls the
          recording's video track and runs it through the vision model —
          same pipeline as the transcript, just reading frames instead of
          audio. Nothing new to install on anyone's laptop; it rides the
          Graph API recording download you're already building.
        </div>
      ) : (
        <div className="space-y-3">
          {screenInsights.map((item, i) => (
            <div
              key={i}
              className="flex gap-3 rounded-xl2 border border-ink-line bg-ink-900/40 p-3.5"
            >
              <div className="flex flex-col items-center gap-1 shrink-0 w-14 pt-0.5">
                <Clock size={13} className="text-paper-dim" />
                <span className="font-mono text-[11px] text-paper-dim">
                  {formatTime(item.timestamp_seconds)}
                </span>
              </div>
              <div className="min-w-0">
                <div className="text-[13px] font-semibold text-paper-hi">
                  {item.label}
                </div>
                <p className="text-[12.5px] text-paper-mid mt-1 leading-relaxed">
                  {item.description}
                </p>
                {item.linked_task && (
                  <Badge tone="teal" className="mt-2">
                    Linked: {item.linked_task}
                  </Badge>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </Card>
  );
}
