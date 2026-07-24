"""
==========================================================
Sprint Repository

Purpose:
Provides sprint information from
the database.

Later this repository can be extended
to fetch sprint data from Jira or
Azure DevOps without affecting the
business logic.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from database.connection import DatabaseConnection

from models.sprint import Sprint


class SprintRepository:

    """
    Repository for Sprint data.
    """

    def __init__(self):

        self.connection = DatabaseConnection.get_connection()

        self.cursor = self.connection.cursor()

    # --------------------------------------------------
    # Existing Function
    # --------------------------------------------------

    def get_story_points(self, assignee):

        row = self.cursor.execute(

            """

            SELECT
                SUM(story_points)
            FROM sprint_tasks
            WHERE assignee=?
            AND status!='Done'

            """,

            (assignee,)

        ).fetchone()

        if row[0] is None:

            return 0

        return row[0]

    # --------------------------------------------------
    # NEW
    # Active Sprint
    # --------------------------------------------------

    def get_active_sprint(self):

        """
        Returns the currently active sprint.

        Currently returns a default sprint.

        Later this will fetch the active
        sprint from Jira or Azure DevOps.
        """

        return Sprint(

            id=1,

            name="Sprint 1",

            goal="Current Sprint",

            start_date="2026-07-01",

            end_date="2026-07-14",

            capacity=40,

            used_capacity=18,

            velocity=32,

            status="ACTIVE"

        )
