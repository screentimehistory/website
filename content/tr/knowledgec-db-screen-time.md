---
title: Mac'te knowledgeC.db ve Ekran Süresi verileri
description: knowledgeC.db, Ekran Süresi'nin arkasındaki uygulama kullanımını tutan macOS SQLite veritabanıdır. Nerede durur, nasıl okunur, neden birkaç hafta tutar?
question: knowledgeC.db nedir ve Ekran Süresi verilerini oradan nasıl okurum?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db, macOS'in hangi uygulamanın ne zaman kullanıldığı gibi etkinlikleri kaydettiği bir SQLite veritabanıdır.** Kullanıcıya ait kopyası `~/Library/Application Support/Knowledge/knowledgeC.db` konumundadır ve Ekran Süresi'nin veri kaynaklarından biridir. Terminal'e Tam Disk Erişimi verdikten sonra yerleşik `sqlite3` aracıyla, tercihen bir kopyası üzerinde okuyabilirsiniz. Belgelenmemiştir, Ekran Süresi raporuyla aşağı yukarı aynı dört haftayı kapsar ve yeni macOS sürümlerinde kullanım verilerinin çoğu Biome adlı daha yeni bir depoya taşınmıştır.

## Nerede durur, içinde ne var

Dosya, kullanıcı Library klasörünüzde, son yazılanları tutan `-wal` ve `-shm` uzantılı yardımcı dosyaların yanında durur. Ana tablo `ZOBJECT`'tir. Her satır, başlangıç ve bitiş zamanı olan bir olaydır ve olayın türünü belirten bir "stream" adı taşır. Ekran Süresi için önemli olanlar:

- `/app/usage`: hangi uygulamanın ön planda olduğu; `ZVALUESTRING` paket kimliğini tutar (örneğin `com.apple.Safari`).
- `/app/webUsage`: tarayıcılar için kaydedilen web sitesi süresi.

`ZSTARTDATE` ve `ZENDDATE`, Mac mutlak zamanıyla tutulur: 1 Ocak 2001'den bu yana geçen saniye. Unix zamanına çevirmek için 978307200 ekleyin. `ZSOURCE` sütunu, aygıt kimliği de içeren `ZSOURCE` tablosuna işaret eder; böylece diğer aygıtlardan eşzamanlanan satırlar ayırt edilebilir.

Bir de `/private/var/db/CoreDuet/Knowledge/` altında daha sıkı korunan sistem genelinde bir kopya bulunur. Kendi kullanımınız için bakmanız gereken, Library klasörünüzdeki kopyadır.

## Güvenle nasıl okunur

1. **Apple menüsü > Sistem Ayarları > Gizlilik ve Güvenlik > Tam Disk Erişimi**'ni açın ve **Terminal** için etkinleştirin. Terminal'den çıkıp yeniden açın.
2. Veritabanını ve yardımcı dosyalarını kendi klasörünüze kopyalayın: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Kopyayı açın: `sqlite3 ~/kc/knowledgeC.db`
4. Mac'inizin kaydettiği stream'leri listeleyin: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Tarih aralığını kontrol edin: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. İşiniz bitince `.quit` yazın; artık gerekmiyorsa Terminal'in Tam Disk Erişimi'ni kapatın.

Neden önce kopyalıyoruz: canlı dosya sistem tarafından kullanılıyor. Bir kopyayı okumak ona karışmaz ve yanlışlıkla bir şeyi değiştirmezsiniz. `-wal` dosyasını da kopyalayın, yoksa en son kayıtlar eksik kalabilir.

Uygulama ve gün bazında, tablo dosyası yazan hazır bir sorgu için [Ekran Süresi CSV dışa aktarma](/screen-time-csv-export/) sayfasına bakın.

## Akılda tutulması gereken sınırlar

- **Aynı kısa dönem.** Kayıtlar kabaca Ekran Süresi'yle aynı takvimle, yaklaşık dört haftada bir temizlenir. Veritabanı gizli bir uzun dönem arşivi değildir ve silinmiş günler buradan kurtarılamaz.
- **Biome.** macOS 13 ve iOS 16'dan bu yana Apple kullanım verilerinin çoğunu `~/Library/Biome` altında, belgelenmemiş bir biçimde Biome'a kaydediyor. Sürümünüze bağlı olarak `knowledgeC.db` Ekran Süresi raporunun gösterdiğinden daha az veri tutabilir veya bazı stream'ler boş olabilir.
- **Belgelenmemiş ve değişken.** Apple tablo ve stream adlarını herhangi bir güncellemede değiştirebilir. Bugün çalışan bir sorgu bir güncellemeden sonra hiçbir şey döndürmeyebilir.
- **Toplamlar her zaman tutmaz.** Ekran Süresi çakışan ve çok kısa oturumlara kendi kurallarını uygular; bu yüzden sizin toplamlarınız Apple'ın raporundan farklı çıkabilir.
- **iPhone verileri.** iPhone kullanımı Mac'e yalnızca Tüm Aygıtlarla Paylaş açıkken ulaşır ve nerede saklandığı macOS sürümüne bağlıdır.

## Sık sorulan sorular

### knowledgeC.db'yi Tam Disk Erişimi olmadan açabilir miyim?

Hayır. macOS, Knowledge klasörünü korur; Terminal (veya herhangi bir uygulama) Tam Disk Erişimi verilene kadar "Operation not permitted" hatası alır. macOS'in Ekran Süresi verilerinin okunmasına izin verdiği tek yol budur.

### knowledgeC.db'de Sistem Ayarları'ndakinden daha eski Ekran Süresi verisi var mı?

Pratikte hayır. Aşağı yukarı aynı takvimle temizlenir, bu yüzden genellikle aylar değil birkaç hafta görürsünüz.

### iPhone'da knowledgeC.db var mı?

iOS'te benzer veritabanları var, ama normal bir iPhone'da bunlara erişilemez. Ne uygulamalar ne de kullanıcılar onları açabilir; bu yüzden bu verileri okumanın pratik yeri Mac'tir.

### Silebilir veya düzenleyebilir miyim?

Yapmayın. Sistem veritabanlarını düzenlemek Ekran Süresi'ni veya başka özellikleri bozabilir ve hiçbir kazancı yoktur. Yalnızca kopyalar üzerinde çalışın.

## Screen Time History nerede işe yarar

[Screen Time History](/), Ekran Süresi verilerini Tam Disk Erişimi ile okuyan bir Mac uygulamasıdır; sorgu yazmanız ya da biçim değişikliklerini takip etmeniz gerekmez. Yüklendiği günden itibaren her günü saklar (Tüm Aygıtlarla Paylaş açıksa iPhone dahil) ve sistemin zaten sildiği günleri geri getiremez.
