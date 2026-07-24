from database.connection import DatabaseConnection
from repositories.base_repository import BaseRepository
import json


class ProjectMemoryRepository(BaseRepository):

    def __init__(self):

        self.connection = DatabaseConnection.get_connection()

        self.cursor = self.connection.cursor()

    def save(self, memory):

        # `memory` is a MemoryRecord dataclass (memory/memory_models.py),
        # not a dict — dataclasses use dot-attribute access, they don't
        # support memory["field"] subscripting unless __getitem__ is
        # explicitly implemented, which this one isn't. Was previously
        # written as if `memory` were a dict, causing every call here to
        # fail with "'MemoryRecord' object is not subscriptable".
        self.cursor.execute("""

        INSERT INTO project_memory(

            meeting_id,

            summary,

            tasks,

            project_id,

            created_at

        )

        VALUES(?,?,?,?,datetime('now'))

        """,(

            memory.meeting_id,

            memory.summary,

            json.dumps(memory.tasks),

            str(memory.project) if memory.project else None

        ))

        self.connection.commit()

    def get_recent(self, limit=5, project_id=None):

        if project_id is not None:
            rows = self.cursor.execute("""

            SELECT *
            FROM project_memory
            WHERE project_id = ?
            ORDER BY id DESC
            LIMIT ?

            """, (str(project_id), limit)).fetchall()
        else:
            rows=self.cursor.execute("""

            SELECT *
            FROM project_memory
            ORDER BY id DESC
            LIMIT ?

            """,(limit,)).fetchall()

        return [dict(r) for r in rows]

    def get_all(self, project_id=None):

        return self.get_recent(100, project_id=project_id)

    def get_by_id(self,id):

        pass

    def update(self,e):

        pass

    def delete(self,id):

        pass