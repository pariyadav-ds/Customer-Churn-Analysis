-- CUSTOMER CHURN ANALYSIS PROJECT

-- 1. Total number of customers
SELECT COUNT(*) AS total_customers
FROM customers;

-- 2. Customers who left and stayed
SELECT Churn, COUNT(*) AS customer_count
FROM customers
GROUP BY Churn;

-- 3. Churn percentage
SELECT
    Churn,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM customers), 2)
    AS percentage
FROM customers
GROUP BY Churn;

-- 4. Average monthly charges
SELECT
    Churn,
    ROUND(AVG(MonthlyCharges), 2) AS avg_monthly_charges
FROM customers
GROUP BY Churn;

-- 5. Churn by contract type
SELECT
    Contract,
    Churn,
    COUNT(*) AS customer_count
FROM customers
GROUP BY Contract, Churn
ORDER BY Contract;

-- 6. Average customer tenure
SELECT
    Churn,
    ROUND(AVG(tenure), 2) AS avg_tenure
FROM customers
GROUP BY Churn;