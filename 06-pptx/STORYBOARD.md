# STORYBOARD: Rancangan 14 Slide Presentasi Sidang PKL Konversi (Gaya Minimalis)

**Penyaji:** Muhammad Akmal Firmansyah (NPM `24081010291`)
**Program Studi:** Informatika — Fakultas Ilmu Komputer, UPN "Veteran" Jawa Timur
**Mitra Industri:** PT Jawa Pos Media Televisi (JTV), Graha Pena Surabaya
**Pembimbing:** Ardhon Rakhmadi, S.Tr.T., M.Kom. (Dosen Pembimbing) & M. Triman Prasodjo, S.T. (Pembimbing Lapangan JTV)
**Target Durasi:** **13–15 menit** (14 slide padat, bebas *wall of text*, gaya minimalis [`TEMPLATE-ANALYSIS.md`](TEMPLATE-ANALYSIS.md))
**Status Pembangunan:** **Gelombang 1 (Slide 01–06)** dan **Gelombang 2A (Slide 07–11)** terbangun; **Gelombang 2B (Slide 12–14)** menyusul setelah evaluasi visual Slide 07–11.

---

## 1. Peta Ringkas 14 Slide Sidang

|     No.     |   Gelombang   | Judul Slide                                                                                              | Pola Layout Minimalis                                                              | Aset Gambar Aktual (`ASSET-INVENTORY.md`)                   |  Durasi  |
| :----------: | :-----------: | :------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------- | :------------------------------------------------------------ | :------: |
| **01** | **G1** | Rancang Bangun Ekosistem Enterprise ERP Data Center (MSDC) Berbasis Arsitektur Modular Laravel dan React | **P1** — Cover Minimalis Navy `#002655`                                   | `PPT-ID-01`, `04`, `05`, `06`, `02`                 | `0:35` |
| **02** | **G1** | Profil PT JTV & Alasan Proyek MSDC ERP Dibangun                                                          | **P2** — Grid `2×2` Kartu Tint (`#FFFFFF`)                             | *4 Kartu Visi, Misi, MSDC, Peran*                           | `0:55` |
| **03** | **G1** | 5 Kendala Operasional Awal yang Mendorong Pembangunan MSDC ERP                                           | **P3** — Grid 3-Atas + 2-Bawah Terpusat (`#F8FAFC`)                       | *5 Kartu Kendala → Solusi native*                          | `1:00` |
| **04** | **G1** | Peran, Tech Stack, Metodologi & Keselarasan MK Konversi                                                  | **P4-Stack** — 2 Kolom (Stack & MK) + Strip Metodologi (`#FFFFFF`)        | *Kartu Posisi, Tech Stack, 3 MK Inti MG220, & Alur 5 Tahap* | `1:00` |
| **05** | **G1** | Design System & Navigasi Global 2-Tier Sidebar                                                           | **P4** — Kiri 3 Blok + Kanan Galeri 3 Gambar (`#FFFFFF`)                  | `PPT-FIG-02`, `PPT-FIG-03`, `PPT-FIG-04`                | `1:00` |
| **06** | **G1** | Alur Kerja Arsitektur Terpisah (Decoupled) Laravel 12 & React 18                                         | **P5-Flow** — KPI Strip + Diagram Alur 3 Lapisan + Peta Aktor (`#F8FAFC`) | *Diagram alur native 3 lapis + 6 aktor*                     | `1:00` |
| **07** | **G2A** | Klaster 1 & 2: Penataan Ruang Rak 42U, Jalur Kabel, dan Alamat IP                                        | **P6** — 2 Kartu Atas + 2 Screenshot Bawah (`#FFFFFF`)                    | `PPT-K1-03`, `PPT-K2-02`                                  | `1:10` |
| **08** | **G2A** | Klaster 3: Deteksi Suhu Dua Arah ASHRAE & Siaran CCTV Aman                                               | **P7** — 2 Kartu (Badge Status) + 2 Screenshot (`#F8FAFC`)                | `PPT-K3-01`, `PPT-K3-03`                                  | `1:10` |
| **09** | **G2A** | Klaster 4: Menyatukan Tiket Layanan, Perintah Kerja, Tagihan, & Surat DC                                 | **P8** — 3 Kartu Bernomor + 2 Screenshot (`#FFFFFF`)                      | `PPT-K4-01`, `PPT-K4-02`                                  | `1:05` |
| **10** | **G2A** | Klaster 5: Izin Kunjungan QR Sekali Pakai & Verifikasi 6 Lapis Pos Jaga                                  | **P9** — Kartu Kontras Navy/Putih + 2 Bukti (`#F8FAFC`)                   | `PPT-K5-02`, `PPT-K5-03`                                  | `1:15` |
| **11** | **G2A** | Integrasi Kontrak API dengan Empat Modul Mitra ERP                                                       | **P6** — Grid `2×2` Kartu + 4 Screenshot Staging (`#FFFFFF`)           | `PPT-INT-01` s.d. `PPT-INT-04`                            | `1:00` |
| **12** |      G2B      | Verifikasi Kualitas PHPUnit (11 Suite) & Kontrak Postman                                                 | **P10** — Tabel Uji Ringkas + 2 Bukti (`#F8FAFC`)                         | `PPT-TST-01`, `PPT-TST-04`                                | `1:05` |
| **13** |      G2B      | Validasi UAT Staging (8/8) & Rekognisi 6 MK Paket MG220                                                  | **P11** — Tabel 6 MK + Strip/Foto UAT (`#FFFFFF`)                         | `PPT-WFO-02`                                                | `1:00` |
| **14** |      G2B      | Kesimpulan, Saran Lanjutan, & Sesi Tanya Jawab                                                           | **P12** — Penutup Navy 2 Kartu `#0A366C`                                  | *Minimalis bersih*                                          | `0:50` |

*Total estimasi penyampaian: **±14 menit 00 detik**.*

---

## 2. Rincian Gelombang 1 (Slide 01 s.d. Slide 06 — Siap Build)

### Slide 01 — Cover Minimalis (`P1`, latar `#002655`)

- **Kicker:** `SEMINAR HASIL / SIDANG PKL KONVERSI • INFORMATIKA UPN "VETERAN" JAWA TIMUR` (`#FF6C00`)
- **Judul:** Rancang Bangun Ekosistem Enterprise ERP Data Center (MSDC) Berbasis Arsitektur Modular Laravel dan React
- **Subjudul:** Pada PT Jawa Pos Media Televisi (JTV) Surabaya *(tanpa nomor PKS)*
- **Identitas Kiri:** **Muhammad Akmal Firmansyah (NPM: 24081010291)** — *Fullstack Developer • Unit IT Direktorat Teknik JTV • Senin, 14 Desember 2026*
- **Pembimbing Kanan:** **Dosen Pembimbing:** Ardhon Rakhmadi, S.Tr.T., M.Kom. | **Pembimbing Lapangan:** M. Triman Prasodjo, S.T.
- **Aset Visual (1 baris horizontal rapi dalam *pill* putih elegan di pojok kanan atas, sejajar sumbu tengah *kicker*):**
  - `PPT-ID-01` (`../01-laporan-magang/gambar/01-profil/logo-upn.png`) — UPN "Veteran" Jawa Timur
  - `PPT-ID-04` (`../01-laporan-magang/gambar/01-profil/Logo-Tut-Wuri-Handayani-PNG-Warna.webp`) — Tut Wuri Handayani
  - `PPT-ID-05` (`../01-laporan-magang/gambar/01-profil/logo-BLU-Speed.png`) — BLU Speed
  - `PPT-ID-06` (`../01-laporan-magang/gambar/01-profil/Primary_Horizontal-Logo.png`) — Diktisaintek Berdampak
  - *(garis pemisah halus)* → `PPT-ID-02` (`../01-laporan-magang/gambar/01-profil/logo-jtv.png`) — PT Jawa Pos Media Televisi (JTV)
- **Speaker Notes:**
  > "Selamat pagi/siang Bapak/Ibu dosen penguji dan pembimbing. Saya Muhammad Akmal Firmansyah, NPM 24081010291. Hari ini saya mempresentasikan hasil Praktik Kerja Lapangan Konversi selama 20 minggu sebagai Fullstack Developer di Unit IT PT Jawa Pos Media Televisi (JTV) Surabaya dengan judul Rancang Bangun Ekosistem Enterprise ERP Data Center (MSDC) Berbasis Arsitektur Modular Laravel dan React."
  >

### Slide 02 — Profil PT JTV & Alasan Proyek MSDC ERP Dibangun (`P2`, latar `#FFFFFF`, Grid `2×2`)

- **Kicker:** `PROFIL MITRA & LATAR PROYEK`
- **Judul:** Profil PT JTV & Alasan Proyek MSDC ERP Dibangun
- **4 Kartu Bersih (`2×2`, masing-masing 2 poin singkat ber-bullet rapi):**
  1. **Visi PT JTV** (`VISI`, `#F8FAFC`):
     - Pelopor **televisi swasta regional** pertama di Indonesia (Jawa Pos Group, sejak 2001).
     - Bertransformasi menjadi media sekaligus **penyedia infrastruktur TI** yang inovatif dan berdaya saing.
  2. **Misi Mitra** (`MISI`, `#F8FAFC`):
     - Menyajikan siaran dan konten digital yang dekat dengan **kearifan lokal Jawa Timur**.
     - Menghadirkan layanan **pusat data komersial** yang andal, aman, dan dikelola secara transparan.
  3. **Mengapa Proyek Ini Diberikan?** (`MSDC`, `#FFF7ED` + aksen atas `#FF6C00`):
     - Merespons **transformasi digital**, JTV merintis unit bisnis baru (*startup* internal) berupa **sewa ruang server (*Micro Scale Data Center*)** di Graha Pena.
     - Karena lini usaha masih baru dan **belum ada sistem terpadu**, JTV menugaskan pembangunan **MSDC ERP dari nol**.
  4. **Peran Saya di Proyek** (`TIM 3`, `#F0F4F8`):
     - Ditempatkan di **Unit IT Direktorat Teknik** (hibrida Senin–Jumat) sebagai ***Fullstack Developer* Tim 3**.
     - Fokus membangun **standar tampilan lintas modul** dan **modul inti operasional ruang peladen** (*Data Center Operations*) yang terhubung dengan tim lain.
- **Aset Visual:** 4 kartu minimalis berbingkai lembut dengan lencana `VISI`, `MISI`, `MSDC`, `TIM 3` serta penekanan aksen oranye `#FF6C00` pada Kartu 3 (*Mengapa Proyek Ini Diberikan?*).
- **Speaker Notes:**
  > "Sebelum masuk ke teknis sistem, saya ingin menjelaskan singkat profil mitra dan alasan proyek ini ada. PT Jawa Pos Media Televisi atau JTV adalah televisi swasta regional pertama di Indonesia di bawah Jawa Pos Group yang berdiri sejak 2001. Seiring perkembangan teknologi digital, JTV tidak hanya berhenti di penyiaran televisi—mereka merintis lini bisnis baru, semacam startup internal di Graha Pena Surabaya, yaitu layanan penyewaan ruang server atau Micro Scale Data Center (MSDC). Nah, karena bisnis pusat data ini masih baru dirintis, JTV belum punya aplikasi terpadu untuk mengelolanya. Dari situlah proyek ini diberikan kepada kami untuk membangun ekosistem MSDC ERP dari nol. Di Unit IT Direktorat Teknik JTV, saya tergabung di Tim 3 sebagai Fullstack Developer. Fokus utama saya ada dua: membuat standar tampilan agar aplikasi lintas tim seragam, dan membangun penuh modul inti operasional ruang peladen dari sisi tampilan hingga server. Lalu, kendala apa saja di lapangan yang harus diselesaikan sistem baru ini? Mari kita lihat di slide berikutnya."
  >

### Slide 03 — 5 Kendala Operasional Awal yang Mendorong Pembangunan MSDC ERP (`P3`, latar `#F8FAFC`, Grid 3-Atas + 2-Bawah Terpusat)

- **Kicker:** `LATAR BELAKANG MASALAH`
- **Judul Aksi:** 5 Kendala Operasional Awal yang Mendorong Pembangunan MSDC ERP
- **Subjudul:** Menjawab kebutuhan sistem terintegrasi dari awal agar operasional ruang peladen lebih akurat, efisien, dan aman.
- **5 Kartu Ringkas (`Kendala:` → `→ Solusi:`, lugas & bebas jargon mentah):**
  1. **01 — Risiko Bentrok Ruang Rak 42U**
     - *Kendala:* Slot rak masih dicatat terpisah sehingga rawan dipesan ganda atau terhapus saat kontrak masih aktif.
     - *→ Solusi:* Peta visual rak 42U dengan penguncian alokasi otomatis dan pengaman penghapusan aset.
  2. **02 — Pelacakan Kabel & Alamat IP Lambat**
     - *Kendala:* Catatan perangkat, kabel jaringan, OTB, dan alamat IP tersebar sehingga menyulitkan pelacakan saat gangguan.
     - *→ Solusi:* Katalog konektivitas dan manajemen IP (IPAM) terpusat dengan validasi otomatis.
  3. **03 — Pantauan Suhu & CCTV Terpisah**
     - *Kendala:* Pengecekan suhu ruangan masih manual dan tayangan CCTV berdiri sendiri di luar layar operator NOC.
     - *→ Solusi:* Dasbor pemantauan suhu otomatis (batas aman atas–bawah) terintegrasi siaran CCTV langsung.
  4. **04 — Selisih Tagihan & Berkas Manual**
     - *Kendala:* Durasi bantuan teknisi (Remote Hands) kerap luput tercatat untuk tagihan, sedangkan berita acara kertas rawan tercecer.
     - *→ Solusi:* Tiket layanan, perintah kerja terhubung kontrak, rekap tagihan otomatis, dan surat digital ber-QR.
  5. **05 — Akses Tamu Rentan & Tampilan Tak Seragam**
     - *Kendala:* Buku tamu atau QR statis mudah digandakan, sementara modul ERP lintas tim belum punya standar tampilan bersama.
     - *→ Solusi:* Izin kunjungan QR sekali pakai (anti-replay), pemindai pos jaga, serta Design System bersama.
- **Aset Visual:** 5 kartu putih bersih (`#FFFFFF`, tepi `#E2E8F0`) berpola 3 atas + 2 bawah terpusat dengan lencana nomor oranye dan strip solusi lembut.
- **Speaker Notes:**
  > "Setelah melihat rencana JTV merintis layanan Micro Scale Data Center, pertanyaan utamanya adalah: kendala apa yang terjadi di lapangan sehingga sistem ini perlu dibangun dari awal? Dari observasi ruang peladen, ada lima masalah utama. Pertama, pencatatan slot rak 42U masih terpisah sehingga berisiko terjadi pemesanan ganda atau data terhapus padahal kontrak pelanggan masih berjalan. Kedua, data perangkat, kabel, dan alamat IP tersebar di berkas berbeda sehingga teknisi lambat melacak jalur saat ada gangguan. Ketiga, pemantauan suhu ruangan dan kamera CCTV masih terpisah dari ruang kendali NOC, sehingga perubahan suhu ekstrem rawan terlambat terdeteksi. Keempat, jam kerja bantuan teknisi atau Remote Hands sering luput tercatat yang memicu selisih tagihan bulanan, sementara berita acara kertas mudah tercecer. Kelima, buku tamu dan kode QR statis rawan digandakan, ditambah lagi karena ERP ini dikerjakan beberapa tim, tanpa Design System bersama tampilannya tidak akan seragam. Kelima kendala inilah yang mendasari pembangunan MSDC ERP dari awal agar operasional ruang peladen lebih efisien, akurat, dan siap diaudit."
  >

### Slide 04 — Peran, Tech Stack, Metodologi & Keselarasan MK Konversi (`P4-Stack`, latar `#FFFFFF`, 2 Kolom + Strip Metodologi)

- **Kicker:** `PERAN, TECH STACK & KONVERSI MK`
- **Judul:** Peran, Tech Stack, Metodologi & Keselarasan MK Konversi
- **Kolom Kiri — Posisi & Tech Stack Utama:**
  - **Posisi (`#002655`):** Fullstack Developer — Modul Data Center Operations (Tim 3)
  - **Tech Stack (`#F8FAFC`):**
    - **UI/UX Design:** Figma (*Design System* korporat, *2-Tier Sidebar*, prototipe 5 klaster).
    - **Frontend Web:** React 18, TypeScript 5.6, Vite, Tailwind CSS, TanStack Query, Axios.
    - **Backend & API:** Laravel 12 Modular (`PHP 8.4`), *RESTful JSON*, OAuth2 Passport, RBAC.
    - **Data & Media:** MySQL 8 (12 tabel `dc_*`), MediaMTX + HLS (`hls.js`), `ffprobe`.
    - **QA & Kolaborasi:** PHPUnit (11 *suite*), Postman, Git *Branch/PR*, UAT *Staging*.
- **Kolom Kanan — Keselarasan Mata Kuliah Konversi (`MG220 • 20 SKS`):**
  1. **Analisis Kebutuhan (`IF261206`):** Observasi lapangan, spesifikasi FR/NFR (ASHRAE, TIA-942, ISO 27001), DFD Konteks, & *user flow*.
  2. **Pemrograman Framework (`IF261208`):** Laravel 12 modular (*Controller–Service*, *Multi-Tenancy*) & *Component-Driven UI* React 18 + PHPUnit.
  3. **Pemrograman API (`IF261217`):** Kontrak *RESTful API* `/api/v1/`, keamanan OAuth2/RBAC/API-Key, integrasi 4 modul mitra, & uji Postman.
- **Strip Bawah Full-Width — Metodologi Kerja (5 Tahap Berurutan):**
  - `1. Analisis Kebutuhan` → `2. Perancangan UI/UX` → `3. Implementasi Fullstack` → `4. Integrasi API` → `5. Pengujian & UAT`
- **Speaker Notes:**
  > "Untuk menyelesaikan kelima kendala tadi, saya bekerja sebagai Fullstack Developer Tim 3 dengan fokus pada modul Data Center Operations. Dari sisi tech stack, perancangan antarmuka memakai Figma, sisi frontend menggunakan React 18, TypeScript 5.6, Vite, Tailwind CSS, TanStack Query, dan Axios, sedangkan sisi backend memakai Laravel 12 modular di atas PHP 8.4 dengan MySQL 8, OAuth2 Passport, serta MediaMTX dan hls.js untuk siaran CCTV. Untuk pengujian dan kolaborasi, saya memakai PHPUnit, Postman, dan Git. Seluruh tahapan kerja dari analisis kebutuhan, perancangan UI/UX, implementasi fullstack, integrasi API, hingga pengujian ini selaras langsung dengan mata kuliah konversi paket MG220 sebesar 20 SKS, khususnya Analisis Kebutuhan, Pemrograman Framework, dan Pemrograman API."
  >

### Slide 05 — Design System & Navigasi Global 2-Tier Sidebar (`P4`, latar `#FFFFFF`, Kiri 3 Blok + Kanan Galeri 3 Gambar)

- **Kicker:** `FONDASI UI/UX FIGMA`
- **Judul:** Design System & Navigasi Global 2-Tier Sidebar
- **3 Blok Ringkas Kiri (`#F8FAFC`, teknis namun lugas & mudah dipahami):**
  1. **Palet Warna & Identitas JTV:** Memadukan warna biru–jingga khas JTV dengan warna pembeda modul ERP serta penanda status (normal, peringatan, kritis) agar kondisi ruang peladen cepat terbaca.
  2. **Tipografi & Komponen Siap Pakai:** Huruf *Inter* untuk judul dan angka KPI serta *Poppins* untuk tabel dan formulir, dilengkapi komponen kartu, tabel, dan modal standar agar antarmuka antar-tim seragam.
  3. **Navigasi 2-Tier Sidebar Berbasis Peran:** Memisahkan 6 modul utama ERP di *Tier 1* dari 18 sub-menu *Data Center Ops* di *Tier 2*, dengan penyaringan menu otomatis sesuai hak akses (RBAC).
- **Galeri Kanan (3 Gambar Terbingkai `#CBD5E1` + Caption):**
  - `PPT-FIG-02`: `../01-laporan-magang/gambar/02-uiux-figma/FIG-02.png` — *Palet Warna JTV & Tipografi*
  - `PPT-FIG-03`: `../01-laporan-magang/gambar/02-uiux-figma/FIG-03.png` — *Pustaka Komponen Antarmuka Siap Pakai*
  - `PPT-FIG-04`: `../01-laporan-magang/gambar/02-uiux-figma/FIG-04.png` — *Rancangan 13 Varian Navigasi 2-Tier Sidebar Lintas Modul*
- **Speaker Notes:**
  > "Masuk ke tahap pertama yang saya kerjakan, yaitu perancangan Design System dan pola navigasi antarmuka di Figma sebelum penulisan kode dimulai. Karena MSDC ERP ini dikembangkan oleh beberapa tim secara bersamaan, kami membutuhkan satu standar desain bersama agar tampilan seluruh modul tetap seragam. Pertama, dari sisi warna, saya mengadopsi identitas biru dan jingga khas JTV, ditambah warna pembeda tiap modul serta indikator status normal, peringatan, dan kritis agar operator NOC bisa membaca kondisi ruang peladen secara cepat. Kedua, untuk keterbacaan data operasional yang padat, saya memasangkan font Inter untuk judul dan angka KPI dengan Poppins untuk isi tabel dan formulir, lalu menyusun pustaka komponen siap pakai seperti kartu, tabel, dan modal yang bisa langsung digunakan ulang. Ketiga, agar menu yang banyak tidak menumpuk dalam satu daftar panjang, saya merancang navigasi 2-Tier Sidebar: kolom pertama menampilkan enam modul utama ERP, sedangkan kolom kedua menampilkan delapan belas sub-menu khusus modul Data Center Operations yang otomatis menyesuaikan hak akses tiap peran pengguna."
  >

### Slide 06 — Alur Kerja Arsitektur Terpisah (Decoupled) Laravel 12 & React 18 (`P5-Flow`, latar `#F8FAFC`, KPI Strip + Alur 3 Lapisan + Peta Aktor)

- **Kicker:** `ARSITEKTUR SISTEM`
- **Judul:** Alur Kerja Arsitektur Terpisah (Decoupled) Laravel 12 & React 18
- **Strip KPI Navy (`#002655`, 4 Angka Skala):**
  - **`5`** Klaster DC Ops | **`12`** Tabel Inti MySQL | **`18`** Sub-Menu Modul | **`4`** Modul Mitra Terhubung
- **Diagram Alur Visual 3 Lapisan (Kiri → Kanan, terhubung panah `⇄ REST API` dan `⇄ Transaksi`):**
  1. **Tampilan Web (Frontend)** — `React 18 • TypeScript • Vite`: antarmuka interaktif (rak 42U, CCTV, scanner QR), kirim token login & identitas organisasi otomatis, *caching* data lokal agar cepat.
  2. **Peladen & Logika (Backend)** — `Laravel 12 Modular • PHP 8.4`: kode terisolasi di modul *Data Center Ops*, pisah rute (*Controller*) & logika bisnis (*Service*), verifikasi login OAuth2, hak akses RBAC, & validasi input.
  3. **Basis Data & Layanan Luar** — `MySQL 8 • MediaMTX • IoT`: 12 tabel inti terpisah per organisasi (*multi-tenant*), kunci transaksi cegah bentrok rak & QR, terhubung sensor suhu, kamera CCTV, & 4 modul ERP.
- **Strip Bawah 2 Kartu (Peta Aktor & Koneksi — Pengganti DFD Mini agar Tajam di Proyektor):**
  - **Pengguna Internal:** `Petugas Satpam` (Scan QR Tamu) | `Teknisi NOC` (Rak, Suhu, CCTV) | `Manajer` (Persetujuan & Audit)
  - **Koneksi Eksternal:** `Pengunjung` (Daftar Mandiri) | `4 Modul ERP` (CRM, Finance, HR) | `IoT & CCTV` (Sensor & MediaMTX)
- **Speaker Notes:**
  > "Setelah desain antarmuka selesai, kita masuk ke cara kerja arsitektur sistemnya. Saya membangun modul Data Center Operations dengan pola arsitektur terpisah atau decoupled, jadi bagian tampilan web dan bagian server berdiri sendiri dan saling berkomunikasi lewat RESTful API berformat JSON. Alurnya sederhana, dari kiri ke kanan. Di sisi kiri ada Frontend berbasis React 18 dan TypeScript yang menangani tampilan interaktif seperti peta rak 42U, layar CCTV, dan pemindai QR, sambil otomatis mengirimkan token login di setiap permintaan. Permintaan itu masuk ke lapisan tengah, yaitu Backend Laravel 12 modular. Di sini kode modul saya terisolasi rapi, memisahkan pengatur rute dan logika bisnis, sekaligus memeriksa login OAuth2, hak akses RBAC, dan validasi data. Terakhir di sisi kanan, Backend menyimpan data ke 12 tabel MySQL yang terpisah per organisasi dengan penguncian transaksi agar alokasi rak dan scan QR tidak pernah bentrok, sekaligus terhubung ke sensor suhu IoT, server CCTV MediaMTX, dan empat modul ERP mitra. Di bagian bawah terlihat siapa saja penggunanya: Satpam, Teknisi NOC, dan Manajer di sisi internal, serta pengunjung dan sistem eksternal."
  >

---

## 3. Rincian Gelombang 2A (Slide 07 s.d. Slide 11 — Implementasi 5 Klaster & Integrasi)

### Slide 07 — Klaster 1 & 2: Penataan Ruang Rak 42U, Jalur Kabel, dan Alamat IP (`P6`, latar `#FFFFFF`)

- **Kicker:** `IMPLEMENTASI INTI • KLASTER 1 & 2`
- **Judul:** Klaster 1 & 2: Penataan Ruang Rak 42U, Jalur Kabel, dan Alamat IP
- **2 Kartu Atas (Ringkas, Maks. 3 Poin/Kartu):**
  - **K1 — Fasilitas Fisik & Rak 42U (*ANSI/TIA-942-C*):**
    - **Peta Rak Interaktif:** Menata Gedung, Ruangan, hingga slot rak U1–U42 lewat tampilan visual *RackVisualPicker*.
    - **Cegah Pesan Ganda:** Sistem mengunci slot otomatis saat transaksi agar dua pelanggan tidak memesan ruang yang sama.
    - **Pengaman Aset:** Rak yang masih terikat kontrak ditolak dihapus otomatis (`409`); pelepasan rak wajib disetujui manajer.
  - **K2 — Alur Konektivitas: Perangkat, Kabel, & Alamat IP:**
    - **1. Perangkat & Port:** Mencatat server terpasang beserta lubang port-nya dengan pengecekan otomatis format MAC dan IP.
    - **2. Kabel Cross-Connect & Panel OTB:** Mencatat jalur kabel penghubung dari port server menuju panel serat optik (OTB) yang langsung tertaut kontrak pelanggan.
    - **3. Alamat IP (IPAM):** Membagi daftar alamat IP otomatis dari blok jaringan, dan menolak hapus jika masih ada IP yang aktif dipakai (`409`).
- **2 Screenshot Bawah:**
  - `PPT-K1-03` (`../01-laporan-magang/gambar/03-dc-ops/k1-rack-visual-42u.png`) — *Pemilih Slot Rak 42U Interaktif (RackVisualPicker)*
  - `PPT-K2-02` (`../01-laporan-magang/gambar/03-dc-ops/k2-cross-connect-ipam.png`) — *Katalog Kabel Cross-Connect Tertaut Panel OTB & Kontrak*
- **Speaker Notes (Bridge Slide 06 → Slide 08):**
  > "Dari arsitektur tiga lapis tadi, sekarang kita masuk ke implementasi lima klaster Data Center Operations, dimulai dari fondasi fisiknya pada Klaster 1 dan Klaster 2. Di Klaster 1, sistem menata ruang fisik dari level gedung, ruangan, sampai posisi tiap slot rak U1 hingga U42 lewat tampilan visual RackVisualPicker di kiri bawah. Saat slot dipilih, sistem mengunci transaksi secara otomatis agar tidak terjadi pemesanan ganda, menolak penghapusan rak yang masih punya kontrak aktif, dan mewajibkan persetujuan manajer saat pelepasan rak. Setelah server mendapat tempat di rak, Klaster 2 mengatur cara server tersebut tersambung ke jaringan secara berurutan. Pertama, perangkat dan lubang port-nya didaftarkan dengan pengecekan otomatis format MAC dan IP. Kedua, jalur kabel fisiknya dicatat: kabel penghubung Cross-Connect ditarik dari port server menuju kotak panel serat optik atau OTB, dan langsung diikat ke nomor kontrak pelanggan seperti pada tampilan kanan bawah—jadi saat ada gangguan, teknisi langsung tahu ujung kabelnya milik siapa. Ketiga, agar server bisa berkomunikasi, modul IPAM membagi daftar alamat IP secara otomatis dari blok jaringan dan mencegah blok IP terhapus jika masih ada alamat yang aktif dipakai. Nah, setelah perangkat, kabel, dan IP sudah berjalan, tantangannya adalah menjaga ruang peladen tetap aman selama 24 jam lewat pemantauan suhu dan CCTV di Klaster 3."
  >

### Slide 08 — Klaster 3: Deteksi Suhu Dua Arah ASHRAE & Siaran CCTV Aman (`P7`, latar `#F8FAFC`)

- **Kicker:** `PEMANTAUAN NOC WAKTU NYATA • KLASTER 3`
- **Judul:** Klaster 3: Deteksi Suhu Dua Arah ASHRAE & Siaran CCTV Aman
- **2 Kartu Atas:**
  - **Dasbor NOC & Alur Suhu Dua Arah (*ASHRAE TC 9.9*):**
    - *3 Lencana Status:* `• Normal (18–27 °C)` | `• Warning (Mendekati Batas)` | `• Critical (Bahaya)`
    - **Alur Sensor IoT → API:** Sensor rak mengirim data suhu & kelembapan via API (`X-API-Key`) ke Laravel, lalu dasbor React memuat ringkasannya tiap 15 detik otomatis.
    - **Deteksi Dua Arah (ASHRAE):** Mengawasi rentang `18–27 °C` & `40–60% RH`—mendeteksi terlalu panas maupun terlalu dingin/kering (misal `RACK-00004`: `14 °C / 25%` *Critical*).
    - **Anti Banjir Alarm & Piket:** Menyaring peringatan berulang (*deduplikasi*) dan menampilkan jadwal teknisi piket dari modul *HR*.
  - **Pemantauan CCTV HLS & Pemisahan Beban Server:**
    - *Strip Alur:* `Kamera RTMP → MediaMTX (HLS) → Browser  •  Laravel: Metadata & Keamanan`
    - **Laravel Tidak Memproses Video:** Video diubah ke format web (*HLS `.m3u8`*) oleh *MediaMTX*; Laravel hanya mengirim JSON alamat putar, lalu *browser* mengambil video langsung dari *MediaMTX*.
    - **Pemutar Ringan (Lazy-Load):** Komponen *HlsPlayer* baru dimuat saat dibuka (maks. 4 kamera serentak) agar *browser* operator tidak berat.
    - **Keamanan Tautan (Anti-SSRF):** Memblokir alamat ilegal lewat validasi server, mengenkripsi URL asli (*AES-256*), dan menyamarkannya di layar.
- **2 Screenshot Bawah:**
  - `PPT-K3-01` (`../01-laporan-magang/gambar/03-dc-ops/k3-dashboard-telemetri.png`) — *Dasbor Telemetri Seluruh Rak (Dual-Bounds ASHRAE TC 9.9)*
  - `PPT-K3-03` (`../01-laporan-magang/gambar/03-dc-ops/k3-cctv-hls-modal.png`) — *Pemutar CCTV HLS dengan URL Tersamar & Proteksi Anti-SSRF*
- **Speaker Notes (Bridge Slide 07 → Slide 09):**
  > "Setelah perangkat dan kabel terpasang rapi di Klaster 1 dan 2, ruang peladen harus dipantau 24 jam oleh operator NOC pada Klaster 3. Pertama, di sisi kiri untuk pemantauan suhu, alur datanya berjalan otomatis: sensor IoT di tiap rak—atau input manual sebagai cadangan—mengirim data suhu dan kelembapan dalam format JSON ke API Laravel memakai kunci X-API-Key. Laravel langsung mengevaluasi angka tersebut berdasarkan standar ASHRAE TC 9.9 secara dua arah, bukan hanya saat terlalu panas tetapi juga saat terlalu dingin atau kering—contohnya RACK-00004 di 14 derajat Celsius dan kelembapan 25 persen yang langsung berstatus Critical. Selanjutnya, dasbor React mengambil ringkasan data dari API tiap 15 detik di latar belakang, lengkap dengan penyaring alarm berulang dan daftar teknisi piket dari modul HR. Kedua, di sisi kanan untuk pemantauan CCTV, arsitekturnya sengaja dipisah agar tidak membebani server Laravel. Kamera mengirim siaran mentah lewat RTMP ke server media terpisah bernama MediaMTX, lalu MediaMTX yang mengubahnya menjadi format HLS berekstensi .m3u8 agar bisa diputar di browser. Jadi, backend Laravel sama sekali tidak memproses gambar atau video—Laravel hanya menyimpan data kamera, mengecek keamanannya dengan proteksi Anti-SSRF dan enkripsi AES-256, lalu mengirimkan teks JSON berisi alamat putar HLS ke frontend. Setelah itu, browser operator melalui HlsPlayer menarik aliran video langsung dari MediaMTX dengan metode lazy-load maksimal 4 kamera sekaligus. Ketika ruang peladen sudah terpantau aman, selanjutnya kita lihat bagaimana teknisi menangani tiket, perintah kerja, dan tagihan pelanggan pada Klaster 4."
  >

### Slide 09 — Klaster 4: Menyatukan Tiket Layanan, Perintah Kerja, Tagihan, & Surat DC (`P8`, latar `#FFFFFF`)

- **Kicker:** `OPERASIONAL & ADMINISTRASI • KLASTER 4`
- **Judul:** Klaster 4: Menyatukan Tiket Layanan, Perintah Kerja, Tagihan, & Surat DC
- **3 Kartu Bernomor Sejajar Atas (`1`, `2`, `3`):**
  1. **Tiket *SLA* & Perintah Kerja (*Work Order*):** Tiket gangguan otomatis menghitung tenggat *SLA* dan mengirim pengingat tiap 15 menit via Email/WhatsApp. Pesanan dari *CRM* langsung menjadi daftar periksa instalasi yang memperbarui progres kontrak.
  2. **Rekap Pemakaian & Penagihan Otomatis:** Menghitung pemakaian rak, porsi daya listrik proporsional, dan jam bantuan teknisi (*Remote Hands*) tanpa data ganda, lalu meneruskannya sebagai draf tagihan ke modul *Finance* (anti-tagih ganda `409`).
  3. **Surat Operasional DC Digital:** Menerbitkan Berita Acara Instalasi (*BAI*) dan Uji Terima (*BAUT*) dengan tanda tangan digital ganda serta kode *QR* yang dapat diverifikasi publik tanpa perlu login.
- **2 Screenshot Bawah:**
  - `PPT-K4-01` (`../01-laporan-magang/gambar/03-dc-ops/k4-work-order-ticket.png`) — *Antrean Perintah Kerja Terhubung Kontrak CRM*
  - `PPT-K4-02` (`../01-laporan-magang/gambar/03-dc-ops/k4-usage-surat-dc.png`) — *Rekap Usage Record & Status Kirim Tagihan ke Finance*
- **Speaker Notes (Bridge Slide 08 → Slide 10):**
  > "Melanjutkan dari pemantauan ruang peladen di Klaster 3, Klaster 4 menertibkan seluruh pekerjaan harian teknisi yang menyentuh langsung kontrak, tagihan, dan administrasi pelanggan. Alurnya terhubung dalam tiga bagian. Pertama, setiap gangguan masuk sebagai tiket dengan perhitungan tenggat SLA otomatis yang diingatkan setiap 15 menit, sementara pesanan pelanggan dari modul CRM langsung berubah menjadi daftar periksa Work Order yang otomatis menyinkronkan tanggal progres kontrak. Kedua, pemakaian rak, pembagian daya listrik proporsional, serta jam kerja bantuan teknisi atau Remote Hands direkap dalam Usage Record lalu dikirim sebagai draf faktur ke modul Finance—lengkap dengan pengaman 409 agar tidak pernah tertagih dua kali. Ketiga, Berita Acara Instalasi dan Uji Terima kini diterbitkan secara digital lewat Surat DC bertanda tangan ganda yang keasliannya bisa dipindai lewat kode QR publik tanpa perlu login. Setelah operasional harian dan penagihan tertib, celah paling sensitif berikutnya adalah memastikan keamanan akses fisik setiap tamu yang masuk ke ruang peladen pada Klaster 5."
  >

### Slide 10 — Klaster 5: Izin Kunjungan QR Sekali Pakai & Verifikasi 6 Lapis Pos Jaga (`P9`, latar `#F8FAFC`)

- **Kicker:** `KEAMANAN AKSES FISIK • KLASTER 5 (ISO/IEC 27001:2022)`
- **Judul:** Klaster 5: Izin Kunjungan QR Sekali Pakai & Verifikasi 6 Lapis Pos Jaga
- **2 Kartu Kontras Atas (Kiri Navy `#002655` vs Kanan Putih `#FFFFFF`):**
  - **Kartu Kiri (Navy) — Pendaftaran Mandiri & *E-Badge Fail-Closed*:**
    - Tamu mendaftar lewat tautan undangan unik dengan persetujuan aturan K3 dan kerahasiaan (*NDA*) yang tercatat waktunya.
    - Halaman publik hanya menampilkan 8 data dasar (tanpa nomor KTP atau catatan internal).
    - Begitu tamu *check-in* di pos jaga, kode *QR* pada kartu digital langsung hilang (*fail-closed*) sehingga tidak bisa dipakai ulang.
  - **Kartu Kanan (Putih) — Stasiun Pos Jaga & Pipa 6 Lapis Anti-*Replay*:**
    - Pemindaian di pos jaga dikunci transaksi (`lockForUpdate`) untuk memeriksa 6 lapis berurutan: keaslian token, kesesuaian gedung, kontrak aktif, jadwal WIB, status belum terpakai, dan izin siap masuk.
    - Tangkapan layar *QR* yang dipindai ulang langsung ditolak (`409 Conflict`) sementara jejak percobaannya dicatat permanen untuk audit.
    - Menampilkan jumlah tamu aktif di dalam gedung (*Live Headcount*) dan mendeteksi kunjungan lewat waktu (*overstay*).
- **2 Bukti Bawah:**
  - `PPT-K5-02` (`../01-laporan-magang/gambar/03-dc-ops/k5-ebadge-lifecycle-komposit.png`) — *Perubahan E-Badge VP-202611-0004 Menjadi Fail-Closed Setelah Check-In*
  - `PPT-K5-03` (`../01-laporan-magang/gambar/03-dc-ops/k5-scanner-antireplay-komposit.png`) — *Pengujian Pos Jaga hingga Penolakan Replay 409 & Live Headcount*
- **Speaker Notes (Bridge Slide 09 → Slide 11):**
  > "Setelah alur operasional dan tagihan tertib di Klaster 4, Klaster 5 mengamankan perimeter fisik ruang peladen sesuai standar ISO/IEC 27001. Contoh nyatanya terlihat pada tiket VP-202611-0004 di bawah. Tamu mendaftar mandiri lewat tautan undangan dan menyetujui aturan K3 serta NDA, sementara halaman publik hanya membuka delapan data dasar agar data sensitif tetap terlindungi. Ketika tamu tiba di pos jaga, pemindaian dikunci secara transaksional untuk memeriksa enam lapis berurutan—mulai dari keaslian token, lokasi gedung, status kontrak, jendela waktu WIB, hingga memastikan kode belum pernah dipakai. Begitu check-in berhasil, Live Headcount bertambah dan kode QR pada kartu digital tamu langsung menghilang atau fail-closed. Jika ada yang mencoba memindai ulang tangkapan layar QR tersebut, sistem langsung menolaknya dengan kode 409 Conflict tanpa menggandakan jumlah tamu, sambil menyimpan log percobaannya secara permanen untuk audit. Dari Klaster 1 hingga Klaster 5 tadi, terlihat jelas bahwa login, kontrak, tagihan, hingga jadwal piket saling terhubung dengan modul tim lain, yang akan kita lihat integrasinya pada slide berikutnya."
  >

### Slide 11 — Integrasi Kontrak API dengan Empat Modul Mitra ERP (`P6` Grid `2×2`, latar `#FFFFFF`)

- **Kicker:** `INTEGRASI LINTAS TIM ERP`
- **Judul:** Integrasi Kontrak API dengan Empat Modul Mitra ERP
- **Badge Batas Peran:** `Fokus penulis pada penyelarasan kontrak API dari sisi DC Ops — logika internal keempat modul mitra dikembangkan tim kolaborator.`
- **Grid `2×2` (4 Kartu Ringkas + Tangkapan Layar Staging Masing-Masing):**
  1. **1. *CorePlatform* (Tim 1 — Pondasi Keamanan):** Menyediakan login *OAuth2*, pemisahan data organisasi, hak akses *RBAC*, penomoran otomatis, persetujuan alur kerja, dan notifikasi (`PPT-INT-01`: `../01-laporan-magang/gambar/04-integrasi-tim/INT-UI-01.png`).
  2. **2. *CRM & Sales* (Tim 2 — Dua Arah):** Memasok data pelanggan, kontrak aktif, pesanan instalasi (*Sales Order*), dan penjamin tamu; menerima balik tanggal selesai instalasi (`PPT-INT-02`: `../01-laporan-magang/gambar/04-integrasi-tim/INT-UI-02.png`).
  3. **3. *Finance & Accounting* (Tim 4 — Penagihan & Aset):** Menerima kiriman rekap *Remote Hands* menjadi draf faktur piutang serta menautkan data perangkat ke daftar aset tetap (`PPT-INT-03`: `../01-laporan-magang/gambar/04-integrasi-tim/INT-UI-03.png`).
  4. **4. *HR & Service Support* (Tim 6 — Dua Arah):** Memasok jadwal piket teknisi harian ke dasbor NOC serta menerima penerusan alarm kritis ruang peladen (`PPT-INT-04`: `../01-laporan-magang/gambar/04-integrasi-tim/INT-UI-04.png`).
- **Footer Catatan Makro:** `Ekosistem makro juga mencakup Procurement & Inventory (Tim 5) dan Integration & Analytics (Tim 7) di luar cakupan implementasi penulis.`
- **Speaker Notes (Bridge Slide 10 → Slide 12):**
  > "Seperti yang terlihat pada lima klaster sebelumnya, modul Data Center Operations tidak berdiri sendiri melainkan terintegrasi langsung melalui kontrak API dengan empat modul mitra yang dikerjakan tim lain. Pertama, dengan CorePlatform sebagai pondasi login OAuth2, isolasi organisasi, hak akses RBAC, penomoran, dan persetujuan manajer. Kedua, dua arah dengan CRM dan Sales untuk mengambil data kontrak dan Sales Order sekaligus mengirim balik tanggal selesai instalasi. Ketiga, dengan Finance dan Accounting untuk meneruskan draf tagihan Remote Hands dan menautkan perangkat ke daftar aset tetap. Keempat, dua arah dengan HR dan Service Support untuk menarik jadwal piket teknisi dan meneruskan alarm kritis. Saya menegaskan bahwa kode internal keempat modul ini dikembangkan tim kolaborator, sementara fokus saya ada pada penyelarasan kontrak API dan keseragaman tampilan 2-Tier Sidebar yang bisa Bapak dan Ibu lihat konsisten di keempat layar staging ini. Setelah seluruh fitur dan integrasi selesai dibangun, langkah berikutnya adalah membuktikan keandalannya lewat pengujian otomatis dan UAT pada slide selanjutnya."
  >

---

## 4. Peta Ringkas Gelombang 2B (Slide 12 s.d. Slide 14 — Dikerjakan Setelah Persetujuan Gelombang 2A)

- **Slide 12 (`P10`, `#F8FAFC`) — Verifikasi Kualitas PHPUnit & Kontrak API Postman:** Tabel uji ringkas (**11 *suite*, 170 skenario, 1.149 *assertions* — 100% Lulus**; *Postman* `200 OK` 336 ms, `422` 422 ms, `409 Conflict` 336 ms, `401/403`) + bukti `PPT-TST-01` (`04-phpunit-automated-tests.png`) & `PPT-TST-04` (`03-postman-security-409.png`).
- **Slide 13 (`P11`, `#FFFFFF`) — Validasi UAT Staging (8/8) & Rekognisi 6 MK Paket MG220:** Tabel 6 mata kuliah konversi `MG220` (`IF261206`, `IF261208`, `IF261217`, `IF221129`, `IF221381`, `IF221379` — 20 SKS, Nilai Mitra JTV **93 / A**) + kartu sorotan **8/8 Skenario UAT Diterima** & foto `PPT-WFO-02` (`2.jpeg`).
- **Slide 14 (`P12`, `#002655`) — Kesimpulan, Saran Lanjutan, & Sesi Tanya Jawab:** 2 kartu Navy muda `#0A366C` (*Kesimpulan Utama* menjawab 5 rumusan masalah & *4 Saran Lanjutan*: *Turnstile/RFID*, *IoT/SNMP* fisik, *Load Test MySQL*, *Code-Splitting* & E2E) + baris penutup *Terima Kasih — Sesi Diskusi & Tanya Jawab*.
