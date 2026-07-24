"""
==========================================================
File : task_repository.py

Purpose:
Persists generated tasks and their approval state.

The `tasks` and `approvals` tables were already defined in
database/database.py, but nothing anywhere ever wrote to them — every
meeting's tasks only ever lived inside bot_meetings.result_data as one
JSON blob, with no queryable task/approval history and no way to
remember "this specific ticket was already approved" across a page
reload. This repository actually wires those tables up.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

import time

from database.connection import DatabaseConnection


class TaskRepository:

    def __init__(self):
        self.connection = DatabaseConnection.get_connection()
        self.cursor = self.connection.cursor()

    # -- tasks ----------------------------------------------------------

    def create_task(self, meeting_id: int, task: str, assignee: str, priority: str, story_points: int, status: str = "pending"):
        self.cursor.execute(
            "INSERT INTO tasks (meeting_id, task, assignee, priority, story_points, status) VALUES (?, ?, ?, ?, ?, ?)",
            (meeting_id, task, assignee, priority, story_points, status),
        )
        self.connection.commit()
        return self.get_task(self.cursor.lastrowid)

    def get_task(self, task_id: int):
        self.cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        return self.cursor.fetchone()

    def list_tasks_for_meeting(self, meeting_id: int):
        self.cursor.execute("SELECT * FROM tasks WHERE meeting_id = ?", (meeting_id,))
        return self.cursor.fetchall()

    def set_task_status(self, task_id: int, status: str):
        self.cursor.execute("UPDATE tasks SET status = ? WHERE id = ?", (status, task_id))
        self.connection.commit()

    # -- approvals --------------------------------------------------------

    def create_approval(self, task_id: int, ai_assignee: str, manager_assignee: str, approved: bool = True):
        self.cursor.execute(
            "INSERT INTO approvals (task_id, ai_assignee, manager_assignee, approved, approved_at) VALUES (?, ?, ?, ?, ?)",
            (task_id, ai_assignee, manager_assignee, 1 if approved else 0, str(time.time())),
        )
        self.connection.commit()
        self.set_task_status(task_id, "approved" if approved else "rejected")
        return self.get_approval_for_task(task_id)

    def get_approval_for_task(self, task_id: int):
        self.cursor.execute(
            "SELECT * FROM approvals WHERE task_id = ? ORDER BY id DESC LIMIT 1", (task_id,)
        )
        return self.cursor.fetchone()

    def list_approved_task_ids_for_meeting(self, meeting_id: int):
        """Used to filter a reloaded meeting's tickets down to only the
        ones still actually pending — this is what fixes approved
        tickets reappearing in the queue after a page reload."""
        self.cursor.execute(
            """
            SELECT a.task_id FROM approvals a
            JOIN tasks t ON t.id = a.task_id
            WHERE t.meeting_id = ? AND a.approved = 1
            """,
            (meeting_id,),
        )
        return {row["task_id"] for row in self.cursor.fetchall()}