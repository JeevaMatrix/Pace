"""
==========================================================
File : scoring_engine.py

Purpose:
Calculates recommendation scores for
candidate employees.

This module is responsible for
evaluating candidates using multiple
factors such as:

• Skill Match
• Performance
• Experience
• Current Workload
• Capacity

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from services.employee_capacity_service import (
    EmployeeCapacityService
)


class ScoringEngine:

    """
    Calculates normalized recommendation
    scores.
    """

    def __init__(self):

        self.capacity_service = (
            EmployeeCapacityService()
        )

    # --------------------------------------------------

    def score_candidates(

        self,

        candidates,

        workload_dict

    ):

        scored_candidates = []

        for candidate in candidates:

            employee = candidate["Employee"]

            # -----------------------------------
            # Skill Score
            # -----------------------------------

            skill_score = candidate["SkillScore"]

            # -----------------------------------
            # Performance Score
            # Normalize to 0-1
            # -----------------------------------

            performance_score = (

                candidate["Performance"] / 10

            )

            # -----------------------------------
            # Experience Score
            # Max considered = 10 years
            # -----------------------------------

            experience_score = min(

                candidate["Experience"] / 10,

                1.0

            )

            # -----------------------------------
            # Capacity Score
            # -----------------------------------

            capacity = self.capacity_service.get_capacity(

                employee

            )

            capacity_score = (

                capacity["remaining"]

                /

                capacity["capacity"]

            )

            # -----------------------------------
            # Current Workload
            # -----------------------------------

            workload = workload_dict.get(

                employee,

                0

            )

            workload_score = (

                100 - workload

            ) / 100

            # -----------------------------------
            # Final Weighted Score
            # -----------------------------------

            total_score = (

                skill_score * 0.40 +

                performance_score * 0.25 +

                experience_score * 0.15 +

                capacity_score * 0.10 +

                workload_score * 0.10

            )

            candidate["SkillScore"] = round(

                skill_score * 100,

                1

            )

            candidate["PerformanceScore"] = round(

                performance_score * 100,

                1

            )

            candidate["ExperienceScore"] = round(

                experience_score * 100,

                1

            )

            candidate["CapacityScore"] = round(

                capacity_score * 100,

                1

            )

            candidate["WorkloadScore"] = round(

                workload_score * 100,

                1

            )

            candidate["FinalScore"] = round(

                total_score * 100,

                2

            )

            candidate["RemainingCapacity"] = (

                capacity["remaining"]

            )

            candidate["Capacity"] = (

                capacity["capacity"]

            )

            scored_candidates.append(

                candidate

            )

        return scored_candidates