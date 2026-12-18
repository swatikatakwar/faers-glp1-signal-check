USE faers_glp1;
-- 1) every row must add back to the group totals: expect 0
SELECT COUNT(*) AS bad_rows FROM dbo.pt_2x2 WHERE a + b <> n_exp OR c + d <> n_comp;
-- 2) sum of 'a' must equal exposed pairs: the two numbers must match
SELECT (SELECT SUM(a) FROM dbo.pt_2x2) AS sum_a,
       (SELECT COUNT(*) FROM dbo.report_event_pairs WHERE exposure_group='EXPOSED') AS exposed_pairs;
-- 3) top 10 events by a
SELECT TOP 10 * FROM dbo.pt_2x2 ORDER BY a DESC;
-- 4) how many rows have c = 0 (PRR/ROR cannot be computed directly)
SELECT COUNT(*) AS rows_c_zero, COUNT(*) * 1.0 / (SELECT COUNT(*) FROM dbo.pt_2x2) AS share FROM dbo.pt_2x2 WHERE c = 0;
-- 5) Independent hand-check on one top-10 event (e.g., 'NAUSEA')
SELECT exposure_group, COUNT(DISTINCT primaryid) AS distinct_reports
FROM dbo.report_event_pairs
WHERE pt = 'NAUSEA'
GROUP BY exposure_group;