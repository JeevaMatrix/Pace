"""
==========================================================
Knowledge Reasoning Engine

Provides project reasoning over the
knowledge graph.

Author : Jeevanandh R
Project : PACE
==========================================================
"""


class KnowledgeReasoningEngine:

    def __init__(self):

        pass

    # --------------------------------------------

    def task_history(

        self,

        task,

        graph

    ):

        return graph["tasks"].get(

            task,

            []

        )

    # --------------------------------------------

    def blocker_history(

        self,

        blocker,

        graph

    ):

        return graph["blockers"].get(

            blocker,

            []

        )

    # --------------------------------------------

    def sprint_history(

        self,

        sprint,

        graph

    ):

        return graph["sprints"].get(

            sprint,

            []

        )

    # --------------------------------------------

    def decision_history(

        self,

        decision,

        graph

    ):

        return graph["decisions"].get(

            decision,

            []

        )

    # --------------------------------------------

    def unresolved_tasks(

        self,

        graph

    ):

        unresolved = []

        for task, history in graph["tasks"].items():

            latest = history[-1]

            if "completed" not in latest["summary"].lower():

                unresolved.append(task)

        return unresolved