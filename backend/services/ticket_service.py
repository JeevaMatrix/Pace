"""
==========================================================
File : ticket_service.py

Purpose:
Enterprise Ticket Service.

Acts as the bridge between PACE and any
Project Management provider.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from integrations.project_management.provider_factory import (
    ProviderFactory
)


class TicketService:

    """
    Provider-independent Ticket Service.
    """

    def __init__(self):

        self.provider = ProviderFactory.get_provider()

    # --------------------------------------------------

    def create_ticket(

        self,

        ticket

    ):

        """
        Creates a single ticket.
        """

        return self.provider.create_ticket(

            ticket

        )

    # --------------------------------------------------

    def create_multiple_tickets(

        self,

        tickets

    ):

        return self.provider.create_multiple_tickets(

            tickets

        )

    # --------------------------------------------------

    def get_projects(self):

        return self.provider.get_projects()

    # --------------------------------------------------

    def get_project(

        self,

        project_id

    ):

        return self.provider.get_project(

            project_id

        )

    # --------------------------------------------------

    def health(self):

        return self.provider.health()


# ----------------------------------------------------------
# Legacy Wrapper
# ----------------------------------------------------------

_service = TicketService()


def create_project_ticket(

    ticket

):

    return _service.create_ticket(

        ticket

    )