import os
import uuid
import json
import dataclasses

from repositories.project_repository import ProjectRepository
from repositories.task_repository import TaskRepository
from auth.auth_repository import AuthRepository
from bots.bot_provider_factory import get_bot_provider
from graph.graph_runner import GraphRunner
from vision.screen_vision_service import is_video, build_screen_insights

runner = GraphRunner()


def _json_default(obj):
    """BUG FIX: this used to be `default=str` at the json.dumps call
    site, which for any object json.dumps can't natively handle (e.g. a
    TicketSchema dataclass instance) just calls str(obj) — turning every
    generated ticket into a Python repr string like
    "TicketSchema(summary='...', assignee='Meena', ...)" instead of a
    real JSON object. That string then got stored in result_data, and
    every ticket came back from the database as a plain string on
    reload — breaking the ticket display (every field but the
    assignee-fallback showed blank/"Unassigned") and breaking approval
    entirely (posting a raw string where the API expects an object gets
    rejected with a 422, whose error body isn't even a plain string,
    which is what crashed the frontend with the "Objects are not valid
    as a React child" error). Converting dataclasses to real dicts here
    fixes the problem at its source instead of downstream.
    """
    if dataclasses.is_dataclass(obj) and not isinstance(obj, type):
        return dataclasses.asdict(obj)
    return str(obj)


class BotService:

    def __init__(self):
        self.repo = ProjectRepository()
        self.tasks = TaskRepository()

    # -- projects ----------------------------------------------------------

    def create_project(self, name: str, description: str, created_by: int):
        project = self.repo.create_project(name, description, created_by)
        # Creator becomes the owner — the only one who can add teammates.
        self.repo.add_member(project["id"], created_by, role="owner")
        # One bot per project, created immediately — see project_repository.py
        # for why this is one-bot-per-project rather than shared or per-meeting.
        self.repo.create_bot_for_project(project["id"], f"{name} Bot")
        return project

    def list_projects_for_user(self, user_id: int):
        # Only projects this user is a member of — not every project in
        # the system. Nobody sees a project they weren't added to.
        return self.repo.list_projects_for_user(user_id)

    def get_project_with_bot(self, project_id: int):
        project = self.repo.get_project(project_id)
        if not project:
            return None, None
        bot = self.repo.get_bot_for_project(project_id)
        return project, bot

    def require_member(self, project_id: int, user_id: int):
        if not self.repo.is_member(project_id, user_id):
            raise PermissionError("You don't have access to this project")

    def require_owner(self, project_id: int, user_id: int):
        if self.repo.get_role(project_id, user_id) != "owner":
            raise PermissionError("Only the project owner can do this")

    # -- team management (owner only) ---------------------------------------

    def add_member_by_email(self, project_id: int, email: str, role: str = "member"):
        auth_repo = AuthRepository()
        user = auth_repo.get_by_email(email)
        if not user:
            raise ValueError(f"No account found for {email} — they need to register first")
        self.repo.add_member(project_id, user["id"], role=role)
        return user

    def list_members(self, project_id: int):
        return self.repo.list_members(project_id)

    def list_project_meetings(self, project_id: int):
        return self.repo.list_bot_meetings(project_id)

    def get_project_meeting(self, meeting_id: int):
        return self.repo.get_bot_meeting(meeting_id)

    def record_task_approval(self, task_id: int, ai_assignee: str, manager_assignee: str):
        return self.tasks.create_approval(task_id, ai_assignee, manager_assignee, approved=True)

    def approved_task_ids_for_meeting(self, meeting_id: int):
        return self.tasks.list_approved_task_ids_for_meeting(meeting_id)

    # -- project details (manager, status, client, etc.) --------------------

    def update_project_details(self, project_id: int, fields: dict, updated_by: int):
        return self.repo.update_project_details(project_id, fields, updated_by)

    def set_approver(self, project_id: int, approver_user_id):
        return self.repo.set_approver(project_id, approver_user_id)

    def can_approve(self, project_id: int, user_id: int) -> bool:
        return self.repo.can_approve(project_id, user_id)

    # -- project context / audit log -----------------------------------------

    def add_context_entry(self, project_id: int, author_id: int, author_name: str, content: str, entry_type: str = "note"):
        return self.repo.add_context_entry(project_id, author_id, author_name, content, entry_type)

    def list_context_entries(self, project_id: int):
        return self.repo.list_context_entries(project_id)

    def _build_context_text(self, project_id: int, limit: int = 15) -> str:
        """Folds the most recent manually-logged context entries into a
        plain-text block the LLM prompts can prepend. Kept short (most
        recent N entries) so it doesn't drown out the actual transcript."""
        entries = self.repo.list_context_entries(project_id, limit=limit)
        if not entries:
            return ""
        lines = [
            f"- ({e['entry_type']}) {e['content']} — logged by {e['author_name']}"
            for e in reversed(list(entries))
        ]
        return "Known project background (manually logged, not from this meeting):\n" + "\n".join(lines)

    # -- live bot (stub until Mindsprint provides Graph API creds) ----------

    def start_live_bot(self, bot_id: int, meeting_url: str):
        bot = self.repo.get_bot(bot_id)
        if not bot:
            raise ValueError("Bot not found")

        provider = get_bot_provider()
        result = provider.join(meeting_url, bot["name"])
        self.repo.set_bot_status(bot_id, result.get("status", "inactive"))
        return result

    # -- manual upload (works today, no external API) ------------------------

    def process_upload(self, bot_id: int, project_id: int, file_path: str, title: str = ""):
        import json
        
        bot = self.repo.get_bot(bot_id)
        if not bot:
            raise ValueError("Bot not found")

        context_text = self._build_context_text(project_id)
        result = runner.run(file_path, project_id=project_id, context_text=context_text)

        if is_video(file_path):
            result["screen_insights"] = build_screen_insights(file_path)
        else:
            result["screen_insights"] = []
        print("coming here - bot service")
        try:
            # Record the meeting first (with a placeholder result) so we
            # have a real row id to attach task rows to — result_data is
            # filled in below, once each ticket knows its own task_id.
            meeting_row = self.repo.record_bot_meeting(
                bot_id=bot_id,
                project_id=project_id,
                title=title or os.path.basename(file_path),
                source="manual_upload",
                pipeline_meeting_id=result.get("meeting_id", str(uuid.uuid4())),
                result_data=None,
            )
            meeting_id = meeting_row["id"]

            # BUG FIX: tasks/approvals had real table schemas already
            # defined (database/database.py) but nothing ever wrote to
            # them — every meeting's tasks only lived inside the
            # result_data JSON blob, with no queryable history and no
            # way to remember "this ticket was already approved" across
            # a reload. This persists each generated ticket as a real
            # row and stamps its id back onto the ticket object.
            for ticket in result.get("generated_tickets", []):
                task_row = self.tasks.create_task(
                    meeting_id=meeting_id,
                    task=ticket.summary,
                    assignee=ticket.assignee,
                    priority=ticket.priority,
                    story_points=ticket.story_points,
                )
                ticket.task_id = task_row["id"]
                ticket.project_id = project_id

            self.repo.update_bot_meeting_result(
                meeting_id,
                json.dumps(result, default=_json_default),
            )
        except Exception as e:
            print(f"Error recording bot meeting: {str(e)}")
            # Still set the status to active even if recording fails
        
        self.repo.set_bot_status(bot_id, "active")

        return result