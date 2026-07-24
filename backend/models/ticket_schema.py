"""
==========================================================
File : ticket_schema.py

Purpose:
Defines the standard ticket model used
throughout PACE.

This model is provider-independent.

Plane, Jira and Azure DevOps all consume
this schema.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from dataclasses import dataclass, field, fields as dataclass_fields


@dataclass
class TicketSchema:

    # NOTE: this used to be named `title`, but every real call site
    # (jira_provider, plane_provider, lexical_builder, ticket_node,
    # ticket_generation_agent) already constructs/reads `.summary` — the
    # mismatch meant TicketSchema(summary=...) raised a TypeError on
    # every single ticket generated. Renamed to match the field that's
    # actually used everywhere, with `title` kept below as a read-only
    # alias for the couple of older call sites (planning/dependency_engine.py,
    # services/sprint_service.py) that still read `.title`.
    summary: str

    description: str

    business_value: str

    story_points: int

    priority: str

    assignee: str

    labels: list[str] = field(default_factory=list)

    acceptance_criteria: list[str] = field(default_factory=list)

    # Which project this ticket belongs to — needed so approval can be
    # checked against that project's owner/approver, not just accepted
    # from anyone who can reach the API.
    project_id: int | None = None

    # The tasks-table row id this ticket was persisted as (see
    # bot_service.process_upload / TaskRepository). Lets a reloaded
    # meeting know which tickets were already approved, and lets
    # approval_service record the approval against the right row.
    task_id: int | None = None

    @property
    def title(self) -> str:
        return self.summary

    @classmethod
    def known_fields(cls) -> set:
        return {f.name for f in dataclass_fields(cls)}