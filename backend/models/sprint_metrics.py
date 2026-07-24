"""
==========================================================
File : sprint_metrics.py

Purpose:
Sprint Analytics Model

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from dataclasses import dataclass


@dataclass
class SprintMetrics:

    total_tasks: int

    completed_tasks: int

    pending_tasks: int

    blocked_tasks: int

    completion_percentage: float

    velocity: float

    capacity_used: int