"""
Export SQL query results to CSV files for Power BI import
"""
import sqlite3
import pandas as pd
import os

base = os.path.dirname(__file__)
db_path = os.path.join(base, "..", "sql", "manufacturing.db")
data_path = os.path.join(base, "..", "data")

conn = sqlite3.connect(db_path)

# Query 1 — Defect Rate & Quality Score by Defect Status
q1 = """
SELECT defectstatus,
       ROUND(AVG(defectrate), 4)   AS avg_defect_rate,
       ROUND(AVG(qualityscore), 4) AS avg_quality_score,
       COUNT(*)                     AS jumlah_record
FROM production
GROUP BY defectstatus
ORDER BY defectstatus
"""
pd.read_sql(q1, conn).to_csv(os.path.join(data_path, "q1_result.csv"), index=False)
print("[1] q1_result.csv → disimpan ✓")

# Query 2 — Volume Segment vs Defect Rate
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
pd.read_sql(q2, conn).to_csv(os.path.join(data_path, "q2_result.csv"), index=False)
print("[2] q2_result.csv → disimpan ✓")

# Query 4 — Worker Productivity & Energy Efficiency by Defect Status
q4 = """
SELECT defectstatus,
       ROUND(AVG(workerproductivity), 4) AS avg_worker_productivity,
       ROUND(AVG(energyefficiency), 4)   AS avg_energy_efficiency,
       ROUND(AVG(safetyincidents), 4)    AS avg_safety_incidents
FROM production
GROUP BY defectstatus
ORDER BY defectstatus
"""
pd.read_sql(q4, conn).to_csv(os.path.join(data_path, "q4_result.csv"), index=False)
print("[3] q4_result.csv → disimpan ✓")

conn.close()
print("\nSemua CSV Power BI berhasil dibuat ✓")
