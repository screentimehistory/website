---
title: Paano makita ang Screen Time history sa Mac
description: Nasa System Settings > Screen Time > App & Website Activity ang history sa Mac. Gamitin ang Date menu para balikan ang mga huling apat na linggo.
question: Paano ko makikita ang Screen Time history ko sa Mac?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Buksan ang System Settings > Screen Time > App & Website Activity, pagkatapos ay bumalik gamit ang mga arrow o Date pop-up menu.** Makikita mo ang indibidwal na araw o buong linggo, para sa Mac lang o lahat ng device mo. Mga apat na linggo lang ang naaabot ng history: binubura ng macOS ang mas lumang mga araw, at walang setting, export o iCloud copy na nagtatago sa mga ito nang mas matagal.

## Tingnan ang mga nakaraang araw at linggo sa Mac

1. Piliin ang **Apple menu** > **System Settings** at i-click ang **Screen Time** sa sidebar.
2. I-click ang **App & Website Activity**.
3. Gamitin ang **Device** pop-up menu para piliin ang Mac na ito, iPhone mo, o **All Devices**.
4. Gamitin ang **kaliwa at kanang arrow** para lumipat nang tig-isang araw, o buksan ang **Date** pop-up menu at pumili ng linggo gaya ng **Last Week**.
5. Sa ilalim ng chart, gamitin ang **Show** pop-up menu para lumipat sa mga app o kategorya, at i-click ang app para makita ang oras nito sa napiling panahon.
6. I-click ang **Today** para bumalik sa kasalukuyang araw.

Para sa pickup at notification history, bumalik sa **Screen Time** pane at buksan ang **Pickups** o **Notifications**; may katulad na mga date control ang mga ito.

Kung wala ang iPhone sa **Device** pop-up menu, i-on ang **Share Across Devices** sa parehong iPhone at Mac. Tingnan ang [Screen Time sa Mac](/screen-time-on-mac/) para sa pag-set up.

## Gaano kalayo ang naaabot nito, at bakit

Walang inilalathalang bilang ang Apple, pero halos kaparehong apat na linggo ng iPhone ang itinatago ng Mac report. Kapag masyado nang luma ang isang araw, nawawala ito sa **System Settings** pati sa database. Walang month o year view, kaya hindi masasagot ng report lang ng Apple ang “gaano katagal kong ginamit ang Mac noong Marso?” Higit pang detalye: [gaano katagal ang history ng Screen Time](/see-screen-time-from-months-ago/).

## Saan nakaimbak ang history sa disk

Nasa mga system database ang **Screen Time** data sa Mac, hindi sa file na basta mo lang mabubuksan. Dati, ang pangunahin ay `knowledgeC.db` sa `~/Library/Application Support/Knowledge/`, na may app usage sa `ZOBJECT` table sa mga stream gaya ng `/app/usage`. Mula macOS 13, marami rin dito ang itinatala ng Apple sa Biome (`~/Library/Biome`), na hindi dokumentado ang mga format at nagbabago sa bawat bersiyon.

Kailangan ng **Full Disk Access** ang Terminal o ibang tool para mabasa ang mga file na ito. Kung susubukan mo, kopyahin muna ang file at ang kopya ang i-query. Parehong maikling panahon ang sakop ng mga record, kaya wala itong inilalabas na mas lumang history. Tingnan ang [knowledgeC.db at Screen Time](/knowledgec-db-screen-time/).

## Mga karaniwang tanong

### Puwede ko bang i-export ang Screen Time history mula sa Mac?

Hindi mula sa **System Settings**; walang export button. Ang mga opsiyon ay screenshot, mano-manong pagkopya ng mga numero, sariling pag-query sa database, o app na nagbabasa nito. Tingnan ang [pag-export ng Screen Time data sa Mac](/export-screen-time-data-mac/).

### Bakit mas kaunting araw ang ipinapakita ng Mac kaysa iPhone ko?

May sarili at limitadong sakop na history ang bawat device mula nang i-on ang **Screen Time** doon. Kung kamakailan lang na-on ang **Screen Time** o **Share Across Devices** sa Mac, o na-reset ang Mac o naka-sign in sa ibang Apple Account, mas kaunti ang maipapakita nito.

### Naitatago ba ng Time Machine backup ang lumang Screen Time?

Maaaring may mga kopya ng mga system database na ito sa Time Machine backup, pero walang iniaalok ang Apple na paraan para ibalik ang **Screen Time** history mula rito, at puwedeng magkaproblema kapag mano-manong pinalitan ang mga system database. Huwag itong asahan bilang history.

## Paano nakakatulong ang Screen Time History

Ang [Screen Time History](/) ay Mac app na nagbabasa ng parehong data nang may pahintulot mo (**Full Disk Access**) at nagtatago ng bawat araw mula nang i-install mo ito. Kaya may month at year view, daily average, oras kada app at export ng buong history. Kapag naka-on ang **Share Across Devices**, kasama ang iPhone. Hindi nito maibabalik ang mga araw na binura na ng macOS bago ito na-install.
