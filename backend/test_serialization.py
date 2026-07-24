import sys
sys.path.insert(0, '.')
import json

from database.connection import DatabaseConnection

def _project_public(row):
    return {
        "id": row["id"],
        "name": row["name"],
        "description": row["description"],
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

try:
    conn = DatabaseConnection.get_connection()
    cursor = conn.cursor()
    
    # Test list_projects_for_user query
    user_id = 1  # Test with user 1
    
    cursor.execute(
        """
        SELECT p.* FROM projects p
        JOIN project_members m ON m.project_id = p.id
        WHERE m.user_id = ?
        ORDER BY p.created_at DESC
        """,
        (user_id,),
    )
    rows = cursor.fetchall()
    print(f"Found {len(rows)} projects for user {user_id}")
    
    out = []
    for p in rows:
        cursor.execute("SELECT * FROM bots WHERE project_id = ?", (p["id"],))
        bot = cursor.fetchone()
        project_data = _project_public(p)
        bot_data = _bot_public(bot)
        out.append({"project": project_data, "bot": bot_data})
    
    # Try to serialize to JSON
    result_json = json.dumps(out)
    print("JSON serialization successful!")
    print(f"JSON length: {len(result_json)} chars")
    print("Sample:", result_json[:200])

except Exception as e:
    import traceback
    print("Error:", str(e))
    traceback.print_exc()
