
--Data Inspection
USE HarziResearch;

SELECT TOP 10 *
FROM Canada_Business_Insolvencies
ORDER BY [Date];

-- Data Validaton
SELECT 
    COUNT(*) AS Total_Records,
    MIN([Date]) AS Start_Date,
    MAX([Date]) AS End_Date,
    SUM(Business_Insolvencies) AS Total_Insolvencies
FROM Canada_Business_Insolvencies;

-- Calculate Total_Insolvencies
SELECT
    [Year],
    SUM(Business_Insolvencies) AS Total_Insolvencies
FROM Canada_Business_Insolvencies
WHERE [Month] <= 10
GROUP BY [Year]
ORDER BY [Year];

-- Calculate year-on-year changes
WITH AnnualTotals AS (
 SELECT
    [Year],
    SUM(Business_Insolvencies) AS Total_Insolvencies
 FROM Canada_Business_Insolvencies
 WHERE [Month] <= 10
 GROUP BY [Year]
 ),
 PreviousYear AS (
  SELECT
     [Year],
     Total_Insolvencies,
     LAG(Total_Insolvencies) OVER ( 
       ORDER BY [Year]
       ) AS Previous_Year
     FROM AnnualTotals
     )
     SELECT
     [Year],
     Total_Insolvencies,
     Previous_Year,
     CAST (
          100.0 * (Total_Insolvencies - Previous_Year)/ NULLIF(Previous_Year, 0)
          AS DECIMAL(10, 1) ) AS YoY_Change
          FROM PreviousYear
          ORDER BY [Year]; 

--Calculate rolling 12-month total
SELECT 
   [Date],
   Business_Insolvencies,
   CASE
      WHEN COUNT(*) OVER (
           ORDER BY [Date]
           ROWS BETWEEN 11 PRECEDING AND CURRENT ROW
      ) = 12
      THEN SUM(Business_Insolvencies) OVER (
      ORDER BY [Date]
      ROWS BETWEEN 11 PRECEDING AND CURRENT ROW
      )
    END AS Rolling_12_Months
FROM Canada_Business_Insolvencies
order by [Date]; 


--2024 INSOLVENCY RECORDS
SELECT
[Date],
Business_Insolvencies
FROM Canada_Business_Insolvencies
WHERE[Year] = 2024
ORDER BY Business_Insolvencies DESC;

--average monthly business insolvencies for each complete year from 2021 to 2025.
SELECT 
[Year],
CAST(AVG(1.0 * Business_Insolvencies)
   AS DECIMAL(10,1)) AS Average_Monthly_Insolvencies
FROM Canada_Business_Insolvencies
WHERE [Year] BETWEEN 2021 AND 2025
GROUP BY [Year]
ORDER BY [Year];

--five months with the highest number of business insolvencies
SELECT TOP 5
[Date],
Business_Insolvencies
FROM Canada_Business_Insolvencies
ORDER BY Business_Insolvencies;

--identify years in which January–October business insolvencies exceeded 4,000.
SELECT [Year], SUM(Business_Insolvencies) AS Total_Insolvencies
FROM Canada_Business_Insolvencies
WHERE [Month] <= 10
GROUP BY [Year]
HAVING SUM(Business_Insolvencies) > 4000
ORDER BY Total_Insolvencies;

--calculate the percentage change in business insolvencies between each month and the previous month

WITH MonthlyChange AS (
SELECT [Date], Business_Insolvencies, LAG(Business_Insolvencies) OVER (ORDER BY [Date]) AS Previous_Month
FROM Canada_Business_Insolvencies)
SELECT [Date], Business_Insolvencies, Previous_Month, CAST (100.0 * (Business_Insolvencies - Previous_Month) / NULLIF(Previous_Month, 0) AS DECIMAL (10, 1)) AS MoM_Change
FROM MonthlyChange
ORDER BY [Date]; 