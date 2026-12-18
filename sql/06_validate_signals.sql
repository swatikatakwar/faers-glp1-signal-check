USE faers_glp1;

-- 1) Total rows, total signals, and null check (null_stats must be 0)
SELECT COUNT(*) AS rows_total,
       SUM(is_signal) AS n_signals,
       SUM(CASE WHEN prr IS NULL OR ror IS NULL OR chi2 IS NULL THEN 1 ELSE 0 END) AS null_stats
FROM dbo.pt_signals;

-- 2) Split by pt_type
SELECT pt_type, COUNT(*) AS n, SUM(is_signal) AS n_sig FROM dbo.pt_signals GROUP BY pt_type;

-- 3) Top 20 CLINICAL signals (a >= 20)
SELECT TOP 20 pt, a, c, prr, ror, ror_lo, chi2, is_signal, pt_type
FROM dbo.pt_signals WHERE pt_type='CLINICAL' AND a>=20 ORDER BY prr DESC;

-- 4) Benchmark check on 3 specific PTs
SELECT pt, a, c, prr, ror, ror_lo, chi2, is_signal, pt_type
FROM dbo.pt_signals WHERE pt IN ('Nausea','Impaired gastric emptying','Off label use');

-- 5) Audit Top 50 CLINICAL and Top 50 USE/PRODUCT ISSUE by 'a' for keyword refinement
SELECT TOP 50 pt, a, c, prr, is_signal, pt_type FROM dbo.pt_signals WHERE pt_type='CLINICAL' ORDER BY a DESC;
SELECT TOP 50 pt, a, c, prr, is_signal, pt_type FROM dbo.pt_signals WHERE pt_type='USE/PRODUCT ISSUE' ORDER BY a DESC;
