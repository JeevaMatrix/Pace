"""
==========================================================
File : project_health.py

Purpose:
Represents the overall health of a project.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from dataclasses import dataclass, field


@dataclass
class ProjectHealth:

    overall_health: str

    completion_probability: float

    risk_score: float

    sprint_completion: float

    workload_balance: float

    blockers: list[str] = field(default_factory=list)

    risks: list[str] = field(default_factory=list)

    recommendations: list[str] = field(default_factory=list)