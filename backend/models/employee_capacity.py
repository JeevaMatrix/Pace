"""
==========================================================
Employee Capacity Model
==========================================================
"""

from dataclasses import dataclass


@dataclass
class EmployeeCapacity:

    employee: str

    capacity: int

    used: int

    remaining: int

    utilization: float