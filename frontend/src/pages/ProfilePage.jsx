import { useState } from "react";
import { User, Mail, ShieldCheck, Calendar, Sun, Moon, Loader2, LogOut } from "lucide-react";
import { useAuth } from "../context/AuthContext";
import { useTheme } from "../context/ThemeContext";
import { useNavigate } from "react-router-dom";
import Card from "../components/ui/Card";
import Badge from "../components/ui/Badge";
import Button from "../components/ui/Button";

function initialsOf(name) {
  return (name || "P A")
    .split(" ")
    .map((n) => n[0])
    .join("")
    .substring(0, 2)
    .toUpperCase();
}

export default function ProfilePage() {
  const { user, updateName, changePassword, logout } = useAuth();
  const { theme, toggleTheme } = useTheme();
  const navigate = useNavigate();

  const [name, setName] = useState(user?.name || "");
  const [nameBusy, setNameBusy] = useState(false);
  const [nameMsg, setNameMsg] = useState("");

  const [pwOpen, setPwOpen] = useState(false);
  const [currentPw, setCurrentPw] = useState("");
  const [newPw, setNewPw] = useState("");
  const [pwBusy, setPwBusy] = useState(false);
  const [pwMsg, setPwMsg] = useState("");

  const memberSince = user?.created_at
    ? new Date(user.created_at * 1000).toLocaleDateString("en-IN", {
        month: "long",
        year: "numeric",
      })
    : null;

  const onSaveName = async () => {
    if (!name.trim() || name === user?.name) return;
    setNameBusy(true);
    setNameMsg("");
    try {
      await updateName(name.trim());
      setNameMsg("Saved.");
    } catch (err) {
      setNameMsg(err?.response?.data?.detail || "Couldn't save that.");
    } finally {
      setNameBusy(false);
    }
  };

  const onChangePassword = async () => {
    if (!currentPw || !newPw) return;
    setPwBusy(true);
    setPwMsg("");
    try {
      await changePassword(currentPw, newPw);
      setPwMsg("Password updated.");
      setCurrentPw("");
      setNewPw("");
    } catch (err) {
      setPwMsg(err?.response?.data?.detail || "Couldn't change your password.");
    } finally {
      setPwBusy(false);
    }
  };

  return (
    <div className="max-w-2xl space-y-6 animate-rise">
      <Card>
        <div className="flex items-center gap-4">
          <div className="w-16 h-16 rounded-full bg-signal-violetsoft text-signal-violet flex items-center justify-center text-[20px] font-bold shrink-0">
            {initialsOf(user?.name)}
          </div>
          <div className="min-w-0">
            <h2 className="font-display text-[19px] font-semibold text-paper-hi truncate">
              {user?.name || "Signed in"}
            </h2>
            <p className="text-[13px] text-paper-dim truncate">{user?.email}</p>
          </div>
        </div>

        <div className="hairline-gradient my-5" />

        <div className="space-y-3 text-[13px]">
          <div className="flex items-center gap-2.5 text-paper-mid">
            <Mail size={14} className="text-paper-dim" />
            {user?.email}
          </div>
          <div className="flex items-center gap-2.5 text-paper-mid">
            <ShieldCheck size={14} className="text-paper-dim" />
            <Badge tone="neutral">{user?.role || "member"}</Badge>
          </div>
          {memberSince && (
            <div className="flex items-center gap-2.5 text-paper-mid">
              <Calendar size={14} className="text-paper-dim" />
              Member since {memberSince}
            </div>
          )}
        </div>
      </Card>

      <Card>
        <h3 className="eyebrow mb-3">Display name</h3>
        <div className="flex gap-2">
          <div className="flex-1 relative">
            <User size={14} className="absolute left-3 top-1/2 -translate-y-1/2 text-paper-dim" />
            <input
              value={name}
              onChange={(e) => setName(e.target.value)}
              className="w-full bg-ink-850 border border-ink-line rounded-lg pl-9 pr-3 py-2.5 text-[13px] text-paper-hi outline-none focus:border-gate/60"
            />
          </div>
          <Button
            variant="ghost"
            disabled={nameBusy || !name.trim() || name === user?.name}
            onClick={onSaveName}
          >
            {nameBusy ? <Loader2 size={14} className="animate-spin" /> : "Save"}
          </Button>
        </div>
        {nameMsg && <p className="text-[11.5px] text-paper-dim mt-2">{nameMsg}</p>}
      </Card>

      <Card>
        <button
          onClick={() => setPwOpen((v) => !v)}
          className="eyebrow"
        >
          Change password
        </button>
        {pwOpen && (
          <div className="mt-3 space-y-2">
            <input
              type="password"
              value={currentPw}
              onChange={(e) => setCurrentPw(e.target.value)}
              placeholder="Current password"
              className="w-full bg-ink-850 border border-ink-line rounded-lg px-3 py-2.5 text-[13px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
            />
            <input
              type="password"
              value={newPw}
              onChange={(e) => setNewPw(e.target.value)}
              placeholder="New password (min 8 characters)"
              className="w-full bg-ink-850 border border-ink-line rounded-lg px-3 py-2.5 text-[13px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
            />
            <Button
              variant="ghost"
              disabled={pwBusy || !currentPw || newPw.length < 8}
              onClick={onChangePassword}
            >
              {pwBusy ? <Loader2 size={14} className="animate-spin" /> : "Update password"}
            </Button>
            {pwMsg && <p className="text-[11.5px] text-paper-dim">{pwMsg}</p>}
          </div>
        )}
      </Card>

      <Card>
        <h3 className="eyebrow mb-3">Appearance</h3>
        <div className="flex items-center justify-between">
          <p className="text-[13px] text-paper-mid">
            {theme === "light" ? "Light mode" : "Dark mode"}
          </p>
          <Button variant="ghost" onClick={toggleTheme}>
            {theme === "light" ? <Moon size={14} /> : <Sun size={14} />}
            {theme === "light" ? "Switch to dark" : "Switch to light"}
          </Button>
        </div>
      </Card>

      <Button
        variant="danger"
        onClick={() => {
          logout();
          navigate("/login");
        }}
      >
        <LogOut size={14} /> Sign out
      </Button>
    </div>
  );
}
