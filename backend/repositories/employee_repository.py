"""
==========================================================
File : employee_repository.py

Purpose:
Repository responsible for retrieving
employee information.

The repository never knows whether
employees come from CSV, Azure AD,
SAP or SQL Server.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from repositories.base_repository import (
    BaseRepository
)


class EmployeeRepository(BaseRepository):

    """
    Employee Repository.
    """

    def __init__(self, provider):

        self.provider = provider

    def get_all(self):

        return self.provider.get_all_employees()

    def get_by_id(self, employee_id):

        return self.provider.get_employee(employee_id)

    def save(self, employee):

        raise NotImplementedError(
            "Save is not supported."
        )

    def update(self, employee):

        raise NotImplementedError(
            "Update is not supported."
        )

    def delete(self, employee_id):

        raise NotImplementedError(
            "Delete is not supported."
        )

    # --------------------------------------
    # Repository Helpers
    # --------------------------------------

    def search_by_skill(self, skill):

        employees = self.get_all()

        result = []

        for employee in employees:

            skills = employee.get(

                "Skills",

                ""

            ).lower()

            if skill.lower() in skills:

                result.append(employee)

        return result

    def health(self):

        return self.provider.health()