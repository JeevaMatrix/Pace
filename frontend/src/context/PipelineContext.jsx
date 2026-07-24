import {
  createContext,
  useContext,
  useState,
  useMemo,
  useEffect,
  useCallback,
} from "react";
import client from "../api/client";
import { listProjectMeetings, getProjectMeeting } from "../api/projects";
import { useProjects } from "./ProjectContext";

// FastAPI returns error bodies in two different shapes depending on the
// failure: a handled HTTPException gives `detail` as a plain string, but
// an unhandled 422 request-validation error gives `detail` as an ARRAY
// of {type, loc, msg, input} objects instead. Rendering that array
// directly in JSX crashes with "Objects are not valid as a React
// child" — this normalizes either shape into one readable string.
export function describeApiError(err, fallback) {
  const detail = err?.response?.data?.detail;
  if (!detail) return fallback;
  if (typeof detail === "string") return detail;
  if (Array.isArray(detail)) {
    return detail.map((d) => d.msg || JSON.stringify(d)).join("; ");
  }
  return fallback;
}

const PipelineContext = createContext(null);

const EMPTY_PIPELINE_STATE = {
  summary: "",
  tasks: "",
  team: {},
  tickets: [],
  transcript: "",
  acceptanceCriteria: [],
  generatedTickets: [],
  sprint: {},
  dependency: {},
  impact: {},
  executive: {},
  screenInsights: [],
};

export function PipelineProvider({ children }) {
  const { currentProject } = useProjects();

  const [summary, setSummary] = useState("");
  const [tasks, setTasks] = useState("");
  const [team, setTeam] = useState({});
  const [tickets, setTickets] = useState([]);
  const [approvedTickets, setApprovedTickets] = useState([]);
  const [transcript, setTranscript] = useState("");
  const [acceptanceCriteria, setAcceptanceCriteria] = useState([]);
  const [generatedTickets, setGeneratedTickets] = useState([]);
  const [sprint, setSprint] = useState({});
  const [dependency, setDependency] = useState({});
  const [impact, setImpact] = useState({});
  const [executive, setExecutive] = useState({});
  const [screenInsights, setScreenInsights] = useState([]);
  const [lastProcessedAt, setLastProcessedAt] = useState(null);

  // Which project's data is currently loaded, and the list of past
  // meetings for that project — lets the UI offer "view an older
  // meeting" instead of always showing only the latest one.
  const [loadedProjectId, setLoadedProjectId] = useState(null);
  const [activeMeetingId, setActiveMeetingId] = useState(null);
  const [meetingsList, setMeetingsList] = useState([]);
  const [meetingLoading, setMeetingLoading] = useState(false);

  const resetPipelineState = () => {
    setSummary(EMPTY_PIPELINE_STATE.summary);
    setTasks(EMPTY_PIPELINE_STATE.tasks);
    setTeam(EMPTY_PIPELINE_STATE.team);
    setTickets(EMPTY_PIPELINE_STATE.tickets);
    setTranscript(EMPTY_PIPELINE_STATE.transcript);
    setAcceptanceCriteria(EMPTY_PIPELINE_STATE.acceptanceCriteria);
    setGeneratedTickets(EMPTY_PIPELINE_STATE.generatedTickets);
    setSprint(EMPTY_PIPELINE_STATE.sprint);
    setDependency(EMPTY_PIPELINE_STATE.dependency);
    setImpact(EMPTY_PIPELINE_STATE.impact);
    setExecutive(EMPTY_PIPELINE_STATE.executive);
    setScreenInsights(EMPTY_PIPELINE_STATE.screenInsights);
    setApprovedTickets([]);
    setActiveMeetingId(null);
  };

  const handleMeetingProcessed = (data) => {
    // Same guard as before the redesign: a failed request returns FastAPI's
    // default { detail: "..." } shape, which has none of the fields below.
    if (!data || data.detail) {
      return {
        ok: false,
        message:
          data?.detail ||
          "No response from server. Check the backend is running and reachable.",
      };
    }

    setTranscript(data.cleaned_transcript);
    setSummary(data.summary);
    setTasks(data.tasks);
    setTeam(data.recommendations || {});
    setAcceptanceCriteria(data.acceptance_criteria || []);
    setTickets(data.generated_tickets || []);
    setGeneratedTickets(data.generated_tickets || []);
    setSprint(data.sprint_plan || {});
    setDependency(data.dependency_analysis || {});
    setImpact(data.impact_analysis || {});
    setExecutive(data.executive_decision || {});
    setScreenInsights(data.screen_insights || []);
    setApprovedTickets([]);
    setLastProcessedAt(new Date());
    return { ok: true };
  };

  const approveTicket = async (ticket, sourceKey) => {
    try {
      const res = await client.post("/approve", ticket);
      const data = res.data;
      if (data.success) {
        setApprovedTickets((prev) => [
          ...prev,
          {
            sourceKey,
            Ticket_ID: data.ticket.ticket_id,
            Task: data.ticket.summary,
            Priority: data.ticket.priority,
            Assignee: data.ticket.assignee,
            Acceptance_Criteria: (data.ticket.acceptance_criteria || []).join(
              "\n"
            ),
            Ticket_URL: data.ticket.url,
            Provider: data.ticket.provider || "PM Tool",
            Status: data.ticket.status,
            Tokens: data.ticket.story_points,
          },
        ]);
      }
      return data;
    } catch (err) {
      // BUG FIX: this used to let a failed request (e.g. Jira/Plane not
      // connected yet, or a 403 from the approver check) throw straight
      // out of this function uncaught — ApprovalQueue had no catch
      // block around the call, so the whole app surfaced a raw console
      // error instead of a message the person could act on.
      return {
        success: false,
        detail: describeApiError(
          err,
          "Couldn't reach the server to create this ticket."
        ),
      };
    }
  };

  const rejectTicket = (ticket) => {
    // Reject-only path — nothing external is ever called here by design;
    // the ticket simply never leaves the approval queue.
    return ticket;
  };

  const loadMeeting = async (projectId, meetingId) => {
    try {
      const meeting = await getProjectMeeting(projectId, meetingId);
      if (meeting && meeting.data) {
        handleMeetingProcessed(meeting.data);
        setActiveMeetingId(meetingId);
        return true;
      }
    } catch (err) {
      console.error("Failed to load meeting:", err);
    }
    return false;
  };

  // Wraps loadMeeting for the "pick an older meeting" selector — keeps
  // loadedProjectId in sync so the auto-load effect below doesn't
  // immediately overwrite the user's explicit choice.
  const selectMeeting = useCallback(
    async (projectId, meetingId) => {
      setMeetingLoading(true);
      try {
        await loadMeeting(projectId, meetingId);
      } finally {
        setMeetingLoading(false);
      }
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    []
  );

  const loadLastMeeting = async (projectId) => {
    try {
      const meetings = await listProjectMeetings(projectId);
      setMeetingsList(meetings || []);
      if (meetings && meetings.length > 0) {
        return loadMeeting(projectId, meetings[0].id);
      }
    } catch (err) {
      console.error("Failed to load meetings:", err);
    }
    return false;
  };

  // BUG FIX: this used to live as a near-identical `if (currentProject &&
  // !hasData)` effect copy-pasted into six different page files. Since
  // `hasData` only reflects "is *some* project's data loaded" rather than
  // "is *this* project's data loaded", switching from Project A (already
  // loaded) to Project B never re-fetched — hasData was already true, so
  // Project A's dashboard kept showing under Project B's name. Centralizing
  // it here and keying off `loadedProjectId` instead fixes that, and
  // means a plain page refresh reloads the right project's last meeting
  // automatically instead of showing "No meeting processed yet".
  useEffect(() => {
    if (!currentProject) return;
    if (loadedProjectId === currentProject.id) return;

    setLoadedProjectId(currentProject.id);
    resetPipelineState();
    setMeetingLoading(true);
    loadLastMeeting(currentProject.id).finally(() => setMeetingLoading(false));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [currentProject?.id]);

  const taskCount = tasks
    ? tasks.split("\n").filter((l) => l.includes("Task:")).length
    : 0;
  const teamCount = Object.keys(team).length;
  const ticketCount = tickets.length;
  const hasData = !!summary;

  const value = useMemo(
    () => ({
      summary,
      tasks,
      team,
      tickets,
      approvedTickets,
      transcript,
      acceptanceCriteria,
      generatedTickets,
      sprint,
      dependency,
      impact,
      executive,
      screenInsights,
      taskCount,
      teamCount,
      ticketCount,
      hasData,
      lastProcessedAt,
      meetingsList,
      activeMeetingId,
      meetingLoading,
      handleMeetingProcessed,
      approveTicket,
      rejectTicket,
      loadMeeting,
      loadLastMeeting,
      selectMeeting,
    }),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [
      summary,
      tasks,
      team,
      tickets,
      approvedTickets,
      transcript,
      acceptanceCriteria,
      generatedTickets,
      sprint,
      dependency,
      impact,
      executive,
      screenInsights,
      lastProcessedAt,
      meetingsList,
      activeMeetingId,
      meetingLoading,
    ]
  );

  return (
    <PipelineContext.Provider value={value}>
      {children}
    </PipelineContext.Provider>
  );
}

export function usePipeline() {
  const ctx = useContext(PipelineContext);
  if (!ctx) throw new Error("usePipeline must be used inside PipelineProvider");
  return ctx;
}