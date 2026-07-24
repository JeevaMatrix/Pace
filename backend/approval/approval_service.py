"""
==========================================================
Approval Service

Author : Jeevanandh R
==========================================================
"""

from approval.approval_validator import (
    ApprovalValidator
)

from approval.approval_repository import (
    ApprovalRepository
)


class ApprovalService:

    def __init__(self):

        self.validator = ApprovalValidator()

        self.repository = ApprovalRepository()

    # ------------------------------------------

    def approve(

        self,

        ticket,

        approval_request

    ):

        self.validator.validate(

            approval_request

        )

        # ----------------------------
        # Manager edits
        # ----------------------------

        if approval_request.assignee:

            ticket.assignee = approval_request.assignee

        if approval_request.priority:

            ticket.priority = approval_request.priority

        if approval_request.sprint:

            ticket.sprint = approval_request.sprint

        self.repository.save(

            approval_request

        )

        ticket.status = "Approved"

        return ticket
# ----------------------------------------------------------
# Meeting Approval
# ----------------------------------------------------------

    def approve_meeting(self,state,approval_request):
        """
        Approves the complete meeting.
        """
        self.validator.validate_meeting(
            approval_request
    )
        state["approved_tickets"] = (

          approval_request.modified_tickets

        )
        state["approval_status"] = True
        self.repository.save(
            approval_request

     )
        return state

