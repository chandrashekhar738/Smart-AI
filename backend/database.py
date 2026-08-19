import sqlite3


conn = sqlite3.connect('learning.db', check_same_thread=False)
cursor = conn.cursor()


cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
id INTEGER PRIMARY KEY AUTOINCREMENT,
username TEXT UNIQUE,
password TEXT,
role TEXT
)
''')


cursor.execute('''
CREATE TABLE IF NOT EXISTS progress (
user_id INTEGER,
topic TEXT,
score INTEGER
)
''')


conn.commit()