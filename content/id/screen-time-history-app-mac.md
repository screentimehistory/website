---
title: Screen Time History untuk Mac dan cara menyiapkannya
description: Screen Time History menyimpan Durasi Layar melewati batas empat minggu Apple, termasuk iPhone melalui Bagikan di Semua Perangkat. Siapkan dalam beberapa menit.
question: Adakah app Mac yang menyimpan riwayat Durasi Layar?
updated: 2026-12-01
related: keep-screen-time-history-forever, screen-time-history-vs-apple-screen-time, mac-screen-time-history, share-across-devices-not-working, export-screen-time-data-mac
schema: howto
faq: true
---
**Ada: Screen Time History adalah app Mac yang menyimpan Durasi Layar setiap hari agar tidak hilang setelah batas sekitar empat minggu dari Apple.** App membaca data Durasi Layar yang sudah dicatat Mac, termasuk iPhone jika Bagikan di Semua Perangkat aktif. Diperlukan macOS 14 atau lebih baru dan Akses Disk Penuh. Riwayat disimpan sejak hari pemasangan; hari yang sudah dihapus Apple tidak bisa dikembalikan.

## Cara menyiapkan

1. Unduh app dari [halaman unduhan](/), lalu buka DMG.
2. Seret **Screen Time History** ke folder **Aplikasi**, lalu buka dari sana.
3. Buka **menu Apple** > **Pengaturan Sistem** > **Privasi & Keamanan** > **Akses Disk Penuh**.
4. Aktifkan sakelar di sebelah **Screen Time History**. Jika tidak terdaftar, klik tombol tambah (+) dan pilih app dari Aplikasi. Buka ulang app jika diminta.
5. Di iPhone, buka **Pengaturan** > **Durasi Layar** > **Kelola Durasi Layar**, lalu aktifkan **Bagikan di Semua Perangkat** (di iOS 26 dan versi sebelumnya langsung di **Pengaturan** > **Durasi Layar**).
6. Di Mac, buka **Pengaturan Sistem** > **Durasi Layar**, lalu aktifkan juga **Bagikan di Semua Perangkat**. Kedua perangkat harus menggunakan Akun Apple yang sama.

App telah dinotarisasi oleh Apple dan memperbarui dirinya sendiri. Jika data iPhone belum langsung muncul, tunggu sinkronisasi iCloud, atau lihat [Bagikan di Semua Perangkat tidak berfungsi](/share-across-devices-not-working/).

## Yang ditampilkan

- **Total dan rata-rata harian** untuk hari, minggu, bulan, atau tahun mana pun, beserta perubahan dari periode sebelumnya.
- **Kategori** dan **app yang paling sering digunakan** per hari atau periode.
- **Peta panas berdasarkan waktu dalam sehari**, dengan total untuk malam, pagi, siang, dan sore hingga malam.
- **Layar bangun** dan **app pertama yang digunakan setelah setiap layar bangun**.
- **iPhone dan Mac berdampingan**, agar Anda bisa melihat asal durasi penggunaan.
- **Ekspor** durasi harian per app untuk seluruh riwayat tersimpan.

## Mengapa perlu Akses Disk Penuh?

macOS menyimpan Durasi Layar dalam database sistem terlindungi. Akses Disk Penuh adalah satu-satunya cara yang diizinkan macOS agar app dapat membacanya. App menggunakan izin ini untuk membaca data Durasi Layar dan tidak membutuhkan akun.

## Privasi

Tidak ada akun maupun analitik. Riwayat tersimpan dicadangkan ke iCloud Anda sendiri di folder app, dan tidak ada yang dikirim ke pengembang.

## Batasan yang perlu diketahui

- **Riwayat dimulai pada hari pemasangan.** Hari yang dihapus Apple sebelum app dipasang tidak bisa dipulihkan oleh app ini maupun pihak lain. Semakin cepat dipasang, semakin banyak yang tersimpan.
- **Harus ada Mac.** App berjalan di Mac dengan macOS 14 atau lebih baru.
- **Data iPhone bergantung pada sinkronisasi Apple.** Tanpa Bagikan di Semua Perangkat pada kedua perangkat dan Akun Apple yang sama, hanya penggunaan Mac yang tercakup. Keterlambatan sinkronisasi Apple juga menunda data iPhone di app.
- **Menampilkan yang dicatat Apple.** Jika Durasi Layar salah menghitung, app menampilkan angka yang sama. Lihat [mengapa Durasi Layar bisa salah](/screen-time-wrong/).
- **Tidak memblokir app.** Tidak ada Alokasi Waktu atau Jadwal Durasi Layar (Waktu Henti dan Batas App di iOS 26 dan versi sebelumnya), maupun pengawasan orang tua. Tetap gunakan Durasi Layar Apple untuk itu; app ini melengkapinya. Untuk perbandingan berdampingan, lihat [Screen Time History vs Durasi Layar Apple](/screen-time-history-vs-apple-screen-time/).

## Pertanyaan umum

### Apakah bisa digunakan tanpa Mac?

Tidak. App berjalan di Mac dan membaca data Durasi Layar di sana. Data iPhone sampai melalui Bagikan di Semua Perangkat.

### Apakah app mengubah pengaturan Durasi Layar saya?

Tidak. App hanya membaca data Durasi Layar; tidak memblokir atau membatasi app dan tidak menggantikan kontrol Apple. Durasi Layar Apple tetap bekerja seperti sebelumnya.

### Bagaimana jika saya memasang ulang macOS atau membeli Mac baru?

Riwayat tersimpan dicadangkan ke iCloud Anda sendiri dalam folder app, sehingga tidak hanya berada di disk satu Mac.

## Kapan Screen Time History membantu?

Halaman ini membahas [Screen Time History](/) sendiri. Singkatnya: pasang sedini mungkin, aktifkan Bagikan di Semua Perangkat di iPhone dan Mac, lalu setiap hari data Durasi Layar akan disimpan untuk tampilan bulan dan tahun, perbandingan, serta ekspor, tanpa bergantung pada batas empat minggu Apple.
