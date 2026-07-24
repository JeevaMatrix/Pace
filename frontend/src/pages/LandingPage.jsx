import { Link } from "react-router-dom";
import {
  ShieldCheck,
  ArrowRight,
  Video,
  FileText,
  Users,
  Ticket,
  Check,
  Mic,
  GitBranch,
  Radio,
} from "lucide-react";
import Button from "../components/ui/Button";
import ApprovalGateCard from "../components/landing/ApprovalGateCard";
import { useAuth } from "../context/AuthContext";

const STAGES = [
  {
    n: "01",
    icon: Video,
    title: "Capture",
    body: "Upload a meeting recording, or point PACE at a project's history — audio or video, in.",
  },
  {
    n: "02",
    icon: FileText,
    title: "Understand",
    body: "Transcribed, cleaned of filler and false starts, then summarized in plain language.",
  },
  {
    n: "03",
    icon: Users,
    title: "Structure",
    body: "Tasks extracted, owners suggested by skill and current workload, sprint fit checked.",
  },
  {
    n: "04",
    icon: ShieldCheck,
    title: "Gate",
    body: "Every draft ticket sits in an approval queue. Nothing moves without a person's yes.",
    highlight: true,
  },
  {
    n: "05",
    icon: Ticket,
    title: "Ship",
    body: "Approved tickets are created for real in Jira or Plane, linked back to the meeting.",
  },
];

const INTEGRATIONS = [
  "Microsoft Teams",
  "Jira",
  "Plane",
  "Azure OpenAI",
  "Gemini",
  "Ollama",
];

const ROADMAP = [
  {
    icon: Radio,
    title: "Live meeting join",
    body: "Reading a meeting directly instead of a recording uploaded afterward, via the Microsoft Graph API.",
  },
  {
    icon: Users,
    title: "Real team directory",
    body: "Swapping the demo employee data driving owner suggestions for your team's actual directory.",
  },
  {
    icon: Mic,
    title: "Sharper transcription",
    body: "Tightening transcription accuracy further, since every downstream step builds on it.",
  },
];

function NavLink({ href, children }) {
  return (
    <a
      href={href}
      className="text-[13px] font-medium text-paper-mid hover:text-paper-hi transition"
    >
      {children}
    </a>
  );
}

export default function LandingPage() {
  const { user } = useAuth();

  return (
    <div className="bg-ink-950 text-paper-hi">
      {/* ================= NAV ================= */}
      <header className="sticky top-0 z-30 border-b border-ink-line/70 bg-ink-950/85 backdrop-blur">
        <div className="max-w-6xl mx-auto px-6 h-16 flex items-center justify-between">
          <div className="flex items-center gap-2.5">
            <div className="w-8 h-8 rounded-lg bg-gate-soft border border-gate/30 flex items-center justify-center">
              <ShieldCheck size={16} className="text-gate" />
            </div>
            <span className="font-display font-semibold text-[15px] leading-none">
              PACE
            </span>
          </div>

          <nav className="hidden md:flex items-center gap-7">
            <NavLink href="#how-it-works">How it works</NavLink>
            <NavLink href="#gate">The approval gate</NavLink>
            <NavLink href="#roadmap">Roadmap</NavLink>
          </nav>

          <div className="flex items-center gap-3">
            {user ? (
              <Link to="/app/upload">
                <Button variant="primary" className="!px-4 !py-2">
                  Go to dashboard <ArrowRight size={14} />
                </Button>
              </Link>
            ) : (
              <>
                <Link
                  to="/login"
                  className="hidden sm:block text-[13px] font-medium text-paper-mid hover:text-paper-hi transition"
                >
                  Log in
                </Link>
                <Link to="/register">
                  <Button variant="primary" className="!px-4 !py-2">
                    Get started
                  </Button>
                </Link>
              </>
            )}
          </div>
        </div>
      </header>

      {/* ================= HERO ================= */}
      <section className="max-w-6xl mx-auto px-6 pt-16 pb-24 md:pt-24 md:pb-32 grid md:grid-cols-2 gap-14 items-center">
        <div>
          <span className="eyebrow text-gate">
            Recording in. Reviewed tickets out.
          </span>
          <h1 className="font-display text-[38px] sm:text-[46px] leading-[1.08] font-semibold mt-4 tracking-tight">
            Meetings decide things.
            <br />
            Tickets is where they{" "}
            <span className="text-paper-dim">usually get lost.</span>
          </h1>
          <p className="text-[15.5px] text-paper-mid leading-relaxed mt-5 max-w-md">
            PACE turns a meeting recording into drafted, owner-assigned
            tickets — summarized, sprint-checked, and ready to review. Nothing
            reaches Jira or Plane until a person approves it.
          </p>

          <div className="flex flex-wrap items-center gap-3 mt-8">
            <Link to="/register">
              <Button variant="primary">
                Get started <ArrowRight size={15} />
              </Button>
            </Link>
            <a href="#gate">
              <Button variant="ghost">See the approval gate</Button>
            </a>
          </div>

          <div className="flex items-center gap-2 text-[12px] text-paper-dim mt-8">
            <span className="w-1.5 h-1.5 rounded-full bg-verified motion-safe:animate-pulseGate" />
            Every ticket waits for a human sign-off
          </div>
        </div>

        <div className="flex justify-center md:justify-end">
          <ApprovalGateCard />
        </div>
      </section>

      {/* ================= PROBLEM ================= */}
      <section className="border-y border-ink-line/70 bg-ink-900/40">
        <div className="max-w-6xl mx-auto px-6 py-20 grid md:grid-cols-2 gap-12 items-center">
          <div>
            <span className="eyebrow">The quiet tax</span>
            <h2 className="font-display text-[26px] sm:text-[30px] font-semibold mt-3 leading-tight">
              Someone has to remember the meeting and write it up.
            </h2>
            <p className="text-[14.5px] text-paper-mid leading-relaxed mt-4 max-w-md">
              It's tedious, it's inconsistent depending on who's writing it,
              and half the time it just doesn't happen — decisions made in a
              meeting quietly evaporate instead of becoming tracked work.
              PACE is built for that specific gap, not as a general-purpose
              summarizer.
            </p>
          </div>

          <div className="panel p-5 font-mono text-[12px] leading-relaxed">
            <div className="eyebrow mb-3">cleaned transcript · excerpt</div>
            <p className="text-paper-mid">
              <span className="text-paper-dim">00:14:02</span> — we should fix
              the token refresh bug before the next release
            </p>
            <p className="text-paper-mid mt-2">
              <span className="text-paper-dim">00:14:19</span> — Aria, can you
              take that one, you touched that file last
            </p>
            <p className="text-paper-mid mt-2">
              <span className="text-paper-dim">00:14:26</span> — yeah works
              for me, should fit in this sprint
            </p>
            <div className="hairline-gradient my-3" />
            <p className="text-verified flex items-center gap-1.5">
              <Check size={13} /> 1 task drafted → PACE-014
            </p>
          </div>
        </div>
      </section>

      {/* ================= HOW IT WORKS ================= */}
      <section id="how-it-works" className="max-w-6xl mx-auto px-6 py-24 scroll-mt-16">
        <div className="max-w-lg">
          <span className="eyebrow">How it works</span>
          <h2 className="font-display text-[28px] sm:text-[32px] font-semibold mt-3">
            A pipeline, not one black-box call.
          </h2>
          <p className="text-[14.5px] text-paper-mid leading-relaxed mt-3">
            Five stages, in order. The fourth is the one PACE was actually
            built around.
          </p>
        </div>

        <div className="mt-12 grid md:grid-cols-5 gap-4">
          {STAGES.map(({ n, icon: Icon, title, body, highlight }, i) => (
            <div key={n} className="relative">
              {i > 0 && (
                <div className="hidden md:block absolute -left-2.5 top-8 w-4 h-px bg-ink-line" />
              )}
              <div
                className={`panel p-5 h-full ${
                  highlight ? "border-gate/50 shadow-gate" : ""
                }`}
              >
                <div className="flex items-center justify-between mb-4">
                  <span className="font-mono text-[11px] text-paper-dim">
                    {n}
                  </span>
                  <Icon
                    size={16}
                    className={highlight ? "text-gate" : "text-paper-dim"}
                  />
                </div>
                <h3
                  className={`font-display text-[14.5px] font-semibold ${
                    highlight ? "text-gate" : "text-paper-hi"
                  }`}
                >
                  {title}
                </h3>
                <p className="text-[12.5px] text-paper-mid leading-relaxed mt-2">
                  {body}
                </p>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* ================= THE GATE / TRUST ================= */}
      <section
        id="gate"
        className="border-y border-ink-line/70 bg-ink-900/40 scroll-mt-16"
      >
        <div className="max-w-3xl mx-auto px-6 py-24 text-center">
          <span className="eyebrow text-gate justify-center flex items-center gap-2">
            <ShieldCheck size={13} /> Design decision, not an afterthought
          </span>
          <h2 className="font-display text-[26px] sm:text-[32px] font-semibold mt-4 leading-snug">
            An AI that can silently write into your real project tracker
            is a risk, not a feature.
          </h2>
          <p className="text-[14.5px] text-paper-mid leading-relaxed mt-5 max-w-xl mx-auto">
            PACE drafts. It never commits on its own. Every ticket —
            however confident the pipeline is — waits in a queue for a
            person: the project owner, or whoever they've specifically
            delegated that authority to. The fix for an AI getting something
            wrong isn't "trust the AI more." It's keeping a human in the loop
            by design.
          </p>
        </div>
      </section>

      {/* ================= INTEGRATIONS ================= */}
      <section className="max-w-6xl mx-auto px-6 py-20">
        <div className="text-center max-w-lg mx-auto">
          <span className="eyebrow">Fits what your team already uses</span>
          <p className="text-[14px] text-paper-mid mt-3">
            No new workflow to adopt — PACE sits between the meeting you
            already have and the tracker you already use.
          </p>
        </div>
        <div className="flex flex-wrap justify-center gap-3 mt-8">
          {INTEGRATIONS.map((name) => (
            <span
              key={name}
              className="font-mono text-[12px] text-paper-mid border border-ink-line rounded-full px-4 py-2 bg-ink-850"
            >
              {name}
            </span>
          ))}
        </div>
      </section>

      {/* ================= ROADMAP ================= */}
      <section
        id="roadmap"
        className="max-w-6xl mx-auto px-6 py-20 scroll-mt-16"
      >
        <span className="eyebrow">Where it's headed</span>
        <h2 className="font-display text-[26px] sm:text-[30px] font-semibold mt-3">
          What's working today, and what's next.
        </h2>

        <div className="grid md:grid-cols-3 gap-5 mt-10">
          {ROADMAP.map(({ icon: Icon, title, body }) => (
            <div key={title} className="panel p-5">
              <div className="w-9 h-9 rounded-lg bg-ink-800 border border-ink-line flex items-center justify-center mb-4">
                <Icon size={16} className="text-paper-mid" />
              </div>
              <h3 className="font-display text-[14.5px] font-semibold text-paper-hi">
                {title}
              </h3>
              <p className="text-[12.5px] text-paper-mid leading-relaxed mt-2">
                {body}
              </p>
            </div>
          ))}
        </div>
      </section>

      {/* ================= FINAL CTA ================= */}
      <section className="border-t border-ink-line/70">
        <div className="max-w-6xl mx-auto px-6 py-24 text-center">
          <GitBranch size={20} className="text-gate mx-auto mb-5" />
          <h2 className="font-display text-[28px] sm:text-[34px] font-semibold">
            Give PACE your next meeting.
          </h2>
          <p className="text-[14.5px] text-paper-mid mt-3">
            Recording in. Reviewed tickets out. You decide what ships.
          </p>
          <Link to="/register" className="inline-block mt-8">
            <Button variant="primary">
              Get started <ArrowRight size={15} />
            </Button>
          </Link>
        </div>
      </section>

      {/* ================= FOOTER ================= */}
      <footer className="border-t border-ink-line/70">
        <div className="max-w-6xl mx-auto px-6 py-8 flex flex-col sm:flex-row items-center justify-between gap-4">
          <div className="flex items-center gap-2 text-[12.5px] text-paper-dim">
            <ShieldCheck size={14} className="text-paper-dim" />
            PACE — Project Automation &amp; Coordination Engine
          </div>
          <Link
            to="/login"
            className="text-[12.5px] text-paper-dim hover:text-paper-hi transition"
          >
            Log in →
          </Link>
        </div>
      </footer>
    </div>
  );
}