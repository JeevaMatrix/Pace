"""
File: team_formation_agent.py

Purpose:
Creates a balanced project team.

Rules:

1. One employee cannot occupy
   multiple project roles.

2. Highest ranked available
   employee is selected.
"""


def build_team(workflow_results):

    # Final team output
    team = {}

    # Track already assigned employees
    assigned_employees = set()

    for task, recommendations in workflow_results.items():

        if len(recommendations) == 0:
            continue

        selected_employee = None

        # ---------------------------------
        # Find first unassigned employee
        # ---------------------------------

        for candidate in recommendations:

            employee_name = (
                candidate["Employee"]
            )

            if (
                employee_name
                not in assigned_employees
            ):

                selected_employee = (
                    employee_name
                )

                assigned_employees.add(
                    employee_name
                )

                break

        if selected_employee is None:
            continue

        task_lower = task.lower()

        # ---------------------------------
        # Backend
        # ---------------------------------

        if (
            "backend" in task_lower
            or "api" in task_lower
        ):

            team["Backend Lead"] = (
                selected_employee
            )

        # ---------------------------------
        # Frontend
        # ---------------------------------

        elif (
            "react" in task_lower
            or "dashboard" in task_lower
        ):

            team["Frontend Lead"] = (
                selected_employee
            )

        # ---------------------------------
        # Testing
        # ---------------------------------

        elif (
            "testing" in task_lower
        ):

            team["QA Lead"] = (
                selected_employee
            )

        # ---------------------------------
        # Deployment
        # ---------------------------------

        elif (
            "deployment" in task_lower
        ):

            team["DevOps Lead"] = (
                selected_employee
            )

        # ---------------------------------
        # AI
        # ---------------------------------

        elif (
            "chatbot" in task_lower
            or "ai" in task_lower
        ):

            team["AI Lead"] = (
                selected_employee
            )

    return team