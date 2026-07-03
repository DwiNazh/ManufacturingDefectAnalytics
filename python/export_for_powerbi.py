# -*- coding: utf-8 -*-
"""
Export SQL query results to CSV files for Power BI import
- Includes human-readable labels for defectstatus
- Includes volume_segment column in manufacturing_clean
- Exports all 4 query results
"""
import sqlite3
import pandas as pd
import os

base = os.path.dirname(__file__)
db_path = os.path.join(base, "..", "sql", "manufacturing.db")
data_path = os.path.join(base, "..", "data")

conn = sqlite3.connect(db_path)

print("=" * 50)
print("  Power BI Data Export — Manufacturing Defect")
print("=" * 50)

# ── Query 1 — Defect Rate & Quality Score by Defect Status ──────────────────
q1 = """
SELECT defectstatus,
       CASE defectstatus WHEN 0 THEN 'Low Defect' ELSE 'High Defect' END AS defectstatus_label,
       ROUND(AVG(defectrate), 4)   AS avg_defect_rate,
       ROUND(AVG(qualityscore), 4) AS avg_quality_score,
       COUNT(*)                     AS jumlah_record
FROM production
GROUP BY defectstatus
ORDER BY defectstatus
"""
df_q1 = pd.read_sql(q1, conn)
df_q1.to_csv(os.path.join(data_path, "q1_result.csv"), index=False)
print("[1] q1_result.csv -> disimpan OK")
print(df_q1.to_string(index=False))
print()

# ── Query 2 — Volume Segment vs Defect Rate ──────────────────────────────────
q2 = """
SELECT
  CASE
    WHEN productionvolume < 322             THEN 'Low'
    WHEN productionvolume BETWEEN 322 AND 775 THEN 'Medium'
    ELSE 'High'
  END AS volume_segment,
  ROUND(AVG(defectrate), 4) AS avg_defect_rate,
  COUNT(*) AS jumlah_record
FROM production
GROUP BY volume_segment
ORDER BY avg_defect_rate DESC
"""
df_q2 = pd.read_sql(q2, conn)
# Tambah sort_order untuk urutan di Power BI (Low=1, Medium=2, High=3)
sort_map = {"Low": 1, "Medium": 2, "High": 3}
df_q2["sort_order"] = df_q2["volume_segment"].map(sort_map)
df_q2 = df_q2.sort_values("sort_order").drop(columns=["sort_order"])
df_q2.to_csv(os.path.join(data_path, "q2_result.csv"), index=False)
print("[2] q2_result.csv -> disimpan OK")
print(df_q2.to_string(index=False))
print()

# ── Query 3 — Top 10 Downtime Tertinggi (diperluas dari Top 5) ───────────────
q3 = """
SELECT
    productionvolume,
    ROUND(downtimepercentage, 4) AS downtimepercentage,
    ROUND(defectrate, 4)         AS defectrate,
    maintenancehours,
    CASE defectstatus WHEN 0 THEN 'Low Defect' ELSE 'High Defect' END AS defectstatus_label
FROM production
ORDER BY downtimepercentage DESC
LIMIT 10
"""
df_q3 = pd.read_sql(q3, conn)
df_q3.to_csv(os.path.join(data_path, "q3_result.csv"), index=False)
print("[3] q3_result.csv -> disimpan OK")
print(df_q3.to_string(index=False))
print()

# ── Query 4 — Worker Productivity & Energy Efficiency by Defect Status ────────
q4 = """
SELECT defectstatus,
       CASE defectstatus WHEN 0 THEN 'Low Defect' ELSE 'High Defect' END AS defectstatus_label,
       ROUND(AVG(workerproductivity), 4) AS avg_worker_productivity,
       ROUND(AVG(energyefficiency), 4)   AS avg_energy_efficiency,
       ROUND(AVG(safetyincidents), 4)    AS avg_safety_incidents
FROM production
GROUP BY defectstatus
ORDER BY defectstatus
"""
df_q4 = pd.read_sql(q4, conn)
df_q4.to_csv(os.path.join(data_path, "q4_result.csv"), index=False)
print("[4] q4_result.csv -> disimpan OK")
print(df_q4.to_string(index=False))
print()

# ── manufacturing_clean.csv — Tambah volume_segment & defectstatus_label ─────
print("[5] Mengupdate manufacturing_clean.csv dengan kolom baru...")
clean_path = os.path.join(data_path, "manufacturing_clean.csv")
df_clean = pd.read_csv(clean_path)

# Tambah volume_segment
def get_segment(vol):
    if vol < 322:
        return "Low"
    elif vol <= 775:
        return "Medium"
    else:
        return "High"

df_clean["volume_segment"] = df_clean["productionvolume"].apply(get_segment)
df_clean["defectstatus_label"] = df_clean["defectstatus"].apply(
    lambda x: "Low Defect" if x == 0 else "High Defect"
)
df_clean.to_csv(clean_path, index=False)
print(f"    -> {len(df_clean)} rows, {len(df_clean.columns)} columns OK")
print(f"    -> Kolom baru: volume_segment, defectstatus_label")
print()

conn.close()
print("=" * 50)
print("[DONE] Semua file CSV Power BI berhasil dibuat!")
print("=" * 50)
print()
print("File yang siap diimport ke Power BI:")
for fname in ["manufacturing_clean.csv", "q1_result.csv", "q2_result.csv",
              "q3_result.csv", "q4_result.csv"]:
    fpath = os.path.join(data_path, fname)
    size_kb = os.path.getsize(fpath) / 1024
    print(f"  [CSV] data/{fname} ({size_kb:.1f} KB)")
