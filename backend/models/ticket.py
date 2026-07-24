"""
==========================================================
File : ticket.py

Purpose:
Defines the Ticket model used throughout PACE.

Instead of passing multiple variables or
unstructured dictionaries, the application
passes Ticket objects.

These models also provide automatic validation
through Pydantic.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

from typing import List, Optional

from pydantic import BaseModel


# --------------------------------------------------------
# Ticket Model
# --------------------------------------------------------
from typing import List, Optional
from pydantic import BaseModel


class Ticket(BaseModel):

    ticket_id: Optional[str] = None

    title: str

    description: str

    assignee: Optional[str] = None

    priority: str = "medium"

    story_points: int = 3

    business_value: str = ""

    status: str = "Draft"

    sprint: Optional[str] = None

    labels: List[str] = []

    dependencies: List[str] = []

    acceptance_criteria: List[str] = []

    recommendation: Optional[dict] = None