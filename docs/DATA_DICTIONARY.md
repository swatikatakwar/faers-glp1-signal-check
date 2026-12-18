# Data Dictionary: FAERS 2025 Q1 (ASCII)

Source: FDA FAERS quarterly ASCII extract. Delimiter: `$`. One row per report version, drug mention, or reaction term in each respective table. Files are not cumulative.

## Tables used
| Table | File | Rows (approx.) | Grain (one row = ...) | Used for |
|---|---|---|---|---|
| DEMO | DEMO25Q1.txt | 400k | <fill> | case-level info, dedup |
| DRUG | DRUG25Q1.txt | 2.0M | <fill> | which drugs are in a report |
| REAC | REAC25Q1.txt | 1.4M | <fill> | adverse events (MedDRA PT) |
Not used: INDI, OUTC, RPSR, THER (reason: out of scope—indications, patient outcomes, report sources, and therapy start/stop dates are not required for class-level PRR/ROR signal calculation).

## Columns
| Table | Column | Meaning | Type | Allowed values / notes | Used in project |
|---|---|---|---|---|---|
| DEMO | primaryid | <fill> | text | <fill> | join key |
| DEMO | caseid | | | | |
| DEMO | caseversion | | | | |
| DEMO | i_f_code | | | | |
| DEMO | fda_dt | | | format? | |
| DEMO | rept_cod | | | | |
| DEMO | age, age_cod, sex | | | | |
| DRUG | drug_seq | | | | |
| DRUG | role_cod | | | PS, SS, C, I = ? | |
| DRUG | drugname | | | free text | |
| DRUG | prod_ai | | | | |
| REAC | pt | | | which vocabulary? | |

## Key relationships
DEMO joins to DRUG and REAC via a one-to-many relationship on primaryid (DEMO.primaryid = DRUG.primaryid and DEMO.primaryid = REAC.primaryid).

## Known data quality issues (fill what you can; extend later)
- Multiple versions of the same case: Follow-up reports create new rows in DEMO with the same caseid but a higher caseversion and new primaryid; failing to keep only the latest version double-counts cases.
- Unstandardized free-text drugname: Contains misspellings, brand/generic variations, dosage strengths (e.g., "OZEMPIC 0.5 MG"), and non-US trade names, requiring normalization against both drugname and prod_ai.
- Many-to-many Cartesian explosion on direct join: A single report (primaryid) often lists multiple drugs in DRUG and multiple reactions in REAC; joining DRUG directly to REAC without deduplicating at the (primaryid, drug_class, pt) level artificially inflates drug-event pair counts.