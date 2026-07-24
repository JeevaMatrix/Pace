"""
File: test_recommendation.py

Purpose:
Tests recommendation engine
using dynamic workload data.
"""

from ingestion.employee_loader import (
    load_employees
)

from integrations.jira_loader import (
    load_jira_tasks
)

from integrations.workload_calculator import (
    calculate_workload
)

from recommendation.recommendation_engine import (
    recommend_employees
)

# ----------------------------------
# Load employee database
# ----------------------------------

employees = load_employees(
    "data/employees/employees.csv"
)

# ----------------------------------
# Load JIRA tasks
# ----------------------------------

jira_tasks = load_jira_tasks(
    "data/jira/jira_tasks.csv"
)

# ----------------------------------
# Calculate workload
# ----------------------------------

workload = calculate_workload(
    jira_tasks
)

# ----------------------------------
# Example task
# ----------------------------------

task = "Develop Backend APIs"

# ----------------------------------
# Generate recommendations
# ----------------------------------

recommendations = recommend_employees(
    task,
    employees,
    workload
)

print("\nRECOMMENDATIONS\n")

for employee in recommendations:

    print(
        f"\nEmployee: {employee['Employee']}"
    )

    print(
        f"Score: {employee['Score']}"
    )

    print(
        f"Confidence: {employee['Confidence']}%"
    )

    print(
        f"Performance: {employee['Performance']}"
    )

    print(
        f"Experience: {employee['Experience']} years"
    )

    print(
        f"Workload: {employee['Workload']}%"
    )

    print(
        "\nReasoning:"
    )

    for reason in employee["Reasoning"]:

        print(
            f"  • {reason}"
        )

    print(
        "\n" + "-" * 50
    )