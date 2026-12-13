# TEMPLATE-ANALYSIS: Bedah Teknis Template Minimalis Baru (`template.pptx` / `template_2`)

Dokumen ini merupakan hasil ekstraksi *read-only* terhadap template minimalis baru yang ditempatkan di `laporan_akhir/06-pptx/template.pptx` (menggantikan template Canva lama yang penuh ornamen setengah lingkaran/kubah). Seluruh data diambil secara deterministik memakai `python-pptx` dan pratinjau visual 12 slide melalui PowerPoint COM + PyMuPDF.

> **Batas Isolasi & Anti-Leak:** Template referensi ini milik dek rekan tim (peran berbeda) dan **hanya diambil geometri, struktur grid, tipografi, serta palet HEX-nya**. Seluruh teks, identitas, angka, dan aset gambar pada dek sidang **Muhammad Akmal Firmansyah (`24081010291`)** ditulis 100% dari laporan `01-laporan-magang/` & `02-laporan-pkl/` serta `ASSET-INVENTORY.md`.

---

## 1. Spesifikasi Kanvas & Margin Minimalis

| Parameter | Nilai Aktual Template | Keterangan Implementasi Dek Akmal |
| :--- | :--- | :--- |
| **Dimensi Kanvas** | **`13.333 × 7.500 in`** (`16:9`) | Standar proyektor 16:9 langsung (tanpa faktor skala). |
| **Jumlah Pola Slide Referensi** | **12 pola slide** | Seluruhnya dibangun bersih dari *blank layout*, tanpa ornamen lengkung berat. |
| **Margin Horizontal Konten** | **`0.667 in`** (kiri & kanan) | Lebar bersih konten tepat **`12.000 in`** (`x ∈ [0.667, 12.667]`); Cover & Penutup memakai `0.750 in` (`11.833 in`). |
| **Pola Header Seragam (Slide Konten)** | Garis aksen oranye `(0.667, 0.589, 0.292 × 0.042)` + Kicker `(1.083, 0.500)` + Judul `(0.667, 0.802)` | Sangat bersih, memaksimalkan ruang vertikal `y = 1.40..7.25 in` untuk kartu ringkas & tangkapan layar besar. |
| **Ritme Latar Slide** | Cover (`#002655`) → selang-seling **`#FFFFFF`** & **`#F8FAFC`** → Penutup (`#002655`) | Memberi kontras lembut antar-slide tanpa *clutter* visual. |

---

## 2. Tipografi & Pemetaan Font Aman Windows

| Elemen Teks | Font Referensi Template | Ukuran Aktual (`pt`) | Font Aman Windows Terkunci |
| :--- | :--- | :---: | :--- |
| **Judul Cover** | `Inter` Bold | `33,0 pt` | **`Segoe UI` Bold** (`30–32 pt`) |
| **Subjudul Cover** | `Poppins` Regular | `15,8 pt` | **`Segoe UI` Regular** (`15 pt`) |
| **Kicker Seksi** | `Inter` Bold Kapital | `10,5 – 11,2 pt` | **`Segoe UI` Bold** (`10,5 pt`) |
| **Judul Slide Konten** | `Inter` Bold | `25,5 pt` (`27 pt` Penutup) | **`Segoe UI` Bold** (`24–25,5 pt`) |
| **Angka KPI Strip** | `Inter` Bold | `30,0 pt` | **`Bahnschrift` Bold** (`30 pt`) |
| **Judul Kartu / Sub-Blok** | `Inter` Bold | `15,0 – 18,0 pt` | **`Segoe UI` Bold** (`15–17 pt`) |
| **Teks Isi Kartu / Tabel** | `Poppins` Regular | `13,5 pt` (`12 pt` *badge*) | **`Segoe UI` Regular/Semibold** (`12,5–13,5 pt`) |
| **Kode / Endpoint / NPM** | — | — | **`Consolas`** (`10–12 pt`) |
| **Caption Gambar** | `Poppins` Regular | `9,5 pt` | **`Segoe UI` Regular** (`9,5 pt`) |

*(Catatan: `Inter` dan `Poppins` tidak terpasang secara lokal di Windows sehingga PowerPoint melakukan fallback ke `Segoe UI`/`Arial`. Mengunci `Segoe UI` + `Bahnschrift` + `Consolas` menjamin hasil rendering identik di mesin lokal maupun proyektor ruang sidang.)*

---

## 3. Palet Warna HEX Aktual Template

| Peran Visual | Kode HEX | RGB | Penggunaan pada Desain Minimalis |
| :--- | :---: | :---: | :--- |
| **Corporate Navy Primary** | `#002655` | `(0, 38, 85)` | Latar Cover & Penutup, judul slide terang, strip KPI atas, header tabel, kartu kontras gelap |
| **Deep Navy Card** | `#0A366C` | `(10, 54, 108)` | Kartu konten di atas latar Navy Penutup |
| **Navy Hairline Divider** | `#1E3A8A` | `(30, 58, 138)` | Garis pemisah tipis (`0,01 in`) pada Cover & Penutup |
| **JTV Accent Orange** | `#FF6C00` | `(255, 108, 0)` | Garis *kicker* `(0.292 × 0.042)`, kicker Cover/Penutup, sorotan angka KPI, ikon/lencana aksen |
| **Canvas Pure White** | `#FFFFFF` | `(255, 255, 255)` | Latar slide genap & kartu di atas latar `#F8FAFC` |
| **Canvas Slate 50** | `#F8FAFC` | `(248, 250, 252)` | Latar slide ganjil & kartu lembut di atas latar `#FFFFFF` |
| **Tint Soft Blue** | `#F0F4F8` | `(240, 244, 248)` | Kartu sorotan tanggung jawab utama (Slide 2) |
| **Tint Warm Amber** | `#FFF7ED` | `(255, 247, 237)` | Kartu sorotan batas peran kolaboratif (judul `#9A3412`) |
| **Border & Caption Neutral** | `#CBD5E1` / `#E2E8F0` | `(203, 213, 225)` | Bingkai tipis `1 pt` pada tangkapan layar & pemisah halus |
| **Ink Primary / Body / Muted** | `#0F172A` / `#334155` / `#475569` | — | Kicker/judul gelap, teks isi kartu, dan *caption* gambar |
| **Ink Light (on Navy)** | `#FFFFFF` / `#F1F5F9` / `#CBD5E1` / `#94A3B8` | — | Teks pada latar Cover, Strip KPI, dan Penutup |
| **Semantik Status** | `#ECFDF5`/`#065F46`, `#FFFBEB`/`#92400E`, `#FEF2F2`/`#991B1B`, `#0891B2` | — | Lencana *Normal/Pass*, *Warning*, *Critical*, dan aksen *Cyan* |

---

## 4. Peta 12 Pola Layout Geometri Template Minimalis

| Pola | Slide Ref | Latar | Struktur Geometri Utama | Penggunaan pada Dek 13 Slide Akmal |
| :---: | :---: | :---: | :--- | :--- |
| **P1** | S01 | `#002655` | Cover bersih: kicker oranye atas, judul besar putih, subjudul `#CBD5E1`, garis `#1E3A8A`, identitas kiri + pembimbing kanan (+ logo UPN & JTV bersih) | **Slide 01** (Cover Sidang PKL Konversi) |
| **P2** | S02 | `#FFFFFF` | Header minimalis + Grid `2×2` kartu membulat (`5,81 × 1,40–1,80 in`) dengan variasi tint (`#F8FAFC`, `#F0F4F8`, `#FFF7ED`) | **Slide 02** (Konteks Penempatan & Batas Peran) |
| **P3** | S03 | `#F8FAFC` | Header minimalis + Grid `2×2` kartu putih bersih (`5,875 × 1,51–1,80 in`) untuk 4 akar masalah bernomor | **Slide 03** (4 Persoalan Operasional Ruang Peladen) |
| **P4** | S04 | `#FFFFFF` | Header minimalis + 3 blok pilar desain (*swatch* warna, lencana `Aa`, ikon *sidebar*) + galeri 3 tangkapan layar ber-*caption* | **Slide 04** (Fondasi UI/UX Figma — Kiri 3 Poin + Kanan Galeri 3 Gambar) |
| **P5** | S05 | `#F8FAFC` | Header + Strip KPI Navy penuh (`12,0 × 0,98 in`, 4 angka) + 3 kartu lapisan arsitektur + diagram sistem besar | **Slide 05** (Arsitektur Fullstack Decoupled & DFD Konteks) |
| **P6** | S06 | `#FFFFFF` | 2 kartu teks berdampingan atas (`5,81 × 2,76 in`) + 2 tangkapan layar besar bawah (`y = 4,34..7,00`) + *caption* | **Slide 06** (Klaster 1 & 2: Rak 42U, Jaringan, & IPAM) |
| **P7** | S07 | `#F8FAFC` | 2 kartu atas (kiri memuat 3 lencana status *Normal/Warning/Critical* + narasi; kanan 3 poin *CCTV*) + 2 tangkapan layar bawah | **Slide 07** (Klaster 3: Dasbor ASHRAE Dual-Bounds & CCTV HLS) |
| **P8** | S08 | `#FFFFFF` | 3 kartu bernomor horizontal atas (`1`, `2`, `3` pada lencana bulat/kotak) + 2 tangkapan layar besar bawah | **Slide 08** (Klaster 4: Ticket SLA, Work Order, Usage Billing, & Surat DC) |
| **P9** | S09 | `#F8FAFC` | 2 kartu kontras atas (kiri Navy `#002655` teks oranye/terang; kanan putih) + 2 visual bukti bawah | **Slide 09** (Klaster 5: Visitor Pass ISO/IEC 27001 & Anti-Replay 6 Lapis) |
| **P10** | S10 | `#FFFFFF` | Tabel pengujian ringkas atas (header Navy `#002655`, `12,0 × 2,45 in`) + 2 tangkapan layar bukti terminal/API bawah | **Slide 11** (Verifikasi PHPUnit 11 Suite & Kontrak Postman) |
| **P11** | S11 | `#F8FAFC` | Tabel terstruktur penuh (`12,0 in`, header Navy, baris selang-seling `#FFFFFF`/`#F0F4F8`) | **Slide 12** (Validasi UAT 8/8 & Rekognisi 6 MK Paket `MG220`) |
| **P12** | S12 | `#002655` | Penutup gelap bersih: judul putih + 2 kartu Navy muda (`#0A366C`) berdampingan (*Kesimpulan* & *Saran*) + garis `#1E3A8A` + baris terima kasih | **Slide 13** (Penutup, Kesimpulan, Saran, & Sesi Q&A) |
