# Simulasi Interview — Manufacturing Engineering Data Analyst Intern
## Philips Industry Batam

> **Format:** Tanya-Jawab simulasi interview HRD + User (hiring manager teknis)
> **Posisi:** Manufacturing Engineering – Data Analyst Intern
> **Konteks:** Kandidat membahas project *Manufacturing Defect Analytics Dashboard*

---

## SESI 1 — HR / General Interview

---

**Q1: Ceritakan sedikit tentang diri kamu dan kenapa kamu tertarik dengan posisi ini.**

> 💬 *Jawaban:*
>
> "Saya mahasiswa [jurusan] di [universitas], dengan ketertarikan kuat di bidang data analytics khususnya di konteks manufaktur. Saya tertarik dengan posisi ini di Philips Industry Batam karena Philips dikenal memiliki standar kualitas produksi yang sangat tinggi, dan saya ingin belajar langsung bagaimana data digunakan untuk mengambil keputusan operasional di industri nyata.
>
> Saya sudah membangun project end-to-end manufacturing analytics — mulai dari data cleaning dengan Python, SQL analysis di SQLite, sampai visualisasi di Power BI — dan saya ingin mengaplikasikan pendekatan itu ke tantangan nyata yang ada di lini produksi Philips."

---

**Q2: Kenapa manufacturing? Bukannya data analyst bisa kerja di industri lain?**

> 💬 *Jawaban:*
>
> "Betul, tapi manufacturing punya karakteristik unik — data-nya real-time, berdampak langsung ke kualitas produk dan efisiensi biaya, dan setiap insight yang salah bisa berarti reject rate naik atau mesin berhenti. Saya justru tertantang dengan itu. Di project saya, misalnya, saya harus menjawab pertanyaan: *apakah downtime tinggi selalu berarti defect tinggi?* Ternyata tidak selalu — record dengan maintenance 21 jam punya defect rate lebih rendah meski downtime-nya ~5%. Itu jenis insight yang hanya bermakna di konteks manufaktur."

---

**Q3: Apa kelebihan kamu dibanding kandidat lain?**

> 💬 *Jawaban:*
>
> "Yang membedakan saya adalah saya tidak hanya bisa pakai tools — saya bisa membangun pipeline analisis dari nol. Di project manufacturing saya, saya mengerjakan semua layer: Python untuk cleaning data, SQLite untuk SQL analysis, dan Power BI untuk dashboard. Saya juga terbiasa mendokumentasikan pekerjaan dengan baik — semua langkah ada di README dan implementation plan — karena saya paham bahwa di industri, pekerjaan yang tidak terdokumentasi tidak bisa di-maintain oleh orang lain."

---

## SESI 2 — Technical Interview (Hiring Manager / Engineer)

---

**Q4: Ceritakan project data analytics yang pernah kamu kerjakan.**

> 💬 *Jawaban:*
>
> "Saya baru selesai membangun *Manufacturing Defect Analytics Dashboard* — sebuah pipeline analisis end-to-end berbasis dataset manufaktur publik dari Kaggle yang berisi 3.240 record produksi dengan 17 fitur.
>
> Pipeline-nya terdiri dari tiga layer:
> 1. **Python** — data cleaning: cek missing values, drop duplikat, standardisasi nama kolom, lalu simpan ke CSV bersih
> 2. **SQLite** — SQL analysis: saya menulis 4 query untuk menganalisis defect rate berdasarkan defect status, segmentasi volume produksi, top downtime, dan hubungan worker productivity dengan energy efficiency
> 3. **Power BI** — dashboard interaktif: 4 KPI card, 3 bar chart, scatter chart Downtime vs Defect Rate, dan 2 slicer filter
>
> Dari analisis itu saya mendapat insight konkret — misalnya, batch produksi volume rendah (<322 unit) punya defect rate tertinggi, yaitu 2.82%."

---

**Q5: Dari project itu, apa insight paling penting yang kamu temukan?**

> 💬 *Jawaban:*
>
> "Ada tiga insight yang menurut saya paling actionable:
>
> **Pertama**, DefectStatus 1 (high defect) mendominasi **84% dari total 3.240 record** — artinya kondisi high defect bukan pengecualian, ini kondisi normal di dataset. Avg defect rate-nya 2.89% vs 2.01% untuk low defect.
>
> **Kedua**, segmen produksi volume rendah (<322 unit) punya defect rate **2.82%** — tertinggi dibanding medium dan high volume. Ini mengindikasikan bahwa batch kecil tidak seefisien batch besar karena setup overhead-nya relatif lebih besar.
>
> **Ketiga** dan yang paling menarik: downtime tinggi tidak otomatis berarti defect tinggi. Record dengan maintenance hours 21 jam hanya punya defect rate 2.24% meski downtime-nya ~5%. Ini membuktikan bahwa *preventive maintenance yang intensif* justru bisa menekan defect.
>
> Rekomendasinya: perketat quality control di batch produksi <322 unit, dan alokasikan minimal 15–20 jam maintenance untuk lini dengan downtime >4%."

---

**Q6: Kenapa kamu pakai SQLite, bukan langsung analisis di Pandas saja?**

> 💬 *Jawaban:*
>
> "Pertanyaan bagus. Secara teknis, analisis di Pandas memang bisa menghasilkan output yang sama. Tapi saya sengaja memisahkan layer SQL karena dua alasan:
>
> Pertama, di lingkungan industri nyata, data analyst sering harus berkolaborasi dengan engineer atau sistem yang sudah punya database relasional — SQL adalah *lingua franca*-nya. Dengan menyimpan ke SQLite dan menulis query terpisah, saya mendokumentasikan *business logic* analisis dengan cara yang lebih mudah dibaca dan diaudit.
>
> Kedua, query SQL lebih mudah di-maintain. Kalau bulan depan threshold volume segment berubah dari 322 ke 400, saya cukup ubah satu baris di query — tidak perlu masuk ke kode Python."

---

**Q7: Bagaimana kamu menentukan threshold segmentasi Low/Medium/High untuk production volume?**

> 💬 *Jawaban:*
>
> "Saya menggunakan hasil `describe()` dari Pandas — tepatnya nilai **Q1 (25th percentile)** sebagai batas Low dan **Q3 (75th percentile)** sebagai batas High. Hasilnya:
> - Low: < 322 unit (806 record)
> - Medium: 322–775 unit (1.624 record)
> - High: > 775 unit (810 record)
>
> Pendekatan ini membuat segmentasi **proporsional secara statistik** — bukan angka asal tebak. Distribusi record-nya juga cukup seimbang: ~25%, ~50%, ~25%, yang mencerminkan distribusi kuartil dengan baik."

---

**Q8: Kalau dataset ini punya data time-series (ada kolom tanggal), apa yang akan kamu tambah di analisis?**

> 💬 *Jawaban:*
>
> "Kalau ada kolom tanggal, saya akan menambahkan beberapa analisis:
> 1. **Trend defect rate per minggu/bulan** — untuk melihat apakah ada pola seasonal atau degradasi lini produksi seiring waktu
> 2. **Moving average defect rate** — untuk smoothing dan deteksi anomali lebih akurat
> 3. **Korelasi maintenance schedule dengan defect spike** — apakah defect naik sebelum jadwal maintenance?
> 4. Di Power BI, saya akan tambahkan **Line Chart** dengan drill-down dari bulan ke minggu ke hari
>
> Dataset ini memang sintetis dan tidak punya tanggal, tapi strukturnya sudah saya siapkan — di `cleaning.py` sudah ada handler untuk kolom tanggal kalau nanti ada dataset baru."

---

**Q9: Di Philips, kamu mungkin akan bekerja dengan data sensor mesin real-time. Apa tantangannya dibanding dataset Kaggle yang kamu pakai?**

> 💬 *Jawaban:*
>
> "Setidaknya ada tiga tantangan utama:
>
> **Data volume dan velocity** — data sensor bisa masuk ribuan record per menit, jadi saya tidak bisa lagi pakai pendekatan batch processing sederhana. Perlu pipeline streaming atau minimal scheduled ingestion yang efisien.
>
> **Kualitas data lebih buruk** — sensor bisa mati, drift, atau outlier karena kondisi fisik. Di dataset Kaggle saya tidak ada missing values sama sekali, tapi di data real data jarang sekali sebersih itu. Saya perlu robust handling untuk outlier dan imputasi.
>
> **Konteks domain** — di Kaggle saya harus *menerka* apa arti nilai tertentu. Di Philips, saya perlu berkolaborasi dengan process engineer untuk memahami apa artinya downtime 4.99% di mesin tertentu — apakah normal atau alarm. Itu bagian yang paling saya ingin pelajari di sini."

---

**Q10: Apa yang belum sempurna dari project kamu ini dan apa yang akan kamu perbaiki?**

> 💬 *Jawaban:*
>
> "Saya cukup jujur soal ini. Ada beberapa hal:
>
> **Pertama**, saya belum melakukan analisis korelasi antar variabel secara statistik — misalnya apakah `SupplierQuality` berkorelasi signifikan dengan `DefectRate`? Ini bisa dijawab dengan heatmap korelasi di Python atau scatter matrix.
>
> **Kedua**, segmentasi volume saya masih sederhana — hanya 3 kategori berdasarkan kuartil. Idealnya saya juga eksplorasi clustering (K-Means misalnya) untuk melihat apakah ada segmen alami yang lebih informatif dari data.
>
> **Ketiga**, dashboard saya belum ada alerting — di lingkungan produksi nyata, idealnya ada threshold visual (conditional formatting) yang langsung highlight kalau defect rate melewati 3.5% misalnya.
>
> Saya sudah catat ini sebagai improvement backlog, dan saya berniat mengerjakan versi 2 setelah internship ini."

---

## SESI 3 — Behavioral / Culture Fit

---

**Q11: Ceritakan situasi di mana kamu menemukan masalah teknis yang tidak kamu ekspektasikan. Bagaimana kamu mengatasinya?**

> 💬 *Jawaban:*
>
> "Di project ini, saya mengalami itu saat mencoba menjalankan Python di WSL. Pip tidak bisa digunakan langsung karena sistem Ubuntu di WSL menggunakan *externally managed environment* — Python tidak mengizinkan instalasi paket sistem-wide untuk mencegah konflik.
>
> Saya bisa saja panik atau langsung uninstall-reinstall Python. Tapi saya baca error message-nya dengan tenang, dan ternyata ada flag `--break-system-packages` yang bisa digunakan secara sadar dengan memahami risikonya. Saya pilih opsi itu karena ini environment development pribadi, bukan server produksi.
>
> Pelajarannya: selalu baca error message sampai habis sebelum bertindak — solusinya sering sudah ada di sana."

---

**Q12: Bagaimana kamu bekerja jika diberi tugas tapi requirement-nya tidak jelas?**

> 💬 *Jawaban:*
>
> "Saya cenderung langsung klarifikasi di awal — lebih baik tanya sekarang daripada salah arah 2 jam kemudian. Tapi kalau tidak bisa langsung tanya, saya akan dokumentasikan asumsi saya secara eksplisit.
>
> Di project ini misalnya, dataset tidak punya kolom Machine_ID atau Shift yang awalnya saya rencanakan. Daripada menunggu 'dataset yang sempurna', saya langsung revisi scope analisis — ganti dari 'by Machine/Shift' ke 'by DefectStatus dan Volume Segment' — dan saya dokumentasikan perubahan itu di `IMPLEMENTATION.md` agar tidak ada kebingungan di kemudian hari."

---

**Q13: Apa yang ingin kamu pelajari selama internship di Philips?**

> 💬 *Jawaban:*
>
> "Tiga hal utama:
>
> **Pertama**, bagaimana data analytics diintegrasikan ke dalam proses pengambilan keputusan nyata di lini produksi — bukan hanya membuat dashboard, tapi memahami *siapa* yang menggunakannya dan *keputusan apa* yang dipengaruhinya.
>
> **Kedua**, standar kualitas data di industri manufaktur berstandar global seperti Philips — bagaimana data dikumpulkan, divalidasi, dan di-govern agar bisa dipercaya.
>
> **Ketiga**, saya ingin belajar dari engineer berpengalaman di sini tentang konteks domain — karena analisis data yang baik harus dibaca bersama pemahaman proses produksi, bukan hanya angka di layar."

---

## Tips Tambahan Sebelum Interview

| Situasi | Tips |
|---|---|
| Ditanya tools yang belum dikuasai | Jujur, tapi tunjukkan **pola belajar cepat** kamu dengan contoh konkret |
| Ditanya soal Philips secara spesifik | Riset produk utama Philips Batam (health tech / lighting), sebutkan relevansinya dengan project kamu |
| Ditanya ekspektasi gaji | Untuk intern, cukup sebut "Saya fleksibel dan lebih fokus pada pengalaman belajar, namun saya terbuka mendiskusikan standar yang berlaku di perusahaan" |
| Ada pertanyaan yang tidak tahu jawabannya | Katakan: *"Saya belum pernah menghadapi kasus itu, tapi pendekatan saya adalah..."* — lalu jelaskan logika berpikirmu |
| Akhir interview | Tanya balik: *"Tantangan data terbesar yang tim ini hadapi saat ini seperti apa?"* — ini menunjukkan rasa ingin tahu dan profesionalisme |

---

> ✅ **Kunci utama:** Setiap jawaban teknis harus didukung **angka konkret** dari project (2.89%, 84%, 3.240 record, dll.) — bukan pernyataan umum. Angka = kredibilitas.
