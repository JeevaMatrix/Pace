import { Loader2 } from "lucide-react";
import { usePipeline } from "../../context/PipelineContext";
import EmptyState from "../ui/EmptyState";
import MeetingSwitcher from "./MeetingSwitcher";

/**
 * Every dashboard page (Overview, Summary, Tasks, Team, Tickets, Insights)
 * needs the same three states: still loading the last/selected meeting,
 * no meeting to show yet, or here's the data — plus the meeting-history
 * switcher above the real content once there's something to show.
 * Centralizing this means the "which project's data is loaded" logic
 * lives in one place (PipelineContext) instead of six near-identical
 * copies that could each drift out of sync.
 */
export default function PipelineGate({ children }) {
  const { hasData, meetingLoading } = usePipeline();

  if (meetingLoading && !hasData) {
    return (
      <div className="flex flex-col items-center justify-center py-24 text-paper-dim gap-3">
        <Loader2 size={22} className="animate-spin" />
        <p className="text-[13px]">Loading this project's last meeting…</p>
      </div>
    );
  }

  if (!hasData) return <EmptyState />;

  return (
    <div>
      <MeetingSwitcher />
      {children}
    </div>
  );
}
