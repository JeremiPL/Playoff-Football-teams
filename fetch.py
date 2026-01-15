import sqlite3

conn = sqlite3.connect('my_database.db')

cursor = conn.cursor()

query = """
    SELECT *
    FROM teams;
    
"""

cursor.execute(query)
result = cursor.fetchall()

conn.close()

print(result)