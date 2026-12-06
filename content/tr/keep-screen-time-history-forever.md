---
title: Ekran Süresi geçmişini kalıcı olarak saklama
description: Ekran Süresi günleri yaklaşık dört hafta sonra siler. Kalıcı tutmak için her haftayı silinmeden kaydedin: ekran görüntüsü, basit kayıt veya otomatik uygulama.
question: Ekran Süresi geçmişini sonsuza kadar nasıl saklarım?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Apple silmeden önce kaydedin.** Apple'ın Ekran Süresi yalnızca yaklaşık dört haftayı saklar ve daha uzun tutmasını sağlayan bir ayar yok. Yani "kalıcı olarak" demek, verileri en az birkaç haftada bir başka bir yere kopyalamak demek: ekran görüntüsüyle, not alarak ya da otomatik saklayan bir uygulamayla. Zaten silinmiş günleri hiçbir şey kurtaramaz; ne kadar erken başlarsanız geçmişiniz o kadar uzun olur.

## Uygulamasız da işleyen haftalık bir rutin

1. Sabit bir gün seçin (örneğin her pazartesi) ve tekrarlanan bir hatırlatıcı kurun.
2. iPhone'da **Ayarlar > Ekran Süresi > Günlük Ortalama**'yı açın (iOS 26 ve öncesinde: **Tüm Etkinlikleri Gör**).
3. **Hafta**'ya dokunun ve yeni biten haftaya geri kaydırın.
4. Toplamı ve günlük ortalamayı gösteren grafiğin ekran görüntüsünü alın.
5. Aşağı kaydırıp **En Sık Kullanılanlar**'ın, ilginizi çekiyorsa **Uyandırmalar** ve **Bildirimler**'in de ekran görüntüsünü alın.
6. Haftanın toplamını ve günlük ortalamasını bir tabloya veya nota yazın: her hafta için bir satır.
7. Ekran görüntülerini kaybolmasınlar diye Fotoğraflar'da "Ekran Süresi" adlı bir albüme taşıyın.

Mac'te aynı rapor **Apple menüsü > Sistem Ayarları > Ekran Süresi > Uygulama ve Web Sitesi Etkinliği**'ndedir. Kayıtlarınız tutarlı olsun diye **Aygıt** açılır menüsünden aygıtı seçin.

Apple kabaca dört hafta sakladığı için bir pazartesiyi kaçırmak sorun değil. Koca bir ayı kaçırmak ise kalıcı bir boşluk bırakır.

## Seçenekleriniz karşılaştırmalı

### Ekran görüntüleri

Hızlıdır ve ekranda ne varsa eksiksiz kaydeder, ama sonradan arama yapmak ya da toplamak zordur. Bir kaydın yedeği olarak iyidir.

### Elle tutulan kayıt

Tarih, haftalık toplam, günlük ortalama ve en çok kullandığınız üç uygulamanın yer aldığı bir tablo. Ay ve yıl bazında toplamak ve grafiğe dökmek kolaydır. Yalnızca yazdıklarınızı içerir, bu yüzden uygulama bazında ayrıntı genellikle sınırlı kalır.

### Veritabanını kendiniz okumak (Mac, ileri düzey)

Mac'te Ekran Süresi verileri [knowledgeC.db](/knowledgec-db-screen-time/) gibi sistem veritabanlarında durur. Terminal'e Tam Disk Erişimi verirseniz bunu kopyalayıp `sqlite3` ile sorgulayabilir ve sonuçları kaydedebilirsiniz. Veritabanı da yalnızca aynı birkaç haftayı tutar, yani işlemi düzenli tekrarlamanız gerekir; üstelik Apple saklama biçimini macOS sürümleri arasında haber vermeden değiştirir. [Ekran Süresi CSV dışa aktarma](/screen-time-csv-export/) sayfası adım adım anlatıyor.

### Her günü kaydeden bir uygulama

Tam Disk Erişimi olan bir Mac uygulaması aynı Ekran Süresi verilerini okuyup her günü olduğu gibi saklayabilir. Böylece "her pazartesi hatırlamam lazım" derdi ortadan kalkar ve uygulama bazındaki ayrıntılar korunur.

## Geçmişinizi bozabilecek şeyler

- **Ekran Süresi'ni kapatmak.** **Uygulama ve Web Sitesi Etkinliğini Kapat**, o aygıttaki geçmişi siler. İhtiyacınız olanı önce kaydedin.
- **Yeni bir aygıt.** Yeni bir iPhone veya Mac, yedekten geri yükleseniz bile Ekran Süresi'ni genellikle sıfırdan başlatır.
- **Apple Hesabı'nı değiştirmek.** Çıkış yapmak ya da Ekran Süresi'ni başka bir hesapla kullanmak raporu sıfırlayabilir.
- **Tüm Aygıtlarla Paylaş'ın kapalı olması.** Bu ayar kapalıyken Mac'iniz iPhone'unuzun kullanımını göremez; Mac üzerinden yaptığınız her kayıt yalnızca Mac'i kapsar.

Ekran Süresi'nin iCloud eşzamanlaması bir yedek değildir. Aynı yakın dönemi aygıtlar arasında paylaşır ve eski günleri aynı takvimle siler.

## "Kalıcı" neleri kapsayamaz

Kaydetmeye başlamadan önceki günleri ekleyemezsiniz. Daha eski rakamlara ihtiyacınız varsa Fotoğraflar ve Mesajlar'da eski ekran görüntülerinize bakın. Neyin kurtarılıp neyin kurtarılamayacağı için [aylar önceki Ekran Süresi](/see-screen-time-from-months-ago/) sayfasına göz atın.

## Screen Time History nerede işe yarar

[Screen Time History](/), aynı Ekran Süresi verilerini okuyan ve yüklediğiniz günden itibaren her günü saklayan bir Mac uygulamasıdır (macOS 14 veya daha yenisi); Tüm Aygıtlarla Paylaş açıksa iPhone'unuz da dahil. Geçmiş sizin kendi iCloud'unuza yedeklenir ve tüm dönem için uygulama bazında günlük süreleri dışa aktarabilirsiniz. Tam Disk Erişimi gerektirir ve yüklemeden önce silinmiş günleri geri getiremez.
