"""
==========================================================
File : meeting_repository.py

Purpose:
Repository responsible for storing and
retrieving meeting information.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from datetime import datetime

from repositories.base_repository import BaseRepository
from database.connection import DatabaseConnection


class MeetingRepository(BaseRepository):

    """
    Repository for Meeting persistence.
    """

    def __init__(self):

        self.connection = DatabaseConnection.get_connection()

        self.cursor = self.connection.cursor()

    # --------------------------------------------------

    def save(self, meeting):

        self.cursor.execute(

            """

            INSERT INTO meetings(

                meeting_name,

                meeting_date,

                transcript,

                summary,

                created_at

            )

            VALUES(?,?,?,?,?)

            """,

            (

                meeting["meeting_name"],

                meeting["meeting_date"],

                meeting["transcript"],

                meeting["summary"],

                datetime.now().isoformat()

            )

        )

        self.connection.commit()

        return self.cursor.lastrowid

    # --------------------------------------------------

    def get_all(self):

        rows = self.cursor.execute(

            """

            SELECT *

            FROM meetings

            ORDER BY id DESC

            """

        ).fetchall()

        return [dict(row) for row in rows]

    # --------------------------------------------------

    def get_by_id(self, meeting_id):

        row = self.cursor.execute(

            """

            SELECT *

            FROM meetings

            WHERE id=?

            """,

            (meeting_id,)

        ).fetchone()

        if row:

            return dict(row)

        return None

    # --------------------------------------------------

    def update(self, meeting):

        raise NotImplementedError()

    # --------------------------------------------------

    def delete(self, meeting_id):

        self.cursor.execute(

            """

            DELETE FROM meetings

            WHERE id=?

            """,

            (meeting_id,)

        )

        self.connection.commit()