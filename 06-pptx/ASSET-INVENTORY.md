# ASSET-INVENTORY: Inventaris Aset Visual & Sumber Konten Sidang (`06-pptx/`)

Dokumen ini menginventarisasi seluruh aset visual terkurasi yang sudah tersedia di `01-laporan-magang/gambar/` dan `02-laporan-pkl/gambar/` serta sumber konten tekstual (*Single Source of Truth*) untuk penyusunan presentasi sidang.

> **Kebijakan Jalur Relatif (Zero Duplication):** Skrip generator di `06-pptx/` merujuk langsung ke berkas gambar sumber menggunakan jalur relatif lintas folder (`../01-laporan-magang/gambar/...` atau `../02-laporan-pkl/gambar/...`) secara **baca-saja (*read-only*)** tanpa menyalin ulang biner gambar berukuran besar ke dalam `06-pptx/`.

---

## 1. Ringkasan Kurasi Aset Visual

| Kategori Aset | Jumlah Terkurasi | Status Kelayakan Slide | Catatan Penggunaan |
| :--- | :---: | :--- | :--- |
| **A. Identitas Institusi & Mitra JTV** | 6 | `SLIDE-READY` | Logo UPN, Tut Wuri Handayani, BLU Speed, Diktisaintek Berdampak, JTV, & Struktur Direktorat Teknik |
| **B. Design System Figma & 2-Tier Sidebar** | 4 | `SLIDE-READY` | Kanvas prototipe, papan palet warna, pustaka komponen, 13 varian sidebar |
| **C. Perancangan Sistem (DFD & ERD)** | 2 | 1 `WIDE-BANNER`, 1 `REBUILD-NATIVE` | DFD Konteks siap tampil lebar; ERD (`0.56`) wajib disederhanakan sebagai diagram *native* |
| **D. Tangkapan Layar Unggulan Klaster 1–5** | 15 | `SLIDE-READY` / `COMPOSITE` | Seluruh UI `16:9` tajam (`1919×1079` / `1920×1080`) + opsi *single-view* Klaster 5 dari `02-laporan-pkl` |
| **E. Integrasi Lintas Modul Tim ERP** | 4 | `SLIDE-READY` | Tangkapan layar *staging* 4 modul mitra (wajib label *titik integrasi tim*) |
| **F. Pengujian Otomatis & Kontrak API** | 4 | `SLIDE-READY` | Terminal *PHPUnit* (`170 tests / 1.149 assertions`) + 3 bukti *Postman* (`200/422/409`) |
| **G. Dokumentasi WFO & UAT Graha Pena** | 5 | `PHOTO-16:9` | Foto resolusi `4032×2268` (*code review*, UAT *staging*, diskusi tim) |
| **Total Aset Terkurasi Siap Pakai** | **40** | **100% Terverifikasi Eksis** | **5 diagram arsitektur vertikal klaster (`aspect 0.29–0.79`) dicatat sebagai referensi rekonstruksi *native*** |

### Legenda Label Kelayakan Slide
* `SLIDE-READY` — Proporsi ideal (`1.0–2.1`) untuk langsung ditempatkan pada slot gambar slide 16:9 dengan menjaga rasio aspek asli.
* `COMPOSITE-WIDE` — Gambar komposit lebar (`> 2.1`); cocok ditempatkan membentang penuh (*full-width strip*) di atas/bawah teks singkat.
* `PHOTO-16:9` — Foto dokumentasi beresolusi tinggi (`4032×2268`, rasio `1.78`); cocok untuk kolase 2–3 foto atau *side panel*.
* `REBUILD-NATIVE` — Gambar diagram berorientasi sangat vertikal (`aspect < 0.8`); digunakan hanya sebagai referensi faktual untuk membangun diagram vektor *native* PowerPoint yang tajam dan *editable*.

---

## 2. Daftar Kurasi Aset Visual Lengkap

### A. Identitas Institusi & Profil Mitra JTV

| ID | Jalur Relatif dari `06-pptx/` | Resolusi & Rasio | Ukuran | Kelayakan | Deskripsi & Rekomendasi Slide |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `PPT-ID-01` | `../01-laporan-magang/gambar/01-profil/logo-upn.png` | `987×967` (`1.02`) | 872.3 KB | `SLIDE-READY` | Logo resmi UPN "Veteran" Jawa Timur (RGBA transparan); baris logo kanan atas Slide 01 |
| `PPT-ID-02` | `../01-laporan-magang/gambar/01-profil/logo-jtv.png` | `1248×1056` (`1.18`) | 68.8 KB | `SLIDE-READY` | Logo resmi PT Jawa Pos Media Televisi (JTV, biru tua transparan); baris logo kanan atas Slide 01 |
| `PPT-ID-03` | `../01-laporan-magang/gambar/01-profil/struktur-organisasi-jtv-teknik.png` | `2352×1767` (`1.33`) | 127.2 KB | `SLIDE-READY` | Struktur Direktorat Teknik & Unit IT JTV; referensi profil mitra |
| `PPT-ID-04` | `../01-laporan-magang/gambar/01-profil/Logo-Tut-Wuri-Handayani-PNG-Warna.webp` | `2318×2348` (`0.99`) | 213.1 KB | `SLIDE-READY` | Logo resmi Tut Wuri Handayani (WebP RGBA transparan; dikonversi *in-memory* ke PNG oleh `generate_pptx.py`) |
| `PPT-ID-05` | `../01-laporan-magang/gambar/01-profil/logo-BLU-Speed.png` | `512×512` (`1.00`) | 8.5 KB | `SLIDE-READY` | Logo resmi BLU Speed (PNG palet transparan; dikonversi ke RGBA saat *embed*) |
| `PPT-ID-06` | `../01-laporan-magang/gambar/01-profil/Primary_Horizontal-Logo.png` | `1630×481` (`3.39`) | 51.4 KB | `SLIDE-READY` | Logo horizontal Diktisaintek Berdampak (RGBA transparan); diberi lebar proporsional pada baris logo Slide 01 |

### B. Standardisasi UI/UX Figma & Design System Global ERP

| ID | Jalur Relatif dari `06-pptx/` | Resolusi & Rasio | Ukuran | Kelayakan | Deskripsi & Rekomendasi Slide |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `PPT-FIG-01` | `../01-laporan-magang/gambar/02-uiux-figma/01-figma-prototype-canvas.png` | `1919×1079` (`1.78`) | 497.0 KB | `SLIDE-READY` | Kanvas alur purwarupa interaktif Figma (*Flow 1 & Flow 2*) modul *Data Center Operations* |
| `PPT-FIG-02` | `../01-laporan-magang/gambar/02-uiux-figma/FIG-02.png` | `778×801` (`0.97`) | 99.2 KB | `SLIDE-READY` | Papan *Design System* Figma: palet korporat JTV (`#002655`, `#ff6c00`, `#ffffff`), 7 palet modul ERP, dan standar tipografi |
| `PPT-FIG-03` | `../01-laporan-magang/gambar/02-uiux-figma/FIG-03.png` | `1873×1040` (`1.80`) | 334.5 KB | `SLIDE-READY` | Pustaka komponen standar pakai ulang (*KPI cards*, tabel berpaginasi, modal, grafik *monitoring*, pratinjau tiket/surat) |
| `PPT-FIG-04` | `../01-laporan-magang/gambar/02-uiux-figma/FIG-04.png` | `1678×806` (`2.08`) | 169.5 KB | `SLIDE-READY` | Rancangan 13 varian status aktif navigasi global *2-Tier Sidebar* lintas 6 modul bisnis + *RBAC* |

### C. Perancangan Sistem (DFD Konteks & Physical ERD)

| ID | Jalur Relatif dari `06-pptx/` | Resolusi & Rasio | Ukuran | Kelayakan | Deskripsi & Rekomendasi Slide |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `PPT-SYS-01` | `../01-laporan-magang/gambar/03-dc-ops/00-dfd-konteks-dc-ops.png` | `2352×729` (`3.23`) | 189.9 KB | `COMPOSITE-WIDE` | DFD Konteks (Level 0) interaksi aktor internal & subsistem eksternal dengan modul *DC Ops*; cocok sebagai *wide strip* |
| `PPT-SYS-02` | `../01-laporan-magang/gambar/03-dc-ops/00-physical-erd-dc-ops.png` | `2352×4206` (`0.56`) | 467.7 KB | `REBUILD-NATIVE` | *Physical ERD* 12 tabel inti *DataCenterOps*; terlalu vertikal untuk slide — rangkum relasi domainnya dengan diagram *native* PowerPoint |

### D. Tangkapan Layar Unggulan Modul *Data Center Operations* (Klaster 1–5)

| ID | Klaster | Jalur Relatif dari `06-pptx/` | Resolusi & Rasio | Ukuran | Kelayakan | Deskripsi Visual & Nilai Jual Sidang |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| `PPT-K1-01` | K1 | `../01-laporan-magang/gambar/03-dc-ops/k1-site-room-detail.png` | `1919×1079` (`1.78`) | 550.9 KB | `SLIDE-READY` | *SiteDetailPage*: peta lokasi fasilitas, ringkasan ruangan, dan kapasitas gedung |
| `PPT-K1-02` | K1 | `../01-laporan-magang/gambar/03-dc-ops/k1-rack-detail.png` | `1919×1079` (`1.78`) | 263.6 KB | `SLIDE-READY` | *RackDetailPage*: utilisasi ruang 42U, daya listrik `5000 W`, dan peringatan *Delete Guard* |
| `PPT-K1-03` | K1 | `../01-laporan-magang/gambar/03-dc-ops/k1-rack-visual-42u.png` | `1919×1079` (`1.78`) | 301.4 KB | `SLIDE-READY` | **Unggulan K1:** Modal interaktif *RackVisualPicker 42U* (*front/rear elevation grid*) pencegah *double booking* slot U |
| `PPT-K2-01` | K2 | `../01-laporan-magang/gambar/03-dc-ops/k2-network-port-modal.png` | `1919×1079` (`1.78`) | 312.7 KB | `SLIDE-READY` | *NetworkPortListPage* + modal pendaftaran *port* dengan validasi format *MAC/IP* & keunikan per perangkat |
| `PPT-K2-02` | K2 | `../01-laporan-magang/gambar/03-dc-ops/k2-cross-connect-ipam.png` | `1919×1077` (`1.78`) | 228.5 KB | `SLIDE-READY` | **Unggulan K2:** Katalog jalur *Cross-Connect* lintas rak/panel *OTB* & integrasi alokasi *IPAM* |
| `PPT-K3-01` | K3 | `../01-laporan-magang/gambar/03-dc-ops/k3-dashboard-telemetri.png` | `1872×968` (`1.93`) | 168.0 KB | `SLIDE-READY` | **Unggulan K3:** Dasbor NOC & grafik telemetri seluruh rak berbasis evaluasi *Dual-Bounds ASHRAE TC 9.9* |
| `PPT-K3-02` | K3 | `../01-laporan-magang/gambar/03-dc-ops/k3-cctv-monitoring-list.png` | `1920×1080` (`1.78`) | 574.5 KB | `SLIDE-READY` | Kisi pemantauan kamera CCTV lorong/rak berformat *HLS* simultan beserta status konektivitas |
| `PPT-K3-03` | K3 | `../01-laporan-magang/gambar/03-dc-ops/k3-cctv-hls-modal.png` | `1920×1080` (`1.78`) | 1160.1 KB | `SLIDE-READY` | **Unggulan K3:** Modal *HlsPlayer* dengan penyamaran *Masked Stream URL* (`source_url_masked`) & proteksi *Anti-SSRF* |
| `PPT-K3-04` | K3 | `../01-laporan-magang/gambar/03-dc-ops/k3-cctv-simulasi-obs-mediamtx.jpg` | `1599×899` (`1.78`) | 116.2 KB | `SLIDE-READY` | Bukti simulasi fisik transmisi *RTMP* ke *HLS* memakai *OBS Studio* dan peladen *MediaMTX* |
| `PPT-K4-01` | K4 | `../01-laporan-magang/gambar/03-dc-ops/k4-work-order-ticket.png` | `1919×1079` (`1.78`) | 266.2 KB | `SLIDE-READY` | **Unggulan K4:** Halaman *Work Order* & *Remote Hands* menampilkan antrean *Sales Order* serta progres instalasi |
| `PPT-K4-02` | K4 | `../01-laporan-magang/gambar/03-dc-ops/k4-usage-surat-dc.png` | `1919×1078` (`1.78`) | 267.4 KB | `SLIDE-READY` | **Unggulan K4:** *Usage Records & Billing* ke modul *Finance* dan penerbitan dokumen *Surat Operasional DC* |
| `PPT-K5-01` | K5 | `../01-laporan-magang/gambar/03-dc-ops/k5-flowchart-verifikasi-6-lapis.png` | `2164×1768` (`1.22`) | 226.2 KB | `SLIDE-READY` | Diagram alur transaksi `lockForUpdate()` & pipa verifikasi 6 lapis *anti-replay* |
| `PPT-K5-02` | K5 | `../01-laporan-magang/gambar/03-dc-ops/k5-ebadge-lifecycle-komposit.png` | `2599×964` (`2.70`) | 500.2 KB | `COMPOSITE-WIDE` | **Unggulan K5:** Komposit siklus hidup *E-Badge* tiket `VP-202611-0004` (`TERJADWAL` -> `DI FASILITAS` *fail-closed*) |
| `PPT-K5-03` | K5 | `../01-laporan-magang/gambar/03-dc-ops/k5-scanner-antireplay-komposit.png` | `3148×1954` (`1.61`) | 688.1 KB | `SLIDE-READY` | **Unggulan K5:** Komposit 3 panel *Scanner Pos Jaga* (`VP-202611-0004`): penyamaran token, *check-in* + *Live Headcount*, dan penolakan *replay* HTTP `409` |
| `PPT-K5-04` | K5 | `../02-laporan-pkl/gambar/klaster-5/01-visitor-pass-ticket.png` & `02-scanner-guard-pos.png` | `1919×1079` (`1.78`) | 411 / 269 KB | `SLIDE-READY` | Alternatif *single-view* 16:9 penuh (*E-Badge* & *Scanner Guard*) dari `02-laporan-pkl/gambar/klaster-5/` jika diperlukan tata letak bersebelahan |

### E. Titik Integrasi Lintas Modul Tim ERP (*Batas Klaim: Modul Dikembangkan Tim Kolaborator*)

| ID | Jalur Relatif dari `06-pptx/` | Resolusi & Rasio | Ukuran | Kelayakan | Titik Integrasi dengan *Data Center Operations* |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `PPT-INT-01` | `../01-laporan-magang/gambar/04-integrasi-tim/INT-UI-01.png` | `1873×972` (`1.93`) | 161.5 KB | `SLIDE-READY` | *CorePlatform* — halaman *Organization* (`MSDC-SBY`), isolasi `X-Organization-Id`, *OAuth2*, *RBAC*, *API Key IoT* |
| `PPT-INT-02` | `../01-laporan-magang/gambar/04-integrasi-tim/INT-UI-02.png` | `1874×967` (`1.94`) | 199.9 KB | `SLIDE-READY` | *CRM & Sales* — halaman *Customer* (17 *customer* aktif), pemasok kontrak sewa rak & *Sales Order* -> *Work Order* |
| `PPT-INT-03` | `../01-laporan-magang/gambar/04-integrasi-tim/INT-UI-03.png` | `1877×968` (`1.94`) | 182.1 KB | `SLIDE-READY` | *Finance & Accounting* — halaman *AR Piutang Customer* (26 *invoice*), penerima agregasi *Usage Billing* & aset tetap |
| `PPT-INT-04` | `../01-laporan-magang/gambar/04-integrasi-tim/INT-UI-04.png` | `1877×968` (`1.94`) | 217.7 KB | `SLIDE-READY` | *HR & Service Support* — halaman *Shift Roster* (`DC-SBY-02`), sinkronisasi jadwal *shift* teknisi lapangan |

### F. Bukti Pengujian Otomatis (*PHPUnit*) & Kontrak *RESTful API* (*Postman*)

| ID | Jalur Relatif dari `06-pptx/` | Resolusi & Rasio | Ukuran | Kelayakan | Bukti Verifikasi |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `PPT-TST-01` | `../01-laporan-magang/gambar/05-pengujian/04-phpunit-automated-tests.png` | `1535×863` (`1.78`) | 342.6 KB | `SLIDE-READY` | **Bukti Utama:** Terminal *PowerShell* eksekusi *PHPUnit* Laravel (`11 suites`, `170 skenario`, `1.149 assertions`, 100% *PASS*) |
| `PPT-TST-02` | `../01-laporan-magang/gambar/05-pengujian/01-postman-happy-path-200.png` | `1535×863` (`1.78`) | 231.9 KB | `SLIDE-READY` | *Postman* skenario *happy path* (`HTTP 200 OK`) pada `GET /v1/data-center-ops/dashboard/details` |
| `PPT-TST-03` | `../01-laporan-magang/gambar/05-pengujian/02-postman-validation-422.png` | `1535×861` (`1.78`) | 243.5 KB | `SLIDE-READY` | *Postman* penolakan validasi masukan (`HTTP 422 Unprocessable Entity`) pada pendaftaran rak |
| `PPT-TST-04` | `../01-laporan-magang/gambar/05-pengujian/03-postman-security-409.png` | `1535×863` (`1.78`) | 213.8 KB | `SLIDE-READY` | *Postman* proteksi *Allocation Guard* (`HTTP 409 Conflict`) terhadap penghapusan subnet *IPAM* aktif |

### G. Dokumentasi Kegiatan WFO & *User Acceptance Testing* (UAT) di Graha Pena JTV

| ID | Jalur Relatif dari `06-pptx/` | Resolusi & Rasio | Ukuran | Kelayakan | Momen Dokumentasi |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `PPT-WFO-01` | `../01-laporan-magang/gambar/06-wfo/1.jpeg` | `4032×2268` (`1.78`) | 931.8 KB | `PHOTO-16:9` | Sesi *code review* & demonstrasi dasbor *MSDC ERP* bersama Pembimbing Lapangan di Graha Pena |
| `PPT-WFO-02` | `../01-laporan-magang/gambar/06-wfo/2.jpeg` | `4032×2268` (`1.78`) | 823.3 KB | `PHOTO-16:9` | Pengujian langsung *User Acceptance Testing* (UAT) pada peladen *staging* oleh Pembimbing Lapangan JTV |
| `PPT-WFO-03` | `../01-laporan-magang/gambar/06-wfo/3.jpeg` | `4032×2268` (`1.78`) | 685.8 KB | `PHOTO-16:9` | Diskusi teknis & koordinasi lintas tim WFO di ruang rapat Unit IT PT JTV |
| `PPT-WFO-04` | `../01-laporan-magang/gambar/06-wfo/5.jpeg` | `4032×2268` (`1.78`) | 859.6 KB | `PHOTO-16:9` | Evaluasi bersama tampilan dasbor sistem pada layar proyektor ruang rapat Unit IT JTV |
| `PPT-WFO-05` | `../01-laporan-magang/gambar/06-wfo/6.jpeg` | `4032×2268` (`1.78`) | 881.5 KB | `PHOTO-16:9` | Pengarahan, evaluasi mingguan, dan koordinasi lintas tim bersama Pembimbing Lapangan |

---

## 3. Catatan Aset Referensi Diagram Vertikal (Tidak Ditempel Utuh ke Slide)

Lima diagram arsitektur *fullstack* klaster di bawah ini tersedia di `../01-laporan-magang/gambar/03-dc-ops/` (dan cerminnya di `../02-laporan-pkl/gambar/`), namun memiliki rasio aspek sangat vertikal (`0.29` hingga `0.79`). Untuk menghindari teks yang terlalu kecil di layar proyektor, diagram-diagram ini dipakai sebagai **rujukan alur teknis** untuk membangun diagram arsitektur *native* PowerPoint yang bersih:

1. `../01-laporan-magang/gambar/03-dc-ops/k1-arsitektur-fasilitas-fisik.png` (`2352×8037`, rasio `0.29`)
2. `../01-laporan-magang/gambar/03-dc-ops/k2-arsitektur-jaringan-pengkabelan.png` (`2352×6105`, rasio `0.39`)
3. `../01-laporan-magang/gambar/03-dc-ops/k3-arsitektur-telemetri.png` (`1941×3609`, rasio `0.54`)
4. `../01-laporan-magang/gambar/03-dc-ops/k4-arsitektur-operasional-dokumen.png` (`2352×4188`, rasio `0.56`)
5. `../01-laporan-magang/gambar/03-dc-ops/k5-arsitektur-keamanan-akses.png` (`2352×2964`, rasio `0.79`)

---

## 4. Peta Sumber Konten Tekstual (*Single Source of Truth*)

Setiap angka, spesifikasi teknis, dan klaim pada dek Tahap 2 wajib mengambil sumber dari berkas final berikut:

| Source ID | Jalur Relatif dari `06-pptx/` | Cakupan Fakta & Metrik Kunci |
| :--- | :--- | :--- |
| `SRC-META-01` | `../01-laporan-magang/metadata.yml` | Judul resmi PKL Konversi, NPM, dosen pembimbing, pembimbing lapangan, pejabat pengesahan, No. PKS |
| `SRC-META-02` | `../02-laporan-pkl/metadata.yml` | Judul resmi Laporan Akhir Magang Mandiri (`REKAYASA MODUL DATA CENTER OPERATIONS...`) |
| `SRC-MAG-B1` | `../01-laporan-magang/chapters/bab1-pendahuluan.md` | Latar belakang masalah kolokasi JTV, rumusan masalah, tujuan, dan batasan proyek |
| `SRC-MAG-B2` | `../01-laporan-magang/chapters/bab2-gambaran-umum.md` | Profil PT JTV, sejarah, struktur organisasi Direktorat Teknik & Unit IT |
| `SRC-MAG-B3` | `../01-laporan-magang/chapters/bab3-pelaksanaan.md` | Periode magang (10 Ags – 23 Des 2026), metodologi SDLC/Agile, DFD Konteks, *Physical ERD* 12 tabel |
| `SRC-MAG-B4` | `../01-laporan-magang/chapters/bab4-hasil-dan-pembahasan.md` | *Design System* Figma, *2-Tier Sidebar*, implementasi 5 klaster *DC Ops*, integrasi lintas modul, *PHPUnit* (11 *suites* / 170 skenario / 1.149 *assertions*), *Postman*, & UAT *staging* |
| `SRC-MAG-B5` | `../01-laporan-magang/chapters/bab5-penutup.md` | Kesimpulan terukur dan saran pengembangan lanjutan |
| `SRC-PKL-B3` | `../02-laporan-pkl/chapters/bab3-pelaksanaan-proyek.md` | Detail teknis tambahan implementasi Klaster 1–5 & bukti *API testing* |
| `SRC-BEDAH` | `../00-bedah-klaster/data-center-ops/md/` | Bank pertanyaan sidang penguji & jejak kode *fullstack* mendalam tiap klaster (bahan *Speaker Notes* & *Slide Appendix Q&A*) |
