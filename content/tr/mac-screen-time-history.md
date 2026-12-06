---
title: Mac'te Ekran Süresi geçmişi nasıl görülür?
description: Mac'te Ekran Süresi geçmişi Sistem Ayarları > Ekran Süresi > Uygulama ve Web Sitesi Etkinliği'nde, tarih menüsüyle görülür. Yaklaşık dört hafta geriye gider.
question: Mac'te Ekran Süresi geçmişimi nasıl görürüm?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Sistem Ayarları > Ekran Süresi > Uygulama ve Web Sitesi Etkinliği'ni açın, sonra oklarla ya da tarih açılır menüsüyle geriye gidin.** Tek tek günlere veya haftalara, yalnızca Mac için ya da tüm aygıtlarınız için bakabilirsiniz. Geçmiş yalnızca yaklaşık dört hafta geriye gider: daha eski günleri macOS siler ve onları daha uzun tutan bir ayar, dışa aktarma ya da iCloud kopyası yoktur.

## Mac'te geçmiş günlere ve haftalara bakma

1. **Apple menüsü** > **Sistem Ayarları**'nı seçin ve kenar çubuğunda **Ekran Süresi**'ni tıklayın.
2. **Uygulama ve Web Sitesi Etkinliği**'ni tıklayın.
3. **Aygıt** açılır menüsünden bu Mac'i, iPhone'unuzu ya da **Tüm Aygıtlar**'ı seçin.
4. Günler arasında birer birer ilerlemek için **sol ve sağ okları** kullanın ya da **tarih açılır menüsünü** açıp geçen hafta gibi bir hafta seçin.
5. Grafiğin altındaki açılır menüyle uygulamalar ve kategoriler arasında geçiş yapın; bir uygulamayı tıklayarak o dönemdeki süresini görün.
6. Bugüne dönmek için bugün düğmesini tıklayın.

Uyandırma ve bildirim geçmişi için Ekran Süresi bölümüne dönüp **Uyandırmalar** veya **Bildirimler**'i açın; onlarda da benzer tarih denetimleri var.

iPhone'unuz **Aygıt** açılır menüsünde görünmüyorsa hem iPhone'da hem Mac'te **Tüm Aygıtlarla Paylaş**'ı açın. Kurulum için [Mac'te Ekran Süresi](/screen-time-on-mac/) sayfasına bakın.

## Ne kadar geriye gider ve neden

Apple bir sayı yayımlamıyor, ama Mac raporu da iPhone'daki gibi kabaca dört haftayı saklar. Bir gün bu süreyi aştığında hem Sistem Ayarları'ndan hem de arkadaki veritabanından silinir. Ay veya yıl görünümü yoktur; dolayısıyla "Mart'ta Mac'imi ne kadar kullandım?" gibi bir soruya yalnızca Apple'ın raporuyla cevap veremezsiniz. Ayrıntılar: [Ekran Süresi ne kadar geriye gider](/see-screen-time-from-months-ago/).

## Geçmiş diskte nerede duruyor

Mac'te Ekran Süresi verileri açabileceğiniz bir dosyada değil, sistem veritabanlarında saklanır. Geleneksel olarak ana veritabanı `~/Library/Application Support/Knowledge/` içindeki `knowledgeC.db`'dir; uygulama kullanımı `ZOBJECT` tablosunda `/app/usage` gibi stream adlarıyla tutulur. macOS 13'ten bu yana Apple bunların çoğunu Biome'a da (`~/Library/Biome`) kaydediyor; Biome'un biçimleri belgelenmemiştir ve sürümden sürüme değişir.

Bu dosyaları okumak için Terminal'e veya başka bir araca Tam Disk Erişimi vermeniz gerekir. Denerseniz önce dosyayı kopyalayın ve kopyayı sorgulayın. Kayıtlar aynı kısa dönemi kapsadığı için bu yolla daha eski bir geçmiş ortaya çıkmaz. Bkz. [knowledgeC.db ve Ekran Süresi](/knowledgec-db-screen-time/).

## Sık sorulan sorular

### Mac'imden Ekran Süresi geçmişini dışa aktarabilir miyim?

Sistem Ayarları'ndan hayır; bir dışa aktarma düğmesi yok. Seçenekler şunlar: ekran görüntüsü almak, rakamları elle kopyalamak, veritabanını kendiniz sorgulamak ya da onu okuyan bir uygulama kullanmak. Bkz. [Mac'te Ekran Süresi verilerini dışa aktarma](/export-screen-time-data-mac/).

### Mac'im neden iPhone'umdan daha az gün gösteriyor?

Her aygıt, Ekran Süresi'nin orada açıldığı andan itibaren kendi dönemini tutar. Mac'te Ekran Süresi veya Tüm Aygıtlarla Paylaş yakın zamanda açıldıysa ya da Mac sıfırlandıysa veya başka bir Apple Hesabı'yla giriş yapıldıysa gösterecek daha az verisi olur.

### Time Machine yedeği eski Ekran Süresi verilerini saklar mı?

Time Machine yedeği bu sistem veritabanlarının kopyalarını içerebilir, ama Apple Ekran Süresi geçmişini bir yedekten geri yüklemenin hiçbir yolunu sunmuyor; sistem veritabanlarını elle değiştirmek de sorunlara yol açabilir. Buna bir geçmiş kaydı olarak güvenmeyin.

## Screen Time History nerede işe yarar

[Screen Time History](/), aynı verileri sizin izninizle (Tam Disk Erişimi) okuyan ve yüklediğiniz günden itibaren her günü saklayan bir Mac uygulamasıdır; böylece ay ve yıl görünümleri, günlük ortalamalar, uygulama bazında süreler ve tüm geçmişinizin dışa aktarımı elinizde olur. Tüm Aygıtlarla Paylaş açıksa iPhone'unuz da dahildir. macOS'in kurulumdan önce sildiği günleri geri getiremez.
