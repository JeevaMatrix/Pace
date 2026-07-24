# PACE — Bot-integrated build

## Your architecture question: one bot per project vs. one shared bot

**One bot per project — you're right, and that's what's built.** A shared
bot means every project's meeting context (people, history, tickets) sits
in the same memory, and the LLM has to figure out on every turn which
project a sentence belongs to — that's exactly the kind of ambiguity that
produces wrong assignments and cross-project leakage. A bot per project
keeps each one's context isolated and lets `project_memory` (already in
your schema) actually mean something per project instead of being a shared
pool. Cost is a non-issue here — a "bot" is a DB row + a provider session,
not a running process per project.

Enforced in `repositories/project_repository.py`: `bots.project_id` is
`UNIQUE`, so a project can't accidentally end up with two bots, and
creating a project auto-creates its one bot.

## What's real vs. stubbed

| Piece | Status |
|---|---|
| Manual upload → full pipeline (audio) | **Works today** |
| Manual upload → screen understanding (video) | **Works today**, needs `ffmpeg` + `ollama pull llava` locally (free) |
| Auth (register/login/JWT) | **Works today** |
| Projects + one bot per project | **Works today** |
| Live bot joins a real Teams meeting | **Stubbed** — needs Graph API credentials Mindsprint said they'll provide. See `bots/bot_provider.py` — the join/leave interface is built, `TeamsLiveBotProvider.join()` raises `NotImplementedError` with exactly what's missing. When credentials land, only that one class needs real code; nothing else in the app changes. |

Manager said only the bot matters, not transcript-fetch APIs — so this
build has no Graph transcript-download code. It's built so that dropping
in live Graph credentials later is a small, contained change.

## Run it

**Backend**
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp ../.env.example .env
# needs: ollama running locally, `ollama pull qwen3:8b` (text) and
# `ollama pull llava` (screen vision), ffmpeg on PATH for video uploads
uvicorn main:app --reload
```

**Frontend**
```bash
cd frontend
npm install
cp .env.example .env
npm start
```

Sign up at `/register`, land on **Projects & bots**, create a project
(this creates its bot), set it active, then go to **Upload meeting** and
drop an audio or video file — video also runs screen understanding.
"Start" under Live bot join will correctly tell you it's not wired yet
until Graph credentials exist.

## Fixed this round

- **`[WinError 2] The system cannot find the file specified` on upload** —
  Whisper shells out to `ffmpeg` for every format, including `.wav`. The
  code assumed a portable `ffmpeg.exe` bundled at `ffmpeg/bin/`, but that
  binary was never actually in the repo (only a LICENSE file was).
  `speech/transcription_agent.py` now checks for that bundled copy, falls
  back to system PATH, and — if neither exists — fails with a clear message
  instead of a bare WinError. **Fix on your machine:** install ffmpeg
  (`winget install ffmpeg` on Windows, `brew install ffmpeg` on Mac) and
  open a new terminal so PATH picks it up. `vision/screen_vision_service.py`
  uses the same resolution logic for video frame extraction.
- **Inconsistent `projects` schema** — the previous intern's codebase had a
  dead, unused `projects` table (`manager`/`status`/`current_sprint`
  columns, created by `database.py`, referenced nowhere) sitting alongside
  the new bot-feature `projects` table (`created_by`/`created_at` columns).
  Both existed at once. Removed the dead one entirely (`create_projects_table()`
  in `database.py`, `models/project.py`) — there's now exactly one
  `projects` table, one schema, used everywhere.

## Switching LLM providers (Ollama ↔ Gemini ↔ Azure OpenAI)

One env var: `LLM_PROVIDER=ollama` (default, free/local, currently
blocked on your network), `LLM_PROVIDER=gemini` (free tier, cloud —
different vendor than Ollama, worth trying since your network's block
might be Ollama-specific rather than "all AI tools"), or
`LLM_PROVIDER=azure_openai` (production, needs Mindsprint's credentials).

**Gemini specifics** (`.env`: just `GEMINI_API_KEY`, free at
https://aistudio.google.com/apikey, no credit card): it accepts audio
directly as input, so unlike Ollama or Azure it covers all three needs
— text, vision, *and* transcription — off one API key. Uses Flash
models by default; Gemini's Pro tier moved behind billing in 2026, Flash
stayed free. One real caveat before using it on actual meetings: Google's
free-tier terms allow using your prompts/responses to improve their
models — no data-privacy guarantee like paid tiers get. Fine for a demo
with placeholder audio; flag it before running real internal meetings
through it.

That's the whole switch — verified by loading each provider directly
with no other code changes.

How this is possible without touching every file: all text-LLM calls
already funneled through one function (`llm/llm_provider.py`'s
`get_llm_response` — Jeevanandh R had already set this up well). Extended
that same pattern to vision and transcription:

```
llm/base_provider.py       — the interface (generate_text / analyze_image / transcribe)
llm/ollama_provider.py     — local, free, needs models actually downloaded
llm/gemini_provider.py     — cloud, free tier, one key covers text+vision+audio
llm/azure_openai_provider.py — production; one GPT-4o deployment covers
                                 both text and vision since it's multimodal,
                                 plus a Whisper deployment for transcription
llm/provider_factory.py    — reads LLM_PROVIDER, hands back the right one
```

`vision/screen_vision_service.py` and `graph/nodes/transcription_node.py`
now call `get_llm_provider()` instead of `ollama` or `whisper` directly —
they don't know or care which provider is active.


Every project now has members, not open access:
- Creating a project makes you its **owner**.
- `GET /api/projects` only returns projects you're a member of.
- Only the owner can add teammates (`POST /api/projects/{id}/members`,
  by email — they need to have registered already).
- Non-members get a 404 on a project's routes, not a 403 — so you can't
  even confirm a project exists if you're not on it.


- `backend/auth/` — new: JWT auth, matches the contract the frontend
  already expected.
- `backend/bots/` — new: project/bot repository, bot provider interface
  (mirrors the existing Jira/Plane `provider_factory` pattern on
  purpose), routes.
- `backend/vision/screen_vision_service.py` — new: frame sampling +
  local vision model for the video upload path.
- `backend/main.py` — two routers registered, CORS opened for CRA's
  port 3000 alongside the old Vite 5173.
- `frontend/src/pages/ProjectsPage.jsx`, `context/ProjectContext.jsx`,
  `api/projects.js` — new.
- `frontend/src/components/dashboard/AudioUploader.jsx` — now posts to
  the active project's bot endpoint when one is selected, falls back to
  the old unscoped endpoint otherwise.
