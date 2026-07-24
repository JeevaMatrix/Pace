"""
==========================================================
File : ticket_request.py

Purpose:
API Request Model

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from typing import List, Optional

from pydantic import BaseModel


class TicketRequest(BaseModel):

    title: str

    description: str

    priority: str = "medium"

    story_points: int = 3

    assignee: Optional[str] = None

    business_value: str = ""

    labels: List[str] = []

    acceptance_criteria: List[str] = []