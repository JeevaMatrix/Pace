"""
==========================================================
Project Memory Engine

Maintains long-term memory
for projects.

Provides:

• Store memory
• Load all memories
• Build searchable index
• Build knowledge graph
• Search project history

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from repositories.project_memory_repository import (
    ProjectMemoryRepository
)

from memory.memory_index import (
    MemoryIndex
)

from memory.memory_query_engine import (
    MemoryQueryEngine
)

from memory.knowledge_graph_builder import (
    KnowledgeGraphBuilder
)

from memory.knowledge_reasoning_engine import (
    KnowledgeReasoningEngine
)


# --------------------------------------------------------
# Project Memory Engine
# --------------------------------------------------------

class ProjectMemoryEngine:

    """
    Enterprise Project Memory Engine.

    Responsible for maintaining
    long-term project knowledge.
    """

    def __init__(self):

        self.repository = ProjectMemoryRepository()

        self.index_builder = MemoryIndex()

        self.query_engine = MemoryQueryEngine()

        self.graph_builder = KnowledgeGraphBuilder()

        self.reasoning_engine = (
            KnowledgeReasoningEngine()
        )

    # --------------------------------------------------
    # Store
    # --------------------------------------------------

    def store(

        self,

        memory_record

    ):

        """
        Store a project memory.
        """

        self.repository.save(

            memory_record

        )

    # --------------------------------------------------
    # Load
    # --------------------------------------------------

    def load_all(self, project_id=None):

        """
        Load project memories. Scoped to one project when project_id is
        given — previously this always returned the last 100 memories
        across every project mixed together.
        """

        return self.repository.get_all(project_id=project_id)

    # --------------------------------------------------
    # Build Search Index
    # --------------------------------------------------

    def build_index(self, project_id=None):

        """
        Creates an inverted index
        for fast keyword search.
        """

        memories = self.load_all(project_id=project_id)

        return self.index_builder.build(

            memories

        )

    # --------------------------------------------------
    # Keyword Search
    # --------------------------------------------------

    def search(

        self,

        keyword

    ):

        """
        Search project memory using
        keyword lookup.
        """

        index = self.build_index()

        return self.query_engine.search(

            keyword,

            index

        )

    # --------------------------------------------------
    # Build Knowledge Graph
    # --------------------------------------------------

    def build_knowledge_graph(self, project_id=None):

        """
        Creates a project knowledge graph
        from stored memories.
        """

        memories = self.load_all(project_id=project_id)

        return self.graph_builder.build(

            memories

        )

    # --------------------------------------------------
    # Task History
    # --------------------------------------------------

    def get_task_history(

        self,

        task

    ):

        """
        Returns meetings in which
        a task was discussed.
        """

        graph = self.build_knowledge_graph()

        return self.reasoning_engine.related_tasks(

            task,

            graph

        )

    # --------------------------------------------------
    # Sprint History
    # --------------------------------------------------

    def get_sprint_history(

        self,

        sprint

    ):

        """
        Returns meetings associated
        with a sprint.
        """

        graph = self.build_knowledge_graph()

        return self.reasoning_engine.sprint_history(

            sprint,

            graph

        )

    # --------------------------------------------------
    # Blocker History
    # --------------------------------------------------

    def get_blocker_history(

        self,

        blocker

    ):

        """
        Returns meetings where a blocker
        was discussed.
        """

        graph = self.build_knowledge_graph()

        return self.reasoning_engine.blocker_history(

            blocker,

            graph

        )

    # --------------------------------------------------
    # Decision History
    # --------------------------------------------------

    def get_decision_history(

        self,

        decision

    ):

        """
        Returns meetings where a decision
        was taken.
        """

        graph = self.build_knowledge_graph()

        return self.reasoning_engine.decision_history(

            decision,

            graph

        )