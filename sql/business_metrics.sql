-- RevOps Master Metrics View
-- This view calculates the core KPIs required for the Executive Dashboard

DROP VIEW IF EXISTS vw_tier_performance;

CREATE VIEW vw_tier_performance AS
SELECT 
    SubscriptionTier,
    COUNT(CustomerID) AS Total_Customers,
    SUM(CASE WHEN Status = 'Active' THEN 1 ELSE 0 END) AS Active_Customers,
    SUM(CASE WHEN Status = 'Churned' THEN 1 ELSE 0 END) AS Churned_Customers,
    SUM(CASE WHEN Status = 'Active' THEN MRR ELSE 0 END) AS Total_Active_MRR,
    ROUND(CAST(SUM(CASE WHEN Status = 'Churned' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(CustomerID) * 100, 2) AS Churn_Rate_Pct
FROM 
    saas_customers
GROUP BY 
    SubscriptionTier;