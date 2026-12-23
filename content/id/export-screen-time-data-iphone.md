---
title: Cara ekspor data Screen Time dari iPhone
description: iPhone tidak menyediakan ekspor Durasi Layar. Ambil tangkapan layar, catat manual, atau sinkronkan ke Mac melalui Bagikan di Semua Perangkat untuk diekspor.
question: Bagaimana cara mengekspor data Durasi Layar dari iPhone?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**Tidak ada opsi ekspor di iPhone.** Durasi Layar Apple di iOS tidak memiliki tombol ekspor, bagikan, atau unduh, dan app tidak bisa membaca data mentahnya di ponsel. Ada dua cara praktis: salin laporan secara manual melalui tangkapan layar atau catatan, atau aktifkan **Bagikan di Semua Perangkat** agar penggunaan iPhone tersinkron ke Mac, lalu ambil datanya di sana. Keduanya hanya mencakup sekitar empat minggu terakhir karena hanya itu yang disimpan Apple.

## Cara 1: salin laporan secara manual

1. Buka **Pengaturan > Durasi Layar**, lalu ketuk **Rerata Harian** (di iOS 26 dan versi sebelumnya: **Lihat Semua Aktivitas App & Situs Web**).
2. Ketuk **Minggu** (atau **Hari** untuk satu hari).
3. Ambil tangkapan layar grafik yang menampilkan total dan rata-rata harian.
4. Gulir dan ambil tangkapan layar **Paling Sering Digunakan**, **Layar Bangun**, **First Used after Pickup**, dan **Notifikasi** sesuai kebutuhan. Ketuk **Show More** di bawah Paling Sering Digunakan terlebih dahulu untuk melihat daftar app lengkap.
5. Geser mundur ke minggu sebelumnya dan ulangi untuk setiap minggu yang Anda inginkan.
6. Jika membutuhkan angka dalam lembar kerja, ketikkan dari tangkapan layar. Teks Langsung memungkinkan Anda memilih dan menyalin teks dalam tangkapan layar agar lebih cepat.

Cara ini bisa dilakukan di iPhone mana pun, tidak membutuhkan komputer, dan tangkapan layar dapat langsung dibagikan dari Foto. Namun, prosesnya lama jika Anda ingin rincian per app untuk banyak hari.

## Cara 2: sinkronkan ke Mac lalu ekspor di sana

Jika Mac Anda masuk dengan Akun Apple yang sama, data Durasi Layar iPhone bisa muncul di Mac:

1. Di iPhone, buka **Pengaturan > Durasi Layar > Kelola Durasi Layar**, lalu aktifkan **Bagikan di Semua Perangkat** (di iOS 26 dan versi sebelumnya, opsi ini langsung ada di **Pengaturan > Durasi Layar**).
2. Di Mac, buka **menu Apple > Pengaturan Sistem > Durasi Layar**, lalu aktifkan **Bagikan di Semua Perangkat** di bagian bawah panel.
3. Tunggu hingga tersinkron, lalu buka **Aktivitas App & Situs Web** di Mac dan pilih iPhone dari menu pop-up **Perangkat**.

Setelah data iPhone tersedia di Mac, pilihannya lebih banyak: baca dari database sistem dengan `sqlite3`, atau gunakan app Mac yang membaca data Durasi Layar. Lihat [ekspor data Durasi Layar di Mac](/export-screen-time-data-mac/) dan panduan [ekspor Durasi Layar ke CSV](/screen-time-csv-export/).

Jika iPhone tidak pernah muncul di menu Perangkat, lihat [Bagikan di Semua Perangkat tidak berfungsi](/share-across-devices-not-working/).

## Cara yang tidak berhasil

- **Cadangan iPhone.** Cadangan Finder atau iCloud bukan ekspor Durasi Layar yang bisa dibaca, dan memulihkannya tidak mengembalikan laporan lama.
- **App dari App Store.** API Durasi Layar Apple memungkinkan app mengatur batas dan menampilkan sebagian penggunaan dalam antarmukanya sendiri, tetapi tidak memberikan riwayat penggunaan mentah untuk diekspor.

## Pertanyaan umum

### Bisakah saya mengekspor Durasi Layar ke CSV dari iPhone?

Tidak. Durasi Layar iOS tidak menyediakan ekspor CSV maupun format berkas lain. Cara terdekat di ponsel adalah mengetik angka dari tangkapan layar ke lembar kerja.

### Seberapa jauh data yang bisa diekspor?

Hanya sejauh yang masih ditampilkan Durasi Layar, yaitu sekitar empat minggu. Hari-hari sebelumnya sudah dihapus dan tidak bisa diekspor dengan cara apa pun.

### Apakah harus punya Mac?

Hanya untuk cara kedua. Tangkapan layar dan pencatatan manual bisa dilakukan dengan iPhone saja.

### Apakah data iPhone anak akan tersinkron ke Mac saya?

Tidak bisa diandalkan. Bagikan di Semua Perangkat menyinkronkan perangkat dengan Akun Apple yang sama, sedangkan anak menggunakan akun sendiri. Keluarga Berbagi memungkinkan Anda melihat laporan anak, tetapi untuk menyimpan angkanya, tangkapan layar laporan itu adalah cara yang dapat diandalkan.

## Kapan Screen Time History membantu?

[Screen Time History](/) adalah app Mac, jadi menggunakan cara kedua: saat Bagikan di Semua Perangkat aktif, app membaca data Durasi Layar iPhone yang tersinkron ke Mac, menyimpan setiap hari sejak dipasang, dan dapat mengekspor durasi harian per app untuk seluruh riwayat. App ini tidak bisa mengekspor hari yang sudah dihapus Apple sebelum pemasangan.
