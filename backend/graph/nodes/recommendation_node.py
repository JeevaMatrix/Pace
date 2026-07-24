"""
==========================================================
Recommendation Node

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from recommendation.recommendation_engine import (
    RecommendationEngine
)

engine = RecommendationEngine()


def recommendation_node(state):

    employees = state["employees"]

    workload = state["workload"]

    recommendations = {}

    for ticket in state["generated_tickets"]:

        result = engine.recommend(

            task=ticket.summary,

            employees_df=employees,

            workload_dict=workload

        )

        ticket.recommendation = result

        if result.get("recommended"):

            ticket.assignee = (

                result["recommended"]["Employee"]

            )

        recommendations[ticket.summary] = result

    state["recommendations"] = recommendations

    return state