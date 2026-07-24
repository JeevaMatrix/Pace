"""
File: justification_agent.py

Purpose:
Explains why an employee was selected
for a project role.
"""


def generate_justification(
        employee_name,
        employees_df,
        workload_dict
):
    """
    Returns employee justification.
    """

    employee_row = employees_df[
        employees_df["Employee"]
        == employee_name
    ]

    if employee_row.empty:

        return "No data found."

    employee = employee_row.iloc[0]

    workload = (
        workload_dict.get(
            employee_name,
            0
        )
    )

    justification = {

        "Skills":
            employee["Skills"],

        "Performance":
            employee["Performance"],

        "Experience":
            employee[
                "Experience_Years"
            ],

        "Department":
            employee["Department"],

        "Workload":
            workload
    }

    return justification