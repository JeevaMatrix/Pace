import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { Mail, Lock, User, UserPlus, AlertCircle } from "lucide-react";
import { useAuth } from "../context/AuthContext";
import AuthSidePanel from "../components/layout/AuthSidePanel";
import Button from "../components/ui/Button";

export default function RegisterPage() {
  const { register, authError } = useAuth();
  const navigate = useNavigate();
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [submitting, setSubmitting] = useState(false);

  const onSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    const ok = await register(name, email, password);
    setSubmitting(false);
    if (ok) navigate("/app/upload", { replace: true });
  };

  return (
    <div className="min-h-screen flex bg-ink-950">
      <AuthSidePanel />

      <div className="flex-1 flex items-center justify-center px-8 py-14">
        <div className="w-full max-w-sm">
          <h2 className="font-display text-[24px] font-semibold text-paper-hi">
            Create your account
          </h2>
          <p className="text-[13.5px] text-paper-dim mt-1.5">
            You'll be able to upload meetings and review tickets right away.
          </p>

          {authError && (
            <div className="mt-5 flex items-start gap-2 px-3.5 py-3 rounded-lg bg-signal-redsoft text-signal-red text-[12.5px]">
              <AlertCircle size={15} className="shrink-0 mt-0.5" />
              {authError}
            </div>
          )}

          <form onSubmit={onSubmit} className="mt-6 space-y-4">
            <div>
              <label className="text-[12px] font-medium text-paper-mid">
                Full name
              </label>
              <div className="mt-1.5 relative">
                <User
                  size={16}
                  className="absolute left-3.5 top-1/2 -translate-y-1/2 text-paper-dim"
                />
                <input
                  type="text"
                  required
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  placeholder="Jeevanandh R"
                  className="w-full bg-ink-850 border border-ink-line rounded-lg pl-10 pr-3.5 py-2.5 text-[13.5px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
                />
              </div>
            </div>

            <div>
              <label className="text-[12px] font-medium text-paper-mid">
                Work email
              </label>
              <div className="mt-1.5 relative">
                <Mail
                  size={16}
                  className="absolute left-3.5 top-1/2 -translate-y-1/2 text-paper-dim"
                />
                <input
                  type="email"
                  required
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  placeholder="you@mindsprint.digital"
                  className="w-full bg-ink-850 border border-ink-line rounded-lg pl-10 pr-3.5 py-2.5 text-[13.5px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
                />
              </div>
            </div>

            <div>
              <label className="text-[12px] font-medium text-paper-mid">
                Password
              </label>
              <div className="mt-1.5 relative">
                <Lock
                  size={16}
                  className="absolute left-3.5 top-1/2 -translate-y-1/2 text-paper-dim"
                />
                <input
                  type="password"
                  required
                  minLength={8}
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder="At least 8 characters"
                  className="w-full bg-ink-850 border border-ink-line rounded-lg pl-10 pr-3.5 py-2.5 text-[13.5px] text-paper-hi placeholder:text-paper-dim outline-none focus:border-gate/60"
                />
              </div>
            </div>

            <Button type="submit" disabled={submitting} className="w-full mt-2">
              <UserPlus size={15} />
              {submitting ? "Creating account…" : "Create account"}
            </Button>
          </form>

          <p className="text-[13px] text-paper-dim mt-6 text-center">
            Already have an account?{" "}
            <Link to="/login" className="text-gate-hi font-medium hover:underline">
              Sign in
            </Link>
          </p>
        </div>
      </div>
    </div>
  );
}
