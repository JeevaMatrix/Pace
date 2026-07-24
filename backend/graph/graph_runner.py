"""
==========================================================
File : graph_runner.py

Purpose:
Single entry point for executing
the PACE LangGraph workflow.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

from datetime import datetime
import uuid

from graph.meeting_graph import meeting_graph

from providers.employee.csv_employee_provider import (
    CSVEmployeeProvider
)

from repositories.employee_repository import (
    EmployeeRepository
)

from integrations.jira_loader import (
    load_jira_tasks
)

from integrations.workload_calculator import (
    calculate_workload
)


class GraphRunner:

    """
    Executes the complete
    LangGraph workflow.
    """

    def __init__(self):

        provider = CSVEmployeeProvider()

        self.employee_repository = EmployeeRepository(
            provider
        )

    # --------------------------------------------------

    def run(

        self,

        audio_path,

        project_id=None,

        context_text=""

    ):

        # -----------------------------------------
        # Load Shared Resources
        # -----------------------------------------

        employees = self.employee_repository.get_all()

        jira_tasks = load_jira_tasks(

            "data/jira/jira_tasks.csv"

        )

        workload = calculate_workload(

            jira_tasks

        )

        # -----------------------------------------
        # Initial Graph State
        # -----------------------------------------

        state = {

            # -------------------------
            # Project
            # -------------------------

            "project_id": project_id if project_id is not None else "PACE",

            # Manually-logged project background (see project_context_entries /
            # bot_service._build_context_text) — separate from
            # "project_context", which the existing memory/context_node
            # pipeline populates from past meeting memory.
            "context_text": context_text,

            "meeting_id": str(

                uuid.uuid4()

            ),

            "meeting_date": datetime.now()

            .strftime("%Y-%m-%d"),

            # -------------------------
            # Input
            # -------------------------

            "audio_path": audio_path,

            # -------------------------
            # Shared Resources
            # -------------------------

            "employees": employees,

            "workload": workload,

            # -------------------------
            # Speech
            # -------------------------

            "transcript": "",

            "cleaned_transcript": "",

            # -------------------------
            # AI Outputs
            # -------------------------

            "summary": "",

            "tasks": "",

            "generated_tickets": [],

            "recommendations": {},

            "acceptance_criteria": [],

            "sprint_plan": {},

            "dependency_analysis": {},

            "project_health": {},

            "impact_analysis": {},

            "executive_decision": {},

            "knowledge_graph": {},

            "project_context": {},

            "sprint_metrics": {},

            # -------------------------
            # Human
            # -------------------------

            "meeting_approved": False,

            "approved_by": "",

            "approval_comments": "",

            "approved_tickets": [],

            "rejected_tickets": [],

            # -------------------------
            # Integrations
            # -------------------------

            "jira_results": [],

            "plane_results": [],

            "integration_status": {

                "jira": "Not Connected",

                "plane": "Not Connected",

                "teams": "Not Connected"

            },

            # -------------------------
            # Output
            # -------------------------

            "response": {}

        }

        result = meeting_graph.invoke(

            state

        )

        return {

    "meeting_id":

        result["meeting_id"],

    "project_id":

        result["project_id"],

    "meeting_date":

        result["meeting_date"],

    "transcript":

        result["transcript"],

    "cleaned_transcript":

        result["cleaned_transcript"],

    "summary":

        result["summary"],

    "tasks":

        result["tasks"],

    "generated_tickets":

        result["generated_tickets"],

    "recommendations":

        result["recommendations"],

    "acceptance_criteria":

        result["acceptance_criteria"],

    "sprint_plan":

        result["sprint_plan"],

    "dependency_analysis":

        result["dependency_analysis"],

    "project_health":

        result["project_health"],

    "impact_analysis":

        result["impact_analysis"],

    "executive_decision":

        result["executive_decision"],

    "meeting_approved":

        result["meeting_approved"],

    "jira_results":

        result["jira_results"],

    "plane_results":

        result["plane_results"]

}