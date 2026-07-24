"""
==========================================================
Project Health Agent
==========================================================
"""

from models.project_health import ProjectHealth


class ProjectHealthAgent:

    def analyze(

        self,

        sprint_metrics,

        recommendations,

        tickets

    ):

        total = len(tickets)

        high = 0

        completed = 0

        workload = []

        risks = []

        recommendations_list = []

        blockers = []

        for ticket in tickets:

            if ticket.priority.lower() == "high":

                high += 1

        if total == 0:

            probability = 100

        else:

            probability = max(

                0,

                100 - high * 7

            )

        if probability > 85:

            health = "Healthy"

        elif probability > 60:

            health = "At Risk"

        else:

            health = "Critical"

        if probability < 75:

            risks.append(

                "Large number of high-priority work items."

            )

        recommendations_list.append(

            "Review sprint priorities."

        )

        return ProjectHealth(

            overall_health=health,

            completion_probability=probability,

            risk_score=100-probability,

            sprint_completion=sprint_metrics.get(

                "completion",

                0

            ),

            workload_balance=sprint_metrics.get(

                "workload",

                0

            ),

            blockers=blockers,

            risks=risks,

            recommendations=recommendations_list

        )