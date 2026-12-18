D1: Build pipeline on 2025 Q1 first; extend to Q2-Q4 only if time allows.
D2: Exclude fixed-ratio insulin/GLP-1 combination products (Soliqua, Xultophy) to prevent insulin-related adverse events from confounding GLP-1 signal detection.
D3: Exposure = role_cod PS only (Primary Suspect) for the main analysis to minimize noise; PS+SS noted as a potential sensitivity check.
D4: Exposure vs. Comparator definition — Exposed = reports with at least one in-scope GLP-1 drug where role_cod = 'PS'; Comparator = reports with zero GLP-1-class mentions in any role (excluding combos, albiglutide/Tanzeum, and unspecified GLP-1 entries). Reports with GLP-1 mentions that do not meet Exposed criteria (e.g., SS/C-only or excluded combos) are dropped from the 2x2 analysis to prevent blurring the contrast.
D4 tie-break: An otherwise-exposed report that also mentions a combo product or an out-of-scope GLP-1 (any role) is EXCLUDED, not EXPOSED.
D5: Calculate PRR/ROR for all PTs, but classify each PT as CLINICAL vs. USE/PRODUCT ISSUE via keyword matching (defaulting dashboard views to CLINICAL; noted as an approximation since MedDRA SOC hierarchy is not included in FAERS).
D6: Apply a Haldane 0.5 continuity correction to all four cells for the 53 PTs where c = 0 (flagged with zero_corrected = 1) to prevent division by zero.
