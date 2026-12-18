# Data Cleaning Log
| # | Step | Rule | Rows before | Rows after | Why |
|---|------|------|-------------|------------|-----|
| 1 | Case dedup | keep max caseversion per caseid (tie: fda_dt, primaryid) | 400,514 | 400,514 | avoid double-counting follow-ups |
| 2 | GLP-1 tagging | Regex match on `drugname` and `prod_ai` across 6 ingredients (incl. WEGOVEY, RYBELUS typos) | 2,008,162 | 63,123 | Standardize free-text brand/generic names to ingredient level (19,827 ingredient-report pairs across 6 GLP-1s) |
| 3 | D2 combo exclusion | Exclude SOLIQUA, XULTOPHY, or `drugname`/`prod_ai` containing INSULIN | 63,127 | 62,928 | Prevent insulin-related AEs from confounding GLP-1 signals (199 combo rows removed) |

Note: No superseded versions within 2025 Q1 (400,514 → 400,514). Rule retained for multi-quarter extension, where cross-quarter dedup will be required.

**Reviewed exclusions (left untagged):**
- `TEDUGLUTIDE` / `GATTEX` (3,149 rows combined): GLP-2 analog, not a GLP-1 receptor agonist.
- `MONJUVI` (18 rows): Tafasitamab (oncology monoclonal antibody), not Mounjaro.
- `ALBIGLUTIDE` / `TANZEUM` (2 rows combined): Discontinued globally in 2017/2018; out of scope.
- Unspecified class entries (`GLP-1 AGONISTS`, `UNKNOWN AGLP1`, `GLP-1`, `GLP1 AGONIST`): Cannot be mapped to a specific active ingredient.
