"""
Routes for projects and their bots.

Access control: every route below checks project_members first.
A user only ever sees projects they've been added to — creating a
project makes you its owner; only the owner can add teammates.

    POST /api/projects                             create a project (+ its bot) — you become owner
    GET  /api/projects                              list YOUR projects only
    GET  /api/projects/{project_id}/bot             get the project's bot + status (members only)
    POST /api/projects/{project_id}/members         add a teammate by email (owner only)
    GET  /api/projects/{project_id}/members          list teammates (members only)
    POST /api/projects/{project_id}/bot/live/start   start live join (stub until Graph API creds exist)
    POST /api/projects/{project_id}/bot/upload       manual upload   path — works today
"""

import os

from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
from pydantic import BaseModel

from auth.auth_dependency import get_current_user
from bots.bot_service import BotService

router = APIRouter()


class CreateProjectRequest(BaseModel):
    name: str
    description: str = ""


class StartLiveBotRequest(BaseModel):
    meeting_url: str


class AddMemberRequest(BaseModel):
    email: str
    role: str = "member"


class UpdateProjectDetailsRequest(BaseModel):
    manager_name: str | None = None
    manager_email: str | None = None
    department: str | None = None
    client_name: str | None = None
    status: str | None = None
    priority: str | None = None
    start_date: str | None = None
    target_end_date: str | None = None
    description: str | None = None


class SetApproverRequest(BaseModel):
    email: str | None = None  # None/omitted clears the delegate — owner-only approves again


class AddContextEntryRequest(BaseModel):
    content: str
    entry_type: str = "note"  # note | decision | risk | requirement


def _project_public(row):
    keys = row.keys() if hasattr(row, "keys") else []
    return {
        "id": row["id"],
        "name": row["name"],
        "description": row["description"],
        "created_at": row["created_at"],
        "manager_name": row["manager_name"] if "manager_name" in keys else "",
        "manager_email": row["manager_email"] if "manager_email" in keys else "",
        "department": row["department"] if "department" in keys else "",
        "client_name": row["client_name"] if "client_name" in keys else "",
        "status": row["status"] if "status" in keys else "Planning",
        "priority": row["priority"] if "priority" in keys else "Medium",
        "start_date": row["start_date"] if "start_date" in keys else "",
        "target_end_date": row["target_end_date"] if "target_end_date" in keys else "",
        "updated_at": row["updated_at"] if "updated_at" in keys else None,
        "approver_id": row["approver_id"] if "approver_id" in keys else None,
    }


def _context_entry_public(row):
    return {
        "id": row["id"],
        "project_id": row["project_id"],
        "author_id": row["author_id"],
        "author_name": row["author_name"],
        "entry_type": row["entry_type"],
        "content": row["content"],
        "created_at": row["created_at"],
    }


def _bot_public(row):
    if not row:
        return None
    return {
        "id": row["id"],
        "project_id": row["project_id"],
        "name": row["name"],
        "status": row["status"],
        "provider": row["provider"],
    }


def _guard_member(service: BotService, project_id: int, user_id: int):
    """404, not 403, for non-members — don't confirm a project even exists
    to someone who isn't on it."""
    project, bot = service.get_project_with_bot(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    try:
        service.require_member(project_id, user_id)
    except PermissionError:
        raise HTTPException(status_code=404, detail="Project not found")
    return project, bot


@router.post("/projects")
def create_project(body: CreateProjectRequest, current_user: dict = Depends(get_current_user)):
    service = BotService()
    project = service.create_project(body.name, body.description, current_user["id"])
    _, bot = service.get_project_with_bot(project["id"])
    return {"project": _project_public(project), "bot": _bot_public(bot)}


@router.get("/projects")
def list_projects(current_user: dict = Depends(get_current_user)):
    try:
        service = BotService()
        projects = service.list_projects_for_user(current_user["id"])
        out = []
        for p in projects:
            try:
                _, bot = service.get_project_with_bot(p["id"])
                out.append({"project": _project_public(p), "bot": _bot_public(bot)})
            except Exception as e:
                print(f"Error fetching bot for project {p['id']}: {str(e)}")
                # Still return the project, but with None bot if there's an error
                out.append({"project": _project_public(p), "bot": None})
        return out
    except Exception as e:
        print(f"Error in list_projects: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/projects/{project_id}/bot")
def get_bot(project_id: int, current_user: dict = Depends(get_current_user)):
    service = BotService()
    project, bot = _guard_member(service, project_id, current_user["id"])
    return {"project": _project_public(project), "bot": _bot_public(bot)}


@router.post("/projects/{project_id}/members")
def add_member(project_id: int, body: AddMemberRequest, current_user: dict = Depends(get_current_user)):
    service = BotService()
    _guard_member(service, project_id, current_user["id"])
    try:
        service.require_owner(project_id, current_user["id"])
    except PermissionError as e:
        raise HTTPException(status_code=403, detail=str(e))

    try:
        user = service.add_member_by_email(project_id, body.email, body.role)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    return {"added": {"id": user["id"], "name": user["name"], "email": user["email"]}}


@router.get("/projects/{project_id}/members")
def list_members(project_id: int, current_user: dict = Depends(get_current_user)):
    service = BotService()
    _guard_member(service, project_id, current_user["id"])
    rows = service.list_members(project_id)
    return [{"id": r["id"], "name": r["name"], "email": r["email"], "role": r["role"]} for r in rows]


@router.put("/projects/{project_id}/details")
def update_project_details(project_id: int, body: UpdateProjectDetailsRequest, current_user: dict = Depends(get_current_user)):
    """Any project member can add/update details — not just the owner.
    On a real team the manager, a BA, or a dev lead might all be the one
    filling this in, and every change is attributed via updated_by
    (see project_repository.update_project_details)."""
    service = BotService()
    _guard_member(service, project_id, current_user["id"])
    fields = {k: v for k, v in body.dict().items() if v is not None}
    project = service.update_project_details(project_id, fields, current_user["id"])
    return {"project": _project_public(project)}


@router.put("/projects/{project_id}/approver")
def set_approver(project_id: int, body: SetApproverRequest, current_user: dict = Depends(get_current_user)):
    """Only the owner (manager) can delegate ticket-approval authority —
    and only to someone who's already a member of the project."""
    service = BotService()
    _guard_member(service, project_id, current_user["id"])
    try:
        service.require_owner(project_id, current_user["id"])
    except PermissionError as e:
        raise HTTPException(status_code=403, detail=str(e))

    approver_user_id = None
    if body.email:
        from auth.auth_repository import AuthRepository
        auth_repo = AuthRepository()
        user = auth_repo.get_by_email(body.email)
        if not user:
            raise HTTPException(status_code=404, detail=f"No account found for {body.email}")
        if not service.repo.is_member(project_id, user["id"]):
            raise HTTPException(
                status_code=400,
                detail="That person needs to be added to the project first (see Team).",
            )
        approver_user_id = user["id"]

    project = service.set_approver(project_id, approver_user_id)
    return {"project": _project_public(project)}


@router.get("/projects/{project_id}/context")
def list_context_entries(project_id: int, current_user: dict = Depends(get_current_user)):
    service = BotService()
    _guard_member(service, project_id, current_user["id"])
    rows = service.list_context_entries(project_id)
    return [_context_entry_public(r) for r in rows]


@router.post("/projects/{project_id}/context")
def add_context_entry(project_id: int, body: AddContextEntryRequest, current_user: dict = Depends(get_current_user)):
    service = BotService()
    _guard_member(service, project_id, current_user["id"])
    if not body.content.strip():
        raise HTTPException(status_code=400, detail="Entry can't be empty")
    entry = service.add_context_entry(
        project_id,
        current_user["id"],
        current_user.get("name", current_user.get("email", "Unknown")),
        body.content.strip(),
        body.entry_type,
    )
    return _context_entry_public(entry)


@router.get("/projects/{project_id}/meetings")
def list_project_meetings(project_id: int, current_user: dict = Depends(get_current_user)):
    """List all bot meetings for a project that the user is a member of."""
    service = BotService()
    _guard_member(service, project_id, current_user["id"])
    rows = service.list_project_meetings(project_id)
    return [
        {
            "id": r["id"],
            "bot_id": r["bot_id"],
            "title": r["title"],
            "source": r["source"],
            "pipeline_meeting_id": r["pipeline_meeting_id"],
            "created_at": r["created_at"],
        }
        for r in rows
    ]


@router.get("/projects/{project_id}/meetings/{meeting_id}")
def get_project_meeting(project_id: int, meeting_id: int, current_user: dict = Depends(get_current_user)):
    """Get a specific meeting's full data including pipeline results."""
    import json
    
    service = BotService()
    _guard_member(service, project_id, current_user["id"])
    
    meeting = service.get_project_meeting(meeting_id)
    if not meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")
    
    if meeting["project_id"] != project_id:
        raise HTTPException(status_code=404, detail="Meeting not found")
    
    result = {
        "id": meeting["id"],
        "bot_id": meeting["bot_id"],
        "title": meeting["title"],
        "source": meeting["source"],
        "pipeline_meeting_id": meeting["pipeline_meeting_id"],
        "created_at": meeting["created_at"],
    }
    
    # Parse and include the stored pipeline result. Defensive key check
    # (not just `meeting["result_data"]`) because sqlite3.Row raises
    # IndexError — not KeyError, and not None — for a column that isn't
    # present on the row at all, which crashed this endpoint on any
    # database created before the migration above existed.
    raw_result = meeting["result_data"] if "result_data" in meeting.keys() else None
    if raw_result:
        try:
            result["data"] = json.loads(raw_result)
            # BUG FIX: reloading used to show the meeting's full
            # original ticket list every time, approved ones included,
            # because nothing tracked "this specific ticket was already
            # approved" anywhere. Cross-reference the real approvals
            # table (via task_id, stamped onto each ticket at
            # generation time — see bot_service.process_upload) and
            # drop any ticket that's already been approved.
            if result["data"] and result["data"].get("generated_tickets"):
                approved_ids = service.approved_task_ids_for_meeting(meeting_id)
                result["data"]["generated_tickets"] = [
                    t for t in result["data"]["generated_tickets"]
                    if t.get("task_id") not in approved_ids
                ]
        except (json.JSONDecodeError, TypeError):
            result["data"] = None
    else:
        result["data"] = None
    
    return result


@router.post("/projects/{project_id}/bot/live/start")
def start_live_bot(project_id: int, body: StartLiveBotRequest, current_user: dict = Depends(get_current_user)):
    service = BotService()
    project, bot = _guard_member(service, project_id, current_user["id"])
    if not bot:
        raise HTTPException(status_code=404, detail="Bot not found")

    try:
        result = service.start_live_bot(bot["id"], body.meeting_url)
    except NotImplementedError as e:
        raise HTTPException(status_code=501, detail=str(e))
    return result


@router.post("/projects/{project_id}/bot/upload")
async def upload_to_bot(
    project_id: int,
    file: UploadFile = File(...),
    title: str = Form(default=""),
    current_user: dict = Depends(get_current_user),
):
    service = BotService()
    project, bot = _guard_member(service, project_id, current_user["id"])
    if not bot:
        raise HTTPException(status_code=404, detail="Bot not found")

    try:
        os.makedirs("recordings", exist_ok=True)
        file_path = os.path.join("recordings", file.filename)
        with open(file_path, "wb") as buffer:
            buffer.write(await file.read())
            
        result = service.process_upload(bot["id"], project_id, file_path, title)
        # Ensure the response is JSON serializable
        if isinstance(result, dict):
            return result
        else:
            # Convert to dict if it's not already
            return {
                "success": True,
                "meeting_id": result.get("meeting_id") if hasattr(result, "get") else None,
                "project_id": result.get("project_id") if hasattr(result, "get") else None,
            }
    except Exception as e:
        print(f"Upload error: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))