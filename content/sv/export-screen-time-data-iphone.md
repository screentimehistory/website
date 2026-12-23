---
title: Exportera skärmtidsdata från iPhone
description: iPhone saknar export av Skärmtid. Spara skärmbilder, anteckna uppgifterna eller synka till en Mac med Dela mellan enheter och exportera därifrån.
question: Hur exporterar jag skärmtidsdata från min iPhone?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**Det finns ingen exportfunktion på iPhone.** Apples Skärmtid i iOS saknar knappar för att exportera, dela eller hämta data, och appar kan inte läsa rådata på telefonen. Det finns två praktiska vägar: kopiera rapporten själv med skärmbilder eller anteckningar, eller slå på **Dela mellan enheter** så att användningen på iPhone synkas till en Mac och hämta uppgifterna därifrån. I båda fallen får du bara de senaste ungefär fyra veckorna, eftersom det är allt Apple sparar.

## Alternativ 1: kopiera rapporten själv

1. Öppna **Inställningar > Skärmtid** och tryck på **Dagligt genomsnitt** (i iOS 26 och tidigare: **Visa all app- och webbplatsaktivitet**).
2. Tryck på **Vecka** (eller **Dag** för enskilda dagar).
3. Ta en skärmbild av diagrammet med totalen och det dagliga genomsnittet.
4. Rulla ned och ta vid behov skärmbilder av **Mest använda**, **Väckningar**, **den första appen efter en väckning** och **Notiser**. Tryck först på **Visa mer** under Mest använda för att se hela applistan.
5. Svep bakåt till tidigare veckor och upprepa för varje vecka du vill spara.
6. Behöver du siffrorna i ett kalkylblad skriver du av dem från skärmbilderna. Med Livetext kan du markera och kopiera text i en skärmbild, vilket går snabbare.

Det här fungerar på alla iPhone-modeller, kräver ingen dator och du kan dela skärmbilderna direkt från Bilder. Det tar däremot tid om du vill ha detaljer per app för många dagar.

## Alternativ 2: synka till en Mac och exportera där

Om du har en Mac med samma Apple-konto inloggat kan din iPhones skärmtid visas där:

1. Öppna **Inställningar > Skärmtid > Hantera Skärmtid** på iPhone och aktivera **Dela mellan enheter** (i iOS 26 och tidigare finns det direkt under **Inställningar > Skärmtid**).
2. På Mac öppnar du **Apple-menyn > Systeminställningar > Skärmtid** och slår på **Dela mellan enheter** längre ned i panelen.
3. Låt synkningen få lite tid. Öppna sedan **App- och webbplatsaktivitet** på Mac och välj din iPhone i popupmenyn **Enhet**.

När uppgifterna från iPhone finns på Mac har du fler möjligheter: läs dem ur systemdatabasen med `sqlite3` eller använd en Mac-app som läser skärmtidsdata. Se [exportera skärmtidsdata på Mac](/export-screen-time-data-mac/) och steg-för-steg-guiden [exportera Skärmtid till CSV](/screen-time-csv-export/).

Om din iPhone aldrig dyker upp i enhetsmenyn, se [Dela mellan enheter fungerar inte](/share-across-devices-not-working/).

## Det här fungerar inte

- **iPhone-säkerhetskopior.** En säkerhetskopia i Finder eller iCloud är ingen läsbar export av Skärmtid, och en återställning tar inte tillbaka gamla rapporter.
- **Appar från App Store.** Apples API:er för Skärmtid låter appar sätta gränser och visa viss användning i sina egna vyer, men ger inte apparna rå användningshistorik att exportera.

## Vanliga frågor

### Kan jag exportera Skärmtid till en CSV-fil från iPhone?

Nej. Skärmtid i iOS har varken CSV-export eller någon annan filexport. Det närmaste du kommer på telefonen är att skriva in siffrorna i ett kalkylblad från skärmbilder.

### Hur långt bakåt kan jag exportera?

Bara så långt bakåt som Skärmtid fortfarande visar, ungefär fyra veckor. Äldre dagar raderas och kan inte exporteras med någon metod.

### Behöver jag en Mac?

Bara för alternativ 2. Skärmbilder och egna anteckningar fungerar med enbart iPhone.

### Synkas mitt barns iPhone-data till min Mac?

Inte på ett tillförlitligt sätt. Dela mellan enheter synkar enheter som är inloggade med samma Apple-konto, och ett barn använder sitt eget. Med Familjedelning kan du se barnets rapport, men skärmbilder av rapporten är det säkra sättet att spara siffrorna.

## När Screen Time History är till hjälp

[Screen Time History](/) är en Mac-app och följer därför alternativ 2. Med Dela mellan enheter aktiverat läser den de skärmtidsdata från iPhone som synkas till Mac, sparar varje dag från installationen och kan exportera daglig tid per app för hela historiken. Appen kan inte exportera dagar som Apple raderade innan den installerades.
