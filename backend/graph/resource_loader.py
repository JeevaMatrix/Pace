"""
==========================================================
File : resource_loader.py

Purpose:
Loads all shared resources required
by the LangGraph workflow.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from repositories.employee_repository import EmployeeRepository

from providers.employee.csv_employee_provider import (
    CSVEmployeeProvider
)

from integrations.jira_loader import load_jira_tasks

from integrations.workload_calculator import (
    calculate_workload
)


class ResourceLoader:

    def load(self):

        employee_repository = EmployeeRepository(
            CSVEmployeeProvider()
        )

        employees = employee_repository.get_all()

        jira_tasks = load_jira_tasks(
            "data/jira/jira_tasks.csv"
        )

        workload = calculate_workload(
            jira_tasks
        )

        return {

            "employees": employees,

            "workload": workload

        }