import sqlite3

conn = sqlite3.connect('contacts.db')

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE contacts(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL,
phone TEXT NOT NULL
)
""")

conn.commit()
conn.close()

print("Table created successfully")