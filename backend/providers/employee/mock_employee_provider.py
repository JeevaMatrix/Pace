"""
==========================================================
File : mock_employee_provider.py

Purpose:
Mock employee provider used during
development and testing.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from providers.employee.base_employee_provider import (
    BaseEmployeeProvider
)


class MockEmployeeProvider(BaseEmployeeProvider):

    def __init__(self):

        self.employees = [

            {
                "Employee": "Karthik",
                "Skills": "Python,FastAPI,SQL",
                "Experience": 5
            },

            {
                "Employee": "Meena",
                "Skills": "React,Node.js",
                "Experience": 4
            }

        ]

    def get_all_employees(self):

        return self.employees

    def get_employee(self, employee_id):

        return None

    def health(self):

        return {

            "provider": "Mock",

            "status": "Connected"

        }