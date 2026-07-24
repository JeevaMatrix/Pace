"""
==========================================================
File : jira_provider.py

Purpose:
Enterprise Jira Provider.

Implements the ProjectManagementProvider
interface for Atlassian Jira Cloud.

Plug-and-Play=>Fill the JIRA Credentials in the .env file

JIRA_BASE_URL=https://your-domain.atlassian.net
JIRA_EMAIL=your.email@company.com
JIRA_API_TOKEN=xxxxxxxxxxxxxxxxxxxx
JIRA_PROJECT_KEY=PACE


Author : Jeevanandh R
Project : PACE
==========================================================
"""

# --------------------------------------------------------
# Imports
# --------------------------------------------------------

import requests

from datetime import datetime

from integrations.project_management.base_provider import (
    ProjectManagementProvider
)

from integrations.project_management.lexical_builder import (
    LexicalBuilder
)

from config.settings import (

    JIRA_BASE_URL,

    JIRA_EMAIL,

    JIRA_API_TOKEN,

    JIRA_PROJECT_KEY

)


# --------------------------------------------------------
# Jira Provider
# --------------------------------------------------------

class JiraProvider(ProjectManagementProvider):

    """
    Enterprise Jira Provider.
    """

    def __init__(self):

        self.base_url = JIRA_BASE_URL.rstrip("/")

        self.project_key = JIRA_PROJECT_KEY

        self.headers = {

            "Accept": "application/json",

            "Content-Type": "application/json"

        }

        self.auth = (

            JIRA_EMAIL,

            JIRA_API_TOKEN

        )

    # ====================================================
    # Connection
    # ====================================================

    def connect(self):

        return self.health()

    def health(self):

        try:

            url = f"{self.base_url}/rest/api/3/project"

            response = requests.get(

                url,

                headers=self.headers,

                auth=self.auth,

                timeout=30

            )

            if response.ok:

                return {

                    "provider": "Jira",

                    "status": "Connected"

                }

            return {

                "provider": "Jira",

                "status": "Disconnected",

                "error": response.text

            }

        except Exception as e:

            return {

                "provider": "Jira",

                "status": "Disconnected",

                "error": str(e)

            }

    # ====================================================
    # Projects
    # ====================================================

    def get_projects(self):

        url = f"{self.base_url}/rest/api/3/project"

        response = requests.get(

            url,

            headers=self.headers,

            auth=self.auth,

            timeout=30

        )

        response.raise_for_status()

        return response.json()

    def get_project(

        self,

        project_id

    ):

        url = (

            f"{self.base_url}"

            f"/rest/api/3/project/{project_id}"

        )

        response = requests.get(

            url,

            headers=self.headers,

            auth=self.auth,

            timeout=30

        )

        response.raise_for_status()

        return response.json()

    # ====================================================
    # Team
    # ====================================================

    def get_team_members(self):

        raise NotImplementedError(

            "Will use Atlassian User API."

        )

    def get_workload(self):

        raise NotImplementedError(

            "Implemented after Jira access."

        )

    # ====================================================
    # Sprint
    # ====================================================

    def get_sprints(self):

        raise NotImplementedError(

            "Implemented after Jira access."

        )

    def get_active_sprint(self):

        raise NotImplementedError(

            "Implemented after Jira access."

        )

    # ====================================================
    # Ticket
    # ====================================================

    def create_ticket(

        self,

        ticket

    ):

        description = LexicalBuilder.build(

            ticket

        )

        payload = {

            "fields": {

                "project": {

                    "key": self.project_key

                },

                "summary": ticket.summary,

                "description": {

                    "type": "doc",

                    "version": 1,

                    "content": [

                        {

                            "type": "paragraph",

                            "content": [

                                {

                                    "text": description,

                                    "type": "text"

                                }

                            ]

                        }

                    ]

                },

                "issuetype": {

                    "name": "Story"

                }

            }

        }

        url = (

            f"{self.base_url}"

            f"/rest/api/3/issue"

        )

        response = requests.post(

            url,

            json=payload,

            headers=self.headers,

            auth=self.auth,

            timeout=30

        )

        response.raise_for_status()

        issue = response.json()

        # MODIFIED: Jira's create-issue response only contains
        # {id, key, self} — not a browse-able URL like Plane's
        # response does. Build it here so the frontend has a
        # consistent shape (ticket_id/url/status/created_at)
        # regardless of which provider is active.

        jira_url = (
            f"{self.base_url}"
            f"/browse/{issue['key']}"
        )

        return {

            "provider": "Jira",

            "issue_id": issue["id"],

            "ticket_id": issue["key"],

            "title": ticket.summary,

            "description": ticket.description,

            "priority": ticket.priority,

            "story_points": ticket.story_points,

            "assignee": ticket.assignee,

            "labels": ticket.labels,

            "acceptance_criteria": ticket.acceptance_criteria,

            "url": jira_url,

            "status": "Created",

            "created_at": datetime.now().isoformat()
        }

    def create_multiple_tickets(

        self,

        tickets

    ):

        created = []

        for ticket in tickets:

            created.append(

                self.create_ticket(

                    ticket

                )

            )

        return created

    def get_ticket(

        self,

        ticket_id

    ):

        url = (

            f"{self.base_url}"

            f"/rest/api/3/issue/{ticket_id}"

        )

        response = requests.get(

            url,

            headers=self.headers,

            auth=self.auth,

            timeout=30

        )

        response.raise_for_status()

        return response.json()

    def update_ticket(

        self,

        ticket_id,

        data

    ):

        url = (

            f"{self.base_url}"

            f"/rest/api/3/issue/{ticket_id}"

        )

        response = requests.put(

            url,

            json=data,

            headers=self.headers,

            auth=self.auth,

            timeout=30

        )

        response.raise_for_status()

        return {

            "status": "Updated"

        }

    def assign_ticket(

        self,

        ticket_id,

        assignee

    ):

        raise NotImplementedError(

            "Requires Jira accountId."

        )

    def transition_ticket(

        self,

        ticket_id,

        status

    ):

        raise NotImplementedError(

            "Implemented after Jira access."

        )

    def close_ticket(

        self,

        ticket_id

    ):

        raise NotImplementedError(

            "Implemented after Jira access."

        )

    def delete_ticket(

        self,

        ticket_id

    ):

        raise NotImplementedError(

            "Implemented after Jira access."

        )

    # ====================================================
    # Comments
    # ====================================================

    def add_comment(

        self,

        ticket_id,

        comment

    ):

        raise NotImplementedError()

    def add_attachment(

        self,

        ticket_id,

        attachment

    ):

        raise NotImplementedError()

    # ====================================================
    # Search
    # ====================================================

    def search_ticket(

        self,

        keyword

    ):

        raise NotImplementedError()