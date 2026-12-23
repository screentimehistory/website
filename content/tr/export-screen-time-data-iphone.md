---
title: iPhone'da Ekran Süresi verileri nasıl dışa aktarılır?
description: iPhone'da Ekran Süresi dışa aktarılamaz. Raporu ekran görüntüsüyle kaydedin ya da Tüm Aygıtlarla Paylaş ile Mac'e eşzamanlayıp verileri oradan alın.
question: iPhone'daki Ekran Süresi verilerini nasıl dışa aktarırım?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**iPhone'da dışa aktarma seçeneği yok.** iOS'taki Ekran Süresi'nde dışa aktarma, paylaşma ya da indirme düğmesi bulunmuyor ve uygulamalar telefondaki ham verileri okuyamıyor. Pratikte iki yolunuz var: raporu elle kopyalamak (ekran görüntüsü ya da not) veya **Tüm Aygıtlarla Paylaş**'ı açıp iPhone kullanımının bir Mac'e eşzamanlanmasını sağlamak ve verileri Mac'ten almak. Her iki durumda da yalnızca yaklaşık son dört haftayı alabilirsiniz, çünkü Apple'ın sakladığı bu kadar.

## 1. yol: raporu elle kopyalayın

1. **Ayarlar > Ekran Süresi**'ni açın ve **Günlük Ortalama**'ya dokunun (iOS 26 ve öncesinde: **Tüm Etkinlikleri Gör**).
2. **Hafta**'ya (tek tek günler için **Gün**'e) dokunun.
3. Toplamı ve günlük ortalamayı gösteren grafiğin ekran görüntüsünü alın.
4. Gerekirse aşağı kaydırıp **En Sık Kullanılanlar**, **Uyandırmalar**, **Uyandırmadan Sonra İlk Kullanılanlar** ve **Bildirimler** bölümlerinin de ekran görüntüsünü alın. Uygulama listesinin tamamını görmek için önce En Sık Kullanılanlar altındaki **Daha Fazla Göster**'e dokunun.
5. Önceki haftalara geri kaydırın ve istediğiniz her hafta için tekrarlayın.
6. Rakamları bir tabloda istiyorsanız ekran görüntülerinden yazın. Canlı Metin, ekran görüntüsündeki metni seçip kopyalamanızı sağlar; bu işi epey hızlandırır.

Bu yöntem her iPhone'da çalışır, bilgisayar gerektirmez ve ekran görüntülerini doğrudan Fotoğraflar'dan paylaşabilirsiniz. Ancak birçok gün için uygulama bazında ayrıntı istiyorsanız yavaştır.

## 2. yol: Mac'e eşzamanlayıp oradan dışa aktarın

Aynı Apple Hesabı ile giriş yapılmış bir Mac'iniz varsa, iPhone'unuzun Ekran Süresi verileri orada görünebilir:

1. iPhone'da **Ayarlar > Ekran Süresi > Ekran Süresi'ni Yönet**'i açın ve **Tüm Aygıtlarla Paylaş**'ı açın (iOS 26 ve öncesinde doğrudan **Ayarlar > Ekran Süresi**'ndedir).
2. Mac'te **Apple menüsü > Sistem Ayarları > Ekran Süresi**'ni açın ve bölmenin alt kısmındaki **Tüm Aygıtlarla Paylaş**'ı açın.
3. Eşzamanlama için biraz bekleyin, sonra Mac'te **Uygulama ve Web Sitesi Etkinliği**'ni açın ve **Aygıt** açılır menüsünden iPhone'unuzu seçin.

iPhone'un verileri Mac'e geldiğinde daha fazla seçeneğiniz olur: sistem veritabanını `sqlite3` ile okuyabilir ya da Ekran Süresi verilerini okuyan bir Mac uygulaması kullanabilirsiniz. Bkz. [Mac'te Ekran Süresi verilerini dışa aktarma](/export-screen-time-data-mac/) ve adım adım [Ekran Süresi CSV dışa aktarma](/screen-time-csv-export/).

iPhone, Aygıtlar menüsünde hiç görünmüyorsa [Tüm Aygıtlarla Paylaş çalışmıyor](/share-across-devices-not-working/) sayfasına bakın.

## İşe yaramayanlar

- **iPhone yedeklemeleri.** Finder ya da iCloud yedeği okunabilir bir Ekran Süresi dışa aktarımı değildir ve yedeği geri yüklemek eski raporları geri getirmez.
- **App Store uygulamaları.** Apple'ın Ekran Süresi API'leri, uygulamaların sınır koymasına ve kendi ekranlarında bazı kullanım bilgilerini göstermesine izin verir, ancak dışa aktarma için ham kullanım geçmişini uygulamaya vermez.

## Sık sorulan sorular

### iPhone'dan Ekran Süresi'ni CSV dosyası olarak dışa aktarabilir miyim?

Hayır. iOS'taki Ekran Süresi'nde CSV ya da başka bir dosya biçiminde dışa aktarma yok. Telefonda yapabileceğiniz en yakın şey, rakamları ekran görüntülerinden bir tabloya yazmaktır.

### Ne kadar geriye kadar dışa aktarabilirim?

Yalnızca Ekran Süresi'nin hâlâ gösterdiği kadar, yani yaklaşık dört hafta. Daha eski günler silinir ve hiçbir yöntemle dışa aktarılamaz.

### Mac şart mı?

Yalnızca 2. yol için. Ekran görüntüleri ve elle tutulan kayıt yalnızca iPhone ile de olur.

### Çocuğumun iPhone verileri Mac'ime eşzamanlanır mı?

Güvenilir şekilde değil. Tüm Aygıtlarla Paylaş, aynı Apple Hesabı ile giriş yapılmış aygıtları eşzamanlar; çocuk ise kendi hesabını kullanır. Aile Paylaşımı ile çocuğunuzun raporunu görüntüleyebilirsiniz, ancak rakamlarını saklamak için o raporun ekran görüntülerini almak en güvenilir yoldur.

## Screen Time History nerede işe yarar?

[Screen Time History](/) bir Mac uygulaması olduğu için 2. yolu izler: Tüm Aygıtlarla Paylaş açıkken Mac'e eşzamanlanan iPhone Ekran Süresi verilerini okur, yüklendiği günden itibaren her günü saklar ve tüm geçmiş için günlük, uygulama başına süreyi dışa aktarabilir. Yüklenmeden önce Apple'ın sildiği günleri dışa aktaramaz.
