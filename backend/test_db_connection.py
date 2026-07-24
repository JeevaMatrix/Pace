import sqlite3
from pathlib import Path

DATABASE_PATH = Path("database/pace.db")

try:
    conn = sqlite3.connect(str(DATABASE_PATH), timeout=30.0, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    print("Connection successful")
    
    # Test WAL mode
    result = conn.execute("PRAGMA journal_mode=WAL")
    print("WAL mode:", result.fetchone())
    
    # Test busy timeout
    conn.execute("PRAGMA busy_timeout=30000")
    print("Busy timeout set")
    
    # Try a simple query
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM projects LIMIT 1")
    row = cursor.fetchone()
    print("Query successful, row:", row)
    
    conn.close()
except Exception as e:
    import traceback
    print("Error:", str(e))
    traceback.print_exc()
