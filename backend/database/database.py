"""
==========================================================
File : database.py

Purpose:
Creates all required database tables
for the PACE platform.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from database.connection import DatabaseConnection


class Database:

    """
    Database Initializer.
    """

    def __init__(self):

        self.connection = DatabaseConnection.get_connection()

        self.cursor = self.connection.cursor()

    # ----------------------------------------------

    def initialize(self):

        self.create_meetings_table()

        self.create_tasks_table()

        self.create_approvals_table()

        self.create_audit_table()

        self.create_project_memory_table()
        self.create_sprints_table()


        self.create_sprint_tasks_table()
        self.connection.commit()

    # ----------------------------------------------

    def create_meetings_table(self):

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS meetings(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            meeting_name TEXT,

            meeting_date TEXT,

            transcript TEXT,

            summary TEXT,

            created_at TEXT

        )

        """)

    # ----------------------------------------------

    def create_tasks_table(self):

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS tasks(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            meeting_id INTEGER,

            task TEXT,

            assignee TEXT,

            priority TEXT,

            story_points INTEGER,

            status TEXT

        )

        """)

    # ----------------------------------------------

    def create_approvals_table(self):

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS approvals(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            task_id INTEGER,

            ai_assignee TEXT,

            manager_assignee TEXT,

            approved INTEGER,

            approved_at TEXT

        )

        """)

    # ----------------------------------------------

    def create_audit_table(self):

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS audit_log(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            event TEXT,

            event_time TEXT,

            user TEXT,

            details TEXT

        )

        """)
    def create_project_memory_table(self):

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS project_memory(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        meeting_id INTEGER,

        summary TEXT,

        tasks TEXT,

        created_at TEXT

    )

    """)
        # BUG FIX: this table had no project_id at all, so every
        # meeting's memory from every project landed in one shared pool —
        # get_all()/get_recent() returned the last N memories across the
        # whole system, not per project. That directly contradicts the
        # "one bot per project keeps context isolated" design documented
        # in the README. Migrated in place so existing rows survive.
        self.cursor.execute("PRAGMA table_info(project_memory)")
        existing_cols = {row[1] for row in self.cursor.fetchall()}
        if "project_id" not in existing_cols:
            self.cursor.execute(
                "ALTER TABLE project_memory ADD COLUMN project_id TEXT"
            )
        self.connection.commit()
    def create_sprints_table(self):

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS sprints(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,

        goal TEXT,

        start_date TEXT,

        end_date TEXT,

        capacity INTEGER,

        used_capacity INTEGER,

        velocity REAL,

        status TEXT

        )

        """)
    def create_sprint_tasks_table(self):

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS sprint_tasks(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        sprint_id INTEGER,

        ticket_id INTEGER,

        assignee TEXT,

        priority TEXT,

        story_points INTEGER,

        status TEXT

        )

        """)