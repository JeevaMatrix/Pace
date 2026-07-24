# PACE Frontend (redesigned)

Rebuilt from Vite → **Create React App** + **Tailwind CSS**, with a full
login/auth flow and a production-grade dashboard layout. Functionality
from the original dashboard is preserved 1:1 — every component reads the
same fields from the same `/api/process-meeting-audio` response — only the
UI and app structure changed.

## Run it

```bash
npm install
cp .env.example .env   # point REACT_APP_API_BASE_URL at your backend
npm start
```

## What changed structurally

- **Vite → CRA**: `react-scripts` build, `src/index.js` entry, same env
  var pattern (`REACT_APP_*` instead of `VITE_*`).
- **Routing added**: `react-router-dom`. Each old dashboard "tab" is now a
  real route under `/app/*` (`/app/upload`, `/app/overview`, `/app/tasks`,
  `/app/team`, `/app/tickets`, `/app/insights`, `/app/summary`).
- **Auth added**: `/login`, `/register`, `AuthContext` (JWT in
  localStorage, attached to every request via an axios interceptor),
  `ProtectedRoute` guarding `/app/*`.
- **State**: the old single `App.jsx` `useState` block is now
  `PipelineContext` — same fields, shared across routes instead of one
  giant switch statement.
- **Design system**: Tailwind tokens in `tailwind.config.js` (`ink-*`
  background scale, `gate` amber = "awaiting human approval" — the
  product's core idea, `verified` teal = confirmed/done). Space Grotesk
  for headings, Inter for body, IBM Plex Mono for IDs/timestamps.

## Auth contract the backend needs to implement next

The frontend already calls these — they don't exist on the backend yet
(confirmed: no `auth_routes.py` in the current codebase). This is the spec
for that work:

```
POST /api/auth/login     { email, password }        -> { access_token, user }
POST /api/auth/register  { name, email, password }   -> { access_token, user }
GET  /api/auth/me        (Bearer token)               -> { user }
```

`user` shape assumed: `{ id, name, email, role }`.

## Screen understanding (new)

`ScreenInsightsCard` renders `screen_insights` from the pipeline response,
if present. This is **not** a live meeting bot — see the note in that
component and in the chat — it's designed to run against a downloaded
Teams recording's video track (frames sampled + a vision model), reusing
the same Graph API recording download the transcript already needs. No
new infra, no bot registration, fits inside Option A.

```
screen_insights: [
  {
    timestamp_seconds: 142,
    label: "Code editor — auth_service.py",
    description: "Screen showed a JWT validation function mid-review.",
    tags: ["code", "auth"],
    linked_task: "Fix token refresh bug"   // optional
  }
]
```

## Not done yet (next session: backend + DB)

- Backend auth routes + Postgres `users` table + JWT issuing/verification
- Wiring `screen_insights` extraction (frame sampling + vision call)
- Role-based access if the approval queue should be restricted
