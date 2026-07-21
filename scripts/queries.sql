-- ============================================
-- Superstore Sales Dataset - SQL Queries
-- Task 2: SQL for Data Extraction
-- ============================================

-- Query 1: View first 5 rows
SELECT * FROM orders LIMIT 5;

-- Query 2: Filter orders from West Region
SELECT "Order ID", "Customer Name", Region, Sales, Profit
FROM orders
WHERE Region = 'West';

-- Query 3: West Region orders with Sales > 500
SELECT "Order ID", "Customer Name", Region, Sales, Profit
FROM orders
WHERE Region = 'West' AND Sales > 500;

-- Query 4: Top 10 Orders by Sales (Sorted)
SELECT "Order ID", "Customer Name", Sales, Profit
FROM orders
ORDER BY Sales DESC
LIMIT 10;

-- Query 5: Total Sales and Profit by Category
SELECT Category, SUM(Sales) AS Total_Sales, SUM(Profit) AS Total_Profit
FROM orders
GROUP BY Category
ORDER BY Total_Sales DESC;

-- Query 6: Sub-Categories with Total Profit > 50000 (HAVING)
SELECT "Sub-Category", SUM(Profit) AS Total_Profit
FROM orders
GROUP BY "Sub-Category"
HAVING SUM(Profit) > 50000
ORDER BY Total_Profit DESC;

-- Query 7: JOIN orders with region_managers
SELECT o.Region, o."Customer Name", o.Sales, o.Profit, r.Manager
FROM orders o
JOIN region_managers r ON o.Region = r.Region;

-- Query 8: Orders with Profit Above Average (Subquery)
SELECT "Order ID", "Customer Name", Profit
FROM orders
WHERE Profit > (SELECT AVG(Profit) FROM orders)
ORDER BY Profit DESC;

-- Query 9: Orders from Customer with Highest Total Sales (Subquery)
SELECT "Order ID", "Customer Name", Sales, Profit
FROM orders
WHERE "Customer Name" = (
    SELECT "Customer Name"
    FROM orders
    GROUP BY "Customer Name"
    ORDER BY SUM(Sales) DESC
    LIMIT 1
);

-- Query 10: CTE - Category-wise Avg Profit, then Filter
WITH category_profit AS (
    SELECT Category, AVG(Profit) AS Avg_Profit
    FROM orders
    GROUP BY Category
)
SELECT * FROM category_profit
WHERE Avg_Profit > 20;

-- Query 11: Rank Customers by Sales within each Region (Window Function)
SELECT Region, "Customer Name", Sales,
       RANK() OVER (PARTITION BY Region ORDER BY Sales DESC) AS Sales_Rank
FROM orders;

-- Query 12: Create VIEW - Category-wise Performance Summary
CREATE VIEW IF NOT EXISTS category_summary AS
SELECT Category,
       SUM(Sales) AS Total_Sales,
       SUM(Profit) AS Total_Profit,
       COUNT(*) AS Total_Orders
FROM orders
GROUP BY Category;

-- ============================================
-- 10 BUSINESS QUESTIONS
-- ============================================

-- Q1: Top 5 Products by Sales
SELECT "Product Name", SUM(Sales) AS Total_Sales
FROM orders
GROUP BY "Product Name"
ORDER BY Total_Sales DESC
LIMIT 5;

-- Q2: Monthly Sales Trend
SELECT "Order Month", SUM(Sales) AS Total_Sales
FROM orders
GROUP BY "Order Month"
ORDER BY Total_Sales DESC;

-- Q3: Customer Segmentation by Spend
SELECT Segment, COUNT(DISTINCT "Customer ID") AS Num_Customers, SUM(Sales) AS Total_Sales
FROM orders
GROUP BY Segment
ORDER BY Total_Sales DESC;

-- Q4: Profit Margin by Region
SELECT Region,
       SUM(Sales) AS Total_Sales,
       SUM(Profit) AS Total_Profit,
       ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS Profit_Margin_Pct
FROM orders
GROUP BY Region
ORDER BY Profit_Margin_Pct DESC;

-- Q5: Loss-Making Sub-Categories
SELECT "Sub-Category", SUM(Profit) AS Total_Profit
FROM orders
GROUP BY "Sub-Category"
HAVING SUM(Profit) < 0
ORDER BY Total_Profit ASC;

-- Q6: Ship Mode Usage and Avg Shipping Days
SELECT "Ship Mode", COUNT(*) AS Total_Orders, ROUND(AVG("Shipping Days"), 2) AS Avg_Shipping_Days
FROM orders
GROUP BY "Ship Mode"
ORDER BY Total_Orders DESC;

-- Q7: Top 5 States by Profit
SELECT State, SUM(Profit) AS Total_Profit
FROM orders
GROUP BY State
ORDER BY Total_Profit DESC
LIMIT 5;

-- Q8: Repeat Customers (More than 5 orders)
SELECT "Customer Name", COUNT(DISTINCT "Order ID") AS Total_Orders
FROM orders
GROUP BY "Customer Name"
HAVING COUNT(DISTINCT "Order ID") > 5
ORDER BY Total_Orders DESC;

-- Q9: Average Discount by Category
SELECT Category, ROUND(AVG(Discount), 3) AS Avg_Discount, SUM(Profit) AS Total_Profit
FROM orders
GROUP BY Category
ORDER BY Avg_Discount DESC;

-- Q10: Year-over-Year Sales Growth
SELECT "Order Year", SUM(Sales) AS Total_Sales
FROM orders
GROUP BY "Order Year"
ORDER BY "Order Year";0