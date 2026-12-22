# LAMPIRAN {-}

## Lampiran 1. Rekapitulasi Log Book Kegiatan PKL {-}

Catatan kronologis pelaksanaan Praktik Kerja Lapangan (PKL) penulis pada Tim 3 (*Data Center Operations*) di Unit Teknologi Informasi PT Jawa Pos Media Televisi (JTV) Surabaya selama 20 minggu (10 Agustus sampai 23 Desember 2026) yang telah divalidasi oleh Pembimbing Lapangan dirangkum pada Tabel L.1.

| Minggu / Tanggal | Kegiatan | Hasil | Validasi Pembimbing |
| :------------ | :-------------------------------- | :---------------------- | :-----------: |
| **Minggu\ 1** (10–16 Agt 2026) | Orientasi kerja di Gedung Graha Pena dan Kompleks JTV Surabaya (10 Agt), penetapan peran *Fullstack Developer* Tim 3 (*Data Center Operations*), analisis alur dasar pusat data, serta perumusan *Design System* warna korporat JTV (*#002655*, *#FF6C00*, *#FFFFFF*), tipografi *Inter* dan *Poppins*, komponen formulir, halaman *Login*, dan *Dashboard* awal di *Figma*. | Kesepakatan pola kerja hibrida (WFO tiap Kamis), *Design System* inti di *Figma*, serta rancangan awal navigasi multi-modul ERP. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 2** (17–23 Agt 2026) | Penyelesaian purwarupa modul bisnis ERP dan dasbor *Data Center Operational* (*Add New Device* enam seksi), presentasi WFO perdana bersama Pembimbing Lapangan (20 Agt), pemetaan antarmuka terhadap *API Console*, serta penataan hierarki bilah samping (*sidebar*) khusus *Data Center Operations*. | Masukan validasi visual dari Pembimbing Lapangan, catatan pemetaan *endpoint* dasbor di *API Console*, dan struktur menu *Data Center Operations*. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 3** (24–29 Agt 2026) | Perancangan antarmuka *Site Manager*, *Room Manager*, *Rack Manager* (elevasi rak U1 sampai U42), *Monitoring Rack* (ambang batas alarm), dan *Device Inventory*, presentasi evaluasi WFO (27 Agt), dilanjutkan penyelarasan ulang (*re-skinning*) mengikuti standar *Design System* terpilih. | Purwarupa interaktif *Figma* untuk fasilitas fisik, telemetri, dan inventaris perangkat yang telah selaras dengan tema resmi. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 4** (01–04 Sep 2026) | Pemeriksaan silang (*cross-check*) parameter formulir terhadap *API Console*, presentasi akhir desain *UI/UX* di hadapan Pembimbing Lapangan (3 Sep), pengklonan repositori *MSDCFrontend*, serta inisialisasi cabang kerja *team3/akmal*. | Persetujuan akhir desain antarmuka, akses kolaborator repositori GitHub *MSDCFrontend*, dan lingkungan lokal *React 18* + *Vite* siap pakai. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 5** (08–11 Sep 2026) | Inisialisasi folder modular *src/modules/data-center-ops/*, definisi rute *routes.tsx* dan tipe *TypeScript 5.6*, presentasi WFO progres *slicing* (10 Sep), serta implementasi *SystemStatusBanner*, *KPICardGrid*, *ActiveAlarmsSection*, dan *SeverityBadge*. | Versi perdana *DashboardPage* terhubung dengan *useDashboardData* dan lulus uji *build* lokal pada cabang *team3/akmal*. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 6** (14–20 Sep 2026) | Pembangunan komponen *StaffOnDuty*, *InfrastructureStatusCard*, dan utilitas agregasi *dashboardAggregator.ts*, evaluasi WFO (17 Sep), serta pembenahan *TopBar* dan penyatuan panel *Active Alarms* dengan sakelar (*toggle*). | Dasbor kendali *NOC* yang ringkas, selaras dengan revisi *Figma*, dan memuat pemantauan teknisi piket serta infrastruktur gedung. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 7** (21–27 Sep 2026) | Integrasi *Active Alarms* ke API riil, pembuatan *IpAllocationSection*, *DeviceInventorySection*, *SiteListPage*, *SiteDetailPage*, dan *RoomListPage* (*Smart Room Code Generator*), serta presentasi inovasi navigasi *2-Tier Sidebar* pada sesi WFO (24 Sep). | Halaman manajemen gedung dan ruangan berbasis komponen pakai ulang, serta persetujuan Pembimbing Lapangan atas konsep navigasi *2-Tier Sidebar*. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 8** (28 Sep–03 Okt 2026) | Pembaruan *RackMonitoringPage*, *RackListPage*, *RackDetailPage*, *DeviceListPage*, *OtbListPage*, *CrossConnectListPage*, *IpamListPage*, dan *TicketListPage* (*PR #8*), pembangunan modal alokasi *Work Order*, *SuratDcOpsPage*, *UsageListPage*, serta integrasi peta *Google Maps* (*PR #17*). | Penggabungan *Pull Request #8* dan *#17* ke *MSDCFrontend*, disertai penugasan khusus standardisasi navigasi global ERP (*update-navbar*). | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 9** (06–10 Okt 2026) | Verifikasi *PR #17* dan peta *Google Maps*, koordinasi audit navigasi lintas enam modul aktif ERP, demonstrasi *2-Tier Sidebar* dan *TopBar* di kantor JTV (8 Okt), serta penyelesaian konflik rute dan penggabungan *PR #28*. | Standardisasi navigasi *2-Tier Sidebar* resmi digabungkan ke cabang *main* dan diadopsi seluruh tim pengembang modul *MSDC Enterprise ERP*. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 10** (12–17 Okt 2026) | Pembersihan kode *TypeScript*, eliminasi *N+1 query* *IPAM* memakai *TanStack Query*, implementasi *server-side pagination* hibrida dan modal konfirmasi kustom (WFO 15 Okt), serta kontribusi *fullstack* *endpoint* telemetri ambang batas ganda (*PR #20* *backend* *Laravel 12*). | Peningkatan kecepatan *rendering* tabel, *endpoint* telemetri *dual-threshold* tergabung di *backend*, dan halaman *All Racks Monitoring*. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 11** (19–24 Okt 2026) | Pembangunan penuh *Visitor Pass* dan *QR Gate Access Control*: migrasi *dc_visitor_pass* serta *dc_visitor_access_log*, proteksi *anti-replay* (*ReplayAttemptException*), migrasi *NotificationService*, alur registrasi mandiri dan persetujuan operator WIB, *auto-sync sequence*, serta *Scanner Pos Jaga* (*BarcodeDetector*/*jsQR*). | Penggabungan *PR #21*, *#23*, *#24*, dan *#26* di *backend* serta *PR #33* di *frontend*, disertai demonstrasi langsung pemindai QR di kantor JTV (22 Okt). | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 12** (26–29 Okt 2026) | Penguatan kepatuhan *ISO/IEC 27001:2022* (*fail-closed QR*, *response whitelisting*, verifikasi pos jaga per lokasi gedung, *idempotent check-out*, *Local QR Encoder*, *Compliance Vetting Checklist*), serta pembangunan penuh modul *CCTV Surveillance* (*Anti-SSRF* *CctvStreamProbeService*, *ffprobe*, *hls.js*, *CctvHealthCheckCommand*). | Penggabungan *PR #30* *Visitor Pass* ke cabang *main*, 44 skenario uji otomatis *CCTV* lulus 100%, serta demo siaran langsung *OBS/Larix* via *MediaMTX* pada WFO (29 Okt). | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 13** (03–06 Nov 2026) | Audit keamanan internal *Visitor Pass* dan enkripsi *AES-256* URL *CCTV* pascapenggabungan *PR #30*, koordinasi daring dan *standby* infrastruktur selama perayaan HUT JTV ke-20 (5 Nov), serta perancangan arsitektur siklus lengkap *Surat Operasional DC* dan *RackVisualPicker*. | Kepastian ketahanan proteksi *anti-replay* dan enkripsi basis data, serta rancangan teknis komponen *RackVisualPicker* dan *Surat DC*. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 14** (09–12 Nov 2026) | Modernisasi visual dasbor dan pewaktu nyata (*real-time timer*) *StaffOnDuty* (*PR #44*), implementasi *Error State & Retry Handling* di seluruh tabel *Data Center Operations*, penyelesaian *SuratDcOpsCreatePage* dan *SuratDcOpsDetailPage* (tanda tangan digital serta pratinjau PDF), serta pembangunan komponen *RackVisualPicker.tsx*. | Seluruh tabel tahan terhadap galat jaringan, siklus persuratan digital dan komponen *RackVisualPicker* 42U selesai serta ditinjau daring (12 Nov). | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 15** (16–20 Nov 2026) | Pengembangan penuh *Network Port Management* (validasi *MAC/IP*, keunikan per perangkat *self-ignore*, lepas interkoneksi bersih), *allocation guard* subnet *IPAM* (*HTTP 409*), finalisasi telemetri *dual-bounds* *ASHRAE TC 9.9*, validasi akhir UAT *staging* di kantor JTV (19 Nov), serta arsip dokumentasi API. | Seluruh lima klaster modul *Data Center Operations* dinyatakan tuntas 100% dan stabil pada peladen *staging* oleh Pembimbing Lapangan. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 16** (23–27 Nov 2026) | Penyusunan draf Bab I (Pendahuluan) dan Bab II (Gambaran Umum Mitra), asistensi WFO bersama Pembimbing Lapangan (26 Nov) untuk validasi profil serta struktur organisasi JTV, dan pemeriksaan kelengkapan berkas LOA, IA, serta MoU. | Draf Bab I dan Bab II tervalidasi mitra industri serta kelengkapan administrasi kerja sama terpetakan. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 17** (30 Nov–05 Des 2026) | Penyusunan Bab III (Pelaksanaan, DFD Konteks, *Physical ERD* 12 tabel inti, serta *Design System*) dan draf Bab IV (implementasi lima klaster serta integrasi empat modul mitra), tinjauan teknis WFO (3 Des), serta koordinasi berkas administrasi di Fakultas Ilmu Komputer. | Draf Bab III dan kerangka teknis Bab IV dilengkapi diagram arsitektur serta tangkapan layar terkurasi. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 18** (07–11 Des 2026) | Eksekusi mandiri 11 *suite* pengujian otomatis *PHPUnit* (170 skenario, 1.149 *assertions* lulus 100%) dan verifikasi kontrak API *Postman* (*HTTP 200*, *422*, *409*), penyusunan Bab IV dan Bab V, tinjauan draf lengkap WFO bersama Pembimbing Lapangan (10 Des), serta pengurusan pengesahan berkas JTV dan kampus (11 Des). | Bukti pengujian *PHPUnit* dan *Postman* terverifikasi, naskah Bab I sampai Bab V rampung, serta berkas penilaian kinerja mitra tersahkan. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 19** (14–19 Des 2026) | Finalisasi Abstrak, Kata Pengantar, Daftar Pustaka IEEE, dan Lampiran Laporan PKL Konversi, penyusunan materi presentasi sidang, pelaksanaan Seminar Hasil / Sidang PKL Konversi (16 Des), serta penelaahan masukan revisi pascasidang. | Naskah Laporan PKL Konversi dan materi presentasi sidang terlaksana dengan catatan revisi terakomodasi. | ![](gambar/ttd/signature.png){width=2.0cm} |
| **Minggu\ 20** (21–23 Des 2026) | Penyempurnaan akhir tata letak cetak *Laporan.pdf* dan *Laporan.docx*, pemenuhan kelengkapan lembar pengesahan resmi, serta penutupan program dan serah terima dokumentasi akhir modul *Data Center Operations* di kantor JTV (23 Des 2026). | Laporan PKL Konversi final siap serah, administrasi pengesahan lengkap, dan serah terima proyek modul *Data Center Operations* resmi terlaksana. | ![](gambar/ttd/signature.png){width=2.0cm} |

: Rekapitulasi Log Book Pelaksanaan Praktik Kerja Lapangan Tim 3 (Minggu 1 sampai Minggu 20)

## Lampiran 2. Daftar Singkatan dan Glosarium {-}

Seluruh singkatan teknis dan istilah baku yang digunakan sepanjang Bab I hingga Bab V dirangkum secara alfabetis pada Lampiran 2 untuk memudahkan pembacaan lintas disiplin.

| Istilah / Singkatan | Keterangan |
| :------------------------ | :------------------------------------------------------------------ |
| *AES-256* | *Advanced Encryption Standard* 256-bit, algoritma enkripsi simetris untuk mengamankan token dan alamat sumber *CCTV*. |
| *ANSI/TIA-942-C* | Standar internasional infrastruktur fisik, ruang peladen, lemari rak 42U, dan pengkabelan pusat data. |
| *API* | *Application Programming Interface*, kontrak antarmuka pertukaran data antara peladen dan antarmuka klien. |
| *ASHRAE TC 9.9* | Pedoman internasional batas aman ganda suhu dan kelembapan lingkungan ruang perangkat komputasi. |
| *BAI* | Berita Acara Instalasi, dokumen operasional resmi bukti selesainya pemasangan perangkat pelanggan. |
| *BAUT* | Berita Acara Uji Terima, dokumen resmi hasil verifikasi kelayakan layanan sebelum operasi penuh. |
| *CCTV* | *Closed-Circuit Television*, sistem kamera pengawasan visual untuk pemantauan lorong dan rak. |
| *CIDR* | *Classless Inter-Domain Routing*, notasi pembagian blok jaringan dan alokasi alamat *IP*. |
| *CRM* | *Customer Relationship Management*, modul pengelolaan pelanggan, kontrak kolokasi, dan *Sales Order*. |
| *DFD* | *Data Flow Diagram*, diagram pemodelan aliran data antara proses inti, aktor internal, dan entitas eksternal. |
| *ERD* | *Entity-Relationship Diagram*, diagram pemodelan relasi antartabel pada basis data relasional. |
| *ERP* | *Enterprise Resource Planning*, sistem informasi terpadu lintas unit bisnis perusahaan. |
| *ESD* | *Electrostatic Discharge*, lonjakan listrik statis akibat udara terlalu kering yang dapat merusak komponen elektronik. |
| *HLS* | *HTTP Live Streaming*, protokol transmisi siaran video *CCTV* ke peramban web melalui *HTTP*. |
| *HR* | *Human Resources*, unit dan modul pengelolaan personel serta jadwal piket teknisi. |
| *HTTP* | *Hypertext Transfer Protocol*, protokol komunikasi standar pertukaran permintaan dan respons web. |
| *IoT* | *Internet of Things*, jaringan perangkat sensor fisik pengirim data suhu, kelembapan, dan daya. |
| *IPAM* | *IP Address Management*, manajemen pencatatan blok subnet dan alokasi alamat *Internet Protocol*. |
| *ISO/IEC 27001:2022* | Standar internasional sistem manajemen keamanan informasi termasuk kendali akses fisik dan jejak audit. |
| *ITIL* | *Information Technology Infrastructure Library*, kerangka kerja tata kelola layanan dan penanganan insiden TI. |
| *JSON* | *JavaScript Object Notation*, format pertukaran data terstruktur ringan pada layanan *RESTful API*. |
| *LOA* | *Letter of Acceptance*, surat balasan resmi penerimaan pelaksanaan kegiatan magang dari mitra industri. |
| *MAC* | *Media Access Control*, alamat fisik unik antarmuka jaringan perangkat keras sesuai standar IEEE 802. |
| *MBKM* | Merdeka Belajar Kampus Merdeka, program pembelajaran luar kampus bagi mahasiswa perguruan tinggi. |
| *MSDC* | *Micro Scale Data Center*, unit layanan kolokasi pusat data milik PT Jawa Pos Media Televisi (JTV). |
| *NDA* | *Non-Disclosure Agreement*, perjanjian kerahasiaan data dan fasilitas yang wajib disetujui pengunjung. |
| *NOC* | *Network Operations Center*, pusat komando pemantauan operasional dan infrastruktur ruang peladen 24 jam. |
| *OAuth2* | *Open Authorization 2.0*, kerangka protokol otorisasi berbasis token akses untuk melindungi rute *API*. |
| *OTB* | *Optical Termination Box*, panel terminasi serat optik berdensitas tinggi pada ruang peladen. |
| *OWASP* | *Open Worldwide Application Security Project*, komunitas rujukan standar keamanan aplikasi dan *API*. |
| *PKL* | Praktik Kerja Lapangan, kegiatan praktik industri untuk menerapkan kompetensi akademik pada proyek nyata. |
| *QR* | *Quick Response*, matriks kode dua dimensi yang dipakai pada verifikasi tiket masuk tamu dan dokumen dinas. |
| *RBAC* | *Role-Based Access Control*, mekanisme pengaturan hak akses fitur berdasarkan peran pengguna. |
| *RESTful* | *Representational State Transfer*, gaya arsitektur layanan web berbasis sumber daya dan semantik *HTTP*. |
| *RFID* | *Radio Frequency Identification*, teknologi identifikasi nirkabel berbasis gelombang radio untuk akses pintu fisik. |
| *RTMP* | *Real-Time Messaging Protocol*, protokol pengiriman aliran video dari kamera atau simulator ke peladen media. |
| *SHA-256* | *Secure Hash Algorithm* 256-bit, fungsi *hash* kriptografis satu arah untuk pencocokan token akses. |
| *SLA* | *Service Level Agreement*, perjanjian batas waktu tanggap dan penyelesaian layanan bagi penyewa. |
| *SNMP* | *Simple Network Management Protocol*, protokol standar pemantauan status perangkat jaringan dan sensor fisik. |
| *SPA* | *Single Page Application*, arsitektur aplikasi web interaktif yang memperbarui tampilan tanpa muat ulang penuh. |
| *SSRF* | *Server-Side Request Forgery*, celah keamanan ketika peladen dipaksa mengirim permintaan ke alamat internal terlarang. |
| *TOCTOU* | *Time-of-Check to Time-of-Use*, celah kondisi balapan antara momen pemeriksaan status dan pemakaian sumber daya. |
| *UAT* | *User Acceptance Testing*, pengujian penerimaan operasional aplikasi oleh perwakilan pengguna mitra. |
| *UI/UX* | *User Interface/User Experience*, perancangan tampilan visual dan kemudahan alur interaksi pengguna. |
| *UTC* | *Coordinated Universal Time*, acuan waktu universal untuk penyimpanan stempel waktu pada basis data. |
| *WFH / WFO* | *Work From Home* dan *Work From Office*, pola kerja hibrida yang memadukan kerja daring dan hadir di kantor. |
| *WIB* | Waktu Indonesia Barat (*Asia/Jakarta*), acuan zona waktu bisnis untuk jadwal piket dan masa berlaku kunjungan. |

: Daftar Singkatan dan Glosarium Teknis Laporan PKL

## Lampiran 3. Form Pembagian Tugas Kelompok / Peran Proyek {-}

Laporan PKL ini disusun dalam mode individu sebagai bagian dari kolaborasi pengembangan *MSDC Enterprise ERP* bersama lintas tim pada jajaran Unit Teknologi Informasi milik PT Jawa Pos Media Televisi (JTV). Dalam keseharian proyek, penulis bekerja sebagai *Fullstack Developer* yang menjembatani desain tampilan antarmuka di *Figma*, pembuatan logika peladen di *Laravel 12*, pembangunan halaman interaktif di *React 18*, hingga pengujian penerimaan bersama mitra. Gambaran ringkas peran serta tanggung jawab tersebut tersaji pada Lampiran 3.

| Komponen Peran | Uraian Lingkup Kerja |
| :------------------------ | :------------------------------------------------------------------ |
| Nama & NPM | Muhammad Akmal Firmansyah (24081010291) |
| Posisi & Tim | *Fullstack Developer* (Tim 3 *Data Center Operations*) & Penyusun *Design System* Global |
| Lokasi & Periode PKL | Lingkungan Unit IT PT Jawa Pos Media Televisi (JTV) Surabaya, 10 Agustus sampai 23 Desember 2026 |
| Perancangan *UI/UX* & Navigasi Global | Menyusun panduan *Design System* bersama di *Figma* mulai dari warna korporat JTV, tujuh palet status, tipografi *Inter* dan *Poppins*, hingga komponen pakai ulang. Hasil desain kemudian diterapkan ke *Tailwind CSS* dan navigasi *2-Tier Sidebar* agar keenam modul aktif ERP tampil seragam serta mudah dipelajari pengguna. |
| Pengembangan *Backend* (*Laravel 12* Modular) | Menata struktur 12 tabel inti basis data dan membangun jalur *RESTful API* pada *Modules/DataCenterOps/* untuk lima klaster ruang peladen. Cakupannya meliputi pengaman hapus dan alokasi rak (*HTTP 409*), telemetri *ASHRAE* ambang ganda, proteksi *Anti-SSRF* *CCTV*, serta verifikasi enam lapis *anti-replay* *Visitor Pass* dalam transaksi *lockForUpdate()*. |
| Pengembangan *Frontend* (*React 18* & *TypeScript 5.6*) | Membangun seluruh layar operasional harian di *MSDCFrontend* untuk lima klaster, seperti peta elevasi rak 42U *RackVisualPicker*, pemutar siaran *CCTV* *HlsPlayer*, kartu *E-Badge* lokal *fail-closed*, hingga layar *Scanner Pos Jaga* yang menampilkan jumlah tamu aktif secara langsung (*Live Headcount*). |
| Sinkronisasi Kontrak API Lintas Tim | Menyelaraskan pertukaran data dengan empat tim mitra tanpa mencampuri kode internal mereka: *CorePlatform* untuk autentikasi *OAuth2*, *RBAC*, dan *workflow*; *CRM & Sales* untuk validasi kontrak kolokasi; *Finance & Accounting* untuk penagihan *Remote Hands*; serta *HR & Service Support* untuk jadwal piket teknisi. |
| Pengujian, Kualitas Kode, & UAT *Staging* | Menjaga kerapian kode lewat cabang *Git* terisolasi (*team3/update*), menulis 11 *suite* uji otomatis *PHPUnit* (170 skenario dan 1.149 *assertions* lulus 100%), memeriksa kontrak API pada *Postman*, serta mendampingi demonstrasi alur *end-to-end* saat UAT *staging* bersama Pembimbing Lapangan. |

: Matriks Peran dan Lingkup Kerja Fullstack Developer pada Ekosistem MSDC Enterprise ERP

## Lampiran 4. Letter of Acceptance (LOA) {-}

Surat balasan penerimaan magang (*Letter of Acceptance*, LOA) diterbitkan oleh PT Jawa Pos Media Televisi (JTV) Surabaya bertanggal 20 Agustus 2026. Surat perihal *Balasan Permohonan Magang* tersebut ditujukan kepada Ibu Dr. Intan Yuniar Purbasari, S.Kom., M.Sc. selaku Ketua Program Studi Informatika pada Universitas Pembangunan Nasional "Veteran" Jawa Timur. Melalui ketetapan tersebut, mitra menerima mahasiswa Muhammad Akmal Firmansyah bernomor pokok 24081010291 beserta rekan satu program studi, Najaf Ali bernomor pokok 24081010255, untuk bertugas pada Bagian IT. Rentang penugasan yang tertera pada surat berlangsung mulai 03 Agustus hingga 23 Desember 2026, dengan pengerjaan proyek lapangan efektif berlangsung dua puluh pekan dari 10 Agustus sampai 23 Desember 2026. Surat disahkan oleh Ibu Iffah Maryam selaku pejabat Umum dan HRD lengkap dengan tanda tangan basah dan stempel resmi perusahaan, sebagaimana pindaian yang dilampirkan berikut.

![Surat Penerimaan Magang (Letter of Acceptance) dari PT Jawa Pos Media Televisi (JTV)](gambar/LOA.png){width=70%}

## Lampiran 5. Memorandum of Agreement (MoA) {-}

Pelaksanaan kegiatan Praktik Kerja Lapangan di PT Jawa Pos Media Televisi (JTV) bernaung di bawah payung hukum Perjanjian Kerja Sama (*Memorandum of Agreement*, MoA) mengenai Kerja Sama di Bidang Pendidikan, Penelitian, dan Pengabdian kepada Masyarakat bernomor *015/UN63.7/PKS/2024* dan *006/PKS/JTV/II/2024*. Perjanjian tersebut ditandatangani pada 26 Februari 2024 antara Fakultas Ilmu Komputer Universitas Pembangunan Nasional "Veteran" Jawa Timur yang diwakili Dekan Prof. Dr. Ir. Novirina Hendrasarie, M.T. selaku Pihak Pertama dan PT Jawapos Media Televisi yang diwakili Direktur Ibu Rina Prabawati selaku Pihak Kedua, sebagaimana pindaian halaman pengesahan berikut.

![Perjanjian Kerja Sama (Memorandum of Agreement) antara Fakultas Ilmu Komputer UPN "Veteran" Jawa Timur dan PT Jawa Pos Media Televisi (JTV)](gambar/01-profil/moa-pks-jtv.png){width=70%}

## Lampiran 6. Dokumentasi Kegiatan PKL {-}

Pelaksanaan PKL menerapkan pola kerja hibrida dengan pertemuan *Work From Office* (WFO) rutin setiap hari Kamis di ruang rapat Unit IT Gedung JTV, Kompleks Graha Pena Surabaya. Melengkapi dokumentasi diskusi awal pada Bab III dan sesi UAT pada Bab IV, tiga foto kegiatan luring berikut memperlihatkan suasana persiapan pengujian, evaluasi antarmuka di layar proyektor, serta pengarahan mingguan bersama Pembimbing Lapangan.

![Suasana Persiapan Pengujian dan Sinkronisasi Progres Modul ERP pada Sesi WFO di Graha Pena](gambar/06-wfo/4.jpeg){width=78%}

![Evaluasi Bersama Tampilan Dasbor Sistem pada Layar Proyektor Ruang Rapat Unit IT JTV](gambar/06-wfo/5.jpeg){width=78%}

![Sesi Pengarahan, Evaluasi Mingguan, dan Koordinasi Lintas Tim Bersama Pembimbing Lapangan](gambar/06-wfo/6.jpeg){width=78%}
