---
title: Paano i-export ang Screen Time data mula sa iPhone
description: Walang Screen Time export sa iPhone. Mag-screenshot o magtala nang mano-mano, o i-sync sa Mac gamit ang Share Across Devices at doon i-export.
question: Paano ko i-e-export ang Screen Time data mula sa iPhone ko?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**Walang export option sa iPhone.** Walang export, share o download button ang **Screen Time** ng Apple sa iOS, at hindi mababasa ng mga app ang raw data nito sa phone. Dalawa ang praktikal na paraan: kopyahin nang mano-mano ang report (screenshot o sariling tala), o i-on ang **Share Across Devices** para ma-sync ang paggamit sa iPhone papunta sa Mac, at doon kunin ang data. Alinman dito, mga huling apat na linggo lang ang makukuha mo dahil iyon lang ang itinatago ng Apple.

## Paraan 1: kopyahin nang mano-mano ang report

1. Buksan ang **Settings > Screen Time** at i-tap ang **Daily Average** (sa iOS 26 at mas luma: **See All App & Website Activity**).
2. I-tap ang **Week** (o **Day** para sa indibidwal na araw).
3. I-screenshot ang chart na may total at daily average.
4. Mag-scroll at i-screenshot ang **Most Used**, **Pickups**, **First Used after Pickup** at **Notifications** kung kailangan. I-tap muna ang **Show More** sa ilalim ng **Most Used** para makita ang buong listahan ng app.
5. Mag-swipe pabalik sa mga naunang linggo at ulitin para sa bawat linggong gusto mo.
6. Kung kailangan mo ng mga numero sa spreadsheet, i-type ang mga ito mula sa mga screenshot. Sa Live Text, puwede kang pumili at kumopya ng text mula sa screenshot para mas mabilis.

Gumagana ito sa anumang iPhone, hindi kailangan ng computer, at puwede mong i-share ang mga screenshot mula mismo sa Photos. Matrabaho lang kung gusto mo ng detalye kada app para sa maraming araw.

## Paraan 2: i-sync sa Mac at doon i-export

Kung may Mac kang naka-sign in sa parehong Apple Account, puwedeng lumabas doon ang **Screen Time** ng iPhone mo:

1. Sa iPhone, buksan ang **Settings > Screen Time > Manage Screen Time** at i-on ang **Share Across Devices** (sa iOS 26 at mas luma, nasa **Settings > Screen Time** ito mismo).
2. Sa Mac, buksan ang **Apple menu > System Settings > Screen Time** at i-on ang **Share Across Devices** sa ibabang bahagi ng pane.
3. Hintaying mag-sync, pagkatapos ay buksan ang **App & Website Activity** sa Mac at piliin ang iPhone sa **Device** pop-up menu.

Kapag nasa Mac na ang data ng iPhone, mas marami ka nang pagpipilian: basahin ito mula sa system database gamit ang `sqlite3`, o gumamit ng Mac app na nagbabasa ng **Screen Time** data. Tingnan ang [pag-export ng Screen Time data sa Mac](/export-screen-time-data-mac/) at ang mga hakbang para sa [Screen Time CSV export](/screen-time-csv-export/).

Kung hindi lumalabas ang iPhone sa **Devices** menu, tingnan ang [hindi gumaganang Share Across Devices](/share-across-devices-not-working/).

## Mga paraang hindi gumagana

- **iPhone backup.** Hindi nababasang **Screen Time** export ang Finder o iCloud backup, at hindi ibinabalik ng pag-restore nito ang mga lumang report.
- **Mga app sa App Store.** Pinapahintulutan ng mga **Screen Time** API ng Apple ang mga app na magtakda ng limit at magpakita ng ilang usage sa sarili nilang screen, pero hindi ibinibigay sa app ang raw usage history para i-export.

## Mga karaniwang tanong

### Puwede bang i-export ang Screen Time bilang CSV mula sa iPhone?

Hindi. Walang CSV o anumang file export ang **Screen Time** sa iOS. Ang pinakamalapit na magagawa sa phone ay i-type sa spreadsheet ang mga numero mula sa mga screenshot.

### Gaano kalumang data ang puwedeng i-export?

Hanggang sa pinakalumang ipinapakita pa ng **Screen Time**, na mga apat na linggo. Nabubura ang mas lumang mga araw at walang paraang makapag-export sa mga iyon.

### Kailangan ba ng Mac?

Para lang sa ikalawang paraan. Sa iPhone lang, puwede ka nang mag-screenshot at magtala nang mano-mano.

### Magsi-sync ba sa Mac ko ang data ng iPhone ng anak ko?

Hindi ito maaasahan. Ang **Share Across Devices** ay nagsi-sync ng mga device na naka-sign in sa iisang Apple Account, at sariling account ang ginagamit ng bata. Sa **Family Sharing**, makikita mo ang report ng anak mo, pero para magtago ng mga numero nito, mas maaasahan ang mga screenshot ng report.

## Paano nakakatulong ang Screen Time History

Mac app ang [Screen Time History](/), kaya ang ikalawang paraan ang gamit nito: kapag naka-on ang **Share Across Devices**, binabasa nito ang **Screen Time** data ng iPhone na nagsi-sync sa Mac, itinatago ang bawat araw mula sa pag-install, at naie-export ang daily time kada app para sa buong history. Hindi nito maie-export ang mga araw na binura na ng Apple bago ito na-install.
