"""
==========================================================
File : meeting_graph.py

Purpose:
Defines the LangGraph workflow for PACE.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from langgraph.graph import (
    StateGraph,
    START,
    END
)

from graph.state import PACEState

# -------------------------------------------------------
# Nodes
# -------------------------------------------------------

from graph.nodes.transcription_node import (
    transcription_node
)

from graph.nodes.cleaning_node import (
    cleaning_node
)

from graph.nodes.summary_node import (
    summary_node
)

from graph.nodes.task_node import (
    task_node
)

from graph.nodes.ticket_node import (
    ticket_node
)

from graph.nodes.recommendation_node import (
    recommendation_node
)

from graph.nodes.sprint_node import (
    sprint_node
)

from graph.nodes.dependency_node import (
    dependency_node
)

from graph.nodes.project_health_node import (
    project_health_node
)

from graph.nodes.impact_node import (
    impact_node
)

from graph.nodes.executive_node import (
    executive_node
)

from graph.nodes.approval_node import (
    approval_node
)

from graph.nodes.jira_node import (
    jira_node
)

from graph.nodes.project_memory_node import (
    project_memory_node
)
from graph.nodes.context_node import (
    context_node
)
# -------------------------------------------------------
# Graph Builder
# -------------------------------------------------------

graph_builder = StateGraph(PACEState)

# -------------------------------------------------------
# Register Nodes
# -------------------------------------------------------

graph_builder.add_node(
    "transcription",
    transcription_node
)

graph_builder.add_node(
    "cleaning",
    cleaning_node
)

graph_builder.add_node(
    "summary",
    summary_node
)

graph_builder.add_node(
    "tasks",
    task_node
)
graph_builder.add_node(

    "context",

    context_node

)
graph_builder.add_node(
    "ticket",
    ticket_node
)

graph_builder.add_node(
    "recommendation",
    recommendation_node
)

graph_builder.add_node(
    "sprint",
    sprint_node
)

graph_builder.add_node(
    "dependency",
    dependency_node
)

graph_builder.add_node(
    "project_health",
    project_health_node
)

graph_builder.add_node(
    "impact",
    impact_node
)

graph_builder.add_node(
    "executive",
    executive_node
)

graph_builder.add_node(
    "approval",
    approval_node
)

graph_builder.add_node(
    "jira",
    jira_node
)

graph_builder.add_node(
    "project_memory",
    project_memory_node
)

# -------------------------------------------------------
# Workflow
# -------------------------------------------------------

graph_builder.add_edge(
    START,
    "context"
)
graph_builder.add_edge("context", "transcription")

graph_builder.add_edge(
    "transcription",
    "cleaning"
)

graph_builder.add_edge(
    "cleaning",
    "summary"
)

graph_builder.add_edge(
    "summary",
    "tasks"
)

graph_builder.add_edge(
    "tasks",
    "ticket"
)

graph_builder.add_edge(
    "ticket",
    "recommendation"
)

graph_builder.add_edge(
    "recommendation",
    "sprint"
)

graph_builder.add_edge(
    "sprint",
    "dependency"
)

graph_builder.add_edge(
    "dependency",
    "project_health"
)

graph_builder.add_edge(
    "project_health",
    "impact"
)

graph_builder.add_edge(
    "impact",
    "executive"
)

graph_builder.add_edge(
    "executive",
    "approval"
)

graph_builder.add_edge(
    "approval",
    "jira"
)

graph_builder.add_edge(
    "jira",
    "project_memory"
)

graph_builder.add_edge(
    "project_memory",
    END
)

# -------------------------------------------------------
# Compile
# -------------------------------------------------------

meeting_graph = graph_builder.compile()