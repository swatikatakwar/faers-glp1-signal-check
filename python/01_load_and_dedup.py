import pandas as pd
from pathlib import Path

RAW = Path("data/raw/2025Q1/ASCII")  
OUT = Path("data/processed")
OUT.mkdir(parents=True, exist_ok=True)
Q = "25Q1"

def load(name, cols):
    # FAERS: '$' delimiter
    return pd.read_csv(RAW / f"{name}{Q}.txt", sep="$", dtype=str,
                       usecols=cols, encoding="latin-1", quoting=3,
                       on_bad_lines="warn")

demo = load("DEMO", ["primaryid","caseid","caseversion","fda_dt",
                     "age","age_cod","sex","rept_cod","occr_country"])
drug = load("DRUG", ["primaryid","caseid","drug_seq","role_cod","drugname","prod_ai"])
reac = load("REAC", ["primaryid","caseid","pt"])
print("RAW rows:", len(demo), len(drug), len(reac))

# --- Dedup: keep the highest caseversion per caseid ---
demo["caseversion_n"] = pd.to_numeric(demo["caseversion"], errors="coerce")
demo["fda_dt_n"] = pd.to_numeric(demo["fda_dt"], errors="coerce")
demo["primaryid_n"] = pd.to_numeric(demo["primaryid"], errors="coerce")

demo_dd = (demo.sort_values(["caseid","caseversion_n","fda_dt_n","primaryid_n"])
               .drop_duplicates("caseid", keep="last"))
keep_ids = set(demo_dd["primaryid"])

drug_dd = drug[drug["primaryid"].isin(keep_ids)]
reac_dd = reac[reac["primaryid"].isin(keep_ids)]
print("DEDUP rows:", len(demo_dd), len(drug_dd), len(reac_dd))

# --- Validation ---
assert demo_dd["caseid"].is_unique
assert demo_dd["primaryid"].is_unique
print("Unique cases:", demo_dd["caseid"].nunique())
print("Cases removed as old versions:", len(demo) - len(demo_dd))

demo_dd.to_csv(OUT / "demo_dedup.csv", index=False)
drug_dd.to_csv(OUT / "drug_dedup.csv", index=False)
reac_dd.to_csv(OUT / "reac_dedup.csv", index=False)