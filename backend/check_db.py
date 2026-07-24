import sqlite3
from pathlib import Path

DATABASE_PATH = Path('database/pace.db')
conn = sqlite3.connect(str(DATABASE_PATH))
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

# Get list of all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print('Database tables:')
for table in tables:
    print(f'  - {table[0]}')

# Check meetings table
print('\nMeetings table columns:')
cursor.execute('PRAGMA table_info(meetings)')
columns = cursor.fetchall()
for col in columns:
    print(f'  {col[1]}: {col[2]}')

# Count meetings
cursor.execute('SELECT COUNT(*) as cnt FROM meetings')
count = cursor.fetchone()[0]
print(f'\nTotal meetings: {count}')

# Count bot meetings
cursor.execute('SELECT COUNT(*) as cnt FROM bot_meetings')
count_bot = cursor.fetchone()[0]
print(f'Total bot meetings: {count_bot}')

# Show bot meetings
if count_bot > 0:
    cursor.execute('SELECT * FROM bot_meetings LIMIT 3')
    rows = cursor.fetchall()
    print('\nSample bot meetings:')
    for row in rows:
        print(f'  {dict(row)}')

# Show recent meetings
if count > 0:
    cursor.execute('SELECT * FROM meetings ORDER BY created_at DESC LIMIT 3')
    rows = cursor.fetchall()
    print('\nSample meetings (old table):')
    for row in rows:
        print(f'  ID={row[0]}, name={row[1]}, date={row[2]}')

conn.close()
