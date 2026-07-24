"""
==========================================================
File : sprint_task.py

Purpose:
Represents a task assigned to a sprint.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from dataclasses import dataclass


@dataclass
class SprintTask:

    id: int | None

    sprint_id: int

    ticket_id: int

    assignee: str

    priority: str

    story_points: int

    status: str