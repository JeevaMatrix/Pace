"""
Summary Node
"""

from agents.summary_agent import (
    generate_summary
)


def summary_node(state):

    state["summary"] = generate_summary(

        state["cleaned_transcript"]

    )

    return state