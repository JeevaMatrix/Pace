"""
==========================================================
File : employee_capacity_service.py

Purpose:
Calculates employee workload and
remaining sprint capacity.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from repositories.sprint_repository import SprintRepository


class EmployeeCapacityService:

    """
    Calculates sprint workload for employees.
    """

    DEFAULT_CAPACITY = 40 # Can later come from project configuration

    def __init__(self):

        self.repository = SprintRepository()

    # -------------------------------------------------

    def get_capacity(self, employee):

        """
        Returns

        {

            capacity,

            used,

            remaining,

            utilization

        }
        """

        used_story_points = self.repository.get_story_points(
            employee
        )

        remaining = max(

            0,

            self.DEFAULT_CAPACITY - used_story_points

        )

        utilization = round(

            (used_story_points / self.DEFAULT_CAPACITY) * 100,

            2

        )

        return {

            "capacity": self.DEFAULT_CAPACITY,

            "used": used_story_points,

            "remaining": remaining,

            "utilization": utilization

        }