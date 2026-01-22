import sqlite3

conn = sqlite3.connect('spending.db')

conn.execute('''
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    date TEXT
)
''')

conn.commit()
conn.close()

print("Database created successfully.")
