"""
==========================================================
File : dependency_graph.py

Purpose:
Represents project task dependencies.

Author : Jeevanandh R
Project : PACE
==========================================================
"""


class DependencyGraph:

    """
    Stores dependency relationships
    between project tasks.
    """

    def __init__(self):

        self.graph = {}

    # --------------------------------------------------

    def add_task(self, task):

        if task not in self.graph:

            self.graph[task] = []

    # --------------------------------------------------

    def add_dependency(

        self,

        task,

        depends_on

    ):

        self.add_task(task)

        self.add_task(depends_on)

        self.graph[depends_on].append(task)

    # --------------------------------------------------

    def get_dependents(

        self,

        task

    ):

        return self.graph.get(

            task,

            []

        )

    # --------------------------------------------------

    def get_graph(self):

        return self.graph