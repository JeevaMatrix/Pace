"""
==========================================================
File : csv_employee_provider.py

Purpose:
Reads employees from the CSV file.

Later this can be replaced by Azure AD
without affecting the rest of PACE.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from providers.employee.base_employee_provider import (
    BaseEmployeeProvider
)

from ingestion.employee_loader import (
    load_employees
)


class CSVEmployeeProvider(BaseEmployeeProvider):

    """
    CSV implementation of the employee provider.
    """

    def __init__(
        self,
        file_path="data/employees/employees.csv"
    ):

        self.file_path = file_path

    def get_all_employees(self):

        return load_employees(self.file_path)

    def get_employee(self, employee_id):

        employees = self.get_all_employees()

        for employee in employees:

            if employee.get("Employee_ID") == employee_id:

                return employee

        return None

    def health(self):

        try:

            self.get_all_employees()

            return {

                "provider": "CSV",

                "status": "Connected"

            }

        except Exception as e:

            return {

                "provider": "CSV",

                "status": "Disconnected",

                "error": str(e)

            }