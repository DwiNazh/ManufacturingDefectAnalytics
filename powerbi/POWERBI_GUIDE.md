# Power BI Dashboard — Panduan Langkah demi Langkah
## Manufacturing Defect Analytics

---

## 🚀 Quick Start (Cara Paling Cepat)

### Opsi A — Jalankan Setup Script

```powershell
# Di terminal PowerShell, dari root project
python powerbi/setup_powerbi.py
```

Script ini akan:
- ✅ Verifikasi semua CSV sudah siap
- ✅ Membuka Power BI Desktop otomatis
- ✅ Menampilkan panduan step-by-step di terminal

### Opsi B — Manual (ikuti panduan ini)

---

## Dashboard Preview (Target)

![Dashboard Mockup](../images/dashboard_mockup.png)

---

## Prasyarat

- Power BI Desktop sudah terinstal (gratis di [powerbi.microsoft.com](https://powerbi.microsoft.com))
  - Path ditemukan: `C:\Program Files\Microsoft Power BI Desktop\bin\PBIDesktop.exe`
- Semua file CSV sudah ter-generate:

| File | Ukuran | Deskripsi |
|---|---|---|
| `data/manufacturing_clean.csv` | ~792 KB | Data utama (3.240 baris, 19 kolom) |
| `data/q1_result.csv` | ~0.1 KB | Defect Rate & Quality Score by Status |
| `data/q2_result.csv` | ~0.1 KB | Avg Defect Rate by Volume Segment |
| `data/q3_result.csv` | ~0.4 KB | Top 10 Downtime Tertinggi |
| `data/q4_result.csv` | ~0.2 KB | Worker Productivity & Energy Efficiency |

Jika CSV belum ada, jalankan:
```powershell
python python/export_for_powerbi.py
```

---

## BAGIAN 1 — Import Data ke Power BI (via M Query — Direkomendasikan)

### Step 1.1 — Buka Power BI Desktop

Buka **Power BI Desktop** → pilih **Blank Report**

---

### Step 1.2 — Import Setiap Tabel via Advanced Editor

Untuk masing-masing tabel, ikuti langkah:

1. Klik **Home → Get Data → Text/CSV**
2. Pilih file CSV yang sesuai → **Open** → pratinjau muncul → **Transform Data**
3. Di Power Query Editor → Klik **Home → Advanced Editor**
4. Hapus semua isi → **Paste** isi file M Query dari folder `powerbi/m_queries/`
5. Klik **Done**

| File CSV | M Query File | Keterangan |
|---|---|---|
| `manufacturing_clean.csv` | `powerbi/m_queries/manufacturing_clean.m` | Tabel utama — 19 kolom |
| `q1_result.csv` | `powerbi/m_queries/q1_result.m` | Defect Status comparison |
| `q2_result.csv` | `powerbi/m_queries/q2_result.m` | Volume segment (sudah diurutkan) |
| `q3_result.csv` | `powerbi/m_queries/q3_result.m` | Top 10 Downtime |
| `q4_result.csv` | `powerbi/m_queries/q4_result.m` | Worker & Energy |

6. Setelah semua tabel selesai → **Home → Close & Apply**

---

## BAGIAN 2 — Tambahkan DAX Measures

> Lihat file `powerbi/dax_measures.md` untuk formula lengkap.

### Cara Import DAX

1. Klik kanan tabel **`manufacturing_clean`** di panel Fields → **New Measure**
2. Paste formula → Enter
3. Ulangi untuk setiap measure

### 5 Measure Utama (KPI Cards)

```dax
Total Records = COUNTROWS('manufacturing_clean')
```
```dax
Avg Defect Rate = ROUND(AVERAGE('manufacturing_clean'[defectrate]), 2)
```
```dax
Avg Quality Score = ROUND(AVERAGE('manufacturing_clean'[qualityscore]), 2)
```
```dax
Avg Downtime % = ROUND(AVERAGE('manufacturing_clean'[downtimepercentage]), 2)
```
```dax
% High Defect = 
DIVIDE(
    CALCULATE(COUNTROWS('manufacturing_clean'), 'manufacturing_clean'[defectstatus] = "1"),
    COUNTROWS('manufacturing_clean')
) * 100
```

---

## BAGIAN 3 — Membuat Visualisasi

> Pastikan di tab **Report View** (ikon grafik di panel kiri Power BI)

### Tema Warna Dashboard

| Elemen | Warna |
|---|---|
| Canvas background | `#1A1A2E` (navy gelap) |
| High Defect / negatif | `#E63946` (merah) |
| Low Defect / positif | `#2A9D8F` (teal) |
| Aksen | `#F4A261` (oranye) |
| Font | Segoe UI Semibold, ukuran 11 |

---

### Step 3.1 — KPI Cards (Baris Atas)

Buat **4 Card visual** berjajar di baris paling atas:

| Card | Field | Measure | Label |
|---|---|---|---|
| 1 | — | `Total Records` | "Total Records" |
| 2 | — | `Avg Defect Rate` | "Avg Defect Rate" |
| 3 | — | `Avg Quality Score` | "Avg Quality Score" |
| 4 | — | `Avg Downtime %` | "Avg Downtime %" |

Untuk setiap Card:
1. Klik area canvas kosong
2. Pilih visual **Card**
3. Drag measure ke field **Fields**
4. Format → **Callout value → Decimal places: 2**

---

### Step 3.2 — Bar Chart 1: Defect Rate & Quality Score by Defect Status

**Sumber:** tabel `q1_result`

1. Pilih visual **Clustered Column Chart**
2. Field:
   - **X-axis:** `defectstatus_label` (dari `q1_result`)
   - **Y-axis:** `avg_defect_rate` **dan** `avg_quality_score`
3. Format:
   - **Title:** `Defect Rate & Quality Score by Defect Status`
   - **Data labels:** On
   - Warna `avg_defect_rate`: `#E63946`, `avg_quality_score`: `#2A9D8F`

---

### Step 3.3 — Scatter Chart: Downtime % vs Defect Rate

**Sumber:** tabel `manufacturing_clean`

1. Pilih visual **Scatter Chart**
2. Field:
   - **X-axis:** `downtimepercentage` (Average)
   - **Y-axis:** `defectrate`
   - **Legend:** `defectstatus_label`
   - **Size (opsional):** `productionvolume`
3. Format → **Title:** `Downtime % vs Defect Rate`

---

### Step 3.4 — Bar Chart 2: Avg Defect Rate by Volume Segment

**Sumber:** tabel `q2_result`

1. Pilih visual **Clustered Column Chart**
2. Field:
   - **X-axis:** `volume_segment`
   - **Y-axis:** `avg_defect_rate`
3. Sort: Klik `...` → **Sort by: sort_order → Ascending**
4. Format → **Title:** `Avg Defect Rate by Volume Segment`

---

### Step 3.5 — Slicers

**Slicer 1 — Defect Status:**
1. Pilih visual **Slicer**
2. Drag `defectstatus_label` (dari `manufacturing_clean`) ke field **Field**
3. Format → Style: **Tile**

**Slicer 2 — Volume Segment:**
1. Pilih visual **Slicer**
2. Drag `volume_segment` (dari `manufacturing_clean`) ke field **Field**
3. Format → Style: **Tile**

---

### Step 3.6 — Bar Chart 3: Worker Productivity & Energy Efficiency

**Sumber:** tabel `q4_result`

1. Pilih visual **Clustered Bar Chart** (horizontal)
2. Field:
   - **Y-axis:** `defectstatus_label`
   - **X-axis:** `avg_worker_productivity` **dan** `avg_energy_efficiency`
3. Format → **Title:** `Worker Productivity & Energy Efficiency by Defect Status`

---

### Step 3.7 — Tabel: Top 10 Downtime Tertinggi (Bonus)

**Sumber:** tabel `q3_result`

1. Pilih visual **Table**
2. Kolom: `row_label`, `downtimepercentage`, `defectrate`, `maintenancehours`, `defectstatus_label`
3. Format → **Title:** `Top 10: Downtime Tertinggi`

---

## BAGIAN 4 — Tata Letak Canvas

```
┌──────────┬──────────┬──────────┬──────────┐
│  Total   │   Avg    │   Avg    │   Avg    │
│  Records │  Defect  │ Quality  │ Downtime │
│  (Card)  │  Rate    │  Score   │    %     │
├──────────┴──────────┼──────────┴──────────┤
│   Bar Chart 1       │   Scatter Chart     │
│   (Defect by        │   (Downtime vs      │
│    Status)          │    Defect Rate)     │
├──────────┬──────────┴──────────┬──────────┤
│ Slicer 1 │   Bar Chart 2       │ Slicer 2 │
│ (Status) │   (Volume Segment)  │ (Volume) │
├──────────┴─────────────────────┴──────────┤
│       Bar Chart 3                         │
│       (Worker Productivity & Energy)      │
├───────────────────────────────────────────┤
│       Table: Top 10 Downtime              │
└───────────────────────────────────────────┘
```

---

## BAGIAN 5 — Simpan File

1. Klik **File → Save As**
2. Navigate ke:
   ```
   C:\Users\ADVAN\AnalytixProjects\ManufacturingDefectAnalytics\powerbi\
   ```
3. Nama file: `ManufacturingDashboard`
4. Klik **Save** → tersimpan sebagai `ManufacturingDashboard.pbix`

---

## BAGIAN 6 — Screenshot Dashboard

1. Reset semua slicer (tidak ada filter aktif)
2. Tekan **Windows + Shift + S** → pilih seluruh area dashboard
3. Paste di **Paint** atau **Snipping Tool**
4. Simpan sebagai:
   ```
   C:\Users\ADVAN\AnalytixProjects\ManufacturingDefectAnalytics\images\dashboard.png
   ```

---

## ✅ Checklist Final Deliverables

- [x] `data/manufacturing_clean.csv` ✅ (3.240 baris, 19 kolom — sudah ada volume_segment & label)
- [x] `sql/manufacturing.db` ✅ (sudah ada)
- [x] `data/q1_result.csv` ✅ (dengan defectstatus_label)
- [x] `data/q2_result.csv` ✅ (dengan sort_order Low→Medium→High)
- [x] `data/q3_result.csv` ✅ (Top 10 Downtime — baru!)
- [x] `data/q4_result.csv` ✅ (dengan defectstatus_label)
- [x] `powerbi/m_queries/*.m` ✅ (4 file M Query siap pakai)
- [x] `powerbi/dax_measures.md` ✅ (10 DAX measures dengan formula)
- [x] `powerbi/setup_powerbi.py` ✅ (script otomatis)
- [x] `images/dashboard_mockup.png` ✅ (referensi visual)
- [ ] 4 KPI Cards di Power BI ← **manual di Power BI Desktop**
- [ ] Bar Chart 1 — Defect Rate & Quality Score by Status ← **manual**
- [ ] Bar Chart 2 — Avg Defect Rate by Volume Segment ← **manual**
- [ ] Bar Chart 3 — Worker Productivity & Energy Efficiency ← **manual**
- [ ] Scatter Chart — Downtime % vs Defect Rate ← **manual**
- [ ] Table — Top 10 Downtime ← **manual**
- [ ] 2 Slicer (Defect Status & Volume Segment) ← **manual**
- [ ] `powerbi/ManufacturingDashboard.pbix` ← **manual**
- [ ] `images/dashboard.png` ← **setelah PBIX selesai**
