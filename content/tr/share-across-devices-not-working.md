---
title: Ekran Süresi Tüm Aygıtlarla Paylaş çalışmıyor mu? Çözümler
description: Tüm Aygıtlarla Paylaş için her aygıtta aynı Apple Hesabı ve açık bir anahtar gerekir. İkisini nasıl kontrol edersiniz, eşzamanlama yavaşsa ne yapılır.
question: Ekran Süresi'nde Tüm Aygıtlarla Paylaş neden çalışmıyor?
updated: 2026-12-01
related: screen-time-on-mac, screen-time-not-updating, screen-time-not-showing-apps, mac-screen-time-history, screen-time-wrong
schema: howto
---
**Önce iki şeyi kontrol edin: aynı Apple Hesabı ve her aygıtta açık olan anahtar.** Tüm Aygıtlarla Paylaş yalnızca aynı Apple Hesabı'na giriş yapmış aygıtları birleştirir ve Apple'a göre bu seçeneğin dahil etmek istediğiniz her aygıtta ayrı ayrı açılması gerekir. İkisi de doğruysa sorun genellikle zamanlamadadır: kullanım iCloud üzerinden eşzamanlanır ve özellikle aygıt uyku modundaysa, çevrimdışıysa ya da Düşük Güç Modu'ndaysa saatlerce gecikebilir.

## Tüm Aygıtlarla Paylaş'ı doğru ayarlama

1. iPhone'da **Ayarlar**'ı açın ve en üstte adınıza dokunun. Apple Hesabı e-posta adresini not edin.
2. Mac'te **Sistem Ayarları**'nı açın ve kenar çubuğunun en üstündeki adınızı tıklayın. Aynı Apple Hesabı olduğundan emin olun.
3. iPhone'da **Ayarlar** > **Ekran Süresi** > **Ekran Süresi'ni Yönet**'e gidin ve **Tüm Aygıtlarla Paylaş**'ı açın (iOS 26 ve öncesinde: **Ayarlar** > **Ekran Süresi**'nde aşağı kaydırın).
4. Mac'te **Sistem Ayarları** > **Ekran Süresi**'ne gidin, aşağı kaydırın ve **Tüm Aygıtlarla Paylaş**'ı açın.
5. İki aygıtta da **Uygulama ve Web Sitesi Etkinliği**'nin açık olduğundan emin olun.
6. İki aygıtı da Wi-Fi'ye bağlayın, kilitlerini açın ve bir süre bekleyin.
7. Mac'te **Uygulama ve Web Sitesi Etkinliği**'ni açın ve **Aygıt** açılır menüsünde iPhone'unuzun olup olmadığına bakın.

Dahil etmek istediğiniz her iPad'de 3. ve 5. adımları tekrarlayın.

## Genellikle ne ters gider?

### Farklı Apple Hesapları

En yaygın uyumsuzluk: Mac bir hesapla (eski bir hesap, iş hesabı ya da bir aile üyesinin hesabı), iPhone başka bir hesapla giriş yapmıştır. Ekran Süresi bunları birleştiremez. Çocuğun aygıtları ayrı bir durumdur: ebeveyne Tüm Aygıtlarla Paylaş üzerinden değil, Aile Paylaşımı üzerinden görünürler.

### Anahtar yalnızca bir aygıtta açık

iPhone'da açmak Mac'te de açıldığı anlamına gelmez. Apple'ın kılavuzu her aygıtta ayrı ayrı açılması gerektiğini açıkça söylüyor.

### Eşzamanlama gecikmesi

Sabit bir eşzamanlama takvimi yok. Mac, iPhone'unuzun günün daha erken saatlerindeki kullanımını gösterebilir ya da dünün toplamını ancak bugün getirebilir. iPhone **Aygıt** açılır menüsünde görünüyor ama rakamlar eskiyse bir şeyi değiştirmeden önce biraz zaman tanıyın. Kilitli, uyku modunda ya da Düşük Güç Modu'ndaki aygıtlar daha geç eşzamanlanma eğilimindedir; bu son bilgi Apple belgelerinden değil, kullanıcı topluluğu raporlarından geliyor.

### Yazılım sürümleri arasında büyük fark

Birbirinden çok farklı iOS ve macOS sürümleri tutarsız davranabilir. En basit çözüm ikisini de güncel sürüme yükseltmek.

### iCloud sorunları

Bir aygıtta iCloud'un kendisinde sorun varsa (bekleyen bir giriş isteği, Ayarlar'da onaylanması gereken bir koşul güncellemesi gibi) Ekran Süresi eşzamanlaması da onunla birlikte takılabilir. Ayarlar'da ve Sistem Ayarları'nda adınızın altında uyarı olup olmadığına bakın.

## Hâlâ eşzamanlanmıyorsa

Aşağıdakiler resmi Apple adımları değil, Apple'ın topluluk forumlarında sık önerilen çözümler:

- İki aygıtta da **Tüm Aygıtlarla Paylaş**'ı kapatın, aygıtları yeniden başlatın, sonra tekrar açın.
- Mac'te Apple Hesabı'ndan çıkış yapıp tekrar giriş yapın. Bu, Mac'teki Ekran Süresi'ni sıfırlayabilir.
- Son çare olarak Uygulama ve Web Sitesi Etkinliği'ni kapatıp açın. Bu, o aygıtın geçmişini siler; önce ekran görüntüsü alın.

Eşzamanlanan verilerin de Apple'ın yaklaşık dört haftalık aralığına bağlı olduğunu unutmayın. Tüm Aygıtlarla Paylaş uzun vadeli bir arşiv değildir; [Mac'te ekran süresi geçmişi](/mac-screen-time-history/) sayfasına bakın.

## Screen Time History nerede işe yarar?

[Screen Time History](/), iPhone'unuzu dahil etmek için Tüm Aygıtlarla Paylaş'a dayanır: Mac'e eşzamanlanmış iPhone kullanımını okur, bu yüzden önce bu eşzamanlamanın çalışması gerekir. Çalıştığında uygulama, yüklediğiniz günden itibaren eşzamanlanan her günü iPhone ve Mac yan yana olacak şekilde saklar; yaklaşık dört hafta sonra kaybolmalarına izin vermez.
