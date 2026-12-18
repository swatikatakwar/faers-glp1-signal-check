USE faers_glp1;
DROP TABLE IF EXISTS dbo.nonclinical_kw;
CREATE TABLE dbo.nonclinical_kw (kw VARCHAR(60) PRIMARY KEY);
INSERT INTO dbo.nonclinical_kw VALUES
 ('incorrect dose'),('extra dose'),('dose omission'),('underdose'),('wrong'),
 ('off label'),('product '),('drug ineffective'),('expired'),('incorrect route'),
 ('medication error'),('device'),('needle'),('syringe'),('inappropriate schedule'),
 ('intentional product'),('incorrect product'),('circumstance or information'), ('accidental overdose'),('accidental exposure');

DROP TABLE IF EXISTS dbo.pt_signals;
WITH x AS (
  SELECT pt, a, b, c, d,
         CASE WHEN a=0 OR b=0 OR c=0 OR d=0 THEN 1 ELSE 0 END AS zero_corrected,
         CASE WHEN a=0 OR b=0 OR c=0 OR d=0 THEN 0.5 ELSE 0 END AS k
  FROM dbo.pt_2x2),
y AS (
  SELECT pt, a, b, c, d, zero_corrected,
         CAST(a+k AS FLOAT) fa, CAST(b+k AS FLOAT) fb,
         CAST(c+k AS FLOAT) fc, CAST(d+k AS FLOAT) fd
  FROM x),
z AS (
  SELECT *,
    (fa/(fa+fb)) / (fc/(fc+fd))                                  AS prr,
    SQRT(1/fa - 1/(fa+fb) + 1/fc - 1/(fc+fd))                    AS se_prr,
    (fa*fd)/(fb*fc)                                              AS ror,
    SQRT(1/fa + 1/fb + 1/fc + 1/fd)                              AS se_ror,
    (fa+fb+fc+fd) * POWER(fa*fd - fb*fc, 2)
      / ((fa+fb)*(fc+fd)*(fa+fc)*(fb+fd))                        AS chi2
  FROM y)
SELECT pt, a, b, c, d, zero_corrected,
       prr, EXP(LOG(prr) - 1.96*se_prr) AS prr_lo, EXP(LOG(prr) + 1.96*se_prr) AS prr_hi,
       ror, EXP(LOG(ror) - 1.96*se_ror) AS ror_lo, EXP(LOG(ror) + 1.96*se_ror) AS ror_hi,
       chi2,
       CASE WHEN a>=3 AND prr>=2 AND chi2>=4 AND EXP(LOG(ror)-1.96*se_ror)>1
            THEN 1 ELSE 0 END AS is_signal,
       CASE WHEN EXISTS (SELECT 1 FROM dbo.nonclinical_kw k WHERE (z.pt + ' ') LIKE '%'+k.kw+'%')
            THEN 'USE/PRODUCT ISSUE' ELSE 'CLINICAL' END AS pt_type
INTO dbo.pt_signals
FROM z;