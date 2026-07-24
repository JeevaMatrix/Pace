"""
==========================================================
File : sprint.py

Purpose:
Sprint Domain Model

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from dataclasses import dataclass


@dataclass
class Sprint:

    id: int | None

    name: str

    goal: str

    start_date: str

    end_date: str

    capacity: int

    used_capacity: int

    velocity: float

    status: str