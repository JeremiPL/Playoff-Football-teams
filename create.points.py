import sqlite3

conn = sqlite3.connect('my_database.db')

cursor = conn.cursor()

query = """
    CREATE TABLE IF NOT EXISTS teams(
        id INTEGER PRIMARY KEY,
        City  TEXT,
        Name  TEXT
    );
"""

cursor.execute(query)
conn.commit()
conn.close()