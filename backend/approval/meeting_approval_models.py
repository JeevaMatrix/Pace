"""
==========================================================
Meeting Approval Models

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel

from models.ticket import Ticket


class MeetingApprovalRequest(BaseModel):

    meeting_id: str

    project_id: str

    approved: bool

    approved_by: str

    comments: Optional[str] = None

    modified_tickets: List[Ticket] = []


class MeetingApprovalResponse(BaseModel):

    success: bool

    approval_time: datetime

    message: str