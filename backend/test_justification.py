"""
File: test_justification.py

Purpose:
Tests employee justification generation.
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

from agents.justification_agent import (
    generate_justification
)

# -----------------------
# Load Employees
# -----------------------

employees = load_employees(
    "data/employees/employees.csv"
)

# -----------------------
# Load JIRA
# -----------------------

jira_tasks = load_jira_tasks(
    "data/jira/jira_tasks.csv"
)

workload = calculate_workload(
    jira_tasks
)

# -----------------------
# Example Employee
# -----------------------

employee = "Ananya"

result = generate_justification(
    employee,
    employees,
    workload
)

print("\nJUSTIFICATION\n")

for key, value in result.items():

    print(
        f"{key}: {value}"
    )