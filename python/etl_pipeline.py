import pandas as pd
from sqlalchemy import create_engine
import os

print("Initializing ETL Pipeline...")

# 1. Setup dynamic paths to connect our folders
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
csv_path = os.path.join(project_root, 'data', 'raw_saas_customers.csv')
db_path = os.path.join(project_root, 'sql', 'revops_database.db')

# 2. EXTRACT: Read the raw CSV data we just generated
print("Extracting raw CSV data...")
df = pd.read_csv(csv_path)

# 3. TRANSFORM: Ensure dates are formatted as true DateTime objects for SQL
print("Transforming data types...")
df['SignupDate'] = pd.to_datetime(df['SignupDate'])

# 4. LOAD: Spin up a local SQL Database Engine and push the data
print("Connecting to SQL Engine...")
# We use SQLite here as it perfectly mimics a cloud data warehouse on your local machine
engine = create_engine(f'sqlite:///{db_path}')

# Push the Pandas DataFrame into a SQL table named 'saas_customers'
df.to_sql('saas_customers', con=engine, if_exists='replace', index=False)

print(f"✅ Success! Data securely loaded into SQL database at: {db_path}")