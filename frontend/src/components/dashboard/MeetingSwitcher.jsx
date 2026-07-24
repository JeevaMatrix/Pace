import { History, Loader2 } from "lucide-react";
import { usePipeline } from "../../context/PipelineContext";
import { useProjects } from "../../context/ProjectContext";

function formatMeetingLabel(meeting, index, total) {
  const when = meeting.created_at
    ? new Date(meeting.created_at * 1000).toLocaleString("en-IN", {
        day: "numeric",
        month: "short",
        hour: "2-digit",
        minute: "2-digit",
      })
    : `Meeting ${meeting.id}`;
  const tag = index === 0 ? "Latest — " : "";
  return `${tag}${meeting.title || "Untitled meeting"} · ${when}`;
}

/**
 * Lets someone pick which of a project's past meetings to view, instead
 * of always being locked to whatever was processed most recently — this
 * is the "which project/bot's details should be shown" selector.
 * Renders nothing if there's only zero/one meeting to choose from.
 */
export default function MeetingSwitcher() {
  const { currentProject } = useProjects();
  const { meetingsList, activeMeetingId, meetingLoading, selectMeeting } =
    usePipeline();

  if (!currentProject || meetingsList.length <= 1) return null;

  return (
    <div className="flex items-center gap-2.5 mb-5 text-[12.5px]">
      <History size={14} className="text-paper-dim shrink-0" />
      <span className="text-paper-dim shrink-0">Viewing meeting:</span>
      <select
        value={activeMeetingId ?? ""}
        onChange={(e) =>
          selectMeeting(currentProject.id, Number(e.target.value))
        }
        disabled={meetingLoading}
        className="flex-1 max-w-sm bg-ink-850 border border-ink-line rounded-lg px-3 py-1.5 text-paper-hi outline-none focus:border-gate/60 disabled:opacity-50"
      >
        {meetingsList.map((m, i) => (
          <option key={m.id} value={m.id}>
            {formatMeetingLabel(m, i, meetingsList.length)}
          </option>
        ))}
      </select>
      {meetingLoading && (
        <Loader2 size={14} className="animate-spin text-paper-dim shrink-0" />
      )}
    </div>
  );
}
