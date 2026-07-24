"""
==========================================================
File : reasoning_engine.py

Purpose:
Generates explainable AI reasoning for
employee recommendations.

This module converts recommendation
scores into human-readable explanations
that managers can understand before
approving task assignments.

Author : Jeevanandh R
Project : PACE
==========================================================
"""


class ReasoningEngine:

    """
    Generates explainable AI reasoning
    for recommendation candidates.
    """

    def __init__(self):

        pass

    # --------------------------------------------------

    def generate(

        self,

        ranking_result

    ):

        ranking = ranking_result["ranking"]

        for candidate in ranking:

            reasons = []

            # --------------------------------------
            # Skill Match
            # --------------------------------------

            if candidate["SkillScore"] >= 90:

                reasons.append(

                    "Excellent skill match for this task."

                )

            elif candidate["SkillScore"] >= 75:

                reasons.append(

                    "Strong technical skill alignment."

                )

            elif candidate["SkillScore"] >= 50:

                reasons.append(

                    "Partial skill match."

                )

            else:

                reasons.append(

                    "Limited direct skill match."

                )

            # --------------------------------------
            # Performance
            # --------------------------------------

            if candidate["PerformanceScore"] >= 90:

                reasons.append(

                    "Consistently high performer."

                )

            elif candidate["PerformanceScore"] >= 75:

                reasons.append(

                    "Good historical performance."

                )

            # --------------------------------------
            # Experience
            # --------------------------------------

            if candidate["ExperienceScore"] >= 80:

                reasons.append(

                    "Extensive project experience."

                )

            elif candidate["ExperienceScore"] >= 50:

                reasons.append(

                    "Relevant project experience."

                )

            # --------------------------------------
            # Capacity
            # --------------------------------------

            utilization = round(

                (
                    1 -

                    (
                        candidate["RemainingCapacity"]

                        /

                        candidate["Capacity"]

                    )

                ) * 100,

                1

            )

            if utilization < 50:

                reasons.append(

                    "Low workload. High availability."

                )

            elif utilization < 75:

                reasons.append(

                    "Balanced workload."

                )

            else:

                reasons.append(

                    "Currently handling multiple tasks."

                )

            # --------------------------------------
            # Recommendation Score
            # --------------------------------------

            reasons.append(

                f"Overall recommendation score: {candidate['FinalScore']}%."

            )

            candidate["Reasoning"] = reasons

        return ranking_result