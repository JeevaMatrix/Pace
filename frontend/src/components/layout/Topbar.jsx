import { useEffect, useRef, useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import { Wifi, ChevronDown, LogOut, User, Sun, Moon } from "lucide-react";
import { useAuth } from "../../context/AuthContext";
import { useTheme } from "../../context/ThemeContext";

const TITLES = {
  "/app/projects": ["Projects & bots", "One bot per project — pick which one you're feeding"],
  "/app/upload": ["Upload meeting", "Turn a recording into a reviewed set of tickets"],
  "/app/overview": ["Overview", "Where this meeting's output stands right now"],
  "/app/summary": ["Summary & transcript", "What the AI heard and how it read it"],
  "/app/tasks": ["Extracted tasks", "Action items pulled from the conversation"],
  "/app/team": ["Team recommendations", "Who PACE thinks should own each task, and why"],
  "/app/tickets": ["Tickets & approval", "Nothing reaches Jira without a yes here"],
  "/app/insights": ["Insights", "Workload spread and AI-generated notes"],
  "/app/profile": ["Profile", "Your account details"],
};

export default function Topbar() {
  const location = useLocation();
  const navigate = useNavigate();
  const { user, logout } = useAuth();
  const { theme, toggleTheme } = useTheme();
  const [menuOpen, setMenuOpen] = useState(false);
  const menuRef = useRef(null);
  const [title, subtitle] = TITLES[location.pathname] || ["PACE", ""];
  const today = new Date().toLocaleDateString("en-IN", {
    day: "numeric",
    month: "long",
    year: "numeric",
  });

  // Close on click-outside and on Escape — without this the menu had no
  // way to dismiss itself except clicking the same toggle button again,
  // which read as broken/stuck open when a click landed anywhere else.
  useEffect(() => {
    if (!menuOpen) return;
    const onClick = (e) => {
      if (menuRef.current && !menuRef.current.contains(e.target)) {
        setMenuOpen(false);
      }
    };
    const onKey = (e) => {
      if (e.key === "Escape") setMenuOpen(false);
    };
    document.addEventListener("mousedown", onClick);
    document.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("mousedown", onClick);
      document.removeEventListener("keydown", onKey);
    };
  }, [menuOpen]);

  const initials = (user?.name || "P A")
    .split(" ")
    .map((n) => n[0])
    .join("")
    .substring(0, 2)
    .toUpperCase();

  return (
    <header className="sticky top-0 z-20 bg-ink-950/90 backdrop-blur border-b border-ink-line px-8 py-5 flex items-center justify-between">
      <div>
        <h1 className="font-display text-[19px] font-semibold text-paper-hi">
          {title}
        </h1>
        {subtitle && (
          <p className="text-[12.5px] text-paper-dim mt-0.5">{subtitle}</p>
        )}
      </div>

      <div className="flex items-center gap-5">
        <div className="hidden md:flex items-center gap-2 text-[12px] text-paper-dim">
          <Wifi size={14} className="text-verified" />
          Backend connected · {today}
        </div>

        <button
          onClick={toggleTheme}
          aria-label={theme === "light" ? "Switch to dark mode" : "Switch to light mode"}
          title={theme === "light" ? "Switch to dark mode" : "Switch to light mode"}
          className="w-9 h-9 flex items-center justify-center rounded-lg border border-ink-line text-paper-mid hover:text-paper-hi hover:bg-ink-800 transition"
        >
          {theme === "light" ? <Moon size={15} /> : <Sun size={15} />}
        </button>

        <div className="relative" ref={menuRef}>
          <button
            onClick={() => setMenuOpen((v) => !v)}
            aria-expanded={menuOpen}
            aria-haspopup="menu"
            className="flex items-center gap-2 pl-1 pr-2 py-1 rounded-lg hover:bg-ink-800 transition"
          >
            <div className="w-8 h-8 rounded-full bg-signal-violetsoft text-signal-violet flex items-center justify-center text-[12px] font-bold">
              {initials}
            </div>
            <ChevronDown
              size={14}
              className={`text-paper-dim transition-transform ${menuOpen ? "rotate-180" : ""}`}
            />
          </button>
          {menuOpen && (
            <div
              role="menu"
              className={`absolute right-0 top-full mt-2 w-56 z-30 rounded-xl shadow-lg p-1.5 border ${
                theme === "dark"
                  ? "bg-gray-900 border-gray-700"
                  : "bg-white border-black"
              }`}
            >
              <div className="px-3 py-2 border-b border-ink-line mb-1">
                <div className="text-[13px] font-semibold text-paper-hi truncate">
                  {user?.name || "Signed in"}
                </div>
                <div className="text-[11px] text-paper-dim truncate">
                  {user?.email || ""}
                </div>
              </div>
              <button
                onClick={() => {
                  setMenuOpen(false);
                  navigate("/app/profile");
                }}
                className="w-full flex items-center gap-2 px-3 py-2 rounded-md text-[13px] text-paper-mid hover:bg-ink-800 hover:text-paper-hi transition"
              >
                <User size={14} /> Profile
              </button>
              <button
                onClick={() => {
                  setMenuOpen(false);
                  logout();
                  navigate("/login");
                }}
                className="w-full flex items-center gap-2 px-3 py-2 rounded-md text-[13px] text-signal-red hover:bg-signal-redsoft transition"
              >
                <LogOut size={14} /> Sign out
              </button>
            </div>
          )}
        </div>
      </div>
    </header>
  );
}
