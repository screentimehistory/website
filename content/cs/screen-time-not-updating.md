---
title: Čas u obrazovky se neaktualizuje: příčiny a řešení
description: Čas u obrazovky se může zaseknout po aktualizaci, při nízkém nabití nebo pomalé synchronizaci. Pomůže restart, aktualizace a kontrola sdílení.
question: Proč se mi neaktualizuje Čas u obrazovky?
updated: 2026-12-01
related: screen-time-not-showing, share-across-devices-not-working, screen-time-wrong, screen-time-reset-after-ios-update, screen-time-on-mac
schema: howto
---
**Obvykle jde o zpoždění, ne ztracená data.** Čas u obrazovky na samotném zařízení se normálně obnovuje během minut. Přehled se ale může zaseknout po aktualizaci, při nízkém nabití nebo když se ještě nesynchronizovala data z jiného zařízení. Na jednom zařízení většinou pomůže restart. Pokud se nemění čísla jiného zařízení (iPhone zobrazený na Macu nebo telefon dítěte na zařízení rodiče), téměř vždy jde o synchronizaci, která může mít i několikahodinové zpoždění.

## Jak znovu rozběhnout aktualizaci Času u obrazovky

1. Úplně zavřete Nastavení (na Macu Nastavení systému) a znovu je otevřete. Otevřený přehled se ne vždy průběžně obnovuje.
2. Zkontrolujte, že je v **Nastavení** > **Čas u obrazovky** stále zapnutá **Aktivita v aplikacích a na webových stránkách**.
3. Restartujte zařízení.
4. Nainstalujte čekající aktualizace v **Nastavení** > **Obecné** > **Aktualizace softwaru** (Mac: **Nastavení systému** > **Obecné** > **Aktualizace softwaru**).
5. Ověřte datum a čas: v **Nastavení** > **Obecné** > **Datum a čas** zapněte **Nastavit automaticky**.
6. Pro data z jiného zařízení připojte obě zařízení k Wi-Fi, odemkněte je a chvíli je nechte být. V nastavení Času u obrazovky na obou ověřte **Sdílet mezi zařízeními**.

## Proč se Čas u obrazovky přestane aktualizovat

### Pomalá synchronizace mezi zařízeními

Údaje z dalších zařízení putují přes iCloud. Apple neslibuje konkrétní dobu a v praxi to trvá od minut po mnoho hodin. Uspané či odpojené zařízení nebo zařízení s vybitou baterií může data odeslat až později. To je nejčastější důvod, proč Mac ukazuje několik hodin starý součet iPhonu.

### Režim nízké spotřeby a omezení na pozadí

Režim nízké spotřeby omezuje činnost na pozadí včetně části synchronizace. Zkušenosti komunity naznačují, že při něm může být synchronizace Času u obrazovky pomalejší. Apple to konkrétně pro Čas u obrazovky nedokumentuje, proto jde spíš o pravděpodobný vliv než potvrzenou příčinu.

### Těsně po aktualizaci iOS nebo macOS

Lidé často hlásí zhruba den zaseknutý či prázdný přehled po velké aktualizaci. Restart a někdy jen čas ho obvykle obnoví. Pokud existuje oprava, zpravidla dorazí v další dílčí aktualizaci, proto je průběžně instalujte.

### Změna data, času nebo časového pásma

Pokud hodiny přeskočily, Čas u obrazovky může používání zařadit pod jiný den a dnešek pak vypadá, že se nemění. Cestování mezi pásmy má na jeden den podobný dopad.

### Zaseknutý přehled dítěte

U Rodinného sdílení musí být zařízení dítěte online a přihlášené k jeho účtu Apple, aby rodič viděl nová čísla. Nejdřív zkuste restart zařízení dítěte.

## Krajní možnosti

Pokud se přehled nehýbe několik dní:

- Odhlaste se z účtu Apple a přihlaste se znovu (Nastavení > vaše jméno > **Odhlásit se**). To může na zařízení vynulovat Čas u obrazovky.
- Vypněte a zapněte **Aktivita v aplikacích a na webových stránkách**. Komunitní fóra Applu to často doporučují a měření se tím znovu spustí, ale smaže to historii na zařízení.
- Pokud nepomůže ani jedno, kontaktujte podporu Apple.

Než to zkusíte, pořiďte snímky všeho, co si chcete ponechat. Je-li přehled spíš prázdný než zaseknutý, viz [Čas u obrazovky nezobrazuje data](/screen-time-not-showing/).

## S čím pomůže Screen Time History

[Screen Time History](/) čte data Času u obrazovky na Macu, takže zobrazuje to, co Apple zaznamenal a synchronizoval, se stejným zpožděním: dny iPhonu se objeví po synchronizaci do Macu. Navíc uchovává zaznamenané dny od instalace dál, takže krajní řešení v podobě vynulování Času u obrazovky na Macu už uloženou historii nesmaže.
