import pandas as pd

demo = pd.read_csv("data/processed/demo_dedup.csv", dtype=str)
drug = pd.read_csv("data/processed/drug_tagged.csv", dtype=str)
reac = pd.read_csv("data/processed/reac_dedup.csv", dtype=str)
for c in ["glp1_any", "is_combo", "oos"]:
    drug[c] = drug[c].eq("True")

all_ids = set(demo["primaryid"])
ps_inscope = drug[drug["glp1_ingredient"].notna() & drug["role_cod"].eq("PS")]
exposed_raw = set(ps_inscope["primaryid"])
blocked = set(drug.loc[drug["is_combo"] | drug["oos"], "primaryid"])   # combos / out-of-scope GLP-1
any_glp1 = set(drug.loc[drug["glp1_any"] | drug["is_combo"] | drug["oos"], "primaryid"])

exposed = exposed_raw - blocked          # D4 + tie-break
comparator = all_ids - any_glp1
excluded = all_ids - exposed - comparator

groups = pd.DataFrame({"primaryid": sorted(all_ids)})
groups["exposure_group"] = "EXCLUDED"
groups.loc[groups["primaryid"].isin(exposed), "exposure_group"] = "EXPOSED"
groups.loc[groups["primaryid"].isin(comparator), "exposure_group"] = "COMPARATOR"

# ingredient list for exposed reports (for later drill-down)
ing = (ps_inscope.groupby("primaryid")["glp1_ingredient"]
       .agg(lambda s: "|".join(sorted(set(s)))).rename("ingredients"))
groups = groups.merge(ing, on="primaryid", how="left")
groups.loc[groups["exposure_group"] != "EXPOSED", "ingredients"] = None

# distinct report-event pairs (count each event once per report)
reac["pt"] = reac["pt"].str.strip()
pairs = (reac[["primaryid", "pt"]].dropna().drop_duplicates()
         .merge(groups[["primaryid", "exposure_group"]], on="primaryid"))
pairs = pairs[pairs["exposure_group"] != "EXCLUDED"]

# --- validation ---
print(groups["exposure_group"].value_counts())
assert len(groups) == len(all_ids) == groups["primaryid"].nunique()
print("Exposed reports with >1 ingredient:", groups["ingredients"].fillna("").str.contains(r"\|").sum())
print("Exposed reports with no event rows:", len(exposed - set(reac["primaryid"])))
print("Distinct pairs:", len(pairs), "| distinct PTs:", pairs["pt"].nunique())
print(pairs.groupby("exposure_group")["primaryid"].nunique())

groups.to_csv("data/processed/report_groups.csv", index=False)
pairs[["primaryid", "pt", "exposure_group"]].to_csv("data/processed/report_event_pairs.csv", index=False)