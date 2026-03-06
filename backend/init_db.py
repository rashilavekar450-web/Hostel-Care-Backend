import sqlite3
import os

# Get the directory of this script (backend/) and build paths from there
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, 'database', 'hostelcare.db')
SCHEMA_PATH = os.path.join(BASE_DIR, 'database', 'schema.sql')

# Connect to database
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Read and execute the schema.sql file
with open(SCHEMA_PATH, 'r') as sql_file:
    sql_script = sql_file.read()
    cursor.executescript(sql_script)

conn.commit()
conn.close()

print("Database schema created successfully!")

# Verify tables were created
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print("Tables created:", [t[0] for t in tables])
conn.close()