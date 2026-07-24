"""
==========================================================
Impact Service
==========================================================
"""

from planning.impact_engine import (
    ImpactEngine
)

from planning.impact_analyzer import (
    ImpactAnalyzer
)

from planning.impact_reasoning import (
    ImpactReasoning
)


class ImpactService:

    def __init__(self):

        self.engine = ImpactEngine()

        self.analyzer = ImpactAnalyzer()

        self.reasoning = ImpactReasoning()

    def evaluate(

        self,

        sprint_plan,

        dependency_analysis,

        project_health

    ):

        impact = self.engine.evaluate(

            sprint_plan,

            dependency_analysis,

            project_health

        )

        impact["summary"] = self.analyzer.summarize(

            impact

        )

        impact["reasoning"] = self.reasoning.generate(

            impact

        )

        return impact