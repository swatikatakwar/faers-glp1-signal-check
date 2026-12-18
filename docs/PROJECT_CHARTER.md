# Project Charter: FAERS Signal Check for GLP-1 Drugs

## 1. Business Problem
Pharmacovigilance teams must screen spontaneous adverse event reports for
safety signals. GLP-1 receptor agonists are widely used and heavily reported.
This project identifies which adverse events are reported disproportionately
for GLP-1 drugs compared with all other drugs. Flagging these disproportionate patterns early helps safety teams prioritize rare or emerging clinical risks for deeper medical evaluation.

## 2. Objectives
- Clean and standardize GLP-1 drug names in FAERS data.
- Calculate PRR and ROR (with confidence intervals) for adverse events.
- Flag signals using standard disproportionality thresholds.
- Present results in a one-page Power BI dashboard.

## 3. Scope
- Data: FDA FAERS quarterly ASCII files, 2025 Q1 (extend to Q2-Q4 if time allows)
- Drug class: GLP-1 receptor agonists, mapped across generic ingredients and brand names: semaglutide (Ozempic, Wegovy, Rybelsus), tirzepatide (Mounjaro, Zepbound), liraglutide (Victoza, Saxenda), dulaglutide (Trulicity), exenatide (Byetta, Bydureon), and lixisenatide (Adlyxin).
- Class notes: Tirzepatide is a dual GIP/GLP-1 agonist, included as part of the incretin-based GLP-1 class. Adlyxin (lixisenatide) was discontinued in the US, so minimal 2025 report volume is expected. Fixed-ratio insulin combination products (Soliqua, Xultophy) are excluded to avoid confounding from insulin-related adverse events.
- Out of scope: causality assessment, clinical conclusions, dose analysis

## 4. Method (summary)
- Python: load, clean, deduplicate cases, normalize generic and brand drug names.
- SQL Server: build 2x2 tables per drug-event pair; compute PRR and ROR.
- Comparator: all reports in the same quarter for drugs outside the GLP-1 list.
- Chi-square: uncorrected Pearson chi-square (standard convention for Evans criteria).
- Signal rule: Signal = Evans criteria (PRR ≥ 2, χ² ≥ 4, N ≥ 3) AND ROR 95% CI lower bound > 1 (stricter project rule).
- Power BI: dashboard on the SQL results.

## 5. Deliverables
Cleaned dataset, SQL scripts, Python scripts, data dictionary, cleaning log,
Power BI dashboard (.pbix + screenshot), README, insights summary.

## 6. Limitations
FAERS is spontaneous reporting: no incidence rates, under-reporting, duplicate
and stimulated reporting, and disproportionality shows association, not causation.