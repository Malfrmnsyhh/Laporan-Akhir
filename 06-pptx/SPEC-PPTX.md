# SPEC-PPTX: Standar Desain Minimalis Presentasi Sidang MSDC Enterprise ERP

**Pemilik Presentasi:** Muhammad Akmal Firmansyah (NPM `24081010291`)  
**Institusi:** Program Studi Informatika, Fakultas Ilmu Komputer, UPN "Veteran" Jawa Timur  
**Mitra Industri:** PT Jawa Pos Media Televisi (JTV) — Graha Pena Surabaya (`No. PKS: 015/UN63.7/PKS/2024`)  
**Pembimbing:** Ardhon Rakhmadi, S.Tr.T., M.Kom. (Dosen Pembimbing) & M. Triman Prasodjo, S.T. (Pembimbing Lapangan JTV)  
**Acuan Visual Tunggal:** Gaya korporat-akademik minimalis pada `laporan_akhir/06-pptx/template.pptx` (terdokumentasi lengkap di [`TEMPLATE-ANALYSIS.md`](TEMPLATE-ANALYSIS.md))  
**Skill Acuan:** `.agent/skills/pptx-deck-creation` & `.agent/skills/python-pptx-generator`

---

## 1. Filosofi Visual & Aturan Anti-Ornamen

Dek presentasi sidang ini menerapkan pendekatan **minimalis, bersih, dan korporat-akademik**:
1. **Tanpa Ornamen Berat:** Dilarang memasang bentuk setengah lingkaran raksasa, kubah melengkung, atau blok dekoratif yang memakan ruang kanvas dan mengganggu keterbacaan tangkapan layar.
2. **Hierarki Bersih & Konsisten:**
   - **Cover (Slide 01) & Penutup (Slide 13):** Latar Navy korporat `#002655` dengan aksen garis oranye `#FF6C00` dan pembagi tipis `#1E3A8A`.
   - **Slide Konten (Slide 02–12):** Latar terang bergantian `#FFFFFF` dan `#F8FAFC` dengan kartu membulat lembut tanpa *outline* berat, *kicker* kapital kecil beraksen garis oranye di kiri atas, serta nomor slide halus di kanan atas.
3. **Kejujuran Sumber & Batas Klaim:**
   - Seluruh angka (5 klaster, 18 sub-menu, 12 tabel inti `dc_*`, 11 *suite* *PHPUnit*, 170 skenario, 1.149 *assertions*, *Laravel 12*, *React 18*, *TypeScript 5.6*, 8/8 UAT *staging*, 6 MK paket `MG220`) terverifikasi dari `01-laporan-magang/` dan `02-laporan-pkl/`.
   - Integrasi 4 modul mitra (*CorePlatform*, *CRM & Sales*, *Finance & Accounting*, *HR & Service Support*) wajib diberi label jelas sebagai **titik integrasi lintas tim**.
   - **Zero Data Leak:** 0 kemunculan identitas maupun ruang lingkup rekan tim dari berkas template referensi.

---

## 2. Geometri Kanvas Terkunci (`13.333 × 7.500 in`)

| Parameter Geometri | Nilai Terkunci | Keterangan |
| :--- | :--- | :--- |
| **Dimensi Slide** | **`13.333 × 7.500 in`** (`16:9`) | Standar proyektor ruang sidang |
| **Margin Kiri / Kanan** | **`0.667 in`** (`0.750 in` pada Cover & Penutup) | Area kerja bersih selebar `12.000 in` |
| **Zona Header Slide Konten** | `y = 0.48` s.d. `1.28 in` | Aksen oranye `0.292 × 0.042 in`, *kicker* `10.5 pt`, judul `24–25.5 pt` Navy `#002655`, nomor halaman kanan atas `10 pt` |
| **Zona Konten Utama** | `y = 1.40` s.d. `7.20 in` | Tinggi bersih `5.80 in`; tangkapan layar besar berbingkai `#CBD5E1` (`1 pt`) + *caption* `9.5 pt` |
| **Jarak Minimum Antar-Objek** | `>= 0.18 in` | Menjaga *whitespace* lega (25–35%) dan mencegah tabrakan teks |

---

## 3. Token Warna & Tipografi Terkunci

### 3.1. Palet Korporat Minimalis (JTV / MSDC)
- **Primer Gelap:** Navy `#002655`, Navy Kartu Penutup `#0A366C`, Garis Pembagi `#1E3A8A`.
- **Aksen:** JTV Orange `#FF6C00`, Aksen Cyan `#0891B2`.
- **Permukaan Terang:** Pure White `#FFFFFF`, Slate 50 `#F8FAFC`, Soft Blue `#F0F4F8`, Warm Tint `#FFF7ED` (judul `#9A3412`).
- **Teks & Bingkai:** Ink `#0F172A`, Body `#334155`, Muted/Caption `#475569`, Border `#CBD5E1` / `#E2E8F0`.
- **Semantik Status:** Normal/Pass `#ECFDF5`/`#065F46`, Warning `#FFFBEB`/`#92400E`, Critical `#FEF2F2`/`#991B1B`.

### 3.2. Font Aman Proyektor Windows
- **Judul, Kicker, Kartu, & Isi:** `Segoe UI` (Bold / Semibold / Regular) — 100% terpasang lokal di Windows.
- **Angka KPI Besar:** `Bahnschrift` Bold (`28–30 pt`).
- **Kode, NPM, Endpoint, & Status HTTP:** `Consolas` (`10–12 pt`).
- **Batas Bawah Font Mutlak:** `>= 9.5 pt` (hanya untuk *caption* gambar); teks isi `12.5–13.5 pt`; judul kartu `15–17 pt`; judul slide `24–25.5 pt`.

---

## 4. Pipeline Build & QA Visual (`build.ps1`)

1. `python generate_pptx.py --output Presentasi-Sidang-MSDC-Akmal.pptx` — membangun PPTX *native editable* dari *blank layout* lengkap dengan *alt text*, rasio aspek gambar terjaga via `Pillow` (`add_picture_fit`), dan *speaker notes* per slide.
2. Ekspor PDF via Microsoft PowerPoint COM (tanpa menutup jendela PowerPoint pengguna yang sedang terbuka; fallback LibreOffice).
3. Render `preview/slide-01.png` s.d. `slide-NN.png` (180 DPI, `2400×1350 px`) via `pymupdf`.
4. Inspeksi visual langsung seluruh PNG + pemeriksaan otomatis 0 kebocoran data rekan tim sebelum lanjut ke gelombang berikutnya.
