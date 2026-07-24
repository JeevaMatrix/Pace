"""
File: reasoning_engine.py

Purpose:
Generate explainable reasoning
for employee recommendations.
"""


def generate_reasoning(
        employee
):

    reasoning = []

    # ------------------------------------
    # Skill Match Reason
    # ------------------------------------

    if employee["Skill_Match"]:

        reasoning.append(

            f"Strong skill match in {employee['Skills']}"

        )

    else:

        reasoning.append(

            "No direct skill match found."

        )

        reasoning.append(

            "Recommended based on experience, performance and availability."

        )

    # ------------------------------------
    # Experience
    # ------------------------------------

    reasoning.append(

        f"{employee['Experience']} years of relevant experience"

    )

    # ------------------------------------
    # Performance
    # ------------------------------------

    reasoning.append(

        f"Performance rating of {employee['Performance']}"

    )

    # ------------------------------------
    # Availability
    # ------------------------------------

    reasoning.append(

        f"Currently allocated at {employee['Workload']}% workload"

    )

    return reasoning