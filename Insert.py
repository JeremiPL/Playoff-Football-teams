import sqlite3

conn = sqlite3.connect('my_database.db')

cursor = conn.cursor()

query = """
    INSERT INTO teams (City,Name)
    VALUES ('Buffalo','Bills'),
           ('Houston','Texans'),
           ('Denver','Broncos'),
           ('Los Angeles','Rams'),
           ('San Francisco','49ers'),
           ('New England','Patriots'),
           ('Seattle','Seahawks'),
           ('Chicago','Bears');
"""

cursor.execute(query)
conn.commit()
conn.close()