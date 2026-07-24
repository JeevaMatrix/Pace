import { useState, useRef } from "react";
import {
  UploadCloud,
  FileAudio,
  Loader2,
  CheckCircle,
  ExternalLink,
  AlertCircle,
} from "lucide-react";
import client from "../../api/client";
import { uploadToBot } from "../../api/projects";
import { useProjects } from "../../context/ProjectContext";
import Button from "../ui/Button";
import Badge from "../ui/Badge";

const PRI_TONE = { urgent: "red", high: "amber", medium: "teal", low: "neutral" };

const STEPS = [
  "Transcribing audio with Whisper…",
  "Generating meeting summary…",
  "Extracting tasks from transcript…",
  "Recommending team members…",
  "Preparing tickets for review…",
];

export default function AudioUploader({ onProcessComplete }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [drag, setDrag] = useState(false);
  const [step, setStep] = useState("");
  const [pmTickets, setPmTickets] = useState([]);
  const [pmConnected, setPmConnected] = useState(null);
  const [errorMsg, setErrorMsg] = useState("");
  const fileInputRef = useRef(null);

  const { currentProject } = useProjects();

  const handleFile = (f) => {
    if (f) {
      setFile(f);
      setPmTickets([]);
      setStep("");
      setErrorMsg("");
    }
  };
  const onDrop = (e) => {
    e.preventDefault();
    setDrag(false);
    handleFile(e.dataTransfer.files[0]);
  };

  const handleUpload = async () => {
    if (!file) return;
    setLoading(true);
    setErrorMsg("");
    setPmTickets([]);
    let si = 0;
    setStep(STEPS[0]);
    const t = setInterval(() => {
      si = Math.min(si + 1, STEPS.length - 1);
      setStep(STEPS[si]);
    }, 4000);

    const fd = new FormData();
    fd.append("file", file);
    try {
      const data = currentProject
        ? await uploadToBot(currentProject.id, file, file.name)
        : (await client.post("/process-meeting-audio", fd, {
            headers: { "Content-Type": "multipart/form-data" },
          })).data;
      clearInterval(t);
      setStep("Complete");
      const result = onProcessComplete(data);
      if (result && !result.ok) {
        setErrorMsg(result.message);
      }
      if (data.plane_tickets) {
        setPmTickets(data.plane_tickets);
        setPmConnected(data.plane_connected);
      }
    } catch (err) {
      clearInterval(t);
      setStep("");
      setErrorMsg(
        err?.response?.data?.detail ||
          "Unable to process meeting. Check the backend is running and reachable."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-5">
      <div className="panel p-7">
        <div className="mb-6">
          <h3 className="font-display text-[16px] font-semibold text-paper-hi">
            Process a meeting recording
          </h3>
          <p className="text-[13px] text-paper-dim mt-1.5 leading-relaxed max-w-lg">
            Upload a Teams, Zoom, or Google Meet recording. PACE transcribes,
            cleans, summarizes, extracts tasks, recommends owners, and drafts
            tickets — all held for your approval before anything is created.
          </p>
          {currentProject && (
            <p className="text-[12px] text-gate-hi mt-2">
              Feeding <strong>{currentProject.name}</strong>'s bot — video
              uploads also get screen understanding.
            </p>
          )}
        </div>

        <input
          ref={fileInputRef}
          type="file"
          accept=".wav,.mp3,.m4a,.mp4,.mov,.mkv"
          className="hidden"
          onChange={(e) => handleFile(e.target.files[0])}
        />

        <div
          onClick={() => fileInputRef.current?.click()}
          onDragEnter={() => setDrag(true)}
          onDragLeave={() => setDrag(false)}
          onDragOver={(e) => e.preventDefault()}
          onDrop={onDrop}
          className={`rounded-xl2 border-2 border-dashed px-8 py-14 text-center cursor-pointer transition ${
            drag
              ? "border-gate bg-gate-soft"
              : "border-ink-line hover:border-ink-600 bg-ink-900/40"
          }`}
        >
          <div className="w-12 h-12 rounded-full bg-ink-800 border border-ink-line flex items-center justify-center mx-auto mb-4">
            <UploadCloud size={22} className="text-paper-mid" />
          </div>
          <h4 className="font-display font-semibold text-[15px] text-paper-hi">
            Drag & drop the recording here
          </h4>
          <p className="text-[12.5px] text-paper-dim mt-2 max-w-xs mx-auto">
            WAV, MP3 or M4A. The full pipeline usually finishes in under 30
            seconds.
          </p>
          <div className="flex items-center justify-center gap-3 mt-6">
            <Button
              variant="ghost"
              type="button"
              onClick={(e) => {
                e.stopPropagation();
                fileInputRef.current?.click();
              }}
            >
              Browse file
            </Button>
            <Button
              type="button"
              onClick={(e) => {
                e.stopPropagation();
                handleUpload();
              }}
              disabled={!file || loading}
            >
              {loading ? "Processing…" : "Start AI pipeline"}
            </Button>
          </div>
        </div>

        {file && (
          <div className="mt-6 flex items-center gap-4 rounded-xl2 border border-ink-line bg-ink-900/60 px-5 py-4">
            <div className="w-11 h-11 rounded-lg bg-signal-violetsoft flex items-center justify-center shrink-0">
              <FileAudio size={20} className="text-signal-violet" />
            </div>
            <div className="flex-1 min-w-0">
              <div className="text-[13.5px] font-semibold text-paper-hi truncate">
                {file.name}
              </div>
              <div className="text-[12px] text-paper-dim mt-0.5">
                {(file.size / 1024 / 1024).toFixed(2)} MB · ready to process
              </div>
            </div>
            <Badge tone="teal">Ready</Badge>
          </div>
        )}

        {loading && step && (
          <div className="mt-5 flex items-center gap-3 rounded-xl2 bg-gate-soft px-5 py-4 text-[13px] font-medium text-gate-hi">
            <Loader2 size={17} className="animate-spin" />
            {step}
          </div>
        )}

        {!loading && step === "Complete" && (
          <div className="mt-5 flex items-center gap-3 rounded-xl2 bg-verified-soft px-5 py-4 text-[13px] font-medium text-verified">
            <CheckCircle size={17} />
            Meeting processed. Dashboard updated — check the approval queue.
          </div>
        )}

        {errorMsg && (
          <div className="mt-5 flex items-start gap-3 rounded-xl2 bg-signal-redsoft px-5 py-4 text-[13px] font-medium text-signal-red">
            <AlertCircle size={17} className="shrink-0 mt-0.5" />
            {errorMsg}
          </div>
        )}
      </div>

      {pmTickets.length > 0 && (
        <div className="panel p-6">
          <div className="flex items-center justify-between mb-1">
            <div className="flex items-center gap-2 text-[14px] font-semibold text-paper-hi">
              <CheckCircle size={16} className="text-verified" />
              Issues created
            </div>
            {!pmConnected && <Badge tone="amber">Demo mode</Badge>}
          </div>
          <p className="text-[12.5px] text-paper-dim mb-5 mt-2">
            {pmTickets.length} issue{pmTickets.length !== 1 ? "s" : ""}{" "}
            {pmConnected
              ? "pushed to your connected project"
              : "generated in demo mode — add provider credentials in .env to connect"}
          </p>
          <div className="space-y-3">
            {pmTickets.map((tk, i) => (
              <div
                key={i}
                className="rounded-xl2 border border-ink-line bg-ink-900/50 p-4"
              >
                <div className="text-[11px] font-mono text-paper-dim">
                  {tk.Ticket_ID}
                </div>
                <div className="text-[14px] font-semibold text-paper-hi mt-1">
                  {tk.Task}
                </div>
                <div className="flex items-center flex-wrap gap-2.5 mt-3">
                  <Badge tone={PRI_TONE[tk.Priority] || "teal"}>
                    {tk.Priority}
                  </Badge>
                  <Badge tone="violet">{tk.Tokens} pts</Badge>
                  <span className="text-[12.5px] text-paper-dim">
                    {tk.Assignee}
                  </span>
                  {tk.Ticket_URL && (
                    <a
                      href={tk.Ticket_URL}
                      target="_blank"
                      rel="noreferrer"
                      className="ml-auto flex items-center gap-1 text-[12.5px] text-gate-hi hover:underline"
                    >
                      Open <ExternalLink size={11} />
                    </a>
                  )}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
