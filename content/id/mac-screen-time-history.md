---
title: Cara melihat riwayat Screen Time di Mac
description: Riwayat Durasi Layar Mac ada di Pengaturan Sistem > Durasi Layar > Aktivitas App & Situs Web. Gunakan menu tanggal untuk melihat sekitar empat minggu.
question: Bagaimana cara melihat riwayat Durasi Layar di Mac?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Buka Pengaturan Sistem > Durasi Layar > Aktivitas App & Situs Web, lalu mundur dengan panah atau menu pop-up tanggal.** Anda bisa melihat hari tertentu atau satu minggu penuh, untuk Mac saja atau semua perangkat. Riwayat hanya mencakup sekitar empat minggu: hari yang lebih lama dihapus macOS, dan tidak ada pengaturan, ekspor, atau salinan iCloud yang menyimpannya lebih lama.

## Melihat hari dan minggu sebelumnya di Mac

1. Pilih **menu Apple** > **Pengaturan Sistem**, lalu klik **Durasi Layar** di bar samping.
2. Klik **Aktivitas App & Situs Web**.
3. Gunakan menu pop-up **Perangkat** untuk memilih Mac ini, iPhone, atau **Semua Perangkat**.
4. Gunakan **panah kiri dan kanan** untuk berpindah satu hari, atau buka **menu pop-up tanggal** dan pilih minggu, misalnya **Minggu Lalu**.
5. Di bawah grafik, gunakan menu pop-up **Tampilkan** untuk beralih antara app dan kategori. Klik app untuk melihat durasinya dalam periode tersebut.
6. Klik **Hari Ini** agar kembali ke hari berjalan.

Untuk riwayat layar bangun dan notifikasi, kembali ke panel Durasi Layar lalu buka **Layar Bangun** atau **Notifikasi**; kontrol tanggalnya serupa.

Jika iPhone tidak ada di menu pop-up **Perangkat**, aktifkan **Bagikan di Semua Perangkat** di iPhone dan Mac. Lihat [Durasi Layar di Mac](/screen-time-on-mac/) untuk pengaturannya.

## Batas riwayat dan alasannya

Apple tidak memublikasikan angka pasti, tetapi laporan Mac menyimpan kira-kira empat minggu, sama seperti iPhone. Saat suatu hari melewati batas, datanya hilang dari Pengaturan Sistem dan database sumber. Tidak ada tampilan bulan atau tahun, sehingga pertanyaan seperti “berapa lama saya memakai Mac pada bulan Maret?” tidak bisa dijawab dari laporan Apple saja. Selengkapnya: [batas riwayat Durasi Layar](/see-screen-time-from-months-ago/).

## Lokasi penyimpanan riwayat di disk

Data Durasi Layar Mac disimpan dalam database sistem, bukan berkas yang bisa langsung dibuka. Secara historis, database utamanya adalah `knowledgeC.db` di `~/Library/Application Support/Knowledge/`, dengan penggunaan app di tabel `ZOBJECT` dalam stream seperti `/app/usage`. Sejak macOS 13, Apple juga mencatat banyak data ini di Biome (`~/Library/Biome`), dengan format yang tidak didokumentasikan dan berubah antarversi.

Untuk membacanya, Terminal atau alat lain harus diberi Akses Disk Penuh. Jika ingin mencoba, salin berkasnya dahulu dan jalankan kueri pada salinan. Catatan hanya mencakup rentang singkat yang sama, jadi cara ini tidak menemukan riwayat yang lebih lama. Lihat [knowledgeC.db dan Durasi Layar](/knowledgec-db-screen-time/).

## Pertanyaan umum

### Bisakah saya mengekspor riwayat Durasi Layar dari Mac?

Tidak dari Pengaturan Sistem karena tidak ada tombol ekspor. Pilihannya adalah tangkapan layar, mencatat angka manual, menjalankan kueri database sendiri, atau memakai app yang membacanya. Lihat [ekspor data Durasi Layar di Mac](/export-screen-time-data-mac/).

### Mengapa jumlah hari di Mac lebih sedikit daripada di iPhone?

Setiap perangkat menyimpan rentangnya sendiri sejak Durasi Layar diaktifkan di sana. Jika Durasi Layar atau Bagikan di Semua Perangkat baru diaktifkan di Mac, atau Mac direset maupun masuk dengan Akun Apple lain, data yang bisa ditampilkan lebih sedikit.

### Apakah cadangan Time Machine menyimpan Durasi Layar lama?

Cadangan Time Machine mungkin memuat salinan database sistem tersebut, tetapi Apple tidak menyediakan cara untuk memulihkan riwayat Durasi Layar darinya. Mengganti database sistem manual juga bisa menimbulkan masalah. Jangan mengandalkannya sebagai arsip riwayat.

## Kapan Screen Time History membantu?

[Screen Time History](/) adalah app Mac yang membaca data yang sama dengan izin Anda (Akses Disk Penuh) dan menyimpan setiap hari sejak dipasang. Anda mendapatkan tampilan bulan dan tahun, rata-rata harian, durasi per app, dan ekspor seluruh riwayat. iPhone ikut tercakup saat Bagikan di Semua Perangkat aktif. App tidak dapat memulihkan hari yang dihapus macOS sebelum pemasangan.
