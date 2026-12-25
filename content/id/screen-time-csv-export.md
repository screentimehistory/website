---
title: Bisakah data Screen Time diekspor ke CSV?
description: Durasi Layar tidak menyediakan ekspor CSV. Di Mac, buat CSV dari knowledgeC.db dengan sqlite3; di iPhone, gunakan tangkapan layar dan catatan manual.
question: Bagaimana cara mengekspor data Durasi Layar ke berkas CSV?
updated: 2026-12-01
related: 
schema: howto
---
**Tidak dari Durasi Layar Apple; tidak ada ekspor CSV maupun format lain.** Di Mac, Anda bisa membuat CSV sendiri dengan menjalankan kueri database sistem `knowledgeC.db` memakai alat bawaan `sqlite3`, setelah memberi Terminal Akses Disk Penuh. Datanya hanya mencakup sekitar empat minggu terakhir, dan angkanya mungkin tidak persis sama dengan laporan Apple. Tanpa Mac, satu-satunya cara adalah mengetik angka dari tangkapan layar ke lembar kerja.

## Membuat CSV dari knowledgeC.db di Mac

1. Buka **menu Apple > Pengaturan Sistem > Privasi & Keamanan > Akses Disk Penuh**, aktifkan untuk **Terminal** (gunakan tombol **+** untuk menambahkannya jika tidak terdaftar), lalu tutup dan buka kembali Terminal.
2. Buat folder kerja: `mkdir -p ~/Desktop/screentime-copy`
3. Salin database dan berkas pendampingnya agar tidak menyentuh berkas asli yang sedang dipakai: `cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/Desktop/screentime-copy/`
4. Pastikan salinan bisa dibuka: `sqlite3 ~/Desktop/screentime-copy/knowledgeC.db ".tables"` seharusnya menampilkan tabel, termasuk `ZOBJECT` dan `ZSOURCE`.
5. Jalankan kueri di bawah dengan keluaran CSV dan simpan ke berkas di Desktop.
6. Buka `screen-time.csv` di Numbers atau Excel.
7. Matikan kembali Akses Disk Penuh untuk Terminal jika tidak diperlukan lagi.

Kueri ini menjumlahkan penggunaan per hari dan per app. Cap waktu dalam database menggunakan waktu absolut Mac, yaitu detik sejak 1 Januari 2001. Menambahkan 978307200 mengubahnya menjadi waktu Unix biasa:

```
sqlite3 -header -csv ~/Desktop/screentime-copy/knowledgeC.db "
SELECT
  date(o.ZSTARTDATE + 978307200, 'unixepoch', 'localtime') AS day,
  o.ZVALUESTRING AS app,
  ROUND(SUM(o.ZENDDATE - o.ZSTARTDATE) / 60.0, 1) AS minutes,
  s.ZDEVICEID AS device
FROM ZOBJECT o
LEFT JOIN ZSOURCE s ON o.ZSOURCE = s.Z_PK
WHERE o.ZSTREAMNAME = '/app/usage'
GROUP BY day, app, device
ORDER BY day, minutes DESC;
" > ~/Desktop/screen-time.csv
```

`app` adalah pengenal bundel, misalnya `com.apple.Safari`. `device` memisahkan baris dari perangkat berbeda jika ada data perangkat lain. Durasi situs web berada dalam stream terpisah, `/app/webUsage`, yang bisa ditanyakan dengan cara serupa.

## Baca hasilnya dengan cermat

- **Rentangnya singkat.** Database dibersihkan dengan jadwal yang kira-kira sama dengan laporan, jadi hasilnya sekitar empat minggu. Jalankan lagi secara rutin dan simpan setiap CSV jika ingin riwayat lebih panjang.
- **Angkanya mungkin berbeda dari Durasi Layar.** Sejak macOS 13, Apple juga mencatat banyak data penggunaan di penyimpanan baru bernama Biome (`~/Library/Biome`), yang formatnya tidak didokumentasikan. Tergantung versi macOS, sebagian penggunaan mungkin tidak ada di `knowledgeC.db`, dan sesi tumpang tindih atau sangat singkat dihitung berbeda dari laporan Apple.
- **Bisa berhenti berfungsi.** Apple tidak mendokumentasikan tabel ini, dan pembaruan bisa mengganti nama atau mengosongkannya. Jika kueri tidak menghasilkan data, periksa `SELECT DISTINCT ZSTREAMNAME FROM ZOBJECT;` untuk melihat stream yang disimpan versi Anda.
- **“Operation not permitted”** berarti Terminal belum memiliki Akses Disk Penuh, atau belum dibuka ulang setelah diberi izin.

Latar belakang berkas ini dijelaskan di [knowledgeC.db dan Durasi Layar](/knowledgec-db-screen-time/).

## Tanpa Mac: tangkapan layar dan catatan manual

Di iPhone, tidak ada berkas yang bisa Anda kueri. Sebagai gantinya:

- Buka **Pengaturan > Durasi Layar > Rerata Harian** (di iOS 26 dan versi sebelumnya: **Lihat Semua Aktivitas App & Situs Web**), lalu ambil tangkapan layar setiap tampilan **Minggu** atau **Hari** dan daftar **Paling Sering Digunakan**.
- Buat lembar kerja dengan kolom tanggal, app, dan menit, lalu ketik nilainya. Teks Langsung memungkinkan Anda menyalin angka langsung dari tangkapan layar.
- Simpan sebagai CSV dari Numbers (**File > Ekspor Ke > CSV**) atau Google Sheets.

Proses ini melelahkan untuk data harian per app, tetapi masih masuk akal untuk total mingguan. Anda juga bisa mengaktifkan **Bagikan di Semua Perangkat** agar penggunaan iPhone sampai ke Mac, lalu gunakan cara di atas. Lihat [ekspor dari iPhone](/export-screen-time-data-iphone/).

## Kapan Screen Time History membantu?

[Screen Time History](/) adalah app Mac yang membaca data Durasi Layar yang sama dengan Akses Disk Penuh, sehingga Anda tidak memerlukan Terminal atau SQL. App menyimpan setiap hari sejak dipasang, termasuk iPhone jika Bagikan di Semua Perangkat aktif, dan mengekspor durasi harian per app untuk seluruh riwayat. App tidak bisa mengekspor hari yang sudah dihapus Apple sebelum pemasangan.
