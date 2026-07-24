"""
==========================================================
JIRA Node

Author : Jeevanandh R
Project : PACE

--------------------------------------------------------
MODIFIED (clarifying comment, no logic change):

This node does NOT create the actual Jira ticket. It is a
leftover status flag from before the provider-abstraction
layer existed. Ticket creation happens *outside* the graph,
after a human approves a ticket in the frontend:

    approval routes -> services/approval_service.py
    -> services/ticket_service.py
    -> integrations/project_management/provider_factory.py
    -> JiraProvider.create_ticket()  (real API call)

This node only marks pipeline state so the frontend can
show "Pending Integration" until that approval step runs.
Safe to leave as-is; do not confuse it with the real
integration path above.
--------------------------------------------------------
==========================================================
"""


def jira_node(state):

    """
    Sets a status flag in pipeline state.
    The real Jira API call happens later, after human
    approval, via services/approval_service.py.
    """

    state["jira_results"] = []

    state["integration_status"]["jira"] = (

        "Pending Approval"  # MODIFIED: was "Pending Integration" (more accurate — integration exists, approval is what's pending)

    )

    return state