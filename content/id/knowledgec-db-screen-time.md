---
title: Mengenal knowledgeC.db dan Durasi Layar di Mac
description: knowledgeC.db adalah database SQLite macOS yang mencatat penggunaan app. Pelajari lokasi, cara aman membacanya, dan batas riwayat beberapa minggu.
question: Apa itu knowledgeC.db dan bagaimana cara membaca data Durasi Layar darinya?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db adalah database SQLite tempat macOS mencatat aktivitas, seperti app yang digunakan dan waktunya.** Salinan per pengguna berada di `~/Library/Application Support/Knowledge/knowledgeC.db` dan merupakan salah satu sumber data Durasi Layar. Anda bisa membacanya dengan alat bawaan `sqlite3` setelah Terminal mendapat Akses Disk Penuh; sebaiknya gunakan salinan. Database ini tidak didokumentasikan, hanya mencakup sekitar empat minggu seperti laporan Durasi Layar, dan pada macOS versi terbaru banyak data penggunaan sudah dipindahkan ke penyimpanan baru bernama Biome.

## Lokasi dan isinya

Berkas ini ada di Library pengguna Anda, bersama berkas pendamping berakhiran `-wal` dan `-shm` yang menyimpan penulisan terbaru. Tabel utamanya adalah `ZOBJECT`. Setiap baris berisi peristiwa dengan waktu mulai dan selesai, serta nama “stream” yang menunjukkan jenis peristiwa. Yang berkaitan dengan Durasi Layar:

- `/app/usage`: app yang aktif di latar depan, dengan `ZVALUESTRING` berisi pengenal bundel (misalnya `com.apple.Safari`).
- `/app/webUsage`: durasi situs web yang dicatat untuk browser.

`ZSTARTDATE` dan `ZENDDATE` menggunakan waktu absolut Mac: detik sejak 1 Januari 2001. Tambahkan 978307200 untuk mendapatkan waktu Unix. Kolom `ZSOURCE` mengarah ke tabel `ZSOURCE` yang memuat pengenal perangkat, sehingga baris yang tersinkron dari perangkat lain dapat dibedakan.

Ada juga salinan tingkat sistem di `/private/var/db/CoreDuet/Knowledge/`, yang dilindungi lebih ketat. Untuk penggunaan Anda sendiri, periksa salinan dalam Library pengguna.

## Cara membacanya dengan aman

1. Buka **menu Apple > Pengaturan Sistem > Privasi & Keamanan > Akses Disk Penuh**, lalu aktifkan untuk **Terminal**. Tutup dan buka kembali Terminal.
2. Salin database dan berkas pendampingnya ke folder sendiri: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Buka salinannya: `sqlite3 ~/kc/knowledgeC.db`
4. Tampilkan stream yang dicatat Mac: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Periksa rentang tanggal: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Ketik `.quit` setelah selesai, lalu matikan Akses Disk Penuh untuk Terminal jika tidak diperlukan lagi.

Mengapa harus disalin dahulu? Berkas asli sedang dipakai sistem. Membaca salinan tidak mengganggunya, dan Anda tidak akan mengubahnya tanpa sengaja. Salin juga berkas `-wal`, agar catatan terbaru tidak terlewat.

Untuk kueri siap pakai yang menghasilkan data per app per hari ke berkas lembar kerja, lihat [ekspor Durasi Layar ke CSV](/screen-time-csv-export/).

## Batasan yang perlu diingat

- **Rentang singkat yang sama.** Catatan dibersihkan dengan jadwal yang kira-kira sama seperti Durasi Layar, sekitar empat minggu. Database bukan arsip jangka panjang tersembunyi, dan hari yang dihapus tidak dapat dipulihkan darinya.
- **Biome.** Sejak macOS 13 dan iOS 16, Apple mencatat banyak data penggunaan di Biome, dalam `~/Library/Biome`, dengan format yang tidak didokumentasikan. Tergantung versi, isi `knowledgeC.db` mungkin lebih sedikit daripada laporan Durasi Layar, atau beberapa stream kosong.
- **Tidak didokumentasikan dan terus berubah.** Apple bisa mengganti nama tabel dan stream dalam pembaruan apa pun. Kueri yang berhasil hari ini mungkin tidak menghasilkan apa-apa setelah pembaruan.
- **Total tidak selalu sama.** Durasi Layar menerapkan aturan sendiri untuk sesi yang tumpang tindih dan sangat singkat, sehingga penjumlahan Anda bisa berbeda dari laporan Apple.
- **Data iPhone.** Penggunaan iPhone hanya sampai ke Mac jika Bagikan di Semua Perangkat aktif, dan lokasi penyimpanannya tergantung versi macOS.

## Pertanyaan umum

### Bisakah knowledgeC.db dibuka tanpa Akses Disk Penuh?

Tidak. macOS melindungi folder Knowledge, sehingga Terminal atau app lain menerima pesan “Operation not permitted” sampai mendapat Akses Disk Penuh. Itulah satu-satunya cara yang diizinkan macOS untuk membaca data Durasi Layar.

### Apakah knowledgeC.db menyimpan data lebih lama daripada Pengaturan Sistem?

Dalam praktiknya, tidak. Pembersihannya mengikuti jadwal yang kurang lebih sama, sehingga biasanya Anda hanya melihat beberapa minggu, bukan berbulan-bulan.

### Apakah knowledgeC.db ada di iPhone?

iOS memiliki database serupa, tetapi tidak bisa diakses pada iPhone biasa. App maupun pengguna tidak bisa membukanya, jadi Mac adalah tempat yang praktis untuk membaca data ini.

### Bolehkah saya menghapus atau mengeditnya?

Jangan. Mengedit database sistem bisa merusak Durasi Layar atau fitur lain, dan tidak ada manfaatnya. Gunakan salinan saja.

## Kapan Screen Time History membantu?

[Screen Time History](/) adalah app Mac yang membaca data Durasi Layar dengan Akses Disk Penuh, sehingga Anda tidak perlu menulis kueri atau mengikuti perubahan format sendiri. App menyimpan setiap hari sejak dipasang, termasuk iPhone jika Bagikan di Semua Perangkat aktif, dan tidak bisa mengembalikan hari yang sudah dihapus sistem.
