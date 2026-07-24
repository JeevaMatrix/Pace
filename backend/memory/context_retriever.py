"""
==========================================================
Context Retriever

Retrieves relevant project history
before every meeting.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from memory.project_memory_engine import (
    ProjectMemoryEngine
)


class ContextRetriever:

    def __init__(self):

        self.memory = ProjectMemoryEngine()

    # --------------------------------------------

    def retrieve(

        self,

        project

    ):

        # BUG FIX: this used to ignore `project` entirely and call
        # build_knowledge_graph()/load_all() with no filter, so every
        # project's meeting saw every other project's memory mixed
        # together. Now actually scoped.
        graph = self.memory.build_knowledge_graph(project_id=project)

        return {

            "knowledge_graph": graph,

            "recent_memories":

                self.memory.load_all(project_id=project)

        }