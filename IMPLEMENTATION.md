# Implementation Plan — Manufacturing Analytics Project

**Target waktu:** 1 jam
**Tujuan:** Membangun alur analisis Python → SQL → Power BI yang menunjukkan proses berpikir analitis, bukan sekadar dashboard jadi.

---

## Prasyarat
- Python 3.11+, VS Code, Power BI Desktop, SQLite sudah terinstal
- Dataset: **Predicting Manufacturing Defects Dataset**
  https://www.kaggle.com/datasets/rabieelkharoua/predicting-manufacturing-defects-dataset
  Download sebagai `data/manufacturing.csv`

### Kolom Dataset (referensi wajib)
Dataset ini sintetis (dibuat untuk edukasi), **tidak punya** kolom `Machine_ID` atau `Shift`. Kolom yang tersedia:

| Kolom | Keterangan |
|---|---|
| ProductionVolume | Jumlah unit yang diproduksi |
| ProductionCost | Biaya produksi |
| SupplierQuality | Skor kualitas supplier |
| DeliveryDelay | Keterlambatan pengiriman |
| DefectRate | Tingkat defect (%) |
| QualityScore | Skor kualitas produk |
| MaintenanceHours | Jam maintenance |
| DowntimePercentage | Persentase downtime mesin |
| InventoryTurnover | Perputaran inventori |
| StockoutRate | Tingkat kehabisan stok |
| WorkerProductivity | Produktivitas pekerja |
| SafetyIncidents | Jumlah insiden keselamatan |
| EnergyConsumption | Konsumsi energi |
| EnergyEfficiency | Efisiensi energi |
| AdditiveProcessTime | Waktu proses additive manufacturing |
| AdditiveMaterialCost | Biaya material additive |
| **DefectStatus** | Target klasifikasi (0 = low defect, 1 = high defect) |

> Karena tidak ada Machine_ID/Shift, seluruh analisis "by Machine" dan "by Shift" di versi awal plan ini **diganti** menjadi analisis "by DefectStatus" dan segmentasi `ProductionVolume` (Low/Medium/High).

---

## 1. Struktur Folder

```
Manufacturing-Analytics/
├── data/
│   ├── manufacturing.csv
│   └── manufacturing_clean.csv
├── sql/
│   ├── manufacturing.db
│   ├── query1.sql
│   ├── query2.sql
│   ├── query3.sql
│   └── query4.sql
├── powerbi/
│   └── ManufacturingDashboard.pbix
├── python/
│   └── cleaning.py
└── images/
    └── dashboard.png
```

Buat struktur ini terlebih dahulu:
```bash
mkdir -p Manufacturing-Analytics/{data,sql,powerbi,python,images}
```

---

## 2. Data Cleaning — `python/cleaning.py`

**Input:** `data/manufacturing.csv`
**Output:** `data/manufacturing_clean.csv`

Langkah wajib:
1. Load CSV, cek jumlah baris & kolom
2. Cek missing value per kolom (`df.isnull().sum()`)
3. Cek & drop baris duplikat (`df.duplicated().sum()`, `drop_duplicates()`)
4. Rapikan nama kolom → lowercase, snake_case, hapus spasi
5. Convert kolom tanggal ke tipe datetime (jika ada)
6. Simpan hasil ke `manufacturing_clean.csv`
7. Print ringkasan: jumlah baris sebelum/sesudah cleaning, kolom yang tadinya punya missing value

**Contoh kerangka kode:**
```python
import pandas as pd

df = pd.read_csv("data/manufacturing.csv")
print("Sebelum:", df.shape)
print(df.isnull().sum())

print("Duplikat:", df.duplicated().sum())
df = df.drop_duplicates()

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

if "date" in df.columns:
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

df.to_csv("data/manufacturing_clean.csv", index=False)
print("Sesudah:", df.shape)
```

---

## 3. SQL Analysis — folder `sql/`

Import `manufacturing_clean.csv` ke SQLite (`sql/manufacturing.db`, nama tabel `production`).

```python
import sqlite3
conn = sqlite3.connect("sql/manufacturing.db")
df.to_sql("production", conn, if_exists="replace", index=False)
```

> Catatan nama kolom: setelah step cleaning (`str.lower()`), nama kolom jadi huruf kecil tanpa underscore karena aslinya sudah satu kata (contoh: `DefectRate` → `defectrate`, `DowntimePercentage` → `downtimepercentage`). Query di bawah sudah memakai nama hasil cleaning.

Buat 4 file query, jalankan, dan simpan hasilnya (untuk dijadikan insight):

**query1.sql** — Rata-rata defect rate & quality score berdasarkan status defect
```sql
SELECT defectstatus,
       AVG(defectrate) AS avg_defect_rate,
       AVG(qualityscore) AS avg_quality_score,
       COUNT(*) AS jumlah_record
FROM production
GROUP BY defectstatus;
```

**query2.sql** — Segmentasi volume produksi (Low/Medium/High) vs defect rate
```sql
SELECT
  CASE
    WHEN productionvolume < 300 THEN 'Low'
    WHEN productionvolume BETWEEN 300 AND 700 THEN 'Medium'
    ELSE 'High'
  END AS volume_segment,
  AVG(defectrate) AS avg_defect_rate,
  COUNT(*) AS jumlah_record
FROM production
GROUP BY volume_segment;
```
*(Sesuaikan angka batas 300/700 dengan hasil `df["productionvolume"].describe()` agar segmentasi proporsional.)*

**query3.sql** — Top 5 downtime tertinggi (kandidat prioritas maintenance)
```sql
SELECT productionvolume, downtimepercentage, defectrate, maintenancehours
FROM production
ORDER BY downtimepercentage DESC
LIMIT 5;
```

**query4.sql** — Hubungan worker productivity & energy efficiency dengan status defect
```sql
SELECT defectstatus,
       AVG(workerproductivity) AS avg_worker_productivity,
       AVG(energyefficiency) AS avg_energy_efficiency,
       AVG(safetyincidents) AS avg_safety_incidents
FROM production
GROUP BY defectstatus;
```

---

## 4. Power BI Dashboard — `powerbi/ManufacturingDashboard.pbix`

⚠️ Dataset ini **bukan time-series** dan tidak punya Machine_ID/Shift, jadi tidak bisa dibuat "Defect Trend by date" atau "by Machine/Shift". Dashboard dirancang ulang berdasarkan kolom yang benar-benar ada.

**Satu halaman saja** (bukan 4 halaman), berisi:

| Elemen | Isi |
|---|---|
| KPI Card x4 | Total Records, Avg Defect Rate, Avg Quality Score, Avg Downtime % |
| Bar Chart | Avg Defect Rate & Quality Score by Defect Status (dari query1) |
| Bar Chart | Avg Defect Rate by Volume Segment — Low/Medium/High (dari query2) |
| Scatter Chart | Downtime % vs Defect Rate (tiap titik = 1 record, lihat korelasi) |
| Bar Chart | Worker Productivity & Energy Efficiency by Defect Status (dari query4) |
| Slicer | Defect Status, Volume Segment (buat kolom ini di Power Query dari `productionvolume`) |

Ambil screenshot hasil dashboard → simpan sebagai `images/dashboard.png`.

---

## 5. Deliverables Wajib Sesi Ini

- [ ] `data/manufacturing_clean.csv`
- [ ] `sql/manufacturing.db` + 4 file query
- [ ] `powerbi/ManufacturingDashboard.pbix`
- [ ] `images/dashboard.png`
- [ ] 3 insight numerik dari hasil query (harus ada angka konkret, bukan generik)
- [ ] 1 rekomendasi berbasis insight tersebut

Contoh format insight yang benar:
> "Record dengan DefectStatus = 1 memiliki avg defect rate 8.4%, dua kali lipat dibanding DefectStatus = 0 (4.1%). Segmen volume produksi 'High' juga menunjukkan defect rate lebih tinggi dibanding 'Low'. Rekomendasi: perketat quality control saat volume produksi tinggi, dan investigasi kombinasi supplier quality rendah + downtime tinggi sebagai kemungkinan akar masalah."

---

## Di Luar Scope Sesi Ini (dikerjakan terpisah)
- README.md lengkap untuk GitHub
- 3 halaman dashboard tambahan (Production, Quality, Downtime)
- Git init, commit, push ke repo `Manufacturing-Analytics-Dashboard`
