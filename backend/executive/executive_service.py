"""
==========================================================
Executive Service
==========================================================
"""

from executive.executive_engine import (
    ExecutiveEngine
)

from executive.executive_reasoning import (
    ExecutiveReasoning
)

from executive.executive_summary import (
    ExecutiveSummary
)


class ExecutiveService:

    def __init__(self):

        self.engine = ExecutiveEngine()

        self.reasoning = ExecutiveReasoning()

        self.summary = ExecutiveSummary()

    def evaluate(

        self,

        project_health,

        sprint_plan,

        impact,

        recommendation

    ):

        result = self.engine.evaluate(

            project_health,

            sprint_plan,

            impact,

            recommendation

        )

        result["summary"] = (

            self.summary.create(

                result

            )

        )

        result["reasoning"] = (

            self.reasoning.generate(

                result

            )

        )

        return result