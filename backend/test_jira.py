"""
File: test_jira.py

Purpose:
Tests JIRA workload calculation.
"""

from integrations.jira_loader import (
    load_jira_tasks
)

from integrations.workload_calculator import (
    calculate_workload
)

jira_tasks = load_jira_tasks(
    "data/jira/jira_tasks.csv"
)

workload = calculate_workload(
    jira_tasks
)

print("\nWORKLOAD\n")

for employee, tasks in workload.items():

    print(
        f"{employee} : {tasks}"
    )