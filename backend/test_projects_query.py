import sys
sys.path.insert(0, '.')

from database.connection import DatabaseConnection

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
    
    for row in rows:
        print(f"Project: {dict(row)}")
        
        # Now try to get bot for each project
        project_id = row["id"]
        cursor.execute("SELECT * FROM bots WHERE project_id = ?", (project_id,))
        bot = cursor.fetchone()
        print(f"  Bot: {dict(bot) if bot else 'None'}")

except Exception as e:
    import traceback
    print("Error:", str(e))
    traceback.print_exc()
