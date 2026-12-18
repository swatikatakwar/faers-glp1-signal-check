# Data Cleaning Log
| # | Step | Rule | Rows before | Rows after | Why |
|---|------|------|-------------|------------|-----|
| 1 | Case dedup | keep max caseversion per caseid (tie: fda_dt, primaryid) | <DEMO_RAW> | <DEMO_DEDUP> | avoid double-counting follow-ups |