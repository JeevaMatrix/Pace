import sys
sys.path.insert(0, '.')

# First, simulate the request directly by calling the endpoint handler

from bots.bot_routes import list_projects
from fastapi import HTTPException

# Create a mock Depends function that returns a test user
def mock_get_current_user():
    return {"id": 1, "name": "Test", "email": "test@test.com", "role": "user"}

# Manually call the endpoint function
try:
    print("Calling list_projects endpoint...")
    current_user = mock_get_current_user()
    result = list_projects(current_user)
    print(f"Success! Got {len(result)} projects")
    
    # Print the structure
    if result:
        print(f"First project structure: {list(result[0].keys())}")
        print(f"Sample: {result[0]}")
    
except HTTPException as e:
    print(f"HTTP Exception: {e.status_code} - {e.detail}")
except Exception as e:
    import traceback
    print(f"Error: {str(e)}")
    traceback.print_exc()
