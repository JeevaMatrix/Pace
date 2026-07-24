"""
File: skill_matcher.py

Purpose:
Matches employees to tasks
based on skill keywords.
"""


def find_matching_employees(
        task,
        employees_df
):
    """
    Returns matching employees.
    """

    matches = {}

    task = task.lower()

    for _, employee in employees_df.iterrows():

        skills = str(
            employee["Skills"]
        ).lower()

        # --------------------------
        # Backend Tasks
        # --------------------------
        if (
            "backend" in task
            or "api" in task
        ):

            if (
                "python" in skills
                or "fastapi" in skills
            ):
                matches[employee["Employee"]] = 1.0

        # --------------------------
        # Frontend Tasks
        # --------------------------
        elif (
            "react" in task
            or "dashboard" in task
            or "frontend" in task
        ):

            if "react" in skills:

                matches[employee["Employee"]] = 1.0

        # --------------------------
        # Testing Tasks
        # --------------------------
        elif "testing" in task:

            if (
                "testing" in skills
                or "qa" in skills
            ):

                matches[employee["Employee"]] = 1.0

        # --------------------------
        # Deployment Tasks
        # --------------------------
        elif "deployment" in task:

            if (
                "docker" in skills
                or "kubernetes" in skills
                or "aws" in skills
            ):

                matches[employee["Employee"]] = 1.0

        # --------------------------
        # Chatbot / AI Tasks
        # --------------------------
        elif (
            "chatbot" in task
            or "ai" in task
        ):

            if (
                "genai" in skills
                or "machine learning" in skills
                or "langchain" in skills
            ):

                matches[employee["Employee"]] = 1.0

    return matches