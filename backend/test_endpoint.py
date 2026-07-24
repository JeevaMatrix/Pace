import sys
sys.path.insert(0, '.')

from fastapi import Depends, HTTPException
from auth.auth_dependency import get_current_user
from bots.bot_service import BotService
from bots.bot_routes import _project_public, _bot_public

# Mock user (bypassing actual JWT validation)
mock_user = {"id": 1, "name": "Test User", "email": "test@test.com", "role": "user"}

try:
    print("Creating BotService...")
    service = BotService()
    
    print("Listing projects for user 1...")
    projects = service.list_projects_for_user(mock_user["id"])
    print(f"Found {len(projects)} projects")
    
    out = []
    for p in projects:
        try:
            _, bot = service.get_project_with_bot(p["id"])
            project_data = _project_public(p)
            bot_data = _bot_public(bot)
            out.append({"project": project_data, "bot": bot_data})
            print(f"  Project {p['id']}: OK")
        except Exception as e:
            print(f"  Project {p['id']}: ERROR - {str(e)}")
            import traceback
            traceback.print_exc()
            out.append({"project": _project_public(p), "bot": None})
    
    print(f"\nTotal items in response: {len(out)}")
    
    # Try to serialize
    import json
    json_str = json.dumps(out)
    print(f"JSON serialization successful: {len(json_str)} chars")

except Exception as e:
    import traceback
    print(f"Error: {str(e)}")
    traceback.print_exc()
