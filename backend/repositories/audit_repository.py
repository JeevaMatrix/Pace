"""
==========================================================
File : audit_repository.py

Purpose:
Stores every important event happening
inside PACE.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from datetime import datetime

from database.connection import DatabaseConnection

from repositories.base_repository import BaseRepository


class AuditRepository(BaseRepository):

    def __init__(self):

        self.connection = DatabaseConnection.get_connection()

        self.cursor = self.connection.cursor()

    # --------------------------------------------

    def save(self, event):

        self.cursor.execute(

            """

            INSERT INTO audit_log(

                event,

                event_time,

                user,

                details

            )

            VALUES(?,?,?,?)

            """,

            (

                event["event"],

                datetime.now().isoformat(),

                event.get("user", "PACE"),

                event.get("details", "")

            )

        )

        self.connection.commit()

    # --------------------------------------------

    def get_all(self):

        rows = self.cursor.execute(

            """

            SELECT *

            FROM audit_log

            ORDER BY id DESC

            """

        ).fetchall()

        return [dict(r) for r in rows]

    # --------------------------------------------

    def get_by_id(self, entity_id):

        row = self.cursor.execute(

            """

            SELECT *

            FROM audit_log

            WHERE id=?

            """,

            (entity_id,)

        ).fetchone()

        return dict(row) if row else None

    # --------------------------------------------

    def update(self, entity):

        raise NotImplementedError()

    # --------------------------------------------

    def delete(self, entity_id):

        self.cursor.execute(

            """

            DELETE FROM audit_log

            WHERE id=?

            """,

            (entity_id,)

        )

        self.connection.commit()