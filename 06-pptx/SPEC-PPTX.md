# SPEC-PPTX: Standar Desain & Rekayasa Presentasi Sidang MSDC Enterprise ERP

**Pemilik Presentasi:** Muhammad Akmal Firmansyah (NPM `24081010291`)  
**Institusi:** Program Studi Informatika, Fakultas Ilmu Komputer, UPN "Veteran" Jawa Timur  
**Mitra Industri:** PT Jawa Pos Media Televisi (JTV) — Graha Pena Surabaya (`No. PKS: 015/UN63.7/PKS/2024`)  
**Pembimbing:** Ardhon Rakhmadi, S.Tr.T., M.Kom. (Dosen Pembimbing) & M. Triman Prasodjo, S.T. (Pembimbing Lapangan JTV)  
**Fokus Kontribusi:** Modul *Data Center Operations* (5 Klaster, 18 Sub-menu) & Standardisasi *Design System* UI/UX Figma Global ERP  
**Skill Acuan:** `.agent/skills/pptx-deck-creation` & `.agent/skills/python-pptx-generator`  

---

## 1. Tujuan & Kerangka Naratif Sidang

Dek presentasi ini dirancang untuk sidang evaluasi **Praktik Kerja Lapangan (PKL) Konversi / Magang Industri** di hadapan dosen penguji dan pembimbing. Berbeda dari laporan tertulis, slide berfungsi sebagai **jangkar visual (*visual anchor*)** yang menonjolkan kedalaman rekayasa (*engineering depth*), bukan ringkasan teks penuh.

* **Kerangka Utama:** Kombinasi ***Assertion-Evidence*** (untuk arsitektur sistem, mekanisme *guard*, dan hasil pengujian) dan ***Action-Title*** (judul slide merangkum kesimpulan atau pencapaian teknis utama, bukan label generik seperti *"Bab IV"* atau *"Hasil"*).
* **Prinsip *One Job per Slide*:** Setiap slide hanya mengemban satu pesan utama yang dapat diingat penguji dalam 5 detik.
* **Kejujuran Sumber & Batas Klaim:**
  * Seluruh angka, metrik, dan klaim (misalnya 5 klaster, 18 sub-menu, 12 tabel inti, 11 *suite* *PHPUnit*, 170 skenario uji, 1.149 *assertions*) wajib tertaut ke sumber aktual di `01-laporan-magang/` dan `02-laporan-pkl/`.
  * Modul ekosistem lain (*CorePlatform*, *CRM & Sales*, *Finance & Accounting*, *HR & Service Support*) wajib diberi label eksplisit sebagai **titik integrasi lintas tim**, bukan klaim pengembangan individu.

---

## 2. Geometri Kanvas & Tata Letak (*Layout Policy*)

Seluruh slide dibangun secara *programmatic* dari tata letak kosong (*blank slide layout*) dengan koordinat eksplisit dalam satuan inci agar bebas dari pergeseran *placeholder* bawaan PowerPoint.

| Parameter Geometri | Nilai Terkunci | Keterangan |
| :--- | :--- | :--- |
| **Rasio & Dimensi Slide** | **16:9 Widescreen** (`13.333 × 7.500 in`) | Standar proyektor ruang sidang modern |
| **Margin Aman (*Safe Margin*)** | `0.50 in` (Kiri, Kanan, Atas) | Tidak ada objek konten (`classification: "content"`) keluar dari `x ∈ [0.50, 12.833]` |
| **Zona Header (*Kicker + Action Title*)** | `y = 0.35 in` s.d. `1.20 in` | Kicker kategori modul + garis aksen + judul aksi maksimal 2 baris |
| **Zona Konten Utama (*Content Safe Area*)** | `y = 1.32 in` s.d. `6.75 in` | Tinggi bersih `5.43 in`, lebar bersih `12.333 in` |
| **Rel Footer (*Footer Rail*)** | `y = 6.92 in` s.d. `7.32 in` | Identitas singkat (kiri), sumber data/klaster (tengah), nomor slide (kanan) |
| **Jarak Minimum Antar-Objek (*Minimum Gap*)** | `>= 0.15 in` | Mencegah tabrakan visual antar-kartu, gambar, dan kotak teks |
| **Bantalan Dalam Kartu (*Card Padding*)** | `0.15 – 0.20 in` | Teks di dalam *shape/card* tidak boleh menempel ke tepi kotak |
| **Rasio Ruang Kosong (*Whitespace*)** | `25% – 30%` per slide | Menjaga keterbacaan jarak jauh di layar proyektor |

---

## 3. Identitas Visual & Token Warna Korporat (MSDC Enterprise ERP — PT JTV)

Palet warna diturunkan langsung dari papan *Design System* Figma (`01-laporan-magang/gambar/02-uiux-figma/FIG-02.png`) dan konfigurasi `tailwind.config.js` pada `MSDCFrontend` (Bab 4.3 `01-laporan-magang/chapters/bab4-hasil-dan-pembahasan.md`).

### 3.1. Palet Inti (*Core Brand Tokens*)

| Peran Token | Nama Token | Kode HEX | RGB | Penggunaan di Slide |
| :--- | :--- | :---: | :---: | :--- |
| **Dark Canvas / Primary Navy** | `brand.navy` | `#0A2140` | `(10, 33, 64)` | Latar penuh slide sampul, pembatas seksi (*section divider*), dan penutup |
| **Corporate Blue JTV** | `brand.jtv_blue` | `#002655` | `(0, 38, 85)` | Judul utama pada slide terang, *header* tabel, bilah kiri/atas, kartu sorotan |
| **Accent Gold (MSDC UI)** | `accent.gold` | `#F2A602` | `(242, 166, 2)` | Garis aksen tajuk, penanda nomor KPI utama, sorotan menu aktif pada latar gelap |
| **Accent Orange (JTV)** | `accent.orange` | `#FF6C00` | `(255, 108, 0)` | *Badge* fokus, lencana *kicker*, pemicu sorotan kritis, *callout* rekayasa |
| **Canvas Light** | `surface.white` | `#FFFFFF` | `(255, 255, 255)` | Latar bersih mayoritas slide konten (menjamin kontras optimal di proyektor) |
| **Surface Card / Subtle** | `surface.slate50` | `#F8FAFC` | `(248, 250, 252)` | Latar kartu konten, panel kode/arsitektur, baris tabel bergantian |
| **Border / Divider Hairline** | `border.slate200` | `#E2E8F0` | `(226, 232, 240)` | Garis pemisah halus (`0.75–1.0 pt`) dan *outline* kartu |
| **Text Primary** | `ink.primary` | `#0F172A` | `(15, 23, 42)` | Teks isi utama pada kanvas terang (kontras tinggi, lebih lembut dari hitam murni) |
| **Text Secondary / Muted** | `ink.secondary` | `#475569` | `(71, 85, 105)` | Subjudul, keterangan gambar (*caption*), catatan *footer* |

### 3.2. Palet Semantik Status (Telemetri ASHRAE, Pengujian, & Keamanan)

| Status | Kode HEX | Latar Halus (*Tint*) | Penggunaan |
| :--- | :---: | :---: | :--- |
| **Normal / Pass / Verified** | `#16A34A` | `#DCFCE7` | Status *PHPUnit 100% PASS*, HTTP `200 OK`, kondisi termal *Normal* |
| **Warning / Guard Active** | `#D97706` | `#FEF3C7` | Ambang *Warning* ASHRAE, HTTP `422 Unprocessable Entity`, status *Overstayed* |
| **Critical / Blocked / Fail-Closed** | `#DC2626` | `#FEE2E2` | Ambang *Critical*, penolakan *Anti-Replay* / *Allocation Guard* HTTP `409 Conflict` |
| **Informational / Architecture** | `#0284C7` | `#E0F2FE` | Alur API, *badge* klaster, label lapisan arsitektur (*Controller/Service*) |

---

## 4. Standar Tipografi & Mitigasi *Font Fallback* Windows

Berdasarkan dokumentasi *Design System* Figma, portal MSDC menggunakan *Inter* (judul & angka KPI) dan *Poppins* (isi & tabel). Namun hasil audit font Windows lokal pada Tahap 1 menunjukkan bahwa **`Inter` dan `Poppins` tidak terpasang secara lokal pada sistem operasi Windows**, sehingga pemakaian nama font tersebut tanpa *fallback* terkontrol akan memicu substitusi otomatis PowerPoint (*Calibri/Arial*) yang berpotensi merusak perhitungan *word-wrap*.

Oleh karena itu, dek presentasi menetapkan standar tipografi berikut:

* **Profil Utama Aman Proyektor Kampus (Default Terkunci):**
  * **Display / Judul & Angka KPI:** `Segoe UI` (Bold / Semibold) — 100% terpasang bawaan di seluruh Windows 10/11 dan PowerPoint 16.0, metrik spasi identik di laptop penguji maupun proyektor sidang.
  * **Body / Narasi & Tabel:** `Segoe UI` (Regular / Semibold).
  * **Monospace / Kode, Endpoint, Status HTTP:** `Consolas` (tersedia lokal & universal Windows).
* **Profil Alternatif Opsional (Terpasang di Mesin Lokal):** `Plus Jakarta Sans` (Regular/Medium/SemiBold/ExtraBold terverifikasi tersedia di Windows lokal dan sangat dekat secara geometris dengan *Poppins/Inter*). Jika dipilih pada Tahap 2, penyematan font (*Embed Fonts*) wajib diaktifkan atau dek dipresentasikan via PDF/laptop pribadi.

### Skala Ukuran Huruf Terkunci

| Elemen Teks | Gaya | Ukuran (pt) | Batas Baris / Aturan |
| :--- | :--- | :---: | :--- |
| **Judul Sampul (*Cover Title*)** | Bold | `30 – 36 pt` | Maks. 3 baris pada kanvas gelap `#0A2140` |
| **Judul Aksi Slide (*Action Title*)** | Bold | `22 – 25 pt` | Maks. 2 baris, merangkum pesan utama slide |
| **Kicker / Label Seksi** | Bold Kapital | `10 – 11 pt` | Warna `#FF6C00` atau `#F2A602`, di atas judul |
| **Judul Kartu / Sub-Bagian** | Bold | `14 – 16 pt` | Singkat (3–6 kata) |
| **Angka KPI Besar (*Hero Metric*)** | Bold | `28 – 38 pt` | Disertai satuan dan label penjelas `11–12 pt` |
| **Teks Isi / Poin Utama (*Body*)** | Regular / Semibold | `13 – 15 pt` | Nyaman dibaca dari jarak 3–5 meter di ruang sidang |
| **Isi Tabel & Kode Ringkas** | Regular / `Consolas` | `11 – 12.5 pt` | Maks. 6–8 baris isi per slide; pecah jika terlalu padat |
| **Footer / Sumber / Caption** | Regular / Italic | `9.5 – 10.5 pt` | Batas bawah mutlak `9 pt` (dilarang `< 9 pt`) |

---

## 5. Aturan Kepadatan Konten (*Anti-Wall of Text*) & Penggunaan Aset Visual

1. **Batas Kepadatan Teks per Slide:**
   * Slide narasi/poin: maksimal **3–4 poin utama**, masing-masing **1–2 baris (<= 15 kata)** dengan frasa inti dicetak tebal (*bold lead-in*).
   * Slide kartu metrik/fitur: maksimal **3–4 kartu horizontal** atau **grid 2×2** (hindari > 6 kartu pada satu slide).
   * Dilarang menempelkan paragraf penuh dari Bab laporan langsung ke slide. Penjelasan naratif panjang dipindahkan ke ***Speaker Notes*** dalam format kalimat lisan natural.
2. **Aturan Penggunaan Gambar vs. Objek Native Editable:**
   * **Tangkapan layar UI (`16:9`), logo resmi, dan foto WFO/UAT** dimasukkan sebagai gambar pendukung (*raster*) dengan **rasio aspek asli terjaga 100%** (dilarang meregangkan/menggepengkan gambar) serta bingkai tipis (`#E2E8F0`, `0.75–1.0 pt`) agar tepi tangkapan layar putih tidak menyatu dengan latar slide.
   * **Diagram arsitektur super-tinggi (`aspect ratio < 0.8`)** — seperti diagram *fullstack* klaster 1–5 (`2352×8037` s.d. `2352×2964`) dan *Physical ERD* (`2352×4206`) — **DILARANG** ditempel utuh mengecil hingga teksnya tidak terbaca. Diagram tersebut wajib direkonstruksi menjadi **diagram blok/alur *native* PowerPoint** (kotak, panah, lencana *editable*) yang menampilkan alur inti secara tajam dan mudah dibaca.
   * Setiap gambar wajib memiliki *alt text* dan tidak pernah menimpa teks konten (*z-order* gambar selalu di bawah teks label terkait).
3. **Kaidah Bahasa & Tipografi Akademik:**
   * Gunakan Bahasa Indonesia formal ringkas, efektif, dan lugas sesuai EYD V.
   * Istilah asing dan nama kode/teknologi (*multi-tenancy*, *pessimistic locking*, *anti-replay*, *dual-bounds*, *fail-closed*, *RackVisualPicker*) dicetak miring (*italic*) atau dalam lencana `Consolas` secara konsisten.

---

## 6. Arsitektur Build & Gerbang QA Visual (PPTX -> PDF -> PNG)

Proses pembangunan dek di Tahap 2–3 akan mematuhi alur *build-render-inspect-repair* secara deterministik:

```text
[1] Storyboard & JSON Layout Spec (06-pptx/spec/deck-spec.json)
        │
        ▼
[2] Task-Specific Python Builder (06-pptx/scripts/build_deck.py -> python-pptx 1.0.2)
        │  - Membuat objek native editable + speaker notes + alt-text
        │  - Validasi pre-build: positif bbox, safe margin, aspect ratio gambar
        ▼
[3] Output Dek Sidang (06-pptx/output/Presentasi-Sidang-MSDC-Akmal.pptx)
        │
        ▼
[4] Ekspor PDF Presisi via Microsoft PowerPoint COM 16.0 (PowerShell)
        │  - Mengonversi .pptx -> 06-pptx/qa/deck-preview.pdf
        ▼
[5] Render Slide ke PNG via PyMuPDF (fitz / pymupdf 2.1, 150-200 DPI)
        │  - Menghasilkan 06-pptx/qa/slides/slide-01.png ... slide-NN.png
        ▼
[6] Gerbang QA Visual & 15-Point Audit Checklist (pptx-deck-creation)
        │  - Inspeksi visual setiap PNG oleh agen:
        │    [✓] Nol teks tumpang tindih / terpotong / keluar kotak
        │    [✓] Nol gambar gepeng / terpotong / pecah
        │    [✓] Nol objek melewati safe margin atau menabrak footer rail
        │    [✓] Kontras warna, hierarki visual, dan nomor slide konsisten
        ▼
[7] Perbaikan Iteratif hingga 100% Lulus QA
```

### Perintah Build Terencana (Aktif di Tahap 2)

```powershell
# Menjalankan build penuh + ekspor QA visual (PPTX -> PDF -> PNG)
cd 06-pptx
.\build.ps1 -Mode all

# Hanya membangun berkas .pptx
.\build.ps1 -Mode build

# Hanya menjalankan render QA visual (PDF & PNG per slide)
.\build.ps1 -Mode qa
```
