"""
==========================================================
Approval Validator

Author : Jeevanandh R
==========================================================
"""


class ApprovalValidator:

    def validate(self, approval):

        if approval.ticket_id == "":

            raise ValueError("Ticket ID cannot be empty.")

        return True
    def validate_meeting(self,request):
        
        if request.meeting_id == "":

            raise ValueError(

            "Meeting ID required."

            )

        if request.project_id == "":

            raise ValueError(

            "Project ID required."

        )

        return True