
-- 1. Total sales and profit by category
SELECT
    Category,
    SUM(Sales) AS TotalSales,
    SUM(Profit) AS TotalProfit
FROM sales
GROUP BY Category
ORDER BY TotalSales DESC;


-- 2. Find loss-making products
SELECT
    Product,
    Category,
    Sales,
    Profit
FROM sales
WHERE Profit < 0
ORDER BY Profit ASC;


-- 3. Monthly sales trend
SELECT
    SUBSTR(OrderDate, 1, 7) AS Month,
    SUM(Sales) AS TotalSales
FROM sales
GROUP BY SUBSTR(OrderDate, 1, 7)
ORDER BY Month;


-- 4. Sales by region
SELECT
    Region,
    SUM(Sales) AS TotalSales,
    SUM(Profit) AS TotalProfit
FROM sales
GROUP BY Region
ORDER BY TotalSales DESC;


-- 5. Overall business performance
SELECT
    COUNT(*) AS TotalOrders,
    SUM(Sales) AS TotalSales,
    SUM(Profit) AS TotalProfit,
    AVG(Sales) AS AverageOrderSales
FROM sales;
