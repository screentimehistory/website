---
title: Jak uchovat historii Času u obrazovky napořád
description: Čas u obrazovky maže dny asi po čtyřech týdnech. Uchovejte je včas pomocí týdenních snímků, vlastních záznamů nebo aplikace s denním ukládáním.
question: Jak si uchovám historii Času u obrazovky napořád?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Uložte ji dřív, než ji Apple smaže.** Čas u obrazovky uchovává jen přibližně čtyři týdny a žádným nastavením to neprodloužíte. Uchování „napořád“ tedy znamená alespoň jednou za pár týdnů zkopírovat data jinam: snímkem obrazovky, zápisem nebo aplikací, která je ukládá automaticky. Už smazané dny nezachrání nic. Čím dřív začnete, tím delší historii budete mít.

## Týdenní rutina bez další aplikace

1. Vyberte pevný den, například každé pondělí, a nastavte opakovanou připomínku.
2. Na iPhonu otevřete **Nastavení > Čas u obrazovky > Denní průměr** (v iOS 26 a starších: **Aktivita v aplikacích a na webu**).
3. Klepněte na **Týden** a přejeďte na právě skončený týden.
4. Pořiďte snímek grafu se součtem a denním průměrem.
5. Sjeďte níž a vyfoťte **Nejpoužívanější**, případně také **Zvednutí** a **Oznámení**, pokud vás zajímají.
6. Týdenní součet a denní průměr přepište do tabulky nebo poznámky: jeden řádek pro každý týden.
7. Snímky přesuňte do alba ve Fotkách nazvaného „Čas u obrazovky“, aby se neztratily.

Na Macu je stejný přehled v **nabídce Apple > Nastavení systému > Čas u obrazovky > Aktivita v aplikacích a na webových stránkách**. V místní nabídce **Zařízení** vybírejte stejné zařízení, aby byly záznamy srovnatelné.

Protože Apple uchovává zhruba čtyři týdny, jedno vynechané pondělí nevadí. Vynechání celého měsíce vytvoří trvalou mezeru.

## Porovnání možností

### Snímky obrazovky

Rychle zachytí vše, co je na obrazovce, ale později se v nich těžko hledá a sčítá. Hodí se jako záloha k vlastním záznamům.

### Ruční záznamy

Tabulka s datem, týdenním součtem, denním průměrem a třemi nejpoužívanějšími aplikacemi. Snadno ji sečtete po měsících a letech a vytvoříte graf. Obsahuje ale jen to, co zadáte, takže podrobnosti o aplikacích bývají omezené.

### Vlastní načítání databáze (Mac, pro pokročilé)

Na Macu jsou data Času u obrazovky v systémových databázích, například [knowledgeC.db](/knowledgec-db-screen-time/). S úplným přístupem k disku pro Terminál můžete databázi zkopírovat, dotazovat se pomocí `sqlite3` a výsledky uložit. Obsahuje jen stejných několik týdnů, takže postup musíte pravidelně opakovat. Apple navíc mezi verzemi macOS bez upozornění mění ukládání dat. Postup najdete v článku [export Času u obrazovky do CSV](/screen-time-csv-export/).

### Aplikace, která ukládá každý den

Aplikace pro Mac s úplným přístupem k disku může číst stejná data Času u obrazovky a průběžně ukládat jednotlivé dny. Nemusíte tak myslet na každé pondělí a zachováte podrobnosti podle aplikací.

## Co může historii přerušit

- **Vypnutí Času u obrazovky.** Volba **Vypnout funkci Aktivita v aplikacích a na webových stránkách** vymaže historii na daném zařízení. Nejdřív uložte, co potřebujete.
- **Nové zařízení.** Nový iPhone nebo Mac obvykle začíná Čas u obrazovky od nuly, i po obnovení ze zálohy.
- **Změna účtu Apple.** Odhlášení nebo použití jiného účtu pro Čas u obrazovky může přehled vynulovat.
- **Vypnutá volba Sdílet mezi zařízeními.** Mac bez ní nevidí využívání iPhonu, takže ukládání na Macu zahrnuje jen Mac.

Synchronizace Času u obrazovky přes iCloud není záloha. Sdílí mezi zařízeními stejné nedávné období a staré dny maže ve stejném rytmu.

## Co uchování „napořád“ nezahrne

Dny před začátkem ukládání nepřidáte. Pokud potřebujete starší čísla, prohledejte Fotky a Zprávy kvůli starým snímkům. Co lze a nelze obnovit, popisuje [Čas u obrazovky před několika měsíci](/see-screen-time-from-months-ago/).

## S čím pomůže Screen Time History

[Screen Time History](/) je aplikace pro Mac (macOS 14 a novější), která čte stejná data Času u obrazovky a uchovává každý den od instalace, včetně iPhonu při zapnuté volbě Sdílet mezi zařízeními. Historie se zálohuje do vašeho vlastního iCloudu a denní časy jednotlivých aplikací lze exportovat za celé období. Vyžaduje úplný přístup k disku a neobnoví dny smazané před instalací.
