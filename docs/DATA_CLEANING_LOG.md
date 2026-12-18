# Data Cleaning Log
| # | Step | Rule | Rows before | Rows after | Why |
|---|------|------|-------------|------------|-----|
| 1 | Case dedup | keep max caseversion per caseid (tie: fda_dt, primaryid) | 400,514 | 400,514 | avoid double-counting follow-ups |

No superseded versions within 2025 Q1 (400,514 → 400,514). Rule retained for multi-quarter extension, where cross-quarter dedup will be required.
