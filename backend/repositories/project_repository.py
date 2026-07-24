"""
Repository for `projects` and `bots`.

Design: **one bot per project**, not one shared bot and not one bot per
meeting. A project's bot is a long-lived identity that sits in on every
meeting for that project — that's what lets it build up project-specific
context over time (who's on it, what's been discussed before, which
tickets came from which meeting). A shared bot across projects would mix
that context together; a bot per *meeting* would throw the context away
between meetings on the same project. Enforced here with a UNIQUE
constraint on project_id in `bots`.
"""

import time

from database.connection import DatabaseConnection


class ProjectRepository:

    def __init__(self):
        self.connection = DatabaseConnection.get_connection()
        self.cursor = self.connection.cursor()
        self._ensure_tables()

    # Columns added on top of the original (name, description, created_by,
    # created_at) schema. Kept as ALTER TABLE migrations rather than baked
    # into CREATE TABLE so existing installs upgrade in place without
    # losing data — every column is nullable/defaulted so old rows stay valid.
    _PROJECT_DETAIL_COLUMNS = {
        "manager_name": "TEXT DEFAULT ''",
        "manager_email": "TEXT DEFAULT ''",
        "department": "TEXT DEFAULT ''",
        "client_name": "TEXT DEFAULT ''",
        "status": "TEXT DEFAULT 'Planning'",
        "priority": "TEXT DEFAULT 'Medium'",
        "start_date": "TEXT DEFAULT ''",
        "target_end_date": "TEXT DEFAULT ''",
        "updated_at": "REAL",
        "updated_by": "INTEGER",
        # The manager/owner can hand off ticket-approval authority to one
        # specific person (a lead, a BA) instead of approving everything
        # themselves. NULL means "no delegate set — only the owner can
        # approve", which is the safe default.
        "approver_id": "INTEGER",
    }

    def _ensure_tables(self):
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT DEFAULT '',
                created_by INTEGER,
                created_at REAL NOT NULL
            )
            """
        )
        self._migrate_project_columns()
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS bots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER NOT NULL UNIQUE,
                name TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'inactive',
                provider TEXT NOT NULL DEFAULT 'manual_upload',
                created_at REAL NOT NULL,
                FOREIGN KEY (project_id) REFERENCES projects(id)
            )
            """
        )
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS bot_meetings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                bot_id INTEGER NOT NULL,
                project_id INTEGER NOT NULL,
                title TEXT DEFAULT '',
                source TEXT NOT NULL DEFAULT 'manual_upload',
                pipeline_meeting_id TEXT,
                created_at REAL NOT NULL,
                FOREIGN KEY (bot_id) REFERENCES bots(id)
            )
            """
        )
        self._migrate_bot_meetings_columns()
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS project_members (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                role TEXT NOT NULL DEFAULT 'member',
                added_at REAL NOT NULL,
                UNIQUE(project_id, user_id),
                FOREIGN KEY (project_id) REFERENCES projects(id)
            )
            """
        )
        # Audit-logged project knowledge: manual notes/decisions/risks a
        # manager, BA, or dev enters at any time, permanently attributed to
        # whoever entered them. Fed into the AI prompts for future meetings
        # (see bot_service.process_upload) so the model has real project
        # background instead of only what was said in the current meeting.
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS project_context_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER NOT NULL,
                author_id INTEGER NOT NULL,
                author_name TEXT NOT NULL,
                entry_type TEXT NOT NULL DEFAULT 'note',
                content TEXT NOT NULL,
                created_at REAL NOT NULL,
                FOREIGN KEY (project_id) REFERENCES projects(id)
            )
            """
        )
        self.connection.commit()

    def _migrate_project_columns(self):
        """Adds any missing production-level project columns to an
        already-existing `projects` table. Safe to call every startup —
        skips columns that already exist."""
        self.cursor.execute("PRAGMA table_info(projects)")
        existing = {row[1] for row in self.cursor.fetchall()}
        for column, ddl in self._PROJECT_DETAIL_COLUMNS.items():
            if column not in existing:
                self.cursor.execute(
                    f"ALTER TABLE projects ADD COLUMN {column} {ddl}"
                )
        self.connection.commit()

    def _migrate_bot_meetings_columns(self):
        """Same fix as _migrate_project_columns, for bot_meetings.
        `CREATE TABLE IF NOT EXISTS` is a no-op on a table that already
        exists — it does NOT add newly-declared columns — so anyone
        running against a database created before `result_data` was
        added would get 'table bot_meetings has no column named
        result_data' on every upload, and an IndexError reading it back
        in bot_routes.get_project_meeting. This runs every startup and
        is a no-op once the column is already there."""
        self.cursor.execute("PRAGMA table_info(bot_meetings)")
        existing = {row[1] for row in self.cursor.fetchall()}
        if "result_data" not in existing:
            self.cursor.execute(
                "ALTER TABLE bot_meetings ADD COLUMN result_data TEXT"
            )
        self.connection.commit()

    # -- projects ------------------------------------------------------

    def create_project(self, name: str, description: str, created_by: int):
        self.cursor.execute(
            "INSERT INTO projects (name, description, created_by, created_at) VALUES (?, ?, ?, ?)",
            (name, description, created_by, time.time()),
        )
        self.connection.commit()
        return self.get_project(self.cursor.lastrowid)

    def get_project(self, project_id: int):
        self.cursor.execute("SELECT * FROM projects WHERE id = ?", (project_id,))
        return self.cursor.fetchone()

    def list_projects(self):
        self.cursor.execute("SELECT * FROM projects ORDER BY created_at DESC")
        return self.cursor.fetchall()

    def update_project_details(self, project_id: int, fields: dict, updated_by: int):
        """Partial update of the production-level project fields (manager,
        department, client, status, priority, dates). Only known columns
        are ever written — never accepts arbitrary column names."""
        allowed = set(self._PROJECT_DETAIL_COLUMNS.keys()) | {"name", "description"}
        to_set = {k: v for k, v in fields.items() if k in allowed}
        if not to_set:
            return self.get_project(project_id)

        to_set["updated_at"] = time.time()
        to_set["updated_by"] = updated_by
        columns = ", ".join(f"{k} = ?" for k in to_set)
        values = list(to_set.values()) + [project_id]
        self.cursor.execute(f"UPDATE projects SET {columns} WHERE id = ?", values)
        self.connection.commit()
        return self.get_project(project_id)

    # -- project context / audit log ---------------------------------------

    def add_context_entry(self, project_id: int, author_id: int, author_name: str, content: str, entry_type: str = "note"):
        self.cursor.execute(
            """
            INSERT INTO project_context_entries
                (project_id, author_id, author_name, entry_type, content, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (project_id, author_id, author_name, entry_type, content, time.time()),
        )
        self.connection.commit()
        self.cursor.execute(
            "SELECT * FROM project_context_entries WHERE id = ?", (self.cursor.lastrowid,)
        )
        return self.cursor.fetchone()

    def list_context_entries(self, project_id: int, limit: int = 100):
        self.cursor.execute(
            """
            SELECT * FROM project_context_entries
            WHERE project_id = ?
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (project_id, limit),
        )
        return self.cursor.fetchall()

    # -- ticket approval authority --------------------------------------------
    # By default only the project owner (the manager, since creating a
    # project makes you its owner) can approve tickets. The owner can
    # delegate that to exactly one other member — a lead or BA, say —
    # via set_approver. This is intentionally separate from
    # project_members.role so "who can add teammates" (owner) and "who can
    # approve tickets" (owner OR their delegate) can differ.

    def set_approver(self, project_id: int, approver_user_id: int | None):
        self.cursor.execute(
            "UPDATE projects SET approver_id = ? WHERE id = ?",
            (approver_user_id, project_id),
        )
        self.connection.commit()
        return self.get_project(project_id)

    def can_approve(self, project_id: int, user_id: int) -> bool:
        project = self.get_project(project_id)
        if not project:
            return False
        if self.get_role(project_id, user_id) == "owner":
            return True
        approver_id = project["approver_id"] if "approver_id" in project.keys() else None
        return approver_id is not None and int(approver_id) == int(user_id)

    # -- bots ------------------------------------------------------------

    def get_bot_for_project(self, project_id: int):
        self.cursor.execute("SELECT * FROM bots WHERE project_id = ?", (project_id,))
        return self.cursor.fetchone()

    def create_bot_for_project(self, project_id: int, name: str):
        existing = self.get_bot_for_project(project_id)
        if existing:
            return existing
        self.cursor.execute(
            "INSERT INTO bots (project_id, name, status, provider, created_at) VALUES (?, ?, 'inactive', 'manual_upload', ?)",
            (project_id, name, time.time()),
        )
        self.connection.commit()
        return self.get_bot_for_project(project_id)

    def get_bot(self, bot_id: int):
        self.cursor.execute("SELECT * FROM bots WHERE id = ?", (bot_id,))
        return self.cursor.fetchone()

    def set_bot_status(self, bot_id: int, status: str):
        self.cursor.execute("UPDATE bots SET status = ? WHERE id = ?", (status, bot_id))
        self.connection.commit()

    def record_bot_meeting(self, bot_id: int, project_id: int, title: str, source: str, pipeline_meeting_id: str, result_data: str = None):
        self.cursor.execute(
            "INSERT INTO bot_meetings (bot_id, project_id, title, source, pipeline_meeting_id, result_data, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (bot_id, project_id, title, source, pipeline_meeting_id, result_data, time.time()),
        )
        self.connection.commit()
        # BUG FIX: this used to return nothing at all, so callers had no
        # way to get the new row's id — which is needed to link task rows
        # (see task_repository.py) to the meeting that produced them.
        return self.get_bot_meeting(self.cursor.lastrowid)

    def update_bot_meeting_result(self, meeting_id: int, result_data: str):
        self.cursor.execute(
            "UPDATE bot_meetings SET result_data = ? WHERE id = ?",
            (result_data, meeting_id),
        )
        self.connection.commit()
        return self.get_bot_meeting(meeting_id)

    def get_bot_meeting(self, meeting_id: int):
        self.cursor.execute("SELECT * FROM bot_meetings WHERE id = ?", (meeting_id,))
        return self.cursor.fetchone()

    def list_bot_meetings(self, project_id: int):
        self.cursor.execute(
            "SELECT * FROM bot_meetings WHERE project_id = ? ORDER BY created_at DESC", (project_id,)
        )
        return self.cursor.fetchall()

    # -- membership --------------------------------------------------------
    # Access control: a project is invisible and inaccessible to anyone who
    # isn't in project_members. The creator is auto-added as 'owner'; only
    # an owner can add others (see bot_service.add_member).

    def add_member(self, project_id: int, user_id: int, role: str = "member"):
        self.cursor.execute(
            "INSERT OR IGNORE INTO project_members (project_id, user_id, role, added_at) VALUES (?, ?, ?, ?)",
            (project_id, user_id, role, time.time()),
        )
        self.connection.commit()

    def is_member(self, project_id: int, user_id: int) -> bool:
        self.cursor.execute(
            "SELECT 1 FROM project_members WHERE project_id = ? AND user_id = ?",
            (project_id, user_id),
        )
        return self.cursor.fetchone() is not None

    def get_role(self, project_id: int, user_id: int):
        self.cursor.execute(
            "SELECT role FROM project_members WHERE project_id = ? AND user_id = ?",
            (project_id, user_id),
        )
        row = self.cursor.fetchone()
        return row["role"] if row else None

    def list_projects_for_user(self, user_id: int):
        self.cursor.execute(
            """
            SELECT p.* FROM projects p
            JOIN project_members m ON m.project_id = p.id
            WHERE m.user_id = ?
            ORDER BY p.created_at DESC
            """,
            (user_id,),
        )
        return self.cursor.fetchall()

    def list_members(self, project_id: int):
        self.cursor.execute(
            """
            SELECT u.id, u.name, u.email, m.role FROM project_members m
            JOIN users u ON u.id = m.user_id
            WHERE m.project_id = ?
            """,
            (project_id,),
        )
        return self.cursor.fetchall()