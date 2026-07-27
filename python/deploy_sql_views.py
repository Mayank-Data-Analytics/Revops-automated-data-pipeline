import sqlite3
import os

print("Deploying SQL Business Logic...")

# 1. Setup dynamic paths
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
db_path = os.path.join(project_root, 'sql', 'revops_database.db')
sql_path = os.path.join(project_root, 'sql', 'business_metrics.sql')

# 2. Read the SQL file we just created
with open(sql_path, 'r') as file:
    sql_script = file.read()

# 3. Connect to the Database and Execute the script
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.executescript(sql_script)
conn.commit()
conn.close()

print("✅ Success! SQL Views successfully deployed to the database.")