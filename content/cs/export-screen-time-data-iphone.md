---
title: Jak exportovat data Času u obrazovky z iPhonu
description: iPhone export Času u obrazovky nenabízí. Přehled si vyfoťte, opište nebo data přes Sdílet mezi zařízeními synchronizujte do Macu a exportujte tam.
question: Jak exportuji data Času u obrazovky z iPhonu?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**Na iPhonu možnost exportu není.** Čas u obrazovky v iOS nemá tlačítko pro export, sdílení ani stažení a aplikace v telefonu nemohou číst jeho nezpracovaná data. Prakticky máte dvě možnosti: přehled ručně zkopírovat (snímky obrazovky nebo zápisem) nebo zapnout **Sdílet mezi zařízeními**, aby se využívání iPhonu synchronizovalo do Macu, a získat data tam. V obou případech získáte jen přibližně poslední čtyři týdny, protože víc Apple neuchovává.

## Možnost 1: ruční zkopírování přehledu

1. Otevřete **Nastavení > Čas u obrazovky** a klepněte na **Denní průměr** (v iOS 26 a starších: **Aktivita v aplikacích a na webu**).
2. Klepněte na **Týden** (nebo **Den** pro jednotlivé dny).
3. Pořiďte snímek grafu se součtem a denním průměrem.
4. Podle potřeby sjeďte níž a vyfoťte také části **Nejpoužívanější**, **Zvednutí**, **První použití po zvednutí** a **Oznámení**. Pod částí Nejpoužívanější nejdřív klepněte na **Zobrazit více**, aby se ukázal celý seznam aplikací.
5. Vraťte se přejetím k předchozím týdnům a postup opakujte pro každý požadovaný týden.
6. Potřebujete-li čísla v tabulce, přepište je ze snímků. Živý text umožňuje text ve snímku vybrat a zkopírovat, což práci urychlí.

Tento postup funguje na každém iPhonu, nepotřebujete počítač a snímky můžete sdílet přímo z Fotek. Pro podrobné údaje o aplikacích za mnoho dnů je ale zdlouhavý.

## Možnost 2: synchronizace do Macu a export na něm

Máte-li Mac přihlášený ke stejnému účtu Apple, může se na něm zobrazit Čas u obrazovky z iPhonu:

1. Na iPhonu otevřete **Nastavení > Čas u obrazovky > Spravovat čas u obrazovky** a zapněte **Sdílet mezi zařízeními** (v iOS 26 a starších je volba přímo v **Nastavení > Čas u obrazovky**).
2. Na Macu otevřete **nabídku Apple > Nastavení systému > Čas u obrazovky** a v dolní části panelu zapněte **Sdílet mezi zařízeními**.
3. Chvíli počkejte na synchronizaci. Potom na Macu otevřete **Aktivita v aplikacích a na webových stránkách** a v místní nabídce **Zařízení** vyberte iPhone.

Jakmile jsou data z iPhonu na Macu, máte více možností: číst systémovou databázi pomocí `sqlite3` nebo použít aplikaci pro Mac, která data Času u obrazovky načítá. Viz [export dat Času u obrazovky na Macu](/export-screen-time-data-mac/) a podrobný postup [exportu Času u obrazovky do CSV](/screen-time-csv-export/).

Pokud se iPhone v nabídce zařízení vůbec neobjeví, podívejte se na [nefunkční Sdílet mezi zařízeními](/share-across-devices-not-working/).

## Co nefunguje

- **Zálohy iPhonu.** Záloha ve Finderu nebo iCloudu není čitelný export Času u obrazovky a její obnovení nevrátí staré přehledy.
- **Aplikace z App Storu.** Rozhraní Applu pro Čas u obrazovky umožňují aplikacím nastavovat limity a zobrazovat část využívání uvnitř vlastního rozhraní. Nepředávají jim ale nezpracovanou historii k exportu.

## Časté otázky

### Mohu na iPhonu exportovat Čas u obrazovky do CSV?

Ne. Čas u obrazovky v iOS neumí export do CSV ani jiného souboru. Nejblíž tomu na telefonu je přepsání čísel ze snímků obrazovky do tabulky.

### Jak daleko do minulosti mohu data exportovat?

Jen tak daleko, jak je Čas u obrazovky ještě zobrazuje, tedy přibližně čtyři týdny. Starší dny jsou smazané a žádná metoda je nevyexportuje.

### Potřebuji Mac?

Jen pro druhou možnost. Snímky obrazovky a ruční záznam zvládnete na samotném iPhonu.

### Synchronizují se do mého Macu data z iPhonu dítěte?

Ne spolehlivě. Sdílet mezi zařízeními synchronizuje zařízení se stejným účtem Apple, zatímco dítě používá vlastní účet. Rodinné sdílení umožňuje přehled dítěte zobrazit, ale pro uchování jeho údajů jsou spolehlivou cestou snímky tohoto přehledu.

## S čím pomůže Screen Time History

[Screen Time History](/) je aplikace pro Mac, takže využívá druhou cestu: při zapnuté volbě Sdílet mezi zařízeními načítá data iPhonu synchronizovaná do Macu, uchovává každý den od instalace a umí exportovat denní časy jednotlivých aplikací za celou historii. Dny, které Apple smazal před instalací, exportovat nedokáže.
