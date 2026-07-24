"""
==========================================================
PACE LangGraph State

Shared state across every node.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from __future__ import annotations

from typing import TypedDict

from pandas import DataFrame

from models.ticket import Ticket


class PACEState(TypedDict):

    # --------------------------------------------------
    # Project Information
    # --------------------------------------------------

    project_id: str

    meeting_id: str

    meeting_date: str

    # --------------------------------------------------
    # Input
    # --------------------------------------------------

    audio_path: str

    # --------------------------------------------------
    # Shared Resources
    # --------------------------------------------------

    employees: DataFrame

    workload: dict

    # --------------------------------------------------
    # Speech Processing
    # --------------------------------------------------

    transcript: str

    cleaned_transcript: str

    # --------------------------------------------------
    # AI Outputs
    # --------------------------------------------------

    summary: str

    tasks: str

    generated_tickets: list[Ticket]

    recommendations: dict

    acceptance_criteria: list

    sprint_plan: dict

    dependency_analysis: dict

    project_health: dict

    impact_analysis: dict

    executive_decision: dict

    knowledge_graph: dict

    project_context: dict

    # Manually-logged project background (see project_context_entries /
    # bot_service._build_context_text) fed into task extraction. Must be
    # declared here — LangGraph only tracks keys present in this
    # TypedDict; anything else passed into invoke() is silently dropped.
    context_text: str

    # --------------------------------------------------
    # Approval
    # --------------------------------------------------

    meeting_approved: bool

    approved_by: str

    approval_comments: str

    approved_tickets: list[Ticket]

    rejected_tickets: list[Ticket]

    # --------------------------------------------------
    # Integrations
    # --------------------------------------------------

    jira_results: list

    plane_results: list

    integration_status: dict
    sprint_metrics: dict

    # --------------------------------------------------
    # Final Response
    # --------------------------------------------------

    response: dict