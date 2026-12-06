---
title: knowledgeC.db dan Masa Skrin pada Mac, diterangkan
description: knowledgeC.db ialah pangkalan data SQLite macOS yang merekodkan penggunaan app. Ketahui lokasinya, cara membacanya dan mengapa rekodnya hanya beberapa minggu.
question: Apakah knowledgeC.db dan bagaimana saya membaca data Masa Skrin daripadanya?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db ialah pangkalan data SQLite tempat macOS merekodkan aktiviti seperti app yang sedang digunakan dan waktunya.** Salinan bagi setiap pengguna berada di `~/Library/Application Support/Knowledge/knowledgeC.db`, dan ia ialah salah satu sumber data Masa Skrin. Anda boleh membacanya menggunakan alat terbina dalam `sqlite3` setelah Terminal mendapat Akses Cakera Penuh, sebaik-baiknya pada salinan. Ia tidak didokumentasikan, meliputi kira-kira empat minggu yang sama seperti laporan Masa Skrin, dan pada versi macOS terkini, banyak data penggunaan telah berpindah ke stor baharu bernama Biome.

## Lokasi dan kandungannya

Fail ini berada dalam Library pengguna anda, bersebelahan fail iringan yang berakhir dengan `-wal` dan `-shm`, yang menyimpan penulisan terkini. Jadual utamanya ialah `ZOBJECT`. Setiap baris ialah peristiwa dengan masa mula, masa tamat dan nama “strim” yang menunjukkan jenis peristiwa itu. Yang berkaitan dengan Masa Skrin:

- `/app/usage`: app yang berada di latar depan, dengan `ZVALUESTRING` menyimpan pengecam berkasnya (contohnya `com.apple.Safari`).
- `/app/webUsage`: masa tapak web yang direkodkan untuk pelayar.

`ZSTARTDATE` dan `ZENDDATE` menggunakan masa mutlak Mac: saat sejak 1 Januari 2001. Tambah 978307200 untuk mendapatkan masa Unix. Lajur `ZSOURCE` merujuk kepada jadual `ZSOURCE`, yang mengandungi pengecam peranti, supaya baris yang disegerakkan daripada peranti lain boleh dibezakan.

Terdapat juga salinan seluruh sistem di bawah `/private/var/db/CoreDuet/Knowledge/`, yang dilindungi dengan lebih ketat. Untuk penggunaan sendiri, lihat salinan dalam Library anda.

## Cara membacanya dengan selamat

1. Buka **menu Apple > Seting Sistem > Privasi & Keselamatan > Akses Cakera Penuh** dan aktifkannya untuk **Terminal**. Keluar dan buka semula Terminal.
2. Salin pangkalan data dan fail iringannya ke folder sendiri: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Buka salinan: `sqlite3 ~/kc/knowledgeC.db`
4. Senaraikan strim yang direkodkan oleh Mac: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Semak julat tarikh: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Taip `.quit` apabila selesai, dan nyahaktifkan Akses Cakera Penuh untuk Terminal jika tidak diperlukan lagi.

Mengapa perlu menyalin dahulu: fail asal sedang digunakan oleh sistem. Membaca salinan tidak mengganggunya, dan anda tidak akan mengubah apa-apa secara tidak sengaja. Salin fail `-wal` juga, atau rekod terkini mungkin tidak disertakan.

Untuk pertanyaan siap guna bagi setiap app dan setiap hari yang menghasilkan fail hamparan, lihat [eksport CSV Masa Skrin](/screen-time-csv-export/).

## Had yang perlu diingat

- **Tempoh pendek yang sama.** Rekod dibuang mengikut jadual yang lebih kurang sama seperti Masa Skrin, kira-kira empat minggu. Pangkalan data ini bukan arkib jangka panjang tersembunyi, dan hari yang dipadamkan tidak boleh dipulihkan daripadanya.
- **Biome.** Sejak macOS 13 dan iOS 16, Apple merekodkan banyak data penggunaan dalam Biome, di bawah `~/Library/Biome`, dalam format yang tidak didokumentasikan. Bergantung pada versi, `knowledgeC.db` mungkin mengandungi kurang data daripada laporan Masa Skrin, atau sesetengah strim mungkin kosong.
- **Tidak didokumentasikan dan boleh berubah.** Apple boleh mengubah nama jadual dan strim dalam mana-mana kemas kini. Pertanyaan yang berfungsi hari ini mungkin tidak menghasilkan apa-apa selepas kemas kini.
- **Jumlah tidak semestinya sepadan.** Masa Skrin menggunakan peraturannya sendiri untuk sesi bertindih dan sesi yang sangat singkat, jadi jumlah kiraan anda boleh berbeza daripada laporan Apple.
- **Data iPhone.** Penggunaan iPhone hanya sampai ke Mac apabila Kongsi Merentas Peranti diaktifkan, dan tempat penyimpanannya bergantung pada versi macOS.

## Soalan lazim

### Bolehkah saya membuka knowledgeC.db tanpa Akses Cakera Penuh?

Tidak. macOS melindungi folder Knowledge, jadi Terminal (atau mana-mana app) menerima “Operation not permitted” sehingga diberikan Akses Cakera Penuh. Itulah satu-satunya cara macOS membenarkan data Masa Skrin dibaca.

### Adakah knowledgeC.db mengandungi data Masa Skrin yang lebih lama daripada Seting Sistem?

Dalam penggunaan sebenar, tidak. Ia dibersihkan mengikut jadual yang hampir sama, jadi anda biasanya melihat beberapa minggu, bukan beberapa bulan.

### Adakah knowledgeC.db ada pada iPhone?

iOS mempunyai pangkalan data yang serupa, tetapi ia tidak boleh dicapai pada iPhone biasa. App dan pengguna tidak boleh membukanya, jadi Mac ialah tempat yang praktikal untuk membaca data ini.

### Bolehkah saya memadamkan atau menyuntingnya?

Jangan. Menyunting pangkalan data sistem boleh merosakkan Masa Skrin atau ciri lain, dan tiada manfaatnya. Gunakan salinan sahaja.

## Bagaimana Screen Time History membantu

[Screen Time History](/) ialah app Mac yang membaca data Masa Skrin dengan Akses Cakera Penuh, jadi anda tidak perlu menulis pertanyaan atau mengikuti perubahan format sendiri. Ia menyimpan setiap hari sejak dipasang, termasuk iPhone apabila Kongsi Merentas Peranti diaktifkan, dan tidak boleh mengembalikan hari yang sudah dibuang oleh sistem.
