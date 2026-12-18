USE faers_glp1;
DROP TABLE IF EXISTS dbo.pt_2x2;

WITH tot AS (
    SELECT SUM(CASE WHEN exposure_group = 'EXPOSED'    THEN 1 ELSE 0 END) AS n_exp,
           SUM(CASE WHEN exposure_group = 'COMPARATOR' THEN 1 ELSE 0 END) AS n_comp
    FROM dbo.report_groups
),
cnt AS (
    SELECT pt,
           SUM(CASE WHEN exposure_group = 'EXPOSED'    THEN 1 ELSE 0 END) AS a,
           SUM(CASE WHEN exposure_group = 'COMPARATOR' THEN 1 ELSE 0 END) AS c
    FROM dbo.report_event_pairs
    GROUP BY pt
)
SELECT cnt.pt, cnt.a, tot.n_exp - cnt.a AS b, cnt.c, tot.n_comp - cnt.c AS d,
       tot.n_exp, tot.n_comp
INTO dbo.pt_2x2
FROM cnt CROSS JOIN tot
WHERE cnt.a > 0;      -- an event never seen with the exposed group cannot be a signal