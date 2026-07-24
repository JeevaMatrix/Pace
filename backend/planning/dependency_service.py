"""
==========================================================
Dependency Service

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from planning.dependency_engine import (
    DependencyEngine
)

from planning.dependency_analyzer import (
    DependencyAnalyzer
)

from planning.dependency_reasoning import (
    DependencyReasoning
)


class DependencyService:

    def __init__(self):

        self.engine = DependencyEngine()

        self.analyzer = DependencyAnalyzer()

        self.reasoning = DependencyReasoning()

    # --------------------------------------------------

    def analyze(

        self,

        tickets,

        selected_task

    ):

        graph = self.engine.build(

            tickets

        )

        analysis = self.analyzer.analyze(

            graph,

            selected_task

        )

        analysis["reasoning"] = (

            self.reasoning.explain(

                analysis

            )

        )

        return analysis

    # --------------------------------------------------

    def generate(

        self,

        tickets

    ):

        dependency_analysis = {}

        for ticket in tickets:

            dependency_analysis[

                ticket.summary

            ] = self.analyze(

                tickets,

                ticket.summary

            )

        return dependency_analysis