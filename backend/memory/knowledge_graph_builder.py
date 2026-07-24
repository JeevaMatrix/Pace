"""
==========================================================
Knowledge Graph Builder

Builds a project knowledge graph from
stored memories.

Author : Jeevanandh R
Project : PACE
==========================================================
"""


class KnowledgeGraphBuilder:

    """
    Builds a lightweight project
    knowledge graph.
    """

    def __init__(self):

        pass

    # --------------------------------------------------

    def build(self, memories):

        graph = {

            "tasks": {},

            "employees": {},

            "blockers": {},

            "decisions": {},

            "sprints": {}

        }

        for memory in memories:

            # Handle both dict and object access patterns
            sprint = memory.get("sprint", "") if isinstance(memory, dict) else getattr(memory, "sprint", "")
            meeting_id = memory.get("meeting_id") if isinstance(memory, dict) else getattr(memory, "meeting_id")
            summary = memory.get("summary", "") if isinstance(memory, dict) else getattr(memory, "summary", "")
            project = memory.get("project", "") if isinstance(memory, dict) else getattr(memory, "project", "")
            tasks = memory.get("tasks", []) if isinstance(memory, dict) else getattr(memory, "tasks", [])
            decisions = memory.get("decisions", []) if isinstance(memory, dict) else getattr(memory, "decisions", [])
            blockers = memory.get("blockers", []) if isinstance(memory, dict) else getattr(memory, "blockers", [])

            # ----------------------------------
            # Sprint
            # ----------------------------------

            if sprint:
                graph["sprints"].setdefault(

                    sprint,

                    []

                ).append(memory)

            # ----------------------------------
            # Tasks
            # ----------------------------------

            if isinstance(tasks, str):
                import json
                try:
                    tasks = json.loads(tasks)
                except:
                    tasks = []

            for task in tasks:

                graph["tasks"].setdefault(

                    task,

                    []

                ).append(

                    {

                        "meeting": meeting_id,

                        "sprint": sprint,

                        "summary": summary,

                        "project": project

                    }

                )

            # ----------------------------------
            # Decisions
            # ----------------------------------

            if isinstance(decisions, str):
                import json
                try:
                    decisions = json.loads(decisions)
                except:
                    decisions = []

            for decision in decisions:

                graph["decisions"].setdefault(

                    decision,

                    []

                ).append(memory)

            # ----------------------------------
            # Blockers
            # ----------------------------------

            if isinstance(blockers, str):
                import json
                try:
                    blockers = json.loads(blockers)
                except:
                    blockers = []

            for blocker in blockers:

                graph["blockers"].setdefault(

                    blocker,

                    []

                ).append(memory)

        return graph