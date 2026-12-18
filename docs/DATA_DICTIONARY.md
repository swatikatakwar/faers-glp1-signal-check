# Data Dictionary: FAERS 2025 Q1 (ASCII)

Source: FDA FAERS quarterly ASCII extract. Delimiter: `$`. One row per report version, drug mention, or reaction term in each respective table. Files are not cumulative.

## Tables used
| Table | File | Rows (approx.) | Grain (one row = ...) | Used for |
|---|---|---|---|---|
| DEMO | DEMO25Q1.txt | 400k | One submitted report version (unique primaryid) | case-level info, dedup |
| DRUG | DRUG25Q1.txt | 2.0M | One drug recorded within a report version (primaryid + drug_seq) | which drugs are in a report |
| REAC | REAC25Q1.txt | 1.4M | One adverse event Preferred Term within a report version | adverse events (MedDRA PT) |
Not used: INDI, OUTC, RPSR, THER (reason: out of scope—indications, patient outcomes, report sources, and therapy start/stop dates are not required for class-level PRR/ROR signal calculation).

## Columns
| Table | Column | Meaning | Type | Allowed values / notes | Used in project |
|---|---|---|---|---|---|
| DEMO | primaryid | Unique ID for a specific report version (concatenation of caseid and caseversion) | text | Primary key in DEMO; foreign key in DRUG and REAC | join key |
| DEMO | caseid | Unique ID for a patient case across all initial and follow-up versions | text | Groups multiple versions of the same underlying case | dedup |
| DEMO | caseversion | Sequential version number of the report | integer | Starts at `1` (Initial) and increments (`2`, `3`, ...). Keep the row with the highest caseversion per caseid (tie-break: latest fda_dt, then largest primaryid). | dedup |
| DEMO | i_f_code | Initial or Follow-up status code | text | I = Initial report, F = Follow-up report | dedup |
| DEMO | fda_dt | Date FDA received the report version | text | Format: YYYYMMDD | dedup |
| DEMO | rept_cod | Code for the type of report submitted | text | EXP (Expedited), PER (Periodic), DIR (Direct), BSR (5-Day) | |
| DEMO | age, age_cod, sex | Patient age value, age unit code, and sex | text | age_cod: YR, MON, WK, DY, HR, DEC; sex: M, F, UNK | |
| DRUG | drug_seq | Sequence number uniquely identifying a drug entry within a single report | integer | 1, 2, 3... used with primaryid as composite key | |
| DRUG | role_cod | Reporter's characterization of the drug's role in the adverse event | text | PS = Primary Suspect, SS = Secondary Suspect, C = Concomitant, I = Interacting | filter |
| DRUG | drugname | Name of the medicinal product as reported | text | Unstandardized free text (contains brand names, typos, dosages, and routes) | filter |
| DRUG | prod_ai | FDA-standardized active ingredient name | text | Standardized substance name; may be blank for unmapped or foreign products | filter |
| REAC | pt | Adverse event Preferred Term | text | Standardized medical terminology from the MedDRA vocabulary | signal calc |

## Key relationships
DEMO joins to DRUG and REAC via a one-to-many relationship on primaryid (DEMO.primaryid = DRUG.primaryid and DEMO.primaryid = REAC.primaryid).

## Known data quality issues
- Multiple versions of the same case: Follow-up reports create new rows in `DEMO` with the same `caseid` but a higher `caseversion` and new `primaryid`; failing to keep only the latest version double-counts cases.
- Unstandardized free-text `drugname`: Contains misspellings, brand/generic variations, dosage strengths (e.g., "OZEMPIC 0.5 MG"), and non-US trade names, requiring normalization against both `drugname` and `prod_ai`.
- One report can list the same drug or the same event several times, and joining DRUG to REAC multiplies rows. Always count DISTINCT primaryid per drug-class × event pair, never rows.
- Cases withdrawn by the sender appear in FDA's separate deleted-cases list. Noted as a limitation rather than applied in this one-quarter scope.




