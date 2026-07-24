"""
==========================================================
Context Node

Loads previous project knowledge
before AI processing begins.

Author : Jeevanandh R
==========================================================
"""

from memory.context_retriever import (
    ContextRetriever
)

retriever = ContextRetriever()


def context_node(state):

    context = retriever.retrieve(

        state["project_id"]

    )

    state["knowledge_graph"] = (

        context["knowledge_graph"]

    )

    state["project_context"] = (

        context["recent_memories"]

    )

    return state