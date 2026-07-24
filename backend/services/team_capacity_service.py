"""
==========================================================
Team Capacity Service
==========================================================
"""

from services.employee_capacity_service import (
    EmployeeCapacityService
)


class TeamCapacityService:

    def __init__(self):

        self.capacity_service = EmployeeCapacityService()

    def analyze(self, employees):

        report = []

        for employee in employees:

            capacity = self.capacity_service.get_capacity(

                employee["Employee"]

            )

            report.append(

                {

                    "employee": employee["Employee"],

                    **capacity

                }

            )

        return report