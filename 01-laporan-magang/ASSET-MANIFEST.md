# ASSET-MANIFEST: Inventaris Aset Visual Laporan PKL Konversi (01-laporan-magang)

Dokumen ini memetakan seluruh aset gambar yang sudah tersedia (`READY`, tersimpan mandiri di dalam `01-laporan-magang/gambar/`) serta memetakan target penempatannya untuk Bab I hingga Lampiran.

---

## 1. Ringkasan Status Aset per Subfolder

| Subfolder | Jumlah `READY` | Jumlah `PENDING` | Fokus Konten |
| :--- | :---: | :---: | :--- |
| `gambar/01-profil/` | 6 | 0 | Logo UPN, logo resmi JTV (`.svg`/`.png`), struktur organisasi JTV, LOA, dan MoA/PKS |
| `gambar/02-uiux-figma/` | 4 | 0 | Kanvas purwarupa Figma (`FIG-01`), papan palet warna & tipografi (`FIG-02`), pustaka komponen (`FIG-03`), dan 13 varian *2-Tier Sidebar* (`FIG-04`) |
| `gambar/03-dc-ops/` | 21 | 0 | DFD Konteks, *Physical ERD*, 5 diagram arsitektur klaster, tangkapan layar 5 klaster, serta komposit uji *anti-replay* `VP-202611-0004` |
| `gambar/04-integrasi-tim/` | 10 | 0 | 6 diagram arsitektur modul lintas tim + 4 tangkapan layar antarmuka integrasi (`CorePlatform`, `CRM & Sales`, `Finance & Accounting`, `HR & Service Support`) |
| `gambar/05-pengujian/` | 4 | 0 | 3 bukti *Postman* (`200`/`422`/`409`) + hasil terminal *PHPUnit* (`11 suites`, `170 tests`, `1.149 assertions`) |
| `gambar/06-wfo/` | 6 | 0 | 6 foto dokumentasi WFO di Gedung Graha Pena JTV: 1 foto untuk Bab 3.1, 2 foto sesi *code review*/UAT untuk Bab 4.6.3 (`TEST-05A`/`05B`), dan 3 foto untuk Lampiran 4 |
| **Total** | **51** | **0** | **Seluruh 51 aset `READY` terverifikasi secara visual ada di `01-laporan-magang/gambar/`** |

---

## 2. Tabel Inventaris Lengkap Aset

### A. Profil Institusi, Mitra JTV, & Lampiran (`gambar/01-profil/`)

| ID | Path File | Sumber / Pemilik | Target Sub-Bab | Deskripsi Visual | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `PROF-01` | `gambar/01-profil/logo-upn.png` | UPN "Veteran" Jawa Timur | Sampul | Logo resmi UPN "Veteran" Jawa Timur beresolusi tinggi untuk halaman sampul | `READY` |
| `PROF-01B` | `gambar/01-profil/logo-jtv.png` (vektor: `logo-jtv.svg`) | PT JTV (pembaruan identitas 1 April 2022) | Bab 2.1 (Sejarah Perusahaan) | Logo resmi PT Jawa Pos Media Televisi (JTV) resolusi tinggi (salinan raster `.png` dari `logo-jtv.svg`) | `READY` |
| `PROF-02` | `gambar/01-profil/struktur-organisasi-jtv-direksi.png` | PT JTV | Bab 2.2 (Struktur Organisasi) | Bagan struktur organisasi jajaran direksi PT Jawa Pos Media Televisi (JTV) | `READY` |
| `PROF-03` | `gambar/01-profil/struktur-organisasi-jtv-teknik.png` | PT JTV | Bab 2.2 (Struktur Organisasi) | Bagan struktur Direktorat Teknik dan Unit TI beserta posisi tim magang MSDC ERP | `READY` |
| `PROF-04` | `gambar/LOA.png` (salinan arsip: `gambar/01-profil/loa-jtv.png`) | PT JTV | Lampiran 2 | Pindaian resmi *Letter of Acceptance* (LOA) bertanggal 20 Agustus 2026 dari Umum & HRD PT JTV (`606x898`) | `READY` |
| `PROF-05` | `gambar/01-profil/moa-pks-jtv.png` | FIK UPN & PT JTV | Arsip Pendukung PKS | Pindaian dokumen Perjanjian Kerja Sama (PKS No. `015/UN63.7/PKS/2024` / `006/PKS/JTV/II/2024`, opsional di luar 4 lampiran utama) | `READY` |

### B. Perancangan UI/UX Figma & Design System Global (`gambar/02-uiux-figma/`)

| ID | Path File | Sumber / Pemilik | Target Sub-Bab | Deskripsi Visual | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `FIG-01` | `gambar/02-uiux-figma/01-figma-prototype-canvas.png` | Penulis (*Figma* MSDC ERP) | Bab 4.3 (UI/UX & Design System) | Kanvas alur *prototyping* interaktif *Figma* modul *Data Center Operations* | `READY` |
| `FIG-02` | `gambar/02-uiux-figma/FIG-02.png` | Penulis (*Figma* MSDC ERP) | Bab 4.3 (UI/UX & Design System) | Papan *Design System* bersih: palet warna inti korporat JTV (`#002655`, `#ff6c00`, `#ffffff`), 7 palet pendukung modul ERP, dan standar tipografi (*Inter* & *Poppins*) (`778x801`) | `READY` |
| `FIG-03` | `gambar/02-uiux-figma/FIG-03.png` | Penulis (*Figma* MSDC ERP) | Bab 4.3 (UI/UX & Design System) | Kanvas pustaka komponen standar pakai ulang (*buttons*, kartu metrik, modal, tabel data, grafik *monitoring*, *Ticket*, dan *Surat DC*) (`1873x1040`) | `READY` |
| `FIG-04` | `gambar/02-uiux-figma/FIG-04.png` | Penulis (*Figma* MSDC ERP) | Bab 4.3 (UI/UX & Design System) | Rancangan 13 varian status aktif navigasi global *2-Tier Sidebar* *MSDC Surabaya Global Operations* lintas modul ERP (`1678x806`) | `READY` |

### C. Modul Data Center Operations 5 Klaster (`gambar/03-dc-ops/`)

| ID | Path File | Sumber / Pemilik | Target Sub-Bab | Deskripsi Visual | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `DC-00A` | `gambar/03-dc-ops/00-dfd-konteks-dc-ops.png` | Penulis | Bab 3.2.3 (Perancangan Sistem) | Diagram Alir Data (*DFD Konteks*) modul *Data Center Operations* beserta aktor operasional internal dan subsistem eksternal (`2352x729`) | `READY` |
| `DC-00B` | `gambar/03-dc-ops/00-physical-erd-dc-ops.png` | Penulis | Bab 3.2.3 (Perancangan Sistem) | *Physical Entity-Relationship Diagram* (ERD) 12 tabel inti *DataCenterOps* beserta relasi kunci asing dan kunci unik (`2352x4206`) | `READY` |
| `DC-K1A` | `gambar/03-dc-ops/k1-arsitektur-fasilitas-fisik.png` | Penulis | Bab 4.4.1 (Klaster 1) | Diagram arsitektur *fullstack* Klaster 1 (Hierarki Fasilitas Fisik: *Site*, *Room*, *Rack*) | `READY` |
| `DC-K1B` | `gambar/03-dc-ops/k1-site-room-detail.png` | Penulis | Bab 4.4.1 (Klaster 1) | Antarmuka halaman manajemen *Site* dan detail ruangan (*Room Manager*) | `READY` |
| `DC-K1C` | `gambar/03-dc-ops/k1-rack-detail.png` | Penulis | Bab 4.4.1 (Klaster 1) | Antarmuka rincian kapasitas daya, spesifikasi, dan status sewa lemari rak | `READY` |
| `DC-K1D` | `gambar/03-dc-ops/k1-rack-visual-42u.png` | Penulis | Bab 4.4.1 (Klaster 1) | Visualisasi elevasi rak 42U interaktif (*front/rear view*) beserta alokasi unit perangkat | `READY` |
| `DC-K2A` | `gambar/03-dc-ops/k2-arsitektur-jaringan-pengkabelan.png` | Penulis | Bab 4.4.2 (Klaster 2) | Diagram arsitektur *fullstack* Klaster 2 (*Device*, *Network Port*, *Cross-Connect*, *OTB*, *IPAM*) | `READY` |
| `DC-K2B` | `gambar/03-dc-ops/k2-network-port-modal.png` | Penulis | Bab 4.4.2 (Klaster 2) | Modal inventaris perangkat jaringan dan pemetaan *Network Port* | `READY` |
| `DC-K2C` | `gambar/03-dc-ops/k2-cross-connect-ipam.png` | Penulis | Bab 4.4.2 (Klaster 2) | Halaman pengelolaan tautan *Cross-Connect* serat optik dan alokasi subnet *IPAM* | `READY` |
| `DC-K3A` | `gambar/03-dc-ops/k3-arsitektur-telemetri.png` | Penulis | Bab 4.4.3 (Klaster 3) | Diagram arsitektur *fullstack* Klaster 3 (Dasbor NOC, Telemetri *ASHRAE TC 9.9*, CCTV *HLS*) | `READY` |
| `DC-K3B` | `gambar/03-dc-ops/k3-dashboard-telemetri.png` | Penulis | Bab 4.4.3 (Klaster 3) | Antarmuka dasbor operasional NOC dan grafik telemetri termal *dual-bounds* | `READY` |
| `DC-K3C` | `gambar/03-dc-ops/k3-cctv-monitoring-list.png` | Penulis | Bab 4.4.3 (Klaster 3) | Halaman daftar kamera pemantauan lorong dan rak beserta status konektivitas | `READY` |
| `DC-K3D` | `gambar/03-dc-ops/k3-cctv-hls-modal.png` | Penulis | Bab 4.4.3 (Klaster 3) | Modal pemutar siaran langsung *HLS* (*HlsPlayer*) dengan penyamaran URL *stream* | `READY` |
| `DC-K3E` | `gambar/03-dc-ops/k3-cctv-simulasi-obs-mediamtx.jpg` | Penulis | Bab 4.4.3 (Klaster 3) | Dokumentasi simulasi fisik transmisi *RTMP/HLS* menggunakan *OBS Studio* dan *MediaMTX* | `READY` |
| `DC-K4A` | `gambar/03-dc-ops/k4-arsitektur-operasional-dokumen.png` | Penulis | Bab 4.4.4 (Klaster 4) | Diagram arsitektur *fullstack* Klaster 4 (*Ticket*, *Work Order*, *Usage Billing*, *Surat DC*) | `READY` |
| `DC-K4B` | `gambar/03-dc-ops/k4-work-order-ticket.png` | Penulis | Bab 4.4.4 (Klaster 4) | Antarmuka manajemen *Work Order* dan pelacakan progres daftar periksa instalasi | `READY` |
| `DC-K4C` | `gambar/03-dc-ops/k4-usage-surat-dc.png` | Penulis | Bab 4.4.4 (Klaster 4) | Antarmuka *Usage Records & Billing* serta penerbitan dokumen *Surat Operasional DC* | `READY` |
| `DC-K5A` | `gambar/03-dc-ops/k5-arsitektur-keamanan-akses.png` | Penulis | Bab 4.4.5 (Klaster 5) | Diagram arsitektur *fullstack* Klaster 5 (Keamanan Akses Fisik & Kepatuhan *ISO/IEC 27001*) | `READY` |
| `DC-K5B` | `gambar/03-dc-ops/k5-flowchart-verifikasi-6-lapis.png` | Penulis | Bab 4.4.5 (Klaster 5) | Diagram alur transaksi penguncian baris pesimis (*lockForUpdate()*) dan 6 lapis validasi *anti-replay* | `READY` |
| `DC-K5C` | `gambar/03-dc-ops/k5-ebadge-lifecycle-komposit.png` | Penulis | Bab 4.4.5 (Klaster 5) | Komposit 2 panel kartu *E-Badge* tiket *VP-202611-0004*: (a) *TERJADWAL* aktif dan (b) *DI FASILITAS* (*fail-closed*) | `READY` |
| `DC-K5D` | `gambar/03-dc-ops/k5-scanner-antireplay-komposit.png` | Penulis | Bab 4.4.5 (Klaster 5) | Komposit 3 panel stasiun pemindai pos jaga (*VP-202611-0004*): (a) penyamaran token, (b) *check-in* + *Live Headcount*, (c) penolakan *replay* HTTP 409 | `READY` |

### D. Integrasi Lintas Modul Tim ERP (`gambar/04-integrasi-tim/`)

> **Catatan Batas Klaim:** Seluruh aset pada kategori ini merepresentasikan arsitektur dan antarmuka titik integrasi modul yang dikembangkan oleh tim kolaborator MSDC ERP (bukan klaim buatan satu orang).

| ID | Path File | Sumber / Pemilik | Target Sub-Bab | Deskripsi Visual | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `INT-ARC-01` | `gambar/04-integrasi-tim/arsitektur-core-platform.png` | Tim *CorePlatform* | Bab 4.5 (Integrasi Lintas Modul) | Diagram arsitektur modul *CorePlatform* (*OAuth2*, *RBAC*, *Multi-Tenancy*) sebagai penyedia autentikasi global | `READY` |
| `INT-ARC-02` | `gambar/04-integrasi-tim/arsitektur-crm-sales.png` | Tim *CRM & Sales* | Bab 4.5 (Integrasi Lintas Modul) | Diagram arsitektur modul *CRM & Sales* sebagai sumber kontrak pelanggan dan *Sales Order* bagi *DC Ops* | `READY` |
| `INT-ARC-03` | `gambar/04-integrasi-tim/arsitektur-finance-accounting.png` | Tim *Finance & Accounting* | Bab 4.5 (Integrasi Lintas Modul) | Diagram arsitektur modul *Finance & Accounting* sebagai penerima agregasi tagihan *Usage Records* | `READY` |
| `INT-ARC-04` | `gambar/04-integrasi-tim/arsitektur-hr-service-support.png` | Tim *HR & Service Support* | Bab 4.5 (Integrasi Lintas Modul) | Diagram arsitektur modul *HR & Service Support* terkait jadwal *shift* teknisi dan layanan dukungan internal | `READY` |
| `INT-ARC-05` | `gambar/04-integrasi-tim/arsitektur-procurement-inventory.png` | Tim *Procurement* | Bab 4.5 (Integrasi Lintas Modul) | Diagram arsitektur modul *Procurement & Inventory* untuk rantai pasok aset perangkat keras | `READY` |
| `INT-ARC-06` | `gambar/04-integrasi-tim/arsitektur-integration-analytics.png` | Tim *Integration & Analytics* | Bab 4.5 (Integrasi Lintas Modul) | Diagram arsitektur modul *Integration & Analytics* sebagai agregator pelaporan lintas unit | `READY` |
| `INT-UI-01` | `gambar/04-integrasi-tim/INT-UI-01.png` | Tim *CorePlatform* (Staging ERP) | Bab 4.5 (Integrasi Lintas Modul) | Antarmuka *Core Platform* — halaman *Organization* (`MSDC-SBY` *Internal Cabang Sendiri*, menu *Workflow Design*, *API Key & IoT Access*, *Role & Permission*) (`1873x972`) | `READY` |
| `INT-UI-02` | `gambar/04-integrasi-tim/INT-UI-02.png` | Tim *CRM & Sales* (Staging ERP) | Bab 4.5 (Integrasi Lintas Modul) | Antarmuka *CRM & Sales* — halaman *Customer* (`17 Customer` aktif, menu *Contract & SLA*, *Sales Order*, *Customer 360*) (`1874x967`) | `READY` |
| `INT-UI-03` | `gambar/04-integrasi-tim/INT-UI-03.png` | Tim *Finance & Accounting* (Staging ERP) | Bab 4.5 (Integrasi Lintas Modul) | Antarmuka *Finance & Accounting* — halaman *AR — Piutang Customer* (`26 Invoice`, `INV-202611-000001` *PT Contoh Colocation Baru*, menu *Billing Integration* & *Fixed Assets*) (`1877x968`) | `READY` |
| `INT-UI-04` | `gambar/04-integrasi-tim/INT-UI-04.png` | Tim *HR & Service Support* (Staging ERP) | Bab 4.5 (Integrasi Lintas Modul) | Antarmuka *HR & Service Support* — halaman *Shift & Attendance* (*Jadwal Shift Roster* lapangan `DC-SBY-02`, shift `SH2`/`SH3`/`SHF-0001` terkonfirmasi) (`1877x968`) | `READY` |

### E. Pengujian Otomatis, Kontrak API, & Dokumentasi WFO/UAT (`gambar/05-pengujian/` & `gambar/06-wfo/`)

| ID | Path File | Sumber / Pemilik | Target Sub-Bab | Deskripsi Visual | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `TEST-01` | `gambar/05-pengujian/01-postman-happy-path-200.png` | Penulis | Bab 4.6.2 (Pengujian API) | Bukti pengujian *Postman* skenario sukses (*HTTP 200 OK*) pada *endpoint* detail dasbor operasional | `READY` |
| `TEST-02` | `gambar/05-pengujian/02-postman-validation-422.png` | Penulis | Bab 4.6.2 (Pengujian API) | Bukti pengujian validasi masukan (*HTTP 422 Unprocessable Entity*) pada pendaftaran lemari rak | `READY` |
| `TEST-03` | `gambar/05-pengujian/03-postman-security-409.png` | Penulis | Bab 4.6.2 (Pengujian API) | Bukti pengujian proteksi *allocation guard* (*HTTP 409 Conflict*) pada penghapusan subnet *IPAM* aktif | `READY` |
| `TEST-04` | `gambar/05-pengujian/04-phpunit-automated-tests.png` | Penulis | Bab 4.6.1 (Pengujian Otomatis) | Tangkapan layar eksekusi terminal pengujian fitur otomatis *PHPUnit* Laravel (`PASS` 100%) | `READY` |
| `TEST-05A` | `gambar/06-wfo/1.jpeg` | Penulis & Pembimbing Lapangan JTV | Bab 4.6.3 (Validasi UAT Staging) | Sesi *code review* dan demonstrasi *dashboard* *MSDC ERP* di ruang rapat Graha Pena bersama Pembimbing Lapangan (`4032x2268`) | `READY` |
| `TEST-05B` | `gambar/06-wfo/2.jpeg` | Penulis & Pembimbing Lapangan JTV | Bab 4.6.3 (Validasi UAT Staging) | Sesi pengujian langsung *User Acceptance Testing* (UAT) pada lingkungan *staging* oleh Pembimbing Lapangan (`4032x2268`) | `READY` |
| `WFO-01` | `gambar/06-wfo/3.jpeg` | Tim Magang & Pembimbing Lapangan | Bab 3.1 (Waktu dan Tempat PKL) | Suasana kegiatan *Work From Office* (WFO) rutin hari Kamis dan diskusi teknis lintas tim di ruang rapat Unit IT PT JTV Surabaya (`4032x2268`) | `READY` |
| `WFO-02` | `gambar/06-wfo/4.jpeg` | Tim Magang & Pembimbing Lapangan | Lampiran 4 (Dokumentasi Kegiatan) | Persiapan pengujian dan sinkronisasi progres pengembangan modul ERP pada sesi WFO Graha Pena (`4032x2268`) | `READY` |
| `WFO-03` | `gambar/06-wfo/5.jpeg` | Tim Magang & Pembimbing Lapangan | Lampiran 4 (Dokumentasi Kegiatan) | Evaluasi tampilan dasbor sistem bersama Pembimbing Lapangan pada layar proyektor ruang rapat JTV (`4032x2268`) | `READY` |
| `WFO-04` | `gambar/06-wfo/6.jpeg` | Tim Magang & Pembimbing Lapangan | Lampiran 4 (Dokumentasi Kegiatan) | Sesi bimbingan, evaluasi mingguan, dan pengarahan proyek bersama Pembimbing Lapangan di kantor JTV (`4032x2268`) | `READY` |
