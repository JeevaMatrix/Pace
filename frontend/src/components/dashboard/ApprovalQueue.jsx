import { useState } from "react";
import { ShieldCheck, Check, X, ExternalLink, Loader2, AlertTriangle } from "lucide-react";
import Card from "../ui/Card";
import Badge from "../ui/Badge";
import Button from "../ui/Button";
import { usePipeline, describeApiError } from "../../context/PipelineContext";

const PRI_TONE = { urgent: "red", high: "amber", medium: "teal", low: "neutral" };

// Generated tickets don't have a stable id until they're approved (that's
// when Jira/Plane assigns one) — summary + index is a reasonable stand-in
// identity for tracking approve/reject state on this transient list.
const keyOf = (ticket, i) => `${ticket.summary ?? "untitled"}__${i}`;

export default function ApprovalQueue() {
  const { generatedTickets, approvedTickets, approveTicket, rejectTicket } = usePipeline();
  const [busyKey, setBusyKey] = useState(null);
  const [rejectedKeys, setRejectedKeys] = useState([]);
  const [errorByKey, setErrorByKey] = useState({});

  // BUG FIX: this used to dedupe on `t.Task`/`ticket.Task`, a field that
  // doesn't exist on the real ticket objects (they use `summary`,
  // `priority`, `assignee` — no PascalCase fields at all). Since every
  // ticket's `.Task` was `undefined`, rejecting *one* ticket added
  // `undefined` to the rejected list, which then matched *every* other
  // ticket too — clicking reject on one card cleared all five.
  const approvedKeys = new Set(approvedTickets.map((t) => t.sourceKey));
  const pending = generatedTickets
    .map((t, i) => ({ ticket: t, key: keyOf(t, i) }))
    .filter(({ key }) => !approvedKeys.has(key) && !rejectedKeys.includes(key));

  const handleApprove = async (ticket, key) => {
    setBusyKey(key);
    setErrorByKey((e) => ({ ...e, [key]: null }));
    try {
      const data = await approveTicket(ticket, key);
      if (!data?.success) {
        setErrorByKey((e) => ({
          ...e,
          [key]: data?.detail || "Couldn't create the ticket.",
        }));
      }
    } catch (err) {
      // Most common cause right now: Jira/Plane isn't connected yet, or
      // you're not this project's approver — surface it instead of
      // letting the request just throw into the console.
      setErrorByKey((e) => ({
        ...e,
        [key]: describeApiError(
          err,
          "Couldn't reach the server to create this ticket."
        ),
      }));
    } finally {
      setBusyKey(null);
    }
  };

  const handleReject = (ticket, key) => {
    rejectTicket(ticket);
    setRejectedKeys((prev) => [...prev, key]);
  };

  return (
    <Card
      title="Approval queue"
      icon={<ShieldCheck size={16} className="text-gate" />}
      action={<Badge tone="amber">{pending.length} awaiting review</Badge>}
    >
      {pending.length === 0 ? (
        <p className="text-[13px] text-paper-dim py-6 text-center">
          Nothing waiting on you right now.
        </p>
      ) : (
        <div className="space-y-3">
          {pending.map(({ ticket, key }) => (
            <div
              key={key}
              className="rounded-xl2 border border-gate/25 bg-gate-soft/40 p-4"
            >
              <div className="flex items-start justify-between gap-3">
                <div className="min-w-0">
                  <div className="text-[13.5px] font-semibold text-paper-hi">
                    {ticket.summary}
                  </div>
                  <div className="flex items-center gap-2 mt-2 flex-wrap">
                    <Badge tone={PRI_TONE[ticket.priority] || "teal"}>
                      {ticket.priority}
                    </Badge>
                    <span className="text-[12px] text-paper-dim">
                      {ticket.assignee || "Unassigned"}
                    </span>
                  </div>
                </div>
                <div className="flex items-center gap-2 shrink-0">
                  <Button
                    variant="success"
                    className="!px-3 !py-2"
                    disabled={busyKey === key}
                    onClick={() => handleApprove(ticket, key)}
                  >
                    {busyKey === key ? (
                      <Loader2 size={14} className="animate-spin" />
                    ) : (
                      <Check size={14} />
                    )}
                  </Button>
                  <Button
                    variant="danger"
                    className="!px-3 !py-2"
                    onClick={() => handleReject(ticket, key)}
                  >
                    <X size={14} />
                  </Button>
                </div>
              </div>
              {errorByKey[key] && (
                <div className="flex items-start gap-2 mt-3 pt-3 border-t border-ink-line text-[12px] text-signal-red">
                  <AlertTriangle size={13} className="shrink-0 mt-0.5" />
                  {errorByKey[key]}
                </div>
              )}
            </div>
          ))}
        </div>
      )}

      {approvedTickets.length > 0 && (
        <div className="mt-6 pt-5 border-t border-ink-line">
          <div className="eyebrow mb-3">Approved & created</div>
          <div className="space-y-2.5">
            {approvedTickets.map((t, i) => (
              <div
                key={i}
                className="flex items-center justify-between gap-3 rounded-lg bg-verified-soft px-3.5 py-2.5"
              >
                <span className="text-[12.5px] text-verified font-medium truncate">
                  {t.Task}
                </span>
                {t.Ticket_URL && (
                  <a
                    href={t.Ticket_URL}
                    target="_blank"
                    rel="noreferrer"
                    className="flex items-center gap-1 text-[11.5px] text-verified shrink-0"
                  >
                    {t.Ticket_ID} <ExternalLink size={11} />
                  </a>
                )}
              </div>
            ))}
          </div>
        </div>
      )}
    </Card>
  );
}