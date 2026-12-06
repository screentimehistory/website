---
title: Cara menyimpan sejarah Masa Skrin selama-lamanya
description: Masa Skrin memadamkan hari selepas kira-kira empat minggu. Simpan setiap minggu lebih awal melalui tangkap layar, catatan atau app yang menyimpan data.
question: Bagaimanakah saya menyimpan sejarah Masa Skrin selama-lamanya?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Simpan sebelum Apple memadamkannya.** Masa Skrin Apple hanya menyimpan kira-kira empat minggu, dan tiada seting untuk menambah tempoh itu. Jadi, “selama-lamanya” bermaksud menyalin data ke tempat lain sekurang-kurangnya sekali setiap beberapa minggu: melalui tangkap layar, catatan atau app yang menyimpannya secara automatik. Tiada apa-apa boleh menyelamatkan hari yang sudah hilang, jadi lebih awal anda bermula, lebih panjang sejarah anda.

## Rutin mingguan yang boleh dibuat tanpa app tambahan

1. Pilih hari tetap, misalnya setiap Isnin, dan sediakan peringatan berulang.
2. Pada iPhone, buka **Seting > Masa Skrin > Purata Harian** (pada iOS 26 dan lebih lama: **Lihat Aktiviti App & Tapak Web**).
3. Ketik **Minggu** dan leret ke belakang ke minggu yang baru tamat.
4. Ambil tangkap layar carta bersama jumlah dan purata harian.
5. Tatal ke bawah dan ambil tangkap layar **Paling Kerap Digunakan**, serta **Skrin Aktif** dan **Pemberitahuan** jika anda memerlukannya.
6. Salin jumlah dan purata harian minggu itu ke dalam hamparan atau nota: satu baris bagi setiap minggu.
7. Pindahkan tangkap layar ke album Foto bernama “Masa Skrin” supaya mudah dicari.

Pada Mac, laporan yang sama ada dalam **menu Apple > Seting Sistem > Masa Skrin > Aktiviti App & Tapak Web**. Pilih peranti daripada menu timbul **Peranti** supaya rekod anda konsisten.

Oleh sebab Apple menyimpan kira-kira empat minggu, terlepas satu hari Isnin tidak mengapa. Terlepas sebulan penuh akan meninggalkan jurang kekal.

## Perbandingan pilihan anda

### Tangkap layar

Cepat dan lengkap untuk perkara yang terpapar pada skrin, tetapi sukar dicari atau dijumlahkan kemudian. Sesuai sebagai sandaran kepada catatan.

### Catatan manual

Hamparan dengan tarikh, jumlah mingguan, purata harian dan tiga app teratas. Mudah dijumlahkan mengikut bulan dan tahun serta diplotkan dalam carta. Ia hanya menyimpan perkara yang anda taip, jadi butiran setiap app biasanya terhad.

### Membaca sendiri pangkalan data (Mac, lanjutan)

Pada Mac, data Masa Skrin berada dalam pangkalan data sistem seperti [knowledgeC.db](/knowledgec-db-screen-time/). Dengan Akses Cakera Penuh untuk Terminal, anda boleh menyalinnya, menjalankan pertanyaan dengan `sqlite3` dan menyimpan hasilnya. Ia hanya mengandungi beberapa minggu yang sama, jadi anda perlu mengulanginya secara tetap. Apple juga mengubah cara penyimpanan antara versi macOS tanpa notis. [Eksport CSV Masa Skrin](/screen-time-csv-export/) menerangkan langkahnya.

### App yang menyimpan setiap hari

App Mac dengan Akses Cakera Penuh boleh membaca data Masa Skrin yang sama dan menyimpan setiap hari apabila data itu direkodkan. Ini menghapuskan masalah “perlu ingat setiap Isnin” sambil mengekalkan butiran setiap app.

## Perkara yang boleh memutuskan sejarah anda

- **Mematikan Masa Skrin.** **Nyahaktifkan Aktiviti App & Tapak Web** mengosongkan sejarah pada peranti itu. Simpan perkara yang diperlukan terlebih dahulu.
- **Peranti baharu.** iPhone atau Mac baharu biasanya memulakan Masa Skrin dari kosong, walaupun selepas pemulihan sandaran.
- **Menukar Akaun Apple.** Mendaftar keluar, atau menggunakan Masa Skrin di bawah akaun lain, boleh menetapkan semula laporan.
- **Kongsi Merentas Peranti dimatikan.** Tanpanya, Mac tidak boleh melihat penggunaan iPhone, jadi apa-apa penyimpanan berasaskan Mac hanya meliputi Mac.

Penyegerakan Masa Skrin melalui iCloud bukan sandaran. Ia berkongsi tempoh terkini yang sama antara peranti dan memadamkan hari lama mengikut jadual yang sama.

## Perkara yang tidak boleh termasuk dalam “selama-lamanya”

Anda tidak boleh menambah hari sebelum anda mula menyimpan. Jika memerlukan angka lebih lama, semak Foto dan Mesej untuk tangkap layar lama. Untuk perkara yang boleh dan tidak boleh dipulihkan, lihat [Masa Skrin beberapa bulan lalu](/see-screen-time-from-months-ago/).

## Bagaimana Screen Time History membantu

[Screen Time History](/) ialah app Mac (macOS 14 atau lebih baharu) yang membaca data Masa Skrin yang sama dan menyimpan setiap hari sejak dipasang, termasuk iPhone apabila Kongsi Merentas Peranti diaktifkan. Sejarah disandarkan ke iCloud anda sendiri, dan anda boleh mengeksport masa harian setiap app untuk seluruh tempoh. Ia memerlukan Akses Cakera Penuh dan tidak boleh memulihkan hari yang dipadamkan sebelum pemasangan.
