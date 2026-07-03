# Manufacturing Defect Analytics Dashboard

> **End-to-end analytics pipeline** — Python data cleaning → SQLite SQL analysis → Power BI dashboard — dibangun untuk mendemonstrasikan proses berpikir analitis berbasis data manufaktur nyata.

---

## 📋 Daftar Isi

- [Overview](#overview)
- [Dataset](#dataset)
- [Struktur Folder](#struktur-folder)
- [Tech Stack](#tech-stack)
- [Pipeline Analisis](#pipeline-analisis)
- [Key Insights](#key-insights)
- [Cara Menjalankan](#cara-menjalankan)
- [Dashboard Preview](#dashboard-preview)

---

## Overview

Project ini membangun alur analisis data manufaktur dari raw CSV hingga dashboard interaktif menggunakan **Python → SQL → Power BI**. Dataset yang digunakan berisi **3.240 record** dengan 17 fitur produksi, dirancang untuk mengidentifikasi pola defect dan memberikan rekomendasi perbaikan operasional.

---

## Dataset

**Predicting Manufacturing Defects Dataset**
- Sumber: [Kaggle — rabieelkharoua](https://www.kaggle.com/datasets/rabieelkharoua/predicting-manufacturing-defects-dataset)
- File: `data/manufacturing_defect_dataset.csv`
- Ukuran: 3.240 baris × 17 kolom (dataset sintetis untuk edukasi)

### Kolom Dataset

| Kolom | Keterangan |
|---|---|
| `ProductionVolume` | Jumlah unit yang diproduksi |
| `ProductionCost` | Biaya produksi |
| `SupplierQuality` | Skor kualitas supplier |
| `DeliveryDelay` | Keterlambatan pengiriman (hari) |
| `DefectRate` | Tingkat defect (%) |
| `QualityScore` | Skor kualitas produk |
| `MaintenanceHours` | Jam maintenance |
| `DowntimePercentage` | Persentase downtime mesin |
| `InventoryTurnover` | Perputaran inventori |
| `StockoutRate` | Tingkat kehabisan stok |
| `WorkerProductivity` | Produktivitas pekerja |
| `SafetyIncidents` | Jumlah insiden keselamatan |
| `EnergyConsumption` | Konsumsi energi |
| `EnergyEfficiency` | Efisiensi energi |
| `AdditiveProcessTime` | Waktu proses additive manufacturing |
| `AdditiveMaterialCost` | Biaya material additive |
| **`DefectStatus`** | Target klasifikasi: **0** = low defect, **1** = high defect |

---

## Struktur Folder

```
ManufacturingDefectAnalytics/
├── data/
│   ├── manufacturing_defect_dataset.csv   ← raw dataset
│   ├── manufacturing_clean.csv            ← output cleaning (19 kolom)
│   ├── q1_result.csv                      ← hasil query 1 (dengan label)
│   ├── q2_result.csv                      ← hasil query 2 (sorted)
│   ├── q3_result.csv                      ← hasil query 3 (Top 10 Downtime)
│   └── q4_result.csv                      ← hasil query 4 (dengan label)
├── sql/
│   ├── manufacturing.db                   ← SQLite database
│   ├── query1.sql
│   ├── query2.sql
│   ├── query3.sql
│   └── query4.sql
├── python/
│   ├── cleaning.py                        ← data cleaning + SQL import
│   └── export_for_powerbi.py              ← ekspor 5 CSV (updated)
├── powerbi/
│   ├── m_queries/                         ← M Query scripts (Power Query)
│   │   ├── manufacturing_clean.m
│   │   ├── q1_result.m
│   │   ├── q2_result.m
│   │   ├── q3_result.m
│   │   └── q4_result.m
│   ├── dax_measures.md                    ← 10 DAX measures siap pakai
│   ├── setup_powerbi.py                   ← script setup otomatis
│   ├── ManufacturingDashboard.pbix        ← dashboard Power BI
│   └── POWERBI_GUIDE.md                   ← panduan step-by-step (updated)
├── images/
│   ├── dashboard_mockup.png               ← referensi visual dashboard
│   └── dashboard.png                      ← screenshot dashboard
├── IMPLEMENTATION.md
└── README.md
```

---

## Tech Stack

| Layer | Tools |
|---|---|
| Data Cleaning | Python 3, Pandas |
| Database | SQLite 3 |
| SQL Analysis | SQLite queries via Python |
| Visualization | Power BI Desktop |
| Environment | WSL (Ubuntu) + Windows |

---

## Pipeline Analisis

```
manufacturing_defect_dataset.csv
         │
         ▼
  [python/cleaning.py]
  • Cek missing values
  • Drop duplikat
  • Standardisasi nama kolom
         │
         ├──► data/manufacturing_clean.csv
         │
         └──► sql/manufacturing.db (tabel: production)
                        │
               [4 SQL Queries]
                        │
         ├──► q1: Defect Rate by Defect Status
         ├──► q2: Defect Rate by Volume Segment
         ├──► q3: Top 5 Downtime Tertinggi
         └──► q4: Worker Productivity & Energy Efficiency
                        │
                        ▼
         [powerbi/ManufacturingDashboard.pbix]
         • 4 KPI Cards
         • 3 Bar Charts
         • 1 Scatter Chart
         • 2 Slicers
```

---

## Key Insights

Diperoleh dari hasil SQL analysis pada 3.240 record:

> **1. DefectStatus 1 mendominasi 84% data dengan defect rate 43.7% lebih tinggi**
> Record dengan DefectStatus = 1 memiliki avg defect rate **2.89%** vs DefectStatus = 0 sebesar **2.01%**. Quality score lebih rendah 6.31 poin (79.13 vs 85.44).

> **2. Volume produksi rendah (<322 unit) punya defect rate tertinggi (2.82%)**
> Segmen Low volume lebih rentan defect dibanding Medium (2.71%) dan High (2.75%) — mengindikasikan inefficiency pada batch kecil.

> **3. Maintenance hours tinggi mampu menekan defect meski downtime ~5%**
> Record dengan 21 jam maintenance hanya menghasilkan defect rate 2.24%, dibanding record bermaintenancehours rendah (7 jam) yang mencapai 3.45% pada downtime serupa.

**Rekomendasi:** Perketat quality control pada batch produksi <322 unit dan alokasikan minimum 15–20 jam maintenance pada lini dengan downtime >4%.

---

## Cara Menjalankan

### Prasyarat

- Python 3 (via WSL jika di Windows)
- `pandas` library: `pip3 install pandas --break-system-packages`
- Power BI Desktop

### 1. Jalankan Data Cleaning + SQL Import

```bash
# Di WSL atau terminal Linux
python3 python/cleaning.py
```

Output:
- `data/manufacturing_clean.csv`
- `sql/manufacturing.db`

### 2. Ekspor Query Results ke CSV (untuk Power BI)

```bash
python3 python/export_for_powerbi.py
```

Output:
- `data/q1_result.csv`
- `data/q2_result.csv`
- `data/q4_result.csv`

### 3. Buka Power BI Dashboard

Buka `powerbi/ManufacturingDashboard.pbix` di Power BI Desktop.

> Untuk panduan lengkap membangun dashboard dari awal, lihat [`powerbi/POWERBI_GUIDE.md`](powerbi/POWERBI_GUIDE.md).

---

## Dashboard Preview

![Dashboard Mockup](images/dashboard_mockup.png)

> 📝 *Screenshot dashboard aktual akan tersedia setelah file `.pbix` selesai dibuat di Power BI Desktop.*
> Jalankan `python powerbi/setup_powerbi.py` untuk panduan step-by-step interaktif.

---

## Deliverables

- [x] `data/manufacturing_clean.csv` — dataset bersih (3.240 baris, 19 kolom)
- [x] `sql/manufacturing.db` — SQLite database siap query
- [x] 4 file SQL query (`query1.sql` – `query4.sql`)
- [x] 3 insight numerik dengan angka konkret
- [x] 1 rekomendasi berbasis insight
- [x] `data/q1_result.csv`, `q2_result.csv`, `q3_result.csv`, `q4_result.csv` — 4 CSV hasil query
- [x] `powerbi/m_queries/` — 5 M Query scripts siap pakai di Power Query
- [x] `powerbi/dax_measures.md` — 10 DAX measures dengan formula
- [x] `powerbi/setup_powerbi.py` — script setup otomatis
- [x] `images/dashboard_mockup.png` — referensi visual dashboard
- [ ] `powerbi/ManufacturingDashboard.pbix` — dashboard interaktif *(langkah manual di Power BI Desktop)*
- [ ] `images/dashboard.png` — screenshot dashboard *(setelah PBIX selesai)*

---

## License

[MIT](LICENSE)
