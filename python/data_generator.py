import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

# 1. Set random seed so the data remains consistent across pipeline runs
np.random.seed(42)
random.seed(42)

# 2. Define SaaS Business Parameters
num_customers = 5000
tiers = ['Basic', 'Professional', 'Enterprise']
tier_probs = [0.55, 0.35, 0.10]
mrr_mapping = {'Basic': 49, 'Professional': 149, 'Enterprise': 499}

# 3. Generate Core Customer Data
print("Initializing SaaS data generation engine...")
customer_ids = [f"CUST-{str(i).zfill(5)}" for i in range(1, num_customers + 1)]

# Randomize signup dates over the last 3 years
base_date = datetime(2023, 1, 1)
signup_dates = [base_date + timedelta(days=random.randint(0, 1000)) for _ in range(num_customers)]

# Assign subscription tiers based on probability
selected_tiers = np.random.choice(tiers, num_customers, p=tier_probs)

# Map MRR based on the assigned tier
mrr = [mrr_mapping[tier] for tier in selected_tiers]

# 4. Simulate Churn Logic (Enterprise churns less, Basic churns more)
statuses = []
for tier in selected_tiers:
    if tier == 'Enterprise':
        statuses.append(np.random.choice(['Active', 'Churned'], p=[0.92, 0.08]))
    elif tier == 'Professional':
        statuses.append(np.random.choice(['Active', 'Churned'], p=[0.85, 0.15]))
    else:
        statuses.append(np.random.choice(['Active', 'Churned'], p=[0.75, 0.25]))

# 5. Compile into a Pandas DataFrame
df = pd.DataFrame({
    'CustomerID': customer_ids,
    'SignupDate': signup_dates,
    'SubscriptionTier': selected_tiers,
    'MRR': mrr,
    'Status': statuses
})

# 6. Dynamically route the output file to the 'data' directory
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
output_path = os.path.join(project_root, 'data', 'raw_saas_customers.csv')

# Save the CSV
df.to_csv(output_path, index=False)
print(f"Success! {num_customers} customer records injected into: {output_path}")