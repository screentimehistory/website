---
title: Cara menyimpan riwayat Screen Time selamanya
description: Durasi Layar menghapus data setelah sekitar empat minggu. Simpan tiap minggu sebelum hilang lewat tangkapan layar, catatan, atau app penyimpan otomatis.
question: Bagaimana cara menyimpan riwayat Durasi Layar selamanya?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Simpan sebelum Apple menghapusnya.** Durasi Layar Apple hanya menyimpan sekitar empat minggu, dan tidak ada pengaturan untuk menambahnya. Jadi, “selamanya” berarti menyalin data ke tempat lain setidaknya sekali setiap beberapa minggu: melalui tangkapan layar, catatan, atau app yang menyimpannya otomatis. Data yang sudah hilang tidak bisa diselamatkan, jadi semakin cepat mulai, semakin panjang riwayat Anda.

## Rutinitas mingguan tanpa app tambahan

1. Pilih hari tetap, misalnya setiap Senin, lalu atur pengingat berulang.
2. Di iPhone, buka **Pengaturan > Durasi Layar > Rerata Harian** (di iOS 26 dan versi sebelumnya: **Lihat Semua Aktivitas App & Situs Web**).
3. Ketuk **Minggu**, lalu geser mundur ke minggu yang baru selesai.
4. Ambil tangkapan layar grafik yang memuat total dan rata-rata harian.
5. Gulir ke bawah dan ambil tangkapan layar **Paling Sering Digunakan**, serta **Layar Bangun** dan **Notifikasi** jika Anda membutuhkannya.
6. Salin total mingguan dan rata-rata harian ke lembar kerja atau catatan: satu baris per minggu.
7. Pindahkan tangkapan layar ke album Foto bernama “Screen Time” agar mudah ditemukan.

Di Mac, laporan yang sama ada di **menu Apple > Pengaturan Sistem > Durasi Layar > Aktivitas App & Situs Web**. Pilih perangkat dari menu pop-up **Perangkat** agar catatan konsisten.

Karena Apple menyimpan kira-kira empat minggu, melewatkan satu Senin tidak masalah. Melewatkan satu bulan penuh akan meninggalkan celah permanen.

## Perbandingan pilihan

### Tangkapan layar

Cepat dan memuat semua yang terlihat di layar, tetapi sulit dicari atau dijumlahkan nanti. Cocok sebagai pelengkap cadangan untuk catatan.

### Catatan manual

Lembar kerja berisi tanggal, total mingguan, rata-rata harian, dan tiga app teratas. Mudah dijumlahkan per bulan dan tahun, serta dibuat grafiknya. Namun, hanya angka yang Anda ketik yang tersimpan, sehingga rincian per app biasanya terbatas.

### Membaca database sendiri (Mac, tingkat lanjut)

Di Mac, data Durasi Layar berada dalam database sistem seperti [knowledgeC.db](/knowledgec-db-screen-time/). Dengan Akses Disk Penuh untuk Terminal, Anda bisa menyalinnya, menjalankan kueri menggunakan `sqlite3`, lalu menyimpan hasilnya. Datanya hanya mencakup beberapa minggu yang sama, jadi proses ini harus diulang rutin. Apple juga mengubah penyimpanannya antarversi macOS tanpa pemberitahuan. [Ekspor Durasi Layar ke CSV](/screen-time-csv-export/) menjelaskan langkah-langkahnya.

### App yang menyimpan setiap hari

App Mac dengan Akses Disk Penuh bisa membaca data Durasi Layar yang sama dan menyimpan setiap hari saat datanya tersedia. Anda tidak perlu lagi mengingat jadwal setiap Senin, dan rincian per app tetap tersimpan.

## Hal yang bisa memutus riwayat

- **Mematikan Durasi Layar.** **Matikan Aktivitas App & Situs Web** menghapus riwayat pada perangkat itu. Simpan data yang diperlukan terlebih dahulu.
- **Perangkat baru.** iPhone atau Mac baru biasanya memulai Durasi Layar dari nol, bahkan setelah pemulihan.
- **Mengganti Akun Apple.** Keluar dari akun atau menggunakan Durasi Layar dengan akun lain bisa mereset laporan.
- **Bagikan di Semua Perangkat tidak aktif.** Tanpanya, Mac tidak bisa melihat penggunaan iPhone, sehingga penyimpanan melalui Mac hanya mencakup Mac.

Sinkronisasi Durasi Layar melalui iCloud bukan cadangan. Fitur ini membagikan rentang data terbaru yang sama antarperangkat dan menghapus hari lama dengan jadwal yang sama.

## Yang tidak tercakup dalam “selamanya”

Anda tidak bisa menambahkan hari sebelum mulai menyimpan. Jika memerlukan angka lama, periksa Foto dan Pesan untuk mencari tangkapan layar lama. Untuk mengetahui yang bisa dan tidak bisa dipulihkan, lihat [Durasi Layar beberapa bulan lalu](/see-screen-time-from-months-ago/).

## Kapan Screen Time History membantu?

[Screen Time History](/) adalah app Mac (macOS 14 atau lebih baru) yang membaca data Durasi Layar yang sama dan menyimpan setiap hari sejak dipasang, termasuk iPhone saat Bagikan di Semua Perangkat aktif. Riwayat dicadangkan ke iCloud Anda sendiri, dan durasi harian per app bisa diekspor untuk seluruh periode. App memerlukan Akses Disk Penuh dan tidak dapat memulihkan hari yang dihapus sebelum pemasangan.
