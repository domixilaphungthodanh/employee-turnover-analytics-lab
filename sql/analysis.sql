WITH groups AS (
    SELECT Department, OverTime,
           COUNT(*) AS n,
           SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS departed
    FROM employees
    WHERE Attrition IN ('Yes','No')
    GROUP BY Department, OverTime
)
SELECT *, 100.0 * departed / NULLIF(n,0) AS pct,
       DENSE_RANK() OVER (PARTITION BY Department ORDER BY 1.0*departed/n DESC) AS position
FROM groups ORDER BY Department, position;
