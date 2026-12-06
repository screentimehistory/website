---
title: knowledgeC.db a Čas u obrazovky na Macu: co obsahuje a jak ji číst
description: knowledgeC.db je databáze SQLite v macOS s údaji o využívání aplikací. Zjistěte, kde je, jak ji bezpečně číst a proč uchovává jen pár týdnů.
question: Co je knowledgeC.db a jak z ní přečtu data Času u obrazovky?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db je databáze SQLite, do které macOS zaznamenává aktivitu, například kterou aplikaci jste používali a kdy.** Uživatelská kopie je v `~/Library/Application Support/Knowledge/knowledgeC.db` a patří ke zdrojům Času u obrazovky. Jakmile má Terminál úplný přístup k disku, můžete ji číst vestavěným nástrojem `sqlite3`, ideálně z kopie. Databáze není zdokumentovaná, pokrývá přibližně stejné čtyři týdny jako přehled a v novějších verzích macOS se velká část dat přesunula do úložiště Biome.

## Kde ji najdete a co obsahuje

Soubor leží v uživatelské složce Library vedle doprovodných souborů končících na `-wal` a `-shm`, které obsahují nedávné zápisy. Hlavní tabulka je `ZOBJECT`. Každý řádek představuje událost se začátkem, koncem a názvem datového proudu („stream“), který určuje její druh. Pro Čas u obrazovky jsou důležité:

- `/app/usage`: aplikace v popředí; `ZVALUESTRING` obsahuje identifikátor balíčku (například `com.apple.Safari`).
- `/app/webUsage`: čas na webových stránkách zaznamenaný pro prohlížeče.

`ZSTARTDATE` a `ZENDDATE` jsou v absolutním čase Macu: sekundy od 1. ledna 2001. Přičtením 978307200 získáte unixový čas. Sloupec `ZSOURCE` odkazuje na tabulku `ZSOURCE`, která obsahuje identifikátor zařízení, takže lze rozlišit řádky synchronizované z jiných zařízení.

Existuje také systémová kopie v `/private/var/db/CoreDuet/Knowledge/`, která je přísněji chráněná. Pro vlastní využívání se dívejte na kopii ve své složce Library.

## Jak databázi bezpečně číst

1. Otevřete **nabídku Apple > Nastavení systému > Soukromí a zabezpečení > Úplný přístup k disku** a povolte ho pro **Terminál**. Terminál ukončete a znovu otevřete.
2. Zkopírujte databázi i doprovodné soubory do vlastní složky: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Otevřete kopii: `sqlite3 ~/kc/knowledgeC.db`
4. Vypište proudy, které Mac zaznamenává: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Ověřte časový rozsah: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Nakonec zadejte `.quit` a pokud už úplný přístup k disku pro Terminál nepotřebujete, vypněte ho.

Proč nejdřív kopírovat: původní soubor používá systém. Čtením kopie ho nenarušíte ani nic omylem nezměníte. Zkopírujte i soubor `-wal`, jinak mohou chybět nejnovější záznamy.

Hotový dotaz podle aplikací a dnů, který zapisuje soubor pro tabulkový procesor, najdete v článku [export Času u obrazovky do CSV](/screen-time-csv-export/).

## S jakými omezeními počítat

- **Stejně krátké období.** Záznamy se promazávají zhruba stejně jako Čas u obrazovky, přibližně po čtyřech týdnech. Databáze není skrytý dlouhodobý archiv a smazané dny z ní neobnovíte.
- **Biome.** Od macOS 13 a iOS 16 ukládá Apple velkou část dat do Biome v `~/Library/Biome`, v nezdokumentovaném formátu. Podle verze může `knowledgeC.db` obsahovat méně než přehled Času u obrazovky nebo mohou být některé proudy prázdné.
- **Bez dokumentace a se změnami.** Apple může v libovolné aktualizaci změnit názvy tabulek a proudů. Dnešní funkční dotaz nemusí po aktualizaci vrátit nic.
- **Součty se nemusí shodovat.** Čas u obrazovky má vlastní pravidla pro překrývající se a velmi krátké relace, takže vaše součty se mohou od přehledu Applu lišit.
- **Data z iPhonu.** Do Macu dorazí jen se zapnutou volbou Sdílet mezi zařízeními. Místo jejich uložení závisí na verzi macOS.

## Časté otázky

### Mohu otevřít knowledgeC.db bez úplného přístupu k disku?

Ne. macOS chrání složku Knowledge, takže Terminál (nebo jiná aplikace) dostane chybu „Operation not permitted“, dokud nemá úplný přístup k disku. Je to jediný způsob, jak macOS dovoluje číst data Času u obrazovky.

### Obsahuje knowledgeC.db starší data než Nastavení systému?

V praxi ne. Promazává se přibližně stejně, takže obvykle uvidíte několik týdnů, ne měsíců.

### Je knowledgeC.db i na iPhonu?

iOS má podobné databáze, ale na běžném iPhonu nejsou přístupné. Aplikace ani uživatelé je nemohou otevřít, takže praktickým místem pro čtení těchto dat je Mac.

### Mohu databázi smazat nebo upravit?

Nedělejte to. Úpravy systémových databází mohou rozbít Čas u obrazovky nebo další funkce a nic tím nezískáte. Pracujte jen s kopiemi.

## S čím pomůže Screen Time History

[Screen Time History](/) je aplikace pro Mac, která s úplným přístupem k disku čte data Času u obrazovky. Nemusíte tak psát dotazy ani sledovat změny formátu. Uchovává každý den od instalace, včetně iPhonu při zapnuté volbě Sdílet mezi zařízeními, a nevrátí dny, které už systém odstranil.
