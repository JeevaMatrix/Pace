"""
==========================================================
Dependency Engine

Builds the dependency graph from
Ticket objects.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from planning.dependency_graph import (
    DependencyGraph
)


class DependencyEngine:

    """
    Builds dependency graph.
    """

    def __init__(self):

        self.graph = DependencyGraph()

    # --------------------------------------------------

    def build(

        self,

        tickets

    ):

        """
        Builds dependency graph using
        Ticket models.
        """

        # Fresh graph every execution
        self.graph = DependencyGraph()

        for ticket in tickets:

            self.graph.add_task(

                ticket.title

            )

            for dependency in getattr(

                ticket,

                "dependencies",

                []

            ):

                self.graph.add_dependency(

                    ticket.title,

                    dependency

                )

        return self.graph