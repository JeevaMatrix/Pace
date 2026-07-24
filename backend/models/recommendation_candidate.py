"""
==========================================================
Recommendation Candidate

Represents one employee considered
for a task recommendation.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from dataclasses import dataclass, field


@dataclass
class RecommendationCandidate:

    employee: str

    skill_score: float

    capacity_score: float

    experience_score: float

    total_score: float

    confidence: float

    reasoning: list[str] = field(default_factory=list)