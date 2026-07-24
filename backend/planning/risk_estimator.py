"""
==========================================================
Risk Estimator

Author : Jeevanandh R
==========================================================
"""


class RiskEstimator:

    """
    Estimates sprint delivery risk.
    """

    def estimate(

        self,

        capacity_result,

        timeline

    ):

        risk = []

        score = 0

        if not capacity_result["fits"]:

            score += 50

            risk.append(

                "Sprint capacity exceeded."

            )

        if timeline["estimated_days"] >= 8:

            score += 20

            risk.append(

                "Large implementation effort."

            )

        if score == 0:

            level = "Low"

        elif score < 40:

            level = "Medium"

        else:

            level = "High"

        return {

            "risk_score": score,

            "risk_level": level,

            "risks": risk

        }