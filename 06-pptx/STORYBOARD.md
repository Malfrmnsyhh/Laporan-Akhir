# STORYBOARD: Rancangan 14 Slide Presentasi Sidang PKL Konversi (Gaya Minimalis)

**Penyaji:** Muhammad Akmal Firmansyah (NPM `24081010291`)  
**Program Studi:** Informatika — Fakultas Ilmu Komputer, UPN "Veteran" Jawa Timur  
**Mitra Industri:** PT Jawa Pos Media Televisi (JTV), Graha Pena Surabaya  
**Pembimbing:** Ardhon Rakhmadi, S.Tr.T., M.Kom. (Dosen Pembimbing) & M. Triman Prasodjo, S.T. (Pembimbing Lapangan JTV)  
**Target Durasi:** **13–15 menit** (14 slide padat, bebas *wall of text*, gaya minimalis [`TEMPLATE-ANALYSIS.md`](TEMPLATE-ANALYSIS.md))  
**Status Pembangunan:** **Gelombang 1 (Slide 01–06)** dan **Gelombang 2A (Slide 07–11)** terbangun; **Gelombang 2B (Slide 12–14)** menyusul setelah evaluasi visual Slide 07–11.

---

## 1. Peta Ringkas 14 Slide Sidang

| No. | Gelombang | Judul Slide | Pola Layout Minimalis | Aset Gambar Aktual (`ASSET-INVENTORY.md`) | Durasi |
| :-: | :-: | :--- | :--- | :--- | :-: |
| **01** | **G1** | Rancang Bangun Ekosistem Enterprise ERP Data Center (MSDC) Berbasis Arsitektur Modular Laravel dan React | **P1** — Cover Minimalis Navy `#002655` | `PPT-ID-01`, `04`, `05`, `06`, `02` | `0:35` |
| **02** | **G1** | Visi–Misi PT JTV & Mengapa Proyek MSDC ERP Dibangun | **P2** — Grid `2×2` Kartu Tint (`#FFFFFF`) | *4 Kartu Visi, Misi, MSDC, Peran* | `0:55` |
| **03** | **G1** | 5 Kendala Operasional Awal yang Mendorong Pembangunan MSDC ERP | **P3** — Grid 3-Atas + 2-Bawah Terpusat (`#F8FAFC`) | *5 Kartu Kendala → Solusi native* | `1:00` |
| **04** | **G1** | Peran, Tech Stack, Metodologi & Keselarasan MK Konversi | **P4-Stack** — 2 Kolom (Stack & MK) + Strip Metodologi (`#FFFFFF`) | *Kartu Posisi, Tech Stack, 6 MK MG220, & Alur 5 Tahap* | `1:00` |
| **05** | **G1** | Design System & Navigasi Global 2-Tier Sidebar | **P4** — Kiri 3 Blok + Kanan Galeri 3 Gambar (`#FFFFFF`) | `PPT-FIG-02`, `PPT-FIG-03`, `PPT-FIG-04` | `1:00` |
| **06** | **G1** | Alur Kerja Arsitektur Terpisah (Decoupled) Laravel 12 & React 18 | **P5-Flow** — KPI Strip + Diagram Alur 3 Lapisan + Peta Aktor (`#F8FAFC`) | *Diagram alur native 3 lapis + 6 aktor* | `1:00` |
| **07** | **G2A** | Klaster 1 & 2: Menata Ruang Rak 42U, Jalur Kabel, dan Alamat IP | **P6** — 2 Kartu Atas + 2 Screenshot Bawah (`#FFFFFF`) | `PPT-K1-03`, `PPT-K2-02` | `1:10` |
| **08** | **G2A** | Klaster 3: Deteksi Suhu Dua Arah ASHRAE & Siaran CCTV Aman | **P7** — 2 Kartu (Badge Status) + 2 Screenshot (`#F8FAFC`) | `PPT-K3-01`, `PPT-K3-03` | `1:10` |
| **09** | **G2A** | Klaster 4: Menyatukan Tiket Layanan, Perintah Kerja, Tagihan, & Surat DC | **P8** — 3 Kartu Bernomor + 2 Screenshot (`#FFFFFF`) | `PPT-K4-01`, `PPT-K4-02` | `1:05` |
| **10** | **G2A** | Klaster 5: Izin Kunjungan QR Sekali Pakai & Verifikasi 6 Lapis Pos Jaga | **P9** — Kartu Kontras Navy/Putih + 2 Bukti (`#F8FAFC`) | `PPT-K5-02`, `PPT-K5-03` | `1:15` |
| **11** | **G2A** | Integrasi Kontrak API dengan Empat Modul Mitra ERP | **P6** — Grid `2×2` Kartu + 4 Screenshot Staging (`#FFFFFF`) | `PPT-INT-01` s.d. `PPT-INT-04` | `1:00` |
| **12** | G2B | Verifikasi Kualitas PHPUnit (11 Suite) & Kontrak Postman | **P10** — Tabel Uji Ringkas + 2 Bukti (`#F8FAFC`) | `PPT-TST-01`, `PPT-TST-04` | `1:05` |
| **13** | G2B | Validasi UAT Staging (8/8) & Rekognisi 6 MK Paket MG220 | **P11** — Tabel 6 MK + Strip/Foto UAT (`#FFFFFF`) | `PPT-WFO-02` | `1:00` |
| **14** | G2B | Kesimpulan, Saran Lanjutan, & Sesi Tanya Jawab | **P12** — Penutup Navy 2 Kartu `#0A366C` | *Minimalis bersih* | `0:50` |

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

### Slide 02 — Visi–Misi PT JTV & Mengapa Proyek MSDC ERP Dibangun (`P2`, latar `#FFFFFF`, Grid `2×2`)
- **Kicker:** `PROFIL MITRA & LATAR PROYEK`
- **Judul:** Visi–Misi PT JTV & Mengapa Proyek MSDC ERP Dibangun
- **4 Kartu Bersih (`2×2`, konsisten dengan Bab II `02-laporan-pkl` & `01-laporan-magang`):**
  1. **Visi PT JTV (Penyiaran & Infrastruktur TI)** (`#F8FAFC`): Menjadi perusahaan media penyiaran regional pertama di Indonesia (Jawa Pos Group, 2001) sekaligus penyedia infrastruktur TI terkemuka yang adaptif, profesional, inovatif, dan berdaya saing di era transformasi digital.
  2. **Misi & Peran Strategis Mitra** (`#F8FAFC`): Menghadirkan penyiaran serta konten digital berkearifan lokal Jawa Timur, sekaligus menyediakan fasilitas pusat data komersial yang andal, aman, berstandar internasional, dan bertata kelola transparan.
  3. **Alasan Proyek Diberikan (Rintisan Bisnis MSDC)** (`#FFF7ED` + aksen atas `#FF6C00`): Merespons **Revolusi Industri 4.0** dan diversifikasi di luar penyiaran, JTV merintis unit bisnis baru (*startup* internal) layanan kolokasi *Micro Scale Data Center* (MSDC) di Graha Pena sehingga membutuhkan ekosistem ERP pusat data yang dibangun dari awal (*greenfield*).
  4. **Lingkup Penugasan & Batas Peran (Tim 3)** (`#F0F4F8`): Hibrida Unit IT Direktorat Teknik (Senin–Jumat hingga 14 Des 2026) sebagai *Fullstack Developer*: membangun *Design System* global, 5 klaster *DC Ops* (*Laravel 12* + *React 18*), uji *PHPUnit/Postman*, dan kontrak API 4 modul mitra (*selaras 3 MK teknis konversi*).
- **Aset Visual:** 4 kartu minimalis berbingkai lembut dengan penekanan aksen oranye `#FF6C00` pada Kartu 3 (*Alasan Proyek Diberikan*).
- **Speaker Notes:**
  > "PT Jawa Pos Media Televisi atau JTV dikenal sebagai stasiun televisi swasta regional pertama di Indonesia di bawah Jawa Pos Group yang berdiri sejak 2001 dengan karakter lokal Jawa Timur. Sejalan dengan visi dan misinya di tengah percepatan transformasi digital serta Revolusi Industri 4.0, JTV melakukan diversifikasi usaha di luar penyiaran dengan merintis unit bisnis baru—layaknya startup internal—berupa layanan kolokasi Micro Scale Data Center (MSDC) di Graha Pena Surabaya. Karena fasilitas ini merupakan lini bisnis baru, JTV menugaskan tim magang membangun ekosistem ERP pusat data dari awal. Dalam penugasan hibrida Senin sampai Jumat hingga 14 Desember 2026 di Unit IT Direktorat Teknik, saya berperan sebagai Fullstack Developer Tim 3 yang membangun Design System global, 5 klaster Data Center Operations berbasis Laravel 12 dan React 18, pengujian PHPUnit dan Postman, serta integrasi kontrak API lintas 4 modul mitra—selaras dengan tiga mata kuliah teknis konversi."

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
  4. **PKL, Magang Industri I & Seminar Hasil (`IF221129`, `IF221381`, `IF221379`):** >1.000 jam hibrida JTV, Git lintas tim, UAT *staging* 8/8, laporan & sidang.
- **Strip Bawah Full-Width — Metodologi Kerja (5 Tahap Berurutan):**
  - `1. Analisis Kebutuhan` → `2. Perancangan UI/UX` → `3. Implementasi Fullstack` → `4. Integrasi API` → `5. Pengujian & UAT`
- **Speaker Notes:**
  > "Untuk menyelesaikan kelima kendala tadi, saya bekerja sebagai Fullstack Developer Tim 3 dengan fokus pada modul Data Center Operations. Dari sisi tech stack, perancangan antarmuka memakai Figma, sisi frontend menggunakan React 18, TypeScript 5.6, Vite, Tailwind CSS, TanStack Query, dan Axios, sedangkan sisi backend memakai Laravel 12 modular di atas PHP 8.4 dengan MySQL 8, OAuth2 Passport, serta MediaMTX dan hls.js untuk siaran CCTV. Untuk pengujian dan kolaborasi, saya memakai PHPUnit, Postman, dan Git. Seluruh tahapan kerja dari analisis kebutuhan, perancangan UI/UX, implementasi fullstack, integrasi API, hingga pengujian ini selaras langsung dengan enam mata kuliah konversi paket MG220 sebesar 20 SKS, terutama Analisis Kebutuhan, Pemrograman Framework, dan Pemrograman API."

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

---

## 3. Rincian Gelombang 2A (Slide 07 s.d. Slide 11 — Implementasi 5 Klaster & Integrasi)

### Slide 07 — Klaster 1 & 2: Menata Ruang Rak 42U, Jalur Kabel, dan Alamat IP (`P6`, latar `#FFFFFF`)
- **Kicker:** `IMPLEMENTASI INTI • KLASTER 1 & 2`
- **Judul:** Klaster 1 & 2: Menata Ruang Rak 42U, Jalur Kabel, dan Alamat IP
- **2 Kartu Atas (Ringkas, Maks. 3 Poin/Kartu):**
  - **Klaster 1 — Fasilitas Fisik & Rak 42U (*ANSI/TIA-942-C*):**
    - Pemetaan bertingkat Gedung, Ruangan, hingga slot rak U1–U42 melalui *RackVisualPicker* interaktif.
    - Penguncian transaksi basis data (`lockForUpdate`) mencegah dua penyewa memesan slot yang sama bersamaan.
    - Pengaman hapus (*Delete Guard* `409`) menolak penghapusan aset terikat kontrak; lepas rak wajib disetujui manajer.
  - **Klaster 2 — Perangkat, Port, Kabel & IP (*IPAM*):**
    - Pendaftaran perangkat terhubung referensi aset keuangan serta validasi otomatis format alamat *MAC* dan *IP*.
    - Pelacakan kabel *Cross-Connect* tertaut kontrak pelanggan serta pembuatan otomatis seluruh *port* panel serat optik (*OTB*).
    - Pembuatan daftar alamat *IP* otomatis dari blok jaringan (*CIDR*) dengan pengaman tolak hapus jika masih ada *IP* aktif (`409`).
- **2 Screenshot Bawah:**
  - `PPT-K1-03` (`../01-laporan-magang/gambar/03-dc-ops/k1-rack-visual-42u.png`) — *Pemilih Slot Rak 42U Interaktif (RackVisualPicker)*
  - `PPT-K2-02` (`../01-laporan-magang/gambar/03-dc-ops/k2-cross-connect-ipam.png`) — *Katalog Cross-Connect Tertaut Kontrak & IPAM*
- **Speaker Notes (Bridge Slide 06 → Slide 08):**
  > "Dari alur arsitektur tiga lapis tadi, mari kita lihat langsung implementasinya di lima klaster Data Center Operations, dimulai dari fondasi fisiknya pada Klaster 1 dan Klaster 2. Pada Klaster 1, saya memetakan hierarki gedung, ruangan, hingga tiap slot rak U1 sampai U42 lewat pemilih visual interaktif RackVisualPicker. Saat alokasi disimpan, sistem mengunci baris basis data dengan lockForUpdate agar dua penyewa tidak mungkin memesan slot yang sama di waktu bersamaan. Selain itu, ada pengaman hapus kode 409 agar rak yang masih terikat kontrak aktif tidak bisa dihapus sembarangan, dan pelepasan rak wajib disetujui manajer. Berlanjut ke Klaster 2, perangkat yang dipasang langsung tercatat lengkap dengan validasi format MAC dan IP, pelacakan kabel Cross-Connect, pembuatan otomatis seluruh port panel OTB, hingga pengelolaan blok alamat IP atau IPAM yang juga menolak penghapusan subnet bila masih ada IP terpakai. Setelah ruang rak, perangkat, kabel, dan alamat IP tertata rapi, tantangan berikutnya adalah memantau kondisi suhu dan keamanan ruang peladen selama 24 jam pada Klaster 3."

### Slide 08 — Klaster 3: Deteksi Suhu Dua Arah ASHRAE & Siaran CCTV Aman (`P7`, latar `#F8FAFC`)
- **Kicker:** `PEMANTAUAN NOC WAKTU NYATA • KLASTER 3`
- **Judul:** Klaster 3: Deteksi Suhu Dua Arah ASHRAE & Siaran CCTV Aman
- **2 Kartu Atas (Dilengkapi 3 Lencana Status `Normal` / `Warning` / `Critical`):**
  - **Dasbor NOC & Suhu Dua Arah (*ASHRAE TC 9.9*):**
    - Memantau rentang ideal `18–27 °C` & kelembapan `40–60%`, lengkap dengan daftar teknisi piket dari modul *HR*.
    - Mendeteksi bahaya dua arah: terlalu panas sekaligus terlalu dingin/kering (contoh `RACK-00004` di `14 °C / 25%` berstatus *Critical*).
    - Menyaring peringatan ganda (*deduplikasi*) agar operator tidak dibanjiri notifikasi berulang.
  - **Pemantauan CCTV Langsung (*HLS*) & Pengamanan Tautan:**
    - Aliran video kamera dipisah lewat server media (*MediaMTX*) ke format web (*HLS*) agar beban peladen utama tetap ringan.
    - Pemutar *HlsPlayer* dimuat hanya saat dibuka (*lazy-load*) dengan batas maksimal 4 kamera bersamaan.
    - Proteksi *Anti-SSRF* memblokir tautan ilegal, sementara alamat asli kamera dienkripsi (*AES-256*) dan disamarkan di layar.
- **2 Screenshot Bawah:**
  - `PPT-K3-01` (`../01-laporan-magang/gambar/03-dc-ops/k3-dashboard-telemetri.png`) — *Dasbor Telemetri Seluruh Rak (Dual-Bounds ASHRAE TC 9.9)*
  - `PPT-K3-03` (`../01-laporan-magang/gambar/03-dc-ops/k3-cctv-hls-modal.png`) — *Pemutar CCTV HLS dengan URL Tersamar & Proteksi Anti-SSRF*
- **Speaker Notes (Bridge Slide 07 → Slide 09):**
  > "Setelah perangkat dan jaringan terpasang rapi di Klaster 1 dan 2, ruang peladen harus dipantau tanpa henti oleh operator NOC pada Klaster 3. Di sisi kiri, dasbor telemetri memantau suhu dan kelembapan mengacu standar ASHRAE TC 9.9 secara dua arah—bukan hanya saat terlalu panas, tetapi juga saat terlalu dingin atau terlalu kering agar terhindar dari kondensasi dan listrik statis. Seperti terlihat pada layar kiri bawah, RACK-00004 yang berada di 14 derajat Celsius dan kelembapan 25 persen langsung ditandai Critical, disertai penyaring notifikasi agar alarm yang sama tidak membanjiri operator, sekaligus menampilkan daftar teknisi piket dari modul HR. Di sisi kanan, pemantauan CCTV tidak membebani server utama karena video diproses terpisah oleh MediaMTX ke format HLS yang baru dimuat ketika operator membuka pemutarnya. Untuk keamanan, sistem menerapkan Anti-SSRF guna memblokir tautan mencurigakan serta mengenkripsi dan menyamarkan URL kamera di layar. Ketika ruang peladen sudah terpantau stabil dan pesanan pelanggan mulai berjalan, teknisi membutuhkan alur tiket layanan, perintah kerja, tagihan, dan surat resmi yang tertib pada Klaster 4."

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

---

## 4. Peta Ringkas Gelombang 2B (Slide 12 s.d. Slide 14 — Dikerjakan Setelah Persetujuan Gelombang 2A)

- **Slide 12 (`P10`, `#F8FAFC`) — Verifikasi Kualitas PHPUnit & Kontrak API Postman:** Tabel uji ringkas (**11 *suite*, 170 skenario, 1.149 *assertions* — 100% Lulus**; *Postman* `200 OK` 336 ms, `422` 422 ms, `409 Conflict` 336 ms, `401/403`) + bukti `PPT-TST-01` (`04-phpunit-automated-tests.png`) & `PPT-TST-04` (`03-postman-security-409.png`).
- **Slide 13 (`P11`, `#FFFFFF`) — Validasi UAT Staging (8/8) & Rekognisi 6 MK Paket MG220:** Tabel 6 mata kuliah konversi `MG220` (`IF261206`, `IF261208`, `IF261217`, `IF221129`, `IF221381`, `IF221379` — 20 SKS, Nilai Mitra JTV **93 / A**) + kartu sorotan **8/8 Skenario UAT Diterima** & foto `PPT-WFO-02` (`2.jpeg`).
- **Slide 14 (`P12`, `#002655`) — Kesimpulan, Saran Lanjutan, & Sesi Tanya Jawab:** 2 kartu Navy muda `#0A366C` (*Kesimpulan Utama* menjawab 5 rumusan masalah & *4 Saran Lanjutan*: *Turnstile/RFID*, *IoT/SNMP* fisik, *Load Test MySQL*, *Code-Splitting* & E2E) + baris penutup *Terima Kasih — Sesi Diskusi & Tanya Jawab*.
