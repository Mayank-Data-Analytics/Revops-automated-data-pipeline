import numpy as np
from scipy import stats

print("Initializing A/B Testing Statistical Engine...\n")

# 1. Set random seed for reproducibility
np.random.seed(42)

# 2. Simulate A/B Test Data (Metric: Average Revenue Per User in dollars)
# Control Group (Standard Onboarding) - 1000 users
control_group = np.random.normal(loc=110, scale=40, size=1000)

# Treatment Group (New AI Onboarding) - 1000 users 
# The treatment group made slightly more money on average, but is it statistically significant?
treatment_group = np.random.normal(loc=115, scale=40, size=1000)

# 3. Run a Two-Sample T-Test
# This calculates if the difference between the two groups is real, or just random luck
t_stat, p_value = stats.ttest_ind(control_group, treatment_group)

# 4. Output the Executive Summary
print(f"--- A/B Test Results: New AI Onboarding Flow ---")
print(f"Control Group ARPU:   ${control_group.mean():.2f}")
print(f"Treatment Group ARPU: ${treatment_group.mean():.2f}")
print(f"T-Statistic:          {t_stat:.4f}")
print(f"P-Value:              {p_value:.6f}\n")

# 5. Prescriptive Business Logic based on the P-Value (Alpha = 0.05)
if p_value < 0.05:
    print("✅ STATISTICAL CONCLUSION: The new onboarding feature caused a statistically significant increase in revenue. RECOMENDATION: Deploy to all users.")
else:
    print("❌ STATISTICAL CONCLUSION: The revenue increase is NOT statistically significant (high probability of random chance). RECOMENDATION: Do not deploy. Null hypothesis stands.")