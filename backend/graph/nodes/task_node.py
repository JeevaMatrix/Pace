"""
Task Extraction Node
"""

from agents.task_extraction_agent import (
    extract_tasks
)


def task_node(state):

    state["tasks"] = extract_tasks(

        state["cleaned_transcript"],

        context_text=state.get("context_text", "")

    )

    return state