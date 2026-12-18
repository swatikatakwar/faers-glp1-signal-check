import pandas as pd

drug = pd.read_csv("data/processed/drug_dedup.csv", dtype=str)
drug["dn"] = drug["drugname"].fillna("").str.upper().str.strip()
drug["ai"] = drug["prod_ai"].fillna("").str.upper().str.strip()

PATTERNS = {
    "SEMAGLUTIDE":  r"SEMAGLUTIDE|OZEMPIC|WEGOVY|WEGOVEY|RYBELSUS|RYBELUS",
    "TIRZEPATIDE":  r"TIRZEPATIDE|TIRZEPATID|TIRZEP|MOUNJARO|ZEPBOUND",
    "LIRAGLUTIDE":  r"LIRAGLUTIDE|VICTOZA|SAXENDA",
    "DULAGLUTIDE":  r"DULAGLUTIDE|TRULICITY",
    "EXENATIDE":    r"EXENATIDE|BYETTA|BYDUREON",
    "LIXISENATIDE": r"LIXISENATIDE|ADLYXIN",
}

# 1) tag by ingredient (first match wins)
drug["glp1_ingredient"] = None
for ing, pat in PATTERNS.items():
    m = (drug["dn"].str.contains(pat, regex=True) |
         drug["ai"].str.contains(pat, regex=True)) & drug["glp1_ingredient"].isna()
    drug.loc[m, "glp1_ingredient"] = ing

print("Tagged rows BEFORE D2:", drug["glp1_ingredient"].notna().sum())
drug["glp1_any"] = drug["glp1_ingredient"].notna()

# 2) D2: exclude insulin/GLP-1 combination products
combo = (drug["dn"].str.contains(r"SOLIQUA|XULTOPHY", regex=True) |
         ((drug["dn"].str.contains("INSULIN") | drug["ai"].str.contains("INSULIN")) &
          drug["glp1_ingredient"].notna()))
print("Combo rows excluded:", combo.sum())
drug["is_combo"] = combo
drug["oos"] = (drug["dn"] + " " + drug["ai"]).str.contains(r"ALBIGLUTIDE|TANZEUM|GLP-?1|AGLP1", regex=True)
drug.loc[combo, "glp1_ingredient"] = None

# 3) Inspection
tagged = drug[drug["glp1_ingredient"].notna()]
print("Tagged rows AFTER D2:", len(tagged))
print("\nDistinct reports (primaryid) per ingredient:")
print(tagged.groupby("glp1_ingredient")["primaryid"].nunique())
for ing in PATTERNS:
    print(f"\n{ing}: top drugnames")
    print(tagged[tagged["glp1_ingredient"] == ing]["dn"].value_counts().head(10))

# Suspects that were NOT tagged (possible misspellings / missed variants)
sus = r"GLUTIDE|SENATIDE|OZEMP|WEGOV|MOUNJ|ZEPB|TRULIC|VICTOZ|SAXEN|BYDUR|BYETT|RYBEL|ADLYX|GLP"
untagged = drug[drug["glp1_ingredient"].isna() &
                (drug["dn"].str.contains(sus) | drug["ai"].str.contains(sus))]
print("\nUntagged suspects:")
print(untagged["dn"].value_counts().head(30))

drug.drop(columns=["dn", "ai"]).to_csv("data/processed/drug_tagged.csv", index=False)