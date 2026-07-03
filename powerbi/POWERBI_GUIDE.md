# Power BI Dashboard — Panduan Langkah demi Langkah
## Manufacturing Defect Analytics

---

## Prasyarat
- Power BI Desktop sudah terinstal (gratis di [powerbi.microsoft.com](https://powerbi.microsoft.com))
- File tersedia:
  - `data/manufacturing_clean.csv`
  - `sql/manufacturing.db`

---

## BAGIAN 1 — Ekspor Query Results ke CSV (via WSL)

> Power BI tidak punya konektor SQLite native, jadi ekspor dulu hasil query ke CSV.

Jalankan perintah berikut di terminal Windows (biarkan WSL yang menjalankan):

```
wsl python3 -c "
import sqlite3, pandas as pd
conn = sqlite3.connect('sql/manufacturing.db')

pd.read_sql('''SELECT defectstatus,
  ROUND(AVG(defectrate),4) AS avg_defect_rate,
  ROUND(AVG(qualityscore),4) AS avg_quality_score,
  COUNT(*) AS jumlah_record
FROM production GROUP BY defectstatus''', conn).to_csv('data/q1_result.csv', index=False)

pd.read_sql('''SELECT
  CASE WHEN productionvolume < 322 THEN 'Low'
       WHEN productionvolume BETWEEN 322 AND 775 THEN 'Medium'
       ELSE 'High' END AS volume_segment,
  ROUND(AVG(defectrate),4) AS avg_defect_rate,
  COUNT(*) AS jumlah_record
FROM production GROUP BY volume_segment''', conn).to_csv('data/q2_result.csv', index=False)

pd.read_sql('''SELECT defectstatus,
  ROUND(AVG(workerproductivity),4) AS avg_worker_productivity,
  ROUND(AVG(energyefficiency),4) AS avg_energy_efficiency,
  ROUND(AVG(safetyincidents),4) AS avg_safety_incidents
FROM production GROUP BY defectstatus''', conn).to_csv('data/q4_result.csv', index=False)

conn.close()
print('DONE — 3 file CSV berhasil dibuat')
"
```

Hasilnya: 3 file baru di folder `data/`:
- `q1_result.csv` — Defect Rate & Quality Score by Status
- `q2_result.csv` — Defect Rate by Volume Segment
- `q4_result.csv` — Worker Productivity & Energy Efficiency by Status

---

## BAGIAN 2 — Import Data ke Power BI

### Step 2.1 — Buka Power BI Desktop

Buka **Power BI Desktop** → pilih **Blank Report**

---

### Step 2.2 — Import `manufacturing_clean.csv`

1. Klik **Home → Get Data → Text/CSV**
2. Browse ke folder project → pilih `data/manufacturing_clean.csv`
3. Klik **Open** → pratinjau muncul → klik **Load**

✅ Tabel `manufacturing_clean` muncul di panel **Fields** (sisi kanan)

---

### Step 2.3 — Import 3 File Query Result

Ulangi langkah yang sama untuk:

| File | Nama Tabel di Power BI |
|---|---|
| `data/q1_result.csv` | `q1_result` |
| `data/q2_result.csv` | `q2_result` |
| `data/q4_result.csv` | `q4_result` |

> Klik **Home → Get Data → Text/CSV** untuk setiap file

---

## BAGIAN 3 — Transformasi di Power Query

### Step 3.1 — Buka Power Query Editor

Klik **Home → Transform Data**

---

### Step 3.2 — Buat Kolom `volume_segment` (di tabel `manufacturing_clean`)

1. Di panel **Queries** (kiri), klik tabel `manufacturing_clean`
2. Klik **Add Column → Custom Column**
3. **New column name:** `volume_segment`
4. **Custom column formula:**
   ```
   = if [productionvolume] < 322 then "Low"
     else if [productionvolume] <= 775 then "Medium"
     else "High"
   ```
5. Klik **OK**
6. Kolom `volume_segment` muncul di ujung kanan tabel

---

### Step 3.3 — Ubah Tipe `defectstatus` → Text

1. Masih di tabel `manufacturing_clean`
2. Klik kolom `defectstatus`
3. Klik **Data Type** (pojok kiri atas Power Query) → pilih **Text**
4. Konfirmasi → **Replace Current**

> Tujuan: agar slicer menampilkan "0" dan "1" sebagai kategori (bukan dijumlahkan)

---

### Step 3.4 — Apply & Tutup

Klik **Home → Close & Apply** → tunggu data ter-load

---

## BAGIAN 4 — Membuat Visualisasi

> Pastikan di tab **Report View** (ikon grafik di panel kiri Power BI)

---

### Step 4.1 — KPI Card: Total Records

1. Klik area canvas yang kosong
2. Di panel **Visualizations**, klik ikon **Card** (kotak dengan angka besar)
3. Di panel **Fields**, dari tabel `manufacturing_clean`, drag kolom `productionvolume` ke field **Fields** (di Visualizations)
4. Klik dropdown agregasi → pilih **Count**
5. Format (ikon kuas 🖌️):
   - **Category label → Text:** `Total Records`
   - **Callout value → Font size:** 28

---

### Step 4.2 — KPI Card: Avg Defect Rate

1. Klik canvas kosong
2. Pilih visual **Card**
3. Drag `defectrate` → agregasi = **Average**
4. Format → Category label: `Avg Defect Rate`
5. **Callout value → Decimal places:** 2, **Display units:** None

---

### Step 4.3 — KPI Card: Avg Quality Score

1. Klik canvas kosong → visual **Card**
2. Drag `qualityscore` → agregasi = **Average**
3. Label: `Avg Quality Score`, Decimal: 2

---

### Step 4.4 — KPI Card: Avg Downtime %

1. Klik canvas kosong → visual **Card**
2. Drag `downtimepercentage` → agregasi = **Average**
3. Label: `Avg Downtime %`, Decimal: 2

> 📐 Susun 4 card berjajar di baris paling atas canvas

---

### Step 4.5 — Bar Chart 1: Defect Rate & Quality Score by Defect Status

**Sumber:** tabel `q1_result`

1. Klik canvas kosong
2. Pilih visual **Clustered Column Chart** (ikon bar vertikal)
3. Atur field:
   - **X-axis:** drag `defectstatus` (dari `q1_result`)
   - **Y-axis:** drag `avg_defect_rate` **dan** `avg_quality_score` (keduanya sekaligus)
4. Format:
   - **Title:** `Defect Rate & Quality Score by Defect Status`
   - **Data labels:** On
   - Warna `avg_defect_rate`: `#E63946` (merah), `avg_quality_score`: `#2A9D8F` (teal)

---

### Step 4.6 — Bar Chart 2: Avg Defect Rate by Volume Segment

**Sumber:** tabel `q2_result`

1. Klik canvas kosong
2. Pilih visual **Clustered Column Chart**
3. Atur field:
   - **X-axis:** `volume_segment` (dari `q2_result`)
   - **Y-axis:** `avg_defect_rate`
4. Sort urut Low → Medium → High:
   - Klik `...` di pojok kanan atas visual → **Sort axis → volume_segment → Sort ascending**
5. Format:
   - **Title:** `Avg Defect Rate by Volume Segment`
   - **Data labels:** On

---

### Step 4.7 — Scatter Chart: Downtime % vs Defect Rate

**Sumber:** tabel `manufacturing_clean`

1. Klik canvas kosong
2. Pilih visual **Scatter Chart**
3. Atur field:
   - **X-axis:** `downtimepercentage` (Sum → ganti ke **Average** atau biarkan per-row)
   - **Y-axis:** `defectrate`
   - **Values:** `defectstatus` (untuk membedakan warna)
   - **Legend:** `defectstatus`
4. Format:
   - **Title:** `Downtime % vs Defect Rate`
   - **Legend position:** Bottom

> 💡 Tambahkan `productionvolume` ke field **Size** untuk tampilan bubble chart

---

### Step 4.8 — Bar Chart 3: Worker Productivity & Energy Efficiency by Defect Status

**Sumber:** tabel `q4_result`

1. Klik canvas kosong
2. Pilih visual **Clustered Bar Chart** (bar horizontal)
3. Atur field:
   - **Y-axis:** `defectstatus` (dari `q4_result`)
   - **X-axis:** drag `avg_worker_productivity` **dan** `avg_energy_efficiency`
4. Format:
   - **Title:** `Worker Productivity & Energy Efficiency by Defect Status`
   - **Data labels:** On

---

### Step 4.9 — Slicer: Defect Status

1. Klik canvas kosong
2. Pilih visual **Slicer**
3. Drag `defectstatus` (dari `manufacturing_clean`) ke field **Field**
4. Format:
   - **Slicer settings → Style:** Tile
   - **Title:** `Filter: Defect Status`

---

### Step 4.10 — Slicer: Volume Segment

1. Klik canvas kosong
2. Pilih visual **Slicer**
3. Drag `volume_segment` (dari `manufacturing_clean`) ke field **Field**
4. Format:
   - **Slicer settings → Style:** Tile
   - **Title:** `Filter: Volume Segment`

---

## BAGIAN 5 — Tata Letak Canvas

Susun visual mengikuti layout berikut:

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
├──────────┴────────────────────┴───────────┤
│       Bar Chart 3                         │
│       (Worker Productivity & Energy)      │
└───────────────────────────────────────────┘
```

### Tips Tampilan Premium

| Elemen | Pengaturan |
|---|---|
| Canvas background | Format → Canvas background → `#1A1A2E` (navy gelap) |
| Warna defect tinggi | `#E63946` (merah) |
| Warna defect rendah | `#2A9D8F` (teal) |
| Font semua judul | Segoe UI Semibold, ukuran 11 |
| Visual background | Warna putih transparan 10–20% |
| Tambah border visual | Format → Border → On |

---

## BAGIAN 6 — Simpan File

1. Klik **File → Save As**
2. Navigate ke folder:
   ```
   C:\Users\ADVAN\AnalytixProjects\ManufacturingDefectAnalytics\powerbi\
   ```
3. Nama file: `ManufacturingDashboard`
4. Klik **Save** → tersimpan sebagai `ManufacturingDashboard.pbix`

---

## BAGIAN 7 — Screenshot Dashboard

1. Pastikan slicer di-reset (tidak ada filter aktif)
2. Tekan **Windows + Shift + S** → pilih seluruh area dashboard
3. Paste di **Paint** atau **Snipping Tool**
4. Simpan sebagai:
   ```
   C:\Users\ADVAN\AnalytixProjects\ManufacturingDefectAnalytics\images\dashboard.png
   ```

---

## ✅ Checklist Final Deliverables

- [ ] `data/manufacturing_clean.csv` ✅ (sudah ada)
- [ ] `sql/manufacturing.db` ✅ (sudah ada)
- [ ] `data/q1_result.csv`, `q2_result.csv`, `q4_result.csv`
- [ ] 4 KPI Cards di Power BI
- [ ] Bar Chart 1 — Defect Rate & Quality Score by Status
- [ ] Bar Chart 2 — Avg Defect Rate by Volume Segment
- [ ] Bar Chart 3 — Worker Productivity & Energy Efficiency by Status
- [ ] Scatter Chart — Downtime % vs Defect Rate
- [ ] 2 Slicer (Defect Status & Volume Segment)
- [ ] `powerbi/ManufacturingDashboard.pbix`
- [ ] `images/dashboard.png`
