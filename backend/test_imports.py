import sys
sys.path.insert(0, '.')

try:
    print("Importing auth_dependency...")
    from auth.auth_dependency import get_current_user
    print("Success!")
    
    print("Importing bot_service...")
    from bots.bot_service import BotService
    print("Success!")
    
    print("Importing bot_routes...")
    from bots.bot_routes import list_projects
    print("Success!")
    
    print("\nTesting BotService.list_projects_for_user...")
    service = BotService()
    projects = service.list_projects_for_user(1)
    print(f"Got {len(projects)} projects")
    
except Exception as e:
    import traceback
    print(f"Error: {str(e)}")
    traceback.print_exc()
