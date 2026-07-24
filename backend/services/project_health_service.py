"""
==========================================================
Project Health Service
==========================================================
"""

from agents.project_health_agent import ProjectHealthAgent


class ProjectHealthService:

    def __init__(self):

        self.agent = ProjectHealthAgent()

    def generate(

        self,

        sprint_metrics,

        recommendations,

        tickets

    ):

        return self.agent.analyze(

            sprint_metrics,

            recommendations,

            tickets

        )