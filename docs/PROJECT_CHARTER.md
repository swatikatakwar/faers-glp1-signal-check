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
- Drug class: GLP-1 receptor agonists (and dual GIP/GLP-1 agonist), mapped across generic and brand names: semaglutide (Ozempic, Wegovy, Rybelsus), tirzepatide (Mounjaro, Zepbound), liraglutide (Victoza, Saxenda), dulaglutide (Trulicity), exenatide (Byetta, Bydureon), and lixisenatide (Adlyxin).
- Out of scope: causality assessment, clinical conclusions, dose analysis

## 4. Method (summary)
- Python: load, clean, deduplicate cases, normalize drug names
- SQL Server: build 2x2 tables per drug-event pair; compute PRR and ROR
- Power BI: dashboard on the SQL results
- Signal rule: An adverse event is flagged as a signal of disproportionate reporting if it satisfies the Evans et al. (2001) PRR criteria (PRR ≥ 2.0, Yates-corrected chi-square ≥ 4.0, and at least 3 case reports) and shows a statistically significant Reporting Odds Ratio (lower bound of the 95% ROR confidence interval > 1.0 with ≥ 3 cases).

## 5. Deliverables
Cleaned dataset, SQL scripts, Python scripts, data dictionary, cleaning log,
Power BI dashboard (.pbix + screenshot), README, insights summary.

## 6. Limitations
FAERS is spontaneous reporting: no incidence rates, under-reporting, duplicate
and stimulated reporting, and disproportionality shows association, not causation.