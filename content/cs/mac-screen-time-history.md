---
title: Jak zobrazit historii Času u obrazovky na Macu
description: Historii najdete v Nastavení systému > Čas u obrazovky > Aktivita v aplikacích a na webových stránkách. Sahá přibližně čtyři týdny zpět.
question: Jak zobrazím historii Času u obrazovky na Macu?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Otevřete Nastavení systému > Čas u obrazovky > Aktivita v aplikacích a na webových stránkách a vraťte se zpět šipkami nebo místní nabídkou data.** Můžete zobrazit jednotlivé dny i celé týdny za samotný Mac nebo všechna svá zařízení. Historie sahá jen asi čtyři týdny zpět: starší dny macOS maže a žádné nastavení, export ani kopie na iCloudu je neuchovává déle.

## Zobrazení minulých dnů a týdnů na Macu

1. Vyberte **nabídku Apple** > **Nastavení systému** a na bočním panelu klikněte na **Čas u obrazovky**.
2. Klikněte na **Aktivita v aplikacích a na webových stránkách**.
3. V místní nabídce **Zařízení** vyberte tento Mac, iPhone nebo **Všechna zařízení**.
4. **Šipkami doleva a doprava** přecházejte po dnech nebo otevřete **místní nabídku data** a zvolte týden, například **Minulý týden**.
5. V místní nabídce **Zobrazit** pod grafem přepínejte mezi aplikacemi a kategoriemi. Kliknutím na aplikaci zobrazíte její čas za dané období.
6. Kliknutím na **Dnes** se vraťte k aktuálnímu dni.

Pro historii zvednutí a oznámení se vraťte do panelu Času u obrazovky a otevřete **Zvednutí** nebo **Oznámení**. Mají podobné ovládání data.

Pokud iPhone není v místní nabídce **Zařízení**, zapněte **Sdílet mezi zařízeními** na iPhonu i Macu. Nastavení popisuje [Čas u obrazovky na Macu](/screen-time-on-mac/).

## Jak daleko historie sahá a proč

Apple přesný počet dnů nezveřejňuje, ale přehled na Macu uchovává zhruba stejné čtyři týdny jako iPhone. Jakmile den zestárne, zmizí z Nastavení systému i podkladové databáze. Měsíční ani roční přehled neexistuje, takže otázku „kolik jsem používal Mac v březnu?“ samotný přehled Applu nezodpoví. Více v článku [jak daleko sahá historie Času u obrazovky](/see-screen-time-from-months-ago/).

## Kde je historie uložená na disku

Data Času u obrazovky jsou na Macu v systémových databázích, ne v souboru, který jednoduše otevřete. Tradičně je hlavní databází `knowledgeC.db` v `~/Library/Application Support/Knowledge/`, s využíváním aplikací v tabulce `ZOBJECT` pod názvy proudů jako `/app/usage`. Od macOS 13 ukládá Apple velkou část dat také do Biome (`~/Library/Biome`), jehož formáty nejsou zdokumentované a mění se mezi verzemi.

Čtení těchto souborů vyžaduje úplný přístup k disku pro Terminál nebo jiný nástroj. Pokud to zkusíte, nejdřív soubor zkopírujte a dotazujte se nad kopií. Záznamy pokrývají stejně krátké období, takže tím starší historii neodhalíte. Viz [knowledgeC.db a Čas u obrazovky](/knowledgec-db-screen-time/).

## Časté otázky

### Mohu historii Času u obrazovky z Macu exportovat?

Z Nastavení systému ne; tlačítko exportu tam není. Možnosti jsou snímky obrazovky, ruční opisování čísel, vlastní dotazy nad databází nebo aplikace, která ji čte. Viz [export dat Času u obrazovky na Macu](/export-screen-time-data-mac/).

### Proč Mac ukazuje méně dnů než iPhone?

Každé zařízení uchovává vlastní období od chvíle, kdy jste na něm Čas u obrazovky zapnuli. Pokud jste Čas u obrazovky nebo Sdílet mezi zařízeními na Macu zapnuli nedávno, Mac resetovali nebo se přihlásili k jinému účtu Apple, má méně dat k zobrazení.

### Uchová záloha Time Machine starý Čas u obrazovky?

Záloha Time Machine může obsahovat kopie těchto systémových databází. Apple ale nenabízí způsob, jak z ní historii Času u obrazovky obnovit, a ruční výměna databází může způsobit problémy. Nespoléhejte na ni jako na archiv historie.

## S čím pomůže Screen Time History

[Screen Time History](/) je aplikace pro Mac, která s vaším svolením (úplný přístup k disku) čte stejná data a uchovává každý den od instalace. Získáte měsíční a roční přehledy, denní průměry, čas podle aplikací i export celé historie. Se zapnutou volbou Sdílet mezi zařízeními zahrnuje iPhone. Dny, které macOS smazal před instalací, obnovit nedokáže.
