"""
==========================================================
File : recommendation_engine.py

Purpose:
Enterprise AI Recommendation Engine.

This module orchestrates the complete
recommendation pipeline.

Pipeline

Task
    ↓
Candidate Builder
    ↓
Scoring Engine
    ↓
Ranking Engine
    ↓
Confidence Engine
    ↓
Reasoning Engine
    ↓
Final Recommendation

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from recommendation.candidate_builder import (
    CandidateBuilder
)

from recommendation.scoring_engine import (
    ScoringEngine
)

from recommendation.ranking_engine import (
    RankingEngine
)

from recommendation.confidence_engine import (
    ConfidenceEngine
)

from recommendation.reasoning_engine import (
    ReasoningEngine
)


class RecommendationEngine:

    """
    Coordinates the complete
    AI recommendation workflow.
    """

    def __init__(self):

        self.builder = CandidateBuilder()

        self.scoring = ScoringEngine()

        self.ranking = RankingEngine()

        self.confidence = ConfidenceEngine()

        self.reasoning = ReasoningEngine()

    # --------------------------------------------------

    def recommend(

        self,

        task,

        employees_df,

        workload_dict

    ):

        # ----------------------------------------
        # Step 1
        # Build Candidates
        # ----------------------------------------

        candidates = self.builder.build_candidates(

            task,

            employees_df

        )

        # ----------------------------------------
        # Step 2
        # Score Candidates
        # ----------------------------------------

        scored_candidates = self.scoring.score_candidates(

            candidates,

            workload_dict

        )

        # ----------------------------------------
        # Step 3
        # Rank Candidates
        # ----------------------------------------

        ranking_result = self.ranking.rank(

            scored_candidates

        )

        # ----------------------------------------
        # Step 4
        # Confidence
        # ----------------------------------------

        ranking_result["confidence"] = (

            self.confidence.calculate(

                ranking_result["ranking"]

            )

        )

        # ----------------------------------------
        # Step 5
        # Explainability
        # ----------------------------------------

        ranking_result = self.reasoning.generate(

            ranking_result

        )

        return ranking_result


# ------------------------------------------------------
# Backward Compatibility
# ------------------------------------------------------

_engine = RecommendationEngine()


def recommend_employees(

    task,

    employees_df,

    workload_dict

):
    """
    Legacy wrapper.

    Existing code can continue calling
    recommend_employees() without any
    modifications.
    """

    return _engine.recommend(

        task,

        employees_df,

        workload_dict

    )