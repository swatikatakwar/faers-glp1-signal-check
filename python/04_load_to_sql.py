import os
import pandas as pd
import pyodbc

SERVER = os.getenv("SQL_SERVER", "localhost")       # e.g. localhost\SQLEXPRESS
DRIVER = os.getenv("SQL_DRIVER", "ODBC Driver 17 for SQL Server")
conn = pyodbc.connect(
    f"DRIVER={{{DRIVER}}};SERVER={SERVER};DATABASE=faers_glp1;"
    "Trusted_Connection=yes;TrustServerCertificate=yes")
cur = conn.cursor()
cur.fast_executemany = True

def load(table, csv, cols, chunk=50_000):
    df = pd.read_csv(csv, dtype=str)[cols]
    df = df.astype(object).where(pd.notna(df), None)
    cur.execute(f"TRUNCATE TABLE dbo.{table}")      # makes the script re-runnable
    sql = f"INSERT INTO dbo.{table} ({','.join(cols)}) VALUES ({','.join('?'*len(cols))})"
    for i in range(0, len(df), chunk):
        cur.executemany(sql, list(df.iloc[i:i+chunk].itertuples(index=False, name=None)))
        conn.commit()
    print(table, "loaded:", len(df))

load("report_groups", "data/processed/report_groups.csv",
     ["primaryid", "exposure_group", "ingredients"])
load("report_event_pairs", "data/processed/report_event_pairs.csv",
     ["primaryid", "pt", "exposure_group"])
conn.close()