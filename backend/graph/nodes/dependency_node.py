"""
==========================================================
Dependency Node

Analyzes dependencies between
generated tickets.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from planning.dependency_service import (
    DependencyService
)

service = DependencyService()


def dependency_node(state):

    analysis = service.generate(

        state["generated_tickets"]

    )

    state["dependency_analysis"] = analysis

    return state