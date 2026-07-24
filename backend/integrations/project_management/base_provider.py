"""
==========================================================
File : base_provider.py

Purpose:
Defines the enterprise interface that every
Project Management provider must implement.

PACE interacts only with this interface.

Providers:
    • Plane
    • Jira
    • Azure DevOps
    • GitHub Projects
    • ClickUp
    • Asana
    • Monday.com

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from abc import ABC
from abc import abstractmethod


class ProjectManagementProvider(ABC):

    """
    Enterprise Project Management Provider Interface.
    """

    # --------------------------------------------------
    # Connection
    # --------------------------------------------------

    @abstractmethod
    def connect(self):
        """
        Establish provider connection.
        """
        pass

    @abstractmethod
    def health(self):
        """
        Returns provider health.
        """
        pass

    # --------------------------------------------------
    # Projects
    # --------------------------------------------------

    @abstractmethod
    def get_projects(self):
        """
        Returns all projects.
        """
        pass

    @abstractmethod
    def get_project(
        self,
        project_id
    ):
        """
        Returns a project.
        """
        pass

    # --------------------------------------------------
    # Team
    # --------------------------------------------------

    @abstractmethod
    def get_team_members(self):
        """
        Returns project members.
        """
        pass

    @abstractmethod
    def get_workload(self):
        """
        Returns workload information.
        """
        pass

    # --------------------------------------------------
    # Sprint
    # --------------------------------------------------

    @abstractmethod
    def get_sprints(self):
        """
        Returns all sprints.
        """
        pass

    @abstractmethod
    def get_active_sprint(self):
        """
        Returns current sprint.
        """
        pass

    # --------------------------------------------------
    # Tickets
    # --------------------------------------------------

    @abstractmethod
    def create_ticket(
        self,
        ticket
    ):
        """
        Creates one ticket.
        """
        pass

    @abstractmethod
    def create_multiple_tickets(
        self,
        tickets
    ):
        """
        Creates multiple tickets.
        """
        pass

    @abstractmethod
    def get_ticket(
        self,
        ticket_id
    ):
        """
        Returns ticket.
        """
        pass

    @abstractmethod
    def update_ticket(
        self,
        ticket_id,
        data
    ):
        """
        Updates ticket.
        """
        pass

    @abstractmethod
    def assign_ticket(
        self,
        ticket_id,
        assignee
    ):
        """
        Assign ticket.
        """
        pass

    @abstractmethod
    def transition_ticket(
        self,
        ticket_id,
        status
    ):
        """
        Move ticket workflow.
        """
        pass

    @abstractmethod
    def close_ticket(
        self,
        ticket_id
    ):
        """
        Close ticket.
        """
        pass

    @abstractmethod
    def delete_ticket(
        self,
        ticket_id
    ):
        """
        Delete ticket.
        """
        pass

    # --------------------------------------------------
    # Comments
    # --------------------------------------------------

    @abstractmethod
    def add_comment(
        self,
        ticket_id,
        comment
    ):
        """
        Adds comment.
        """
        pass

    @abstractmethod
    def add_attachment(
        self,
        ticket_id,
        attachment
    ):
        """
        Upload attachment.
        """
        pass

    # --------------------------------------------------
    # Search
    # --------------------------------------------------

    @abstractmethod
    def search_ticket(
        self,
        keyword
    ):
        """
        Search tickets.
        """
        pass