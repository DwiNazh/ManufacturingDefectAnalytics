"""
Manufacturing Defect Analytics — Data Cleaning Script
Step 1: Load, clean, dan export dataset ke manufacturing_clean.csv
"""

import pandas as pd
import sqlite3
import os

# ─── 1. Load Data ───────────────────────────────────────────────────────────
csv_path = os.path.join(os.path.dirname(__file__), "..", "data", "manufacturing_defect_dataset.csv")
df = pd.read_csv(csv_path)

print("=" * 55)
print("  MANUFACTURING DEFECT ANALYTICS — DATA CLEANING")
print("=" * 55)
print(f"\n[1] Shape awal  : {df.shape[0]} baris × {df.shape[1]} kolom")
print(f"    Kolom       : {list(df.columns)}\n")

# ─── 2. Missing Values ───────────────────────────────────────────────────────
missing = df.isnull().sum()
missing_cols = missing[missing > 0]
if missing_cols.empty:
    print("[2] Missing values : TIDAK ADA ✓")
else:
    print("[2] Missing values per kolom:")
    print(missing_cols.to_string())
print()

# ─── 3. Duplikat ─────────────────────────────────────────────────────────────
dup_before = df.duplicated().sum()
df = df.drop_duplicates()
print(f"[3] Baris duplikat  : {dup_before} → sudah dihapus ✓")

# ─── 4. Standardisasi Nama Kolom ─────────────────────────────────────────────
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_", regex=False)
    .str.replace(r"[^a-z0-9_]", "", regex=True)
)
print(f"[4] Nama kolom distandarisasi : {list(df.columns)}\n")

# ─── 5. Kolom Tanggal (jika ada) ─────────────────────────────────────────────
date_cols = [c for c in df.columns if "date" in c]
if date_cols:
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors="coerce")
    print(f"[5] Kolom tanggal dikonversi : {date_cols}")
else:
    print("[5] Kolom tanggal : tidak ada (skip)")

# ─── 6. Ringkasan Statistik Kunci ────────────────────────────────────────────
print()
print("[6] Statistik deskriptif kolom utama:")
key_cols = ["defectrate", "qualityscore", "downtimepercentage",
            "workerproductivity", "energyefficiency", "defectstatus"]
avail = [c for c in key_cols if c in df.columns]
print(df[avail].describe().round(3).to_string())

# ─── 7. Simpan Clean CSV ─────────────────────────────────────────────────────
out_csv = os.path.join(os.path.dirname(__file__), "..", "data", "manufacturing_clean.csv")
df.to_csv(out_csv, index=False)
print(f"\n[7] CSV bersih disimpan → data/manufacturing_clean.csv")
print(f"    Shape akhir : {df.shape[0]} baris × {df.shape[1]} kolom ✓")

# ─── 8. Import ke SQLite ─────────────────────────────────────────────────────
db_path = os.path.join(os.path.dirname(__file__), "..", "sql", "manufacturing.db")
conn = sqlite3.connect(db_path)
df.to_sql("production", conn, if_exists="replace", index=False)
conn.close()
print(f"[8] SQLite DB dibuat  → sql/manufacturing.db (tabel: production) ✓")

# ─── 9. Jalankan 4 Query & Print Hasilnya ────────────────────────────────────
conn = sqlite3.connect(db_path)

print("\n" + "=" * 55)
print("  SQL ANALYSIS RESULTS")
print("=" * 55)

# Query 1
q1 = """
SELECT defectstatus,
       ROUND(AVG(defectrate), 4)    AS avg_defect_rate,
       ROUND(AVG(qualityscore), 4)  AS avg_quality_score,
       COUNT(*)                      AS jumlah_record
FROM production
GROUP BY defectstatus
ORDER BY defectstatus;
"""
print("\n[Query 1] Avg Defect Rate & Quality Score by Defect Status:")
print(pd.read_sql(q1, conn).to_string(index=False))

# Query 2 — batas Low/Medium/High dari describe()
vol_desc = df["productionvolume"].describe()
p33 = round(vol_desc["25%"])
p67 = round(vol_desc["75%"])
q2 = f"""
SELECT
  CASE
    WHEN productionvolume < {p33}  THEN 'Low'
    WHEN productionvolume BETWEEN {p33} AND {p67} THEN 'Medium'
    ELSE 'High'
  END AS volume_segment,
  ROUND(AVG(defectrate), 4) AS avg_defect_rate,
  COUNT(*) AS jumlah_record
FROM production
GROUP BY volume_segment
ORDER BY avg_defect_rate DESC;
"""
print(f"\n[Query 2] Volume Segment vs Defect Rate  (batas: Low<{p33}, {p33}–{p67}=Medium, High>{p67}):")
print(pd.read_sql(q2, conn).to_string(index=False))

# Query 3
q3 = """
SELECT productionvolume, downtimepercentage, defectrate, maintenancehours
FROM production
ORDER BY downtimepercentage DESC
LIMIT 5;
"""
print("\n[Query 3] Top 5 Downtime Tertinggi:")
print(pd.read_sql(q3, conn).to_string(index=False))

# Query 4
q4 = """
SELECT defectstatus,
       ROUND(AVG(workerproductivity), 4)  AS avg_worker_productivity,
       ROUND(AVG(energyefficiency), 4)    AS avg_energy_efficiency,
       ROUND(AVG(safetyincidents), 4)     AS avg_safety_incidents
FROM production
GROUP BY defectstatus
ORDER BY defectstatus;
"""
print("\n[Query 4] Worker Productivity & Energy Efficiency by Defect Status:")
print(pd.read_sql(q4, conn).to_string(index=False))

conn.close()
print("\n" + "=" * 55)
print("  SEMUA STEP SELESAI ✓")
print("=" * 55)
