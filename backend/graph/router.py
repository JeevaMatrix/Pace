"""
==========================================================
Graph Router

Determines the next node based on the
current workflow state.

Author : Jeevanandh R
Project : PACE
==========================================================
"""


# --------------------------------------------------------
# Executive Decision Router
# --------------------------------------------------------

def executive_router(state):
    """
    Determines whether the workflow should
    proceed directly to Jira or wait for
    manager approval.
    """

    decision = state.get("executive_decision", {})

    decision_type = decision.get(
        "decision",
        "Review"
    )

    if decision_type == "Approve":
        return "jira"

    return "approval"


# --------------------------------------------------------
# Approval Router
# --------------------------------------------------------

def approval_router(state):
    """
    Determines whether manager approval
    has been completed.
    """

    if state.get("meeting_approved", False):
        return "jira"

    return "approval"


# --------------------------------------------------------
# Jira Router
# --------------------------------------------------------

def jira_router(state):
    """
    Determines whether Project Memory
    should be updated after Jira sync.
    """

    return "project_memory"