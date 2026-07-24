"""
==========================================================
Recommendation Scoring Service
==========================================================
"""


class RecommendationScoringService:

    def calculate(

        self,

        skill_score,

        capacity,

        experience

    ):

        capacity_score = capacity["remaining"] / capacity["capacity"]

        experience_score = min(

            experience / 10,

            1.0

        )

        total = (

            skill_score * 0.50 +

            capacity_score * 0.30 +

            experience_score * 0.20

        )

        confidence = round(

            total * 100,

            1

        )

        return {

            "capacity_score": capacity_score,

            "experience_score": experience_score,

            "total_score": total,

            "confidence": confidence

        }