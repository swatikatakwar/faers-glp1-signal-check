USE faers_glp1;
CREATE INDEX IX_pairs_pt_group ON dbo.report_event_pairs (pt, exposure_group);

SELECT exposure_group, COUNT(*) AS n FROM dbo.report_groups GROUP BY exposure_group;
SELECT COUNT(*) AS total_reports FROM dbo.report_groups;
SELECT COUNT(*) AS pairs, COUNT(DISTINCT pt) AS distinct_pts FROM dbo.report_event_pairs;
-- orphan check: must return 0
SELECT COUNT(*) AS orphans
FROM dbo.report_event_pairs p
LEFT JOIN dbo.report_groups g ON g.primaryid = p.primaryid
WHERE g.primaryid IS NULL;