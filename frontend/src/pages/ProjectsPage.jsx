import { useState } from "react";
import {
  Plus,
  Bot,
  Radio,
  CheckCircle2,
  Loader2,
  UserPlus,
  Users,
  ClipboardList,
  NotebookPen,
} from "lucide-react";
import { useProjects } from "../context/ProjectContext";
import {
  startLiveBot,
  addMember,
  listMembers,
  updateProjectDetails,
  setApprover,
  listContextEntries,
  addContextEntry,
} from "../api/projects";
import Card from "../components/ui/Card";
import Badge from "../components/ui/Badge";
import Button from "../components/ui/Button";

const STATUS_TONE = { active: "teal", awaiting_upload: "amber", inactive: "neutral" };

const PROJECT_STATUSES = ["Planning", "Active", "On Hold", "Completed"];
const PROJECT_PRIORITIES = ["Low", "Medium", "High", "Critical"];
const PRIORITY_TONE = { Low: "neutral", Medium: "amber", High: "violet", Critical: "red" };
const ENTRY_TYPES = ["note", "decision", "risk", "requirement"];

export default function ProjectsPage() {
  const { projects, currentProjectId, selectProject, createProject, loading, refresh } =
    useProjects();
  const [showNew, setShowNew] = useState(false);
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");
  const [meetingUrl, setMeetingUrl] = useState("");
  const [liveMsg, setLiveMsg] = useState({});
  const [liveBusy, setLiveBusy] = useState(null);
  const [teamOpen, setTeamOpen] = useState(null);
  const [members, setMembers] = useState({});
  const [inviteEmail, setInviteEmail] = useState("");
  const [teamMsg, setTeamMsg] = useState({});
  const [approverDraft, setApproverDraft] = useState({});
  const [approverMsg, setApproverMsg] = useState({});
  const [approverBusy, setApproverBusy] = useState(null);

  const onSetApprover = async (projectId) => {
    setApproverBusy(projectId);
    try {
      await setApprover(projectId, approverDraft[projectId] || null);
      setApproverMsg((m) => ({
        ...m,
        [projectId]: approverDraft[projectId]
          ? "Saved — that teammate can now approve tickets too."
          : "Saved — only the owner approves tickets now.",
      }));
      await refresh();
    } catch (err) {
      setApproverMsg((m) => ({
        ...m,
        [projectId]: err?.response?.data?.detail || "Couldn't save that.",
      }));
    } finally {
      setApproverBusy(null);
    }
  };

  const [detailsOpen, setDetailsOpen] = useState(null);
  const [detailsDraft, setDetailsDraft] = useState({});
  const [detailsMsg, setDetailsMsg] = useState({});
  const [detailsBusy, setDetailsBusy] = useState(null);

  const [contextOpen, setContextOpen] = useState(null);
  const [contextEntries, setContextEntries] = useState({});
  const [contextDraft, setContextDraft] = useState("");
  const [contextType, setContextType] = useState("note");
  const [contextMsg, setContextMsg] = useState({});
  const [contextBusy, setContextBusy] = useState(null);

  const toggleDetails = (project) => {
    if (detailsOpen === project.id) {
      setDetailsOpen(null);
      return;
    }
    setDetailsOpen(project.id);
    setDetailsDraft((d) => ({
      ...d,
      [project.id]: {
        manager_name: project.manager_name || "",
        manager_email: project.manager_email || "",
        department: project.department || "",
        client_name: project.client_name || "",
        status: project.status || "Planning",
        priority: project.priority || "Medium",
        start_date: project.start_date || "",
        target_end_date: project.target_end_date || "",
      },
    }));
  };

  const onSaveDetails = async (projectId) => {
    setDetailsBusy(projectId);
    try {
      await updateProjectDetails(projectId, detailsDraft[projectId]);
      setDetailsMsg((m) => ({ ...m, [projectId]: "Saved." }));
      await refresh();
    } catch (err) {
      setDetailsMsg((m) => ({
        ...m,
        [projectId]: err?.response?.data?.detail || "Couldn't save details.",
      }));
    } finally {
      setDetailsBusy(null);
    }
  };

  const toggleContext = async (projectId) => {
    if (contextOpen === projectId) {
      setContextOpen(null);
      return;
    }
    setContextOpen(projectId);
    try {
      const rows = await listContextEntries(projectId);
      setContextEntries((c) => ({ ...c, [projectId]: rows }));
    } catch {
      setContextMsg((m) => ({ ...m, [projectId]: "Couldn't load project notes." }));
    }
  };

  const onAddContext = async (projectId) => {
    if (!contextDraft.trim()) return;
    setContextBusy(projectId);
    try {
      await addContextEntry(projectId, contextDraft.trim(), contextType);
      setContextDraft("");
      const rows = await listContextEntries(projectId);
      setContextEntries((c) => ({ ...c, [projectId]: rows }));
      setContextMsg((m) => ({ ...m, [projectId]: "" }));
    } catch (err) {
      setContextMsg((m) => ({
        ...m,
        [projectId]: err?.response?.data?.detail || "Couldn't save that entry.",
      }));
    } finally {
      setContextBusy(null);
    }
  };

  const toggleTeam = async (projectId) => {
    if (teamOpen === projectId) {
      setTeamOpen(null);
      return;
    }
    setTeamOpen(projectId);
    try {
      const rows = await listMembers(projectId);
      setMembers((m) => ({ ...m, [projectId]: rows }));
    } catch {
      setTeamMsg((m) => ({ ...m, [projectId]: "Couldn't load the team." }));
    }
  };

  const onInvite = async (projectId) => {
    if (!inviteEmail.trim()) return;
    try {
      await addMember(projectId, inviteEmail.trim());
      setTeamMsg((m) => ({ ...m, [projectId]: `Added ${inviteEmail}` }));
      setInviteEmail("");
      const rows = await listMembers(projectId);
      setMembers((m) => ({ ...m, [projectId]: rows }));
    } catch (err) {
      setTeamMsg((m) => ({
        ...m,
        [projectId]: err?.response?.data?.detail || "Couldn't add that person.",
      }));
    }
  };

  const onCreate = async (e) => {
    e.preventDefault();
    if (!name.trim()) return;
    await createProject(name, description);
    setName("");
    setDescription("");
    setShowNew(false);
  };

  const onStartLive = async (projectId) => {
    setLiveBusy(projectId);
    try {
      const res = await startLiveBot(projectId, meetingUrl || "https://teams.microsoft.com/...");
      setLiveMsg((m) => ({ ...m, [projectId]: res.message || res.detail }));
    } catch (err) {
      setLiveMsg((m) => ({
        ...m,
        [projectId]: err?.response?.data?.detail || "Live join isn't available yet.",
      }));
    } finally {
      setLiveBusy(null);
    }
  };

  return (
    <div className="space-y-6">
      <div className="panel p-5 text-[12.5px] text-paper-mid leading-relaxed">
        <strong className="text-paper-hi">One bot per project.</strong> Each
        project below gets its own bot identity that sits in on every
        meeting for that project — that keeps context (people, past
        decisions, tickets) from bleeding across projects. Moving to a new
        project means a new bot, not reusing an old one.
      </div>

      <div className="flex items-center justify-between">
        <h3 className="font-display text-[15px] font-semibold text-paper-hi">
          Projects
        </h3>
        <Button variant="ghost" onClick={() => setShowNew((v) => !v)}>
          <Plus size={15} /> New project
        </Button>
      </div>

      {showNew && (
        <form onSubmit={onCreate} className="panel p-5 space-y-3">
          <input
            value={name}
            onChange={(e) => setName(e.target.value)}
            placeholder="Project name"
            className="w-full bg-ink-850 border border-ink-line rounded-lg px-3.5 py-2.5 text-[13.5px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
          />
          <input
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            placeholder="Short description (optional)"
            className="w-full bg-ink-850 border border-ink-line rounded-lg px-3.5 py-2.5 text-[13.5px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
          />
          <Button type="submit">Create project & bot</Button>
        </form>
      )}

      {loading && (
        <div className="text-[13px] text-paper-dim">Loading projects…</div>
      )}

      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        {projects.map(({ project, bot }) => {
          const isCurrent = String(project.id) === String(currentProjectId);
          return (
            <Card key={project.id}>
              <div className="flex items-start justify-between">
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 rounded-lg bg-signal-violetsoft text-signal-violet flex items-center justify-center">
                    <Bot size={18} />
                  </div>
                  <div>
                    <div className="text-[14.5px] font-semibold text-paper-hi">
                      {project.name}
                    </div>
                    <div className="text-[12px] text-paper-dim">
                      {bot?.name || "No bot yet"}
                    </div>
                  </div>
                </div>
                <Badge tone={STATUS_TONE[bot?.status] || "neutral"}>
                  {bot?.status || "inactive"}
                </Badge>
              </div>

              {project.description && (
                <p className="text-[12.5px] text-paper-mid mt-3">
                  {project.description}
                </p>
              )}

              <div className="flex flex-wrap items-center gap-2 mt-3">
                {project.status && (
                  <Badge tone={project.status === "Active" ? "teal" : "neutral"}>
                    {project.status}
                  </Badge>
                )}
                {project.priority && (
                  <Badge tone={PRIORITY_TONE[project.priority] || "neutral"}>
                    {project.priority} priority
                  </Badge>
                )}
                {project.manager_name && (
                  <span className="text-[11.5px] text-paper-dim">
                    Manager: <span className="text-paper-mid">{project.manager_name}</span>
                  </span>
                )}
              </div>

              <div className="flex items-center gap-2 mt-5">
                {isCurrent ? (
                  <Badge tone="teal">
                    <CheckCircle2 size={12} /> Active project
                  </Badge>
                ) : (
                  <Button variant="ghost" onClick={() => selectProject(project.id)}>
                    Set as active
                  </Button>
                )}
              </div>

              <div className="mt-5 pt-4 border-t border-ink-line">
                <div className="flex items-center gap-2 text-[12px] text-paper-dim mb-2">
                  <Radio size={13} /> Live bot join
                </div>
                <div className="flex gap-2">
                  <input
                    value={isCurrent ? meetingUrl : ""}
                    onChange={(e) => setMeetingUrl(e.target.value)}
                    placeholder="Teams meeting link"
                    className="flex-1 bg-ink-850 border border-ink-line rounded-lg px-3 py-2 text-[12.5px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
                  />
                  <Button
                    variant="ghost"
                    disabled={liveBusy === project.id}
                    onClick={() => onStartLive(project.id)}
                  >
                    {liveBusy === project.id ? (
                      <Loader2 size={14} className="animate-spin" />
                    ) : (
                      "Start"
                    )}
                  </Button>
                </div>
                {liveMsg[project.id] && (
                  <p className="text-[11.5px] text-paper-dim mt-2">
                    {liveMsg[project.id]}
                  </p>
                )}
              </div>

              <div className="mt-4 pt-4 border-t border-ink-line">
                <button
                  onClick={() => toggleTeam(project.id)}
                  className="flex items-center gap-2 text-[12px] text-paper-dim hover:text-paper-hi"
                >
                  <Users size={13} /> Team{" "}
                  {members[project.id] ? `(${members[project.id].length})` : ""}
                </button>

                {teamOpen === project.id && (
                  <div className="mt-3 space-y-3">
                    {(members[project.id] || []).map((m) => (
                      <div
                        key={m.id}
                        className="flex items-center justify-between text-[12.5px]"
                      >
                        <span className="text-paper-mid">
                          {m.name} <span className="text-paper-dim">· {m.email}</span>
                        </span>
                        <div className="flex items-center gap-1.5">
                          {project.approver_id === m.id && (
                            <Badge tone="teal">approver</Badge>
                          )}
                          <Badge tone={m.role === "owner" ? "violet" : "neutral"}>
                            {m.role}
                          </Badge>
                        </div>
                      </div>
                    ))}

                    <div className="bg-ink-800/60 rounded-lg px-3 py-2.5 space-y-2">
                      <p className="text-[11.5px] text-paper-mid">
                        Ticket approvals: by default only the owner above
                        can approve. Delegate that to one teammate instead —
                        useful if a lead or BA reviews tickets day to day.
                      </p>
                      <div className="flex gap-2">
                        <select
                          value={approverDraft[project.id] ?? ""}
                          onChange={(e) =>
                            setApproverDraft((d) => ({ ...d, [project.id]: e.target.value }))
                          }
                          className="flex-1 bg-ink-850 border border-ink-line rounded-lg px-3 py-2 text-[12.5px] text-paper-hi outline-none focus:border-gate/60"
                        >
                          <option value="">No delegate — owner approves</option>
                          {(members[project.id] || [])
                            .filter((m) => m.role !== "owner")
                            .map((m) => (
                              <option key={m.id} value={m.email}>
                                {m.name} ({m.email})
                              </option>
                            ))}
                        </select>
                        <Button
                          variant="ghost"
                          disabled={approverBusy === project.id}
                          onClick={() => onSetApprover(project.id)}
                        >
                          {approverBusy === project.id ? (
                            <Loader2 size={14} className="animate-spin" />
                          ) : (
                            "Save"
                          )}
                        </Button>
                      </div>
                      {approverMsg[project.id] && (
                        <p className="text-[11px] text-paper-dim">{approverMsg[project.id]}</p>
                      )}
                    </div>

                    <div className="flex gap-2">
                      <input
                        value={inviteEmail}
                        onChange={(e) => setInviteEmail(e.target.value)}
                        placeholder="teammate@mindsprint.digital"
                        className="flex-1 bg-ink-850 border border-ink-line rounded-lg px-3 py-2 text-[12.5px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
                      />
                      <Button variant="ghost" onClick={() => onInvite(project.id)}>
                        <UserPlus size={13} /> Add
                      </Button>
                    </div>
                    {teamMsg[project.id] && (
                      <p className="text-[11.5px] text-paper-dim">
                        {teamMsg[project.id]}
                      </p>
                    )}
                    <p className="text-[11px] text-paper-dim">
                      Only the project owner can add teammates — the person
                      you're inviting needs to have registered already.
                    </p>
                  </div>
                )}
              </div>

              <div className="mt-4 pt-4 border-t border-ink-line">
                <button
                  onClick={() => toggleDetails(project)}
                  className="flex items-center gap-2 text-[12px] text-paper-dim hover:text-paper-hi"
                >
                  <ClipboardList size={13} /> Project details
                </button>

                {detailsOpen === project.id && (
                  <div className="mt-3 space-y-2">
                    <div className="grid grid-cols-2 gap-2">
                      <input
                        value={detailsDraft[project.id]?.manager_name || ""}
                        onChange={(e) =>
                          setDetailsDraft((d) => ({
                            ...d,
                            [project.id]: { ...d[project.id], manager_name: e.target.value },
                          }))
                        }
                        placeholder="Manager name"
                        className="bg-ink-850 border border-ink-line rounded-lg px-3 py-2 text-[12.5px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
                      />
                      <input
                        value={detailsDraft[project.id]?.manager_email || ""}
                        onChange={(e) =>
                          setDetailsDraft((d) => ({
                            ...d,
                            [project.id]: { ...d[project.id], manager_email: e.target.value },
                          }))
                        }
                        placeholder="Manager email"
                        className="bg-ink-850 border border-ink-line rounded-lg px-3 py-2 text-[12.5px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
                      />
                      <input
                        value={detailsDraft[project.id]?.department || ""}
                        onChange={(e) =>
                          setDetailsDraft((d) => ({
                            ...d,
                            [project.id]: { ...d[project.id], department: e.target.value },
                          }))
                        }
                        placeholder="Department"
                        className="bg-ink-850 border border-ink-line rounded-lg px-3 py-2 text-[12.5px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
                      />
                      <input
                        value={detailsDraft[project.id]?.client_name || ""}
                        onChange={(e) =>
                          setDetailsDraft((d) => ({
                            ...d,
                            [project.id]: { ...d[project.id], client_name: e.target.value },
                          }))
                        }
                        placeholder="Client / stakeholder"
                        className="bg-ink-850 border border-ink-line rounded-lg px-3 py-2 text-[12.5px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
                      />
                      <select
                        value={detailsDraft[project.id]?.status || "Planning"}
                        onChange={(e) =>
                          setDetailsDraft((d) => ({
                            ...d,
                            [project.id]: { ...d[project.id], status: e.target.value },
                          }))
                        }
                        className="bg-ink-850 border border-ink-line rounded-lg px-3 py-2 text-[12.5px] text-paper-hi outline-none focus:border-gate/60"
                      >
                        {PROJECT_STATUSES.map((s) => (
                          <option key={s} value={s}>{s}</option>
                        ))}
                      </select>
                      <select
                        value={detailsDraft[project.id]?.priority || "Medium"}
                        onChange={(e) =>
                          setDetailsDraft((d) => ({
                            ...d,
                            [project.id]: { ...d[project.id], priority: e.target.value },
                          }))
                        }
                        className="bg-ink-850 border border-ink-line rounded-lg px-3 py-2 text-[12.5px] text-paper-hi outline-none focus:border-gate/60"
                      >
                        {PROJECT_PRIORITIES.map((p) => (
                          <option key={p} value={p}>{p}</option>
                        ))}
                      </select>
                      <input
                        type="date"
                        value={detailsDraft[project.id]?.start_date || ""}
                        onChange={(e) =>
                          setDetailsDraft((d) => ({
                            ...d,
                            [project.id]: { ...d[project.id], start_date: e.target.value },
                          }))
                        }
                        className="bg-ink-850 border border-ink-line rounded-lg px-3 py-2 text-[12.5px] text-paper-hi outline-none focus:border-gate/60"
                      />
                      <input
                        type="date"
                        value={detailsDraft[project.id]?.target_end_date || ""}
                        onChange={(e) =>
                          setDetailsDraft((d) => ({
                            ...d,
                            [project.id]: { ...d[project.id], target_end_date: e.target.value },
                          }))
                        }
                        className="bg-ink-850 border border-ink-line rounded-lg px-3 py-2 text-[12.5px] text-paper-hi outline-none focus:border-gate/60"
                      />
                    </div>
                    <Button
                      variant="ghost"
                      disabled={detailsBusy === project.id}
                      onClick={() => onSaveDetails(project.id)}
                    >
                      {detailsBusy === project.id ? (
                        <Loader2 size={14} className="animate-spin" />
                      ) : (
                        "Save details"
                      )}
                    </Button>
                    {detailsMsg[project.id] && (
                      <p className="text-[11.5px] text-paper-dim">{detailsMsg[project.id]}</p>
                    )}
                    <p className="text-[11px] text-paper-dim">
                      Any teammate can fill these in — who changed what is
                      logged with a timestamp behind the scenes.
                    </p>
                  </div>
                )}
              </div>

              <div className="mt-4 pt-4 border-t border-ink-line">
                <button
                  onClick={() => toggleContext(project.id)}
                  className="flex items-center gap-2 text-[12px] text-paper-dim hover:text-paper-hi"
                >
                  <NotebookPen size={13} /> Project notes & decisions{" "}
                  {contextEntries[project.id] ? `(${contextEntries[project.id].length})` : ""}
                </button>

                {contextOpen === project.id && (
                  <div className="mt-3 space-y-3">
                    <p className="text-[11px] text-paper-dim">
                      Log anything the AI should know for future meetings —
                      a decision, a risk, background a new teammate wouldn't
                      have. Every entry is permanently attributed to whoever
                      wrote it.
                    </p>

                    <div className="space-y-2">
                      {(contextEntries[project.id] || []).length === 0 && (
                        <p className="text-[12px] text-paper-dim">
                          No notes logged yet.
                        </p>
                      )}
                      {(contextEntries[project.id] || []).map((e) => (
                        <div
                          key={e.id}
                          className="bg-ink-850 border border-ink-line rounded-lg px-3 py-2"
                        >
                          <div className="flex items-center justify-between">
                            <Badge tone="neutral">{e.entry_type}</Badge>
                            <span className="text-[11px] text-paper-dim">
                              {e.author_name} ·{" "}
                              {new Date(e.created_at * 1000).toLocaleString()}
                            </span>
                          </div>
                          <p className="text-[12.5px] text-paper-mid mt-1.5">
                            {e.content}
                          </p>
                        </div>
                      ))}
                    </div>

                    <div className="flex gap-2">
                      <select
                        value={contextType}
                        onChange={(e) => setContextType(e.target.value)}
                        className="bg-ink-850 border border-ink-line rounded-lg px-2 py-2 text-[12px] text-paper-hi outline-none focus:border-gate/60"
                      >
                        {ENTRY_TYPES.map((t) => (
                          <option key={t} value={t}>{t}</option>
                        ))}
                      </select>
                      <input
                        value={contextDraft}
                        onChange={(e) => setContextDraft(e.target.value)}
                        placeholder="e.g. Decided to use Postgres in prod instead of SQLite"
                        className="flex-1 bg-ink-850 border border-ink-line rounded-lg px-3 py-2 text-[12.5px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
                      />
                      <Button
                        variant="ghost"
                        disabled={contextBusy === project.id}
                        onClick={() => onAddContext(project.id)}
                      >
                        {contextBusy === project.id ? (
                          <Loader2 size={14} className="animate-spin" />
                        ) : (
                          "Add"
                        )}
                      </Button>
                    </div>
                    {contextMsg[project.id] && (
                      <p className="text-[11.5px] text-paper-dim">{contextMsg[project.id]}</p>
                    )}
                  </div>
                )}
              </div>
            </Card>
          );
        })}
      </div>
    </div>
  );
}
