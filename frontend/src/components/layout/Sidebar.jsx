import { NavLink } from "react-router-dom";
import {
  Upload,
  LayoutDashboard,
  FileText,
  Users,
  CheckSquare,
  Ticket,
  BarChart2,
  ShieldCheck,
  Bot,
} from "lucide-react";
import { usePipeline } from "../../context/PipelineContext";

const NAV = [
  { to: "/app/projects", icon: Bot, label: "Projects & bots" },
  { to: "/app/upload", icon: Upload, label: "Upload meeting" },
  { to: "/app/overview", icon: LayoutDashboard, label: "Overview" },
  { to: "/app/summary", icon: FileText, label: "Summary" },
  { to: "/app/tasks", icon: CheckSquare, label: "Tasks" },
  { to: "/app/team", icon: Users, label: "Team" },
  { to: "/app/tickets", icon: Ticket, label: "Tickets & approval" },
  { to: "/app/insights", icon: BarChart2, label: "Insights" },
];

export default function Sidebar() {
  const { generatedTickets, approvedTickets } = usePipeline();
  const pendingCount = Math.max(
    (generatedTickets?.length || 0) - (approvedTickets?.length || 0),
    0
  );

  return (
    <aside className="w-[248px] shrink-0 bg-ink-900 border-r border-ink-line flex flex-col h-screen sticky top-0">
      <div className="px-5 pt-6 pb-5 border-b border-ink-line">
        <div className="flex items-center gap-2.5">
          <div className="w-9 h-9 rounded-lg bg-gate-soft border border-gate/30 flex items-center justify-center">
            <ShieldCheck size={18} className="text-gate" />
          </div>
          <div>
            <div className="font-display font-semibold text-[15px] text-paper-hi leading-none">
              PACE
            </div>
            <div className="text-[10.5px] text-paper-dim mt-1">
              Coordination Engine
            </div>
          </div>
        </div>
      </div>

      <nav className="flex-1 px-3 py-4 space-y-1 overflow-y-auto">
        {NAV.map(({ to, icon: Icon, label }) => (
          <NavLink
            key={to}
            to={to}
            className={({ isActive }) =>
              `flex items-center justify-between gap-2 px-3 py-2.5 rounded-lg text-[13px] font-medium transition ${
                isActive
                  ? "bg-ink-700 text-paper-hi"
                  : "text-paper-mid hover:bg-ink-800 hover:text-paper-hi"
              }`
            }
          >
            <span className="flex items-center gap-2.5">
              <Icon size={16} />
              {label}
            </span>
            {to === "/app/tickets" && pendingCount > 0 && (
              <span className="text-[10px] font-bold bg-gate text-ink-950 rounded-full w-5 h-5 flex items-center justify-center">
                {pendingCount}
              </span>
            )}
          </NavLink>
        ))}
      </nav>

      <div className="px-4 py-4 border-t border-ink-line">
        <div className="flex items-center gap-2 text-[11px] text-paper-dim">
          <span className="w-1.5 h-1.5 rounded-full bg-verified animate-pulseGate" />
          Every ticket waits for a human sign-off
        </div>
      </div>
    </aside>
  );
}
