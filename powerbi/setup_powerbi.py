"""
Power BI Setup Helper — Manufacturing Defect Analytics
Membuka Power BI Desktop dan mencetak panduan interaktif step-by-step.
"""
import os
import sys
import subprocess
import time

BASE = os.path.dirname(__file__)
PROJECT_ROOT = os.path.abspath(os.path.join(BASE, ".."))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
POWERBI_DIR = os.path.join(PROJECT_ROOT, "powerbi")
PBIX_TARGET = os.path.join(POWERBI_DIR, "ManufacturingDashboard.pbix")

PBI_PATHS = [
    r"C:\Program Files\Microsoft Power BI Desktop\bin\PBIDesktop.exe",
    r"C:\Program Files (x86)\Microsoft Power BI Desktop\bin\PBIDesktop.exe",
    os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WindowsApps\PBIDesktop.exe"),
]

COLORS = {
    "header": "\033[95m",
    "blue":   "\033[94m",
    "cyan":   "\033[96m",
    "green":  "\033[92m",
    "yellow": "\033[93m",
    "red":    "\033[91m",
    "bold":   "\033[1m",
    "end":    "\033[0m",
}

def c(color, text):
    return f"{COLORS.get(color,'')}{text}{COLORS['end']}"

def hr():
    print(c("blue", "─" * 60))

def header(title):
    hr()
    print(c("bold", f"  {title}"))
    hr()

def check_csv_files():
    """Verifikasi semua CSV sudah tersedia."""
    files = [
        ("manufacturing_clean.csv", "Data utama (3.240 baris, 19 kolom)"),
        ("q1_result.csv",           "Defect Rate & Quality Score by Status"),
        ("q2_result.csv",           "Avg Defect Rate by Volume Segment"),
        ("q3_result.csv",           "Top 10 Downtime Tertinggi"),
        ("q4_result.csv",           "Worker Productivity & Energy Efficiency"),
    ]
    header("STEP 0 — Verifikasi Data CSV")
    all_ok = True
    for fname, desc in files:
        fpath = os.path.join(DATA_DIR, fname)
        if os.path.exists(fpath):
            size_kb = os.path.getsize(fpath) / 1024
            print(f"  {c('green', '✓')} {fname:<30} {size_kb:>8.1f} KB  — {desc}")
        else:
            print(f"  {c('red', '✗')} {fname:<30} {'TIDAK ADA':>8}  ← Jalankan export_for_powerbi.py dulu!")
            all_ok = False
    print()
    return all_ok

def find_powerbi():
    """Cari Power BI Desktop di path umum."""
    for path in PBI_PATHS:
        if os.path.exists(path):
            return path
    return None

def open_powerbi(pbi_path):
    """Buka Power BI Desktop."""
    header("STEP 1 — Membuka Power BI Desktop")
    print(f"  Path: {c('cyan', pbi_path)}")
    print(f"  {c('yellow', 'Membuka Power BI Desktop...')}")
    subprocess.Popen([pbi_path])
    time.sleep(3)
    print(f"  {c('green', '✓ Power BI Desktop dibuka! Tunggu sampai loading selesai.')}")
    print()

def print_import_guide():
    """Tampilkan panduan import data."""
    header("STEP 2 — Import Data ke Power BI")
    steps = [
        ("Home → Get Data → Text/CSV", "Pilih: data/manufacturing_clean.csv → Load"),
        ("Home → Get Data → Text/CSV", "Pilih: data/q1_result.csv → Load"),
        ("Home → Get Data → Text/CSV", "Pilih: data/q2_result.csv → Load"),
        ("Home → Get Data → Text/CSV", "Pilih: data/q3_result.csv → Load"),
        ("Home → Get Data → Text/CSV", "Pilih: data/q4_result.csv → Load"),
    ]
    for i, (action, detail) in enumerate(steps, 1):
        print(f"  {c('yellow', str(i)+'.')} {c('bold', action)}")
        print(f"     └─ {detail}")
    print()
    print(f"  {c('cyan', '💡 Tips:')} Gunakan M Query dari:")
    print(f"     {c('cyan', POWERBI_DIR + chr(92) + 'm_queries'+chr(92))}")
    print(f"     (Advanced Editor → paste isi file .m)")
    print()

def print_mquery_guide():
    """Panduan menggunakan M Query."""
    header("STEP 3 — Gunakan M Query (Opsional, Lebih Cepat)")
    print("  Untuk setiap tabel yang di-import:")
    print(f"  1. {c('bold', 'Home → Transform Data')} (buka Power Query Editor)")
    print(f"  2. Pilih tabel di panel Queries (kiri)")
    print(f"  3. {c('bold', 'Home → Advanced Editor')}")
    print(f"  4. Hapus semua isi → paste isi file .m yang sesuai:")
    print()
    m_files = [
        ("manufacturing_clean",  "manufacturing_clean.m"),
        ("q1_result",            "q1_result.m"),
        ("q2_result",            "q2_result.m"),
        ("q3_result",            "q3_result.m"),
        ("q4_result",            "q4_result.m"),
    ]
    for tbl, fname in m_files:
        fpath = os.path.join(POWERBI_DIR, "m_queries", fname)
        print(f"     {c('green', '•')} Tabel {c('bold', tbl):<30} → {fname}")
    print()
    print(f"  5. Klik {c('bold', 'Close & Apply')}")
    print()

def print_dax_guide():
    """Panduan DAX measures."""
    header("STEP 4 — Tambahkan DAX Measures")
    dax_path = os.path.join(POWERBI_DIR, "dax_measures.md")
    print(f"  File referensi: {c('cyan', dax_path)}")
    print()
    measures = [
        ("Total Records",      "COUNTROWS('manufacturing_clean')"),
        ("Avg Defect Rate",    "ROUND(AVERAGE([defectrate]), 2)"),
        ("Avg Quality Score",  "ROUND(AVERAGE([qualityscore]), 2)"),
        ("Avg Downtime %",     "ROUND(AVERAGE([downtimepercentage]), 2)"),
        ("% High Defect",      "DIVIDE(CALCULATE(COUNTROWS,...), COUNTROWS) * 100"),
    ]
    for name, formula in measures:
        print(f"  {c('yellow', '▸')} {c('bold', name)}")
        print(f"    {c('cyan', formula)}")
    print()
    print(f"  {c('green', 'Lihat dax_measures.md untuk formula lengkap')} ↑")
    print()

def print_visual_guide():
    """Panduan membuat visual."""
    header("STEP 5 — Buat Visualisasi")
    visuals = [
        ("Card ×4",           "Total Records, Avg Defect Rate, Avg Quality Score, Avg Downtime %"),
        ("Clustered Column",  "Defect Rate & Quality Score by Status (sumber: q1_result)"),
        ("Clustered Column",  "Avg Defect Rate by Volume Segment (sumber: q2_result)"),
        ("Clustered Bar",     "Worker Productivity & Energy Efficiency (sumber: q4_result)"),
        ("Scatter Chart",     "Downtime % vs Defect Rate (sumber: manufacturing_clean)"),
        ("Table",             "Top 10 Downtime Tertinggi (sumber: q3_result)"),
        ("Slicer ×2",         "defectstatus_label | volume_segment"),
    ]
    for vtype, desc in visuals:
        print(f"  {c('yellow', '▸')} {c('bold', vtype):<20} — {desc}")
    print()
    print(f"  {c('cyan', '🎨 Warna tema:')}")
    print(f"     Background : #1A1A2E (navy gelap)")
    print(f"     High Defect: #E63946 (merah)")
    print(f"     Low Defect : #2A9D8F (teal)")
    print(f"     Accent     : #F4A261 (oranye)")
    print()

def print_save_guide():
    """Panduan simpan file."""
    header("STEP 6 — Simpan File")
    print(f"  1. File → Save As")
    print(f"  2. Navigate ke: {c('cyan', POWERBI_DIR)}")
    print(f"  3. Nama file  : {c('bold', 'ManufacturingDashboard')}")
    print(f"  4. Save → tersimpan sebagai {c('green', 'ManufacturingDashboard.pbix')}")
    print()
    print(f"  {c('yellow', '📸 Screenshot dashboard:')}")
    print(f"     Windows + Shift + S → simpan ke:")
    print(f"     {c('cyan', os.path.join(PROJECT_ROOT, 'images', 'dashboard.png'))}")
    print()

def main():
    print()
    print(c("bold", c("header", "=" * 60)))
    print(c("bold", c("header", "  🏭 Manufacturing Defect Analytics — Power BI Setup")))
    print(c("bold", c("header", "=" * 60)))
    print()

    # Step 0: Verifikasi CSV
    csv_ok = check_csv_files()
    if not csv_ok:
        print(c("red", "  ⚠  Jalankan dulu:"))
        print(c("cyan", "     python python/export_for_powerbi.py"))
        print()
        sys.exit(1)

    # Step 1: Buka Power BI
    pbi_path = find_powerbi()
    if pbi_path:
        choice = input(c("yellow", "  Buka Power BI Desktop sekarang? [Y/n]: ")).strip().lower()
        if choice != "n":
            open_powerbi(pbi_path)
    else:
        print(c("red", "  ⚠  Power BI Desktop tidak ditemukan!"))
        print(c("cyan", "     Install di: https://powerbi.microsoft.com/desktop/"))
        print()

    # Panduan step by step
    print(c("bold", "\n  Ikuti langkah-langkah berikut di Power BI Desktop:\n"))
    print_import_guide()
    print_mquery_guide()
    print_dax_guide()
    print_visual_guide()
    print_save_guide()

    hr()
    print(c("green", c("bold", "  ✅ Setup selesai! Dashboard siap dibangun.")))
    hr()
    print()

if __name__ == "__main__":
    main()
