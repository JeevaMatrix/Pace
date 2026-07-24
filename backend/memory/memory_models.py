"""
==========================================================
Project Memory Models

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from dataclasses import dataclass, field


@dataclass
class MemoryRecord:

    meeting_id: int

    meeting_date: str

    summary: str

    tasks: list

    blockers: list = field(default_factory=list)

    decisions: list = field(default_factory=list)

    sprint: str = ""

    project: str = ""