"""
==========================================================
File : plane_provider.py

Purpose:
Implements the Project Management Provider
interface for Plane.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------
import json
import requests
from .lexical_builder import LexicalBuilder
from datetime import datetime

from .base_provider import ProjectManagementProvider

from config.settings import (

    PLANE_API_KEY,

    PLANE_WORKSPACE,

    PLANE_PROJECT_ID

)


# --------------------------------------------------------
# Plane Provider
# --------------------------------------------------------
class PlaneProvider(ProjectManagementProvider):

    """
    Enterprise Plane Provider.

    Receives TicketSchema objects from
    TicketService and converts them into
    professional Plane issues.

    No LLM logic exists here.
    """

    # --------------------------------------------------
    # Constructor
    # --------------------------------------------------

    def __init__(self):

        self.api_key = PLANE_API_KEY

        self.workspace = PLANE_WORKSPACE

        self.project_id = PLANE_PROJECT_ID

        self.base_url = (

            f"https://api.plane.so/api/v1/"
            f"workspaces/{self.workspace}"

        )

        self.headers = {

            "x-api-key": self.api_key,

            "Content-Type": "application/json"

        }

        # Cache of workspace members (name/email -> Plane user UUID), so
        # ticket.assignee (a plain name like "Meena") can actually be
        # turned into the UUID Plane's API requires. Fetched once and
        # reused — the member list doesn't change often enough to
        # justify a call on every single ticket.
        self._member_cache = None

    def _get_members(self):
        if self._member_cache is not None:
            return self._member_cache
        try:
            response = requests.get(
                f"{self.base_url}/members/",
                headers=self.headers,
                timeout=15,
            )
            response.raise_for_status()
            data = response.json()
            # Some Plane deployments paginate this (a {"results": [...]}
            # envelope), others return a bare list — handle both.
            self._member_cache = data.get("results", data) if isinstance(data, dict) else data
        except Exception as e:
            print(f"Plane: couldn't fetch workspace members, tickets will be created unassigned: {e}")
            self._member_cache = []
        return self._member_cache

    def _resolve_assignee(self, assignee_name: str):
        """Matches a plain name (what the AI put in TicketSchema.assignee)
        against real Plane workspace members by display name or email.
        Returns a member UUID, or None if there's no confident match —
        callers should just omit the assignees field rather than guess,
        since assigning the wrong person is worse than leaving it blank."""
        if not assignee_name or assignee_name.strip().lower() == "unassigned":
            return None

        target = assignee_name.strip().lower()
        for member in self._get_members():
            candidates = [
                member.get("display_name", ""),
                f"{member.get('first_name', '')} {member.get('last_name', '')}".strip(),
                member.get("email", "").split("@")[0],
            ]
            if any(c.strip().lower() == target for c in candidates if c):
                return member.get("id") or member.get("member_id")
        return None
    # --------------------------------------------------
    # Connection
        # --------------------------------------------------

    def connect(self):

        """
        Establish provider connection.
        """

        return self.health()
    
    # --------------------------------------------------
    # Create Issue
    # --------------------------------------------------

    def create_ticket(

        self,
        ticket

    ):

        """
        Creates a professional Agile Story
        inside Plane.
        """

        url = (

            f"{self.base_url}"
            f"/projects/{self.project_id}"
            f"/work-items/"

        )
        description_html = LexicalBuilder.build_html(ticket)
        # ------------------------------------------------
# Normalize Priority for Plane
# ------------------------------------------------

        priority = ticket.priority.lower()

        priority_map = {

            "critical": "urgent",

            "high": "high",

            "medium": "medium",

            "low": "low"

        }

        priority = priority_map.get(

            priority,

            "medium"

        )
        

        assignee_id = self._resolve_assignee(ticket.assignee)

        payload = {

            "name": ticket.summary,

            "description_html": description_html,

            "priority": priority

        }

        if assignee_id:
            payload["assignees"] = [assignee_id]
        else:
            print(
                f"Plane: couldn't match assignee '{ticket.assignee}' to a "
                f"workspace member — creating unassigned. Check they're "
                f"added to this Plane workspace with a matching name."
            )
        
        print("\n========== LEXICAL PAYLOAD ==========")
        print(json.dumps(payload,indent=2))
        print("\n====================\n")

        response = requests.post(

            url,

            headers=self.headers,

            json=payload,

            timeout=30

        )

        if not response.ok:

            raise Exception(

                f"Plane API Error "

                f"{response.status_code}: "

                f"{response.text}"

            )

        plane_ticket= response.json()

        plane_url = (

            f"https://app.plane.so/"
            f"{self.workspace}"
            f"/projects/"
            f"{self.project_id}"
            f"/issues/"
            f"{plane_ticket['id']}"

        )

        return {

            "provider": "Plane",

            "issue_id": plane_ticket["id"],

            "ticket_id": f"PACE-{plane_ticket['sequence_id']}",

            "sequence_id": plane_ticket["sequence_id"],

            "title": ticket.summary,

            "description": ticket.description,

            "business_value": ticket.business_value,

            "story_points": ticket.story_points,

            "priority": ticket.priority,

            "labels": ticket.labels,

            "assignee": ticket.assignee,

            "acceptance_criteria": ticket.acceptance_criteria,

            "plane_url": plane_url,

            "url": plane_url,  # MODIFIED: generic alias so frontend doesn't need provider-specific field names

            "status": "Created",

            "created_at": datetime.now().isoformat()

        }

    # --------------------------------------------------
    # Create Multiple Issues
    # --------------------------------------------------

    def create_multiple_tickets(

        self,

        tickets

    ):

        """
        Creates multiple TicketSchema
        objects inside Plane.
        """
        created = []

        for ticket in tickets:

            created.append(

            self.create_ticket(ticket)

        )

        return created

    # --------------------------------------------------
    # Get Projects
    # --------------------------------------------------

    def get_projects(self):

        url = (

            f"{self.base_url}"

            f"/projects/"

        )

        response = requests.get(

            url,

            headers=self.headers,

            timeout=30

        )

        if not response.ok:

            raise Exception(

                f"Plane API Error "

                f"{response.status_code}: "

                f"{response.text}"

            )

        return response.json()
    def get_project(self,project_id):

        projects = self.get_projects()

        for project in projects:

            if project["id"] == project_id:

                return project

        return None

    # --------------------------------------------------
    # Get Issue
    # --------------------------------------------------

    def get_ticket(

        self,

        ticket_id

    ):

        url = (

            f"{self.base_url}"

            f"/projects/{self.project_id}"

            f"/work-items/{ticket_id}/"

        )

        response = requests.get(

            url,

            headers=self.headers,

            timeout=30

        )

        if not response.ok:

            raise Exception(

                f"Plane API Error "

                f"{response.status_code}: "

                f"{response.text}"

            )

        return response.json()

    # --------------------------------------------------
    # Update Issue
    # --------------------------------------------------

    def update_ticket(

        self,

        ticket_id,

        data

    ):

        url = (

            f"{self.base_url}"

            f"/projects/{self.project_id}"

            f"/work-items/{ticket_id}/"

        )

        response = requests.patch(

            url,

            headers=self.headers,

            json=data,

            timeout=30

        )

        if not response.ok:

            raise Exception(

                f"Plane API Error "

                f"{response.status_code}: "

                f"{response.text}"

            )

        return response.json()

    # --------------------------------------------------
    # Assign Issue
    # --------------------------------------------------

    def assign_ticket(

        self,

        ticket_id,

        assignee

    ):

        """
        Future implementation.

        Plane requires an internal
        User ID.

        PACE HR Mapping Agent will
        later convert employee names
        into Plane IDs automatically.
        """

        raise NotImplementedError(

            "Assign Issue is not implemented."

        )
    # --------------------------------------------------
    # Attachment
    # --------------------------------------------------

    def add_attachment(

    self,

    ticket_id,

    attachment

    ):

        raise NotImplementedError(

        "Plane attachment upload not implemented."

    )

    # --------------------------------------------------
    # Add Comment
    # --------------------------------------------------

    def add_comment(

        self,

        ticket_id,

        comment

    ):

        raise NotImplementedError(

            "Add Comment is not implemented."

        )

    # --------------------------------------------------
    # Close Issue
    # --------------------------------------------------

    def close_ticket(

        self,

        ticket_id

    ):

        raise NotImplementedError(

            "Close Issue is not implemented."

        )

    # --------------------------------------------------
    # Provider Health
    # --------------------------------------------------

    def health(self):

        try:

            self.get_projects()

            return {

                "provider": "Plane",

                "workspace": self.workspace,

                "project": self.project_id,

                "status": "Connected"

            }

        except Exception as e:

            return {

                "provider": "Plane",

                "workspace": self.workspace,

                "project": self.project_id,

                "status": "Disconnected",

                "error": str(e)

            }
    # --------------------------------------------------
    # Sprint
    # --------------------------------------------------

    def get_sprints(self):

        raise NotImplementedError(

            "Sprint retrieval will be implemented with Plane Cycles."

        )


    def get_active_sprint(self):

        raise NotImplementedError(

            "Active Sprint retrieval will be implemented."

        )
    # --------------------------------------------------
    # Team
    # --------------------------------------------------

    def get_team_members(self):

        raise NotImplementedError(

            "Team member retrieval not implemented."

        )


    def get_workload(self):

        raise NotImplementedError(

            "Workload retrieval not implemented."

    )
    # --------------------------------------------------
    # Search
    # --------------------------------------------------

    def search_ticket(

        self,

        keyword

    ):

        raise NotImplementedError(

            "Ticket search not implemented."

        )
    # --------------------------------------------------
    # Delete
    # --------------------------------------------------

    def delete_ticket(

        self,

        ticket_id

    ):

        raise NotImplementedError(

            "Delete Ticket not implemented."

        )
    # --------------------------------------------------
    # Transition
    # --------------------------------------------------

    def transition_ticket(

        self,

        ticket_id,

        status

    ):

        raise NotImplementedError(

        "Workflow transitions not implemented."

        )