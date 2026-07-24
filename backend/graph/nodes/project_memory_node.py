"""
==========================================================
Project Memory Node

Purpose:
Stores the meeting outcome
inside long-term memory.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from memory.project_memory_engine import (
    ProjectMemoryEngine
)

from memory.memory_models import (
    MemoryRecord
)

engine = ProjectMemoryEngine()


def project_memory_node(state):

    """
    Stores project memory.
    """

    record = MemoryRecord(

        meeting_id=state["meeting_id"],

        meeting_date=state["meeting_date"],

        summary=state["summary"],

        tasks=[

        ticket.summary

        for ticket in state["generated_tickets"]

        ],

        # BUG FIX: this was never set, so every memory record saved with
        # project="" — meaning project_memory_repository had nothing to
        # scope by even after the schema gained project_id. Now carries
        # the real project through.
        project=state.get("project_id", "")

    )

    engine.store(

        record

    )

    return state