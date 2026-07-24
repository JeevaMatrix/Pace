"""
File: workload_calculator.py

Purpose:
Calculates workload percentages
using active JIRA tasks.
"""


def calculate_workload(jira_df):
    """
    Returns workload dictionary.

    Example:

    {
        "Shravan": 40,
        "Arjun": 20
    }
    """

    workload = {}

    # Count active tasks
    for _, task in jira_df.iterrows():

        assignee = task["Assignee"]

        status = str(
            task["Status"]
        ).lower()

        if status != "done":

            workload[
                assignee
            ] = (
                workload.get(
                    assignee,
                    0
                ) + 1
            )

    # Convert task count
    # into workload %
    for employee in workload:

        workload[
            employee
        ] = (
            workload[employee] * 20 # Assume each task is 20% workload(For prototype, this is enough. For future purpose we use story points, velcotity,priority etc to calculate workload)
        )

    return workload