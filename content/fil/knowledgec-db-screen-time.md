---
title: Ano ang knowledgeC.db at kaugnayan nito sa Screen Time sa Mac?
description: SQLite database ng macOS ang knowledgeC.db na nagtatala ng app usage. Alamin kung nasaan ito, paano ligtas basahin, at bakit ilang linggo lang ang laman.
question: Ano ang knowledgeC.db at paano basahin ang Screen Time data nito?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**Ang knowledgeC.db ay SQLite database kung saan itinatala ng macOS ang activity, gaya ng kung aling app ang ginagamit at kailan.** Nasa `~/Library/Application Support/Knowledge/knowledgeC.db` ang kopya para sa bawat user, at isa ito sa mga pinanggagalingan ng **Screen Time**. Mababasa mo ito gamit ang built-in na `sqlite3` kapag may **Full Disk Access** na ang Terminal, mas mainam sa isang kopya. Hindi ito dokumentado, halos parehong apat na linggo lang ng **Screen Time** report ang sakop nito, at sa mas bagong macOS, marami nang usage data ang inilipat sa mas bagong storage na Biome.

## Saan ito at ano ang laman

Nasa user Library mo ang file, katabi ng mga file na nagtatapos sa `-wal` at `-shm` na may mga bagong naisulat na data. Ang pangunahing table ay `ZOBJECT`. Bawat row ay event na may simula, katapusan at “stream” name na nagsasabi kung anong uri ng event ito. Ang kaugnay sa **Screen Time**:

- `/app/usage`: kung aling app ang nasa foreground, at nasa `ZVALUESTRING` ang bundle identifier (halimbawa, `com.apple.Safari`).
- `/app/webUsage`: oras sa website na naitala para sa mga browser.

Mac absolute time ang `ZSTARTDATE` at `ZENDDATE`: mga segundo mula Enero 1, 2001. Idagdag ang 978307200 para maging Unix time. Tumuturo ang `ZSOURCE` column sa `ZSOURCE` table, na may device identifier, kaya maihihiwalay ang mga row na na-sync mula sa ibang device.

May system-wide na kopya rin sa `/private/var/db/CoreDuet/Knowledge/`, na mas mahigpit ang proteksiyon. Para sa sarili mong paggamit, ang nasa Library mo ang dapat tingnan.

## Paano ito basahin nang ligtas

1. Buksan ang **Apple menu > System Settings > Privacy & Security > Full Disk Access** at i-on ito para sa **Terminal**. Isara at buksan ulit ang Terminal.
2. Kopyahin ang database at mga kasamang file sa sarili mong folder: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Buksan ang kopya: `sqlite3 ~/kc/knowledgeC.db`
4. Ilista ang mga stream na itinatala ng Mac: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Tingnan ang sakop na mga petsa: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. I-type ang `.quit` kapag tapos na, at i-off ang **Full Disk Access** para sa Terminal kung hindi mo na kailangan.

Bakit kailangang kumopya muna: ginagamit ng system ang orihinal na file. Hindi maaapektuhan iyon kapag kopya ang binabasa, at wala kang aksidenteng mababago. Isama ang `-wal` file, kung hindi ay maaaring mawala sa kopya ang pinakabagong record.

Para sa handang query na kumukuha ng oras kada app kada araw at nagsusulat sa spreadsheet file, tingnan ang [Screen Time CSV export](/screen-time-csv-export/).

## Mga limitasyong dapat tandaan

- **Parehong maikling panahon.** Nililinis ang mga record sa halos parehong iskedyul ng **Screen Time**, mga apat na linggo. Hindi nakatagong pangmatagalang archive ang database, at hindi mababawi rito ang mga naburang araw.
- **Biome.** Mula macOS 13 at iOS 16, maraming usage data ang itinatala ng Apple sa Biome, sa `~/Library/Biome`, sa hindi dokumentadong format. Depende sa bersiyon mo, maaaring mas kaunti ang laman ng `knowledgeC.db` kaysa sa **Screen Time** report, o walang laman ang ilang stream.
- **Hindi dokumentado at pabago-bago.** Puwedeng baguhin ng Apple ang mga pangalan ng table at stream sa anumang update. Maaaring walang ibalik ang query pagkatapos ng update kahit gumagana ito ngayon.
- **Hindi laging tugma ang total.** May sariling patakaran ang **Screen Time** para sa magkapatong at napakaikling session, kaya maaaring iba ang suma mo sa report ng Apple.
- **iPhone data.** Umaabot lang sa Mac ang usage ng iPhone kapag naka-on ang **Share Across Devices**, at depende sa macOS version kung saan ito nakaimbak.

## Mga karaniwang tanong

### Mabubuksan ko ba ang knowledgeC.db nang walang Full Disk Access?

Hindi. Protektado ng macOS ang Knowledge folder, kaya “Operation not permitted” ang makukuha ng Terminal (o anumang app) hangga't wala itong **Full Disk Access**. Iyon lang ang paraan para payagan ng macOS ang pagbasa ng **Screen Time** data.

### Mas lumang Screen Time data ba ang laman ng knowledgeC.db kaysa System Settings?

Sa aktuwal na paggamit, hindi. Halos pareho ang iskedyul ng paglilinis, kaya ilang linggo lang ang karaniwan mong makikita, hindi mga buwan.

### May knowledgeC.db ba sa iPhone?

May katulad na mga database ang iOS, pero hindi naa-access sa karaniwang iPhone. Hindi ito mabubuksan ng mga app o user, kaya sa Mac praktikal na basahin ang data na ito.

### Puwede ko bang burahin o i-edit ito?

Huwag. Puwedeng masira ang **Screen Time** o ibang feature kapag in-edit ang mga system database, at wala kang mapapala rito. Sa mga kopya lang magtrabaho.

## Paano nakakatulong ang Screen Time History

Ang [Screen Time History](/) ay Mac app na nagbabasa ng **Screen Time** data gamit ang **Full Disk Access**, kaya hindi mo kailangang magsulat ng query o subaybayan ang mga pagbabago sa format. Itinatago nito ang bawat araw mula nang ma-install, kasama ang iPhone kapag naka-on ang **Share Across Devices**, at hindi nito maibabalik ang mga araw na inalis na ng system.
