---
title: Cara melihat sejarah Masa Skrin pada Mac
description: Buka Seting Sistem > Masa Skrin > Aktiviti App & Tapak Web dan gunakan menu Tarikh. Sejarah pada Mac hanya meliputi kira-kira empat minggu terakhir.
question: Bagaimanakah saya melihat sejarah Masa Skrin pada Mac?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Buka Seting Sistem > Masa Skrin > Aktiviti App & Tapak Web, kemudian berundur menggunakan anak panah atau menu timbul Tarikh.** Anda boleh melihat hari tertentu atau minggu penuh, untuk Mac sahaja atau semua peranti. Sejarah hanya meliputi kira-kira empat minggu: hari yang lebih lama dipadamkan oleh macOS, dan tiada seting, eksport atau salinan iCloud yang menyimpannya lebih lama.

## Melihat hari dan minggu terdahulu pada Mac

1. Pilih **menu Apple** > **Seting Sistem** dan klik **Masa Skrin** dalam bar sisi.
2. Klik **Aktiviti App & Tapak Web**.
3. Gunakan menu timbul **Peranti** untuk memilih Mac ini, iPhone anda atau **Semua Peranti**.
4. Gunakan **anak panah kiri dan kanan** untuk bergerak sehari demi sehari, atau buka **menu timbul Tarikh** dan pilih minggu seperti **Minggu Lalu**.
5. Di bawah carta, gunakan menu timbul **Tunjukkan** untuk bertukar antara app dan kategori, kemudian klik app untuk melihat masanya bagi tempoh itu.
6. Klik **Hari Ini** untuk kembali ke hari semasa.

Untuk sejarah skrin aktif dan pemberitahuan, kembali ke anak tetingkap Masa Skrin dan buka **Skrin Aktif** atau **Pemberitahuan**; kedua-duanya mempunyai kawalan tarikh yang serupa.

Jika iPhone tiada dalam menu timbul **Peranti**, aktifkan **Kongsi Merentas Peranti** pada kedua-dua iPhone dan Mac. Lihat [Masa Skrin pada Mac](/screen-time-on-mac/) untuk penyediaan.

## Sejauh mana sejarahnya boleh dilihat, dan mengapa

Apple tidak menerbitkan angka tertentu, tetapi laporan Mac menyimpan kira-kira empat minggu yang sama seperti iPhone. Apabila sesuatu hari terlalu lama, ia hilang daripada Seting Sistem dan pangkalan data asasnya. Tiada paparan bulan atau tahun, jadi soalan seperti “berapa lama saya menggunakan Mac pada bulan Mac?” tidak dapat dijawab menggunakan laporan Apple sahaja. Maklumat lanjut: [sejauh mana sejarah Masa Skrin boleh dilihat](/see-screen-time-from-months-ago/).

## Di mana sejarah disimpan pada cakera

Data Masa Skrin pada Mac disimpan dalam pangkalan data sistem, bukan fail yang boleh anda buka terus. Secara tradisinya, pangkalan data utama ialah `knowledgeC.db` dalam `~/Library/Application Support/Knowledge/`, dengan penggunaan app dalam jadual `ZOBJECT` di bawah nama strim seperti `/app/usage`. Sejak macOS 13, Apple turut merekodkan banyak data ini dalam Biome (`~/Library/Biome`), yang formatnya tidak didokumentasikan dan berubah antara versi.

Membaca fail ini memerlukan Akses Cakera Penuh untuk Terminal atau alat lain. Jika mahu mencubanya, salin fail dahulu dan jalankan pertanyaan pada salinan. Rekodnya meliputi tempoh pendek yang sama, jadi cara ini tidak menemukan sejarah yang lebih lama. Lihat [knowledgeC.db dan Masa Skrin](/knowledgec-db-screen-time/).

## Soalan lazim

### Bolehkah saya mengeksport sejarah Masa Skrin daripada Mac?

Bukan daripada Seting Sistem; tiada butang eksport. Pilihannya ialah tangkap layar, menyalin angka sendiri, menjalankan pertanyaan pada pangkalan data atau menggunakan app yang membacanya. Lihat [eksport data Masa Skrin pada Mac](/export-screen-time-data-mac/).

### Mengapa Mac saya memaparkan lebih sedikit hari daripada iPhone?

Setiap peranti menyimpan tempohnya sendiri bermula apabila Masa Skrin diaktifkan di situ. Jika Masa Skrin atau Kongsi Merentas Peranti baru diaktifkan pada Mac, atau Mac diset semula atau didaftar masuk dengan Akaun Apple lain, datanya lebih sedikit.

### Adakah sandaran Time Machine menyimpan Masa Skrin lama?

Sandaran Time Machine mungkin mengandungi salinan pangkalan data sistem ini, tetapi Apple tidak menyediakan cara untuk memulihkan sejarah Masa Skrin daripadanya, dan menggantikan pangkalan data sistem sendiri boleh menyebabkan masalah. Jangan bergantung padanya sebagai rekod sejarah.

## Bagaimana Screen Time History membantu

[Screen Time History](/) ialah app Mac yang membaca data yang sama dengan kebenaran anda (Akses Cakera Penuh) dan menyimpan setiap hari sejak dipasang. Anda mendapat paparan bulanan dan tahunan, purata harian, masa setiap app dan eksport seluruh sejarah. Dengan Kongsi Merentas Peranti diaktifkan, iPhone turut disertakan. Ia tidak boleh memulihkan hari yang macOS padamkan sebelum pemasangan.
