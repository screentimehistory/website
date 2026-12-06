---
title: Spara din skärmtidshistorik för alltid
description: Skärmtid raderar dagar efter ungefär fyra veckor. Spara varje vecka innan den försvinner med skärmbilder, egna anteckningar eller en app som sparar dagligen.
question: Hur sparar jag min skärmtidshistorik för alltid?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Spara uppgifterna innan Apple raderar dem.** Apples Skärmtid sparar bara ungefär fyra veckor och det finns ingen inställning som förlänger tiden. ”För alltid” innebär därför att kopiera uppgifterna någon annanstans minst med några veckors mellanrum: med skärmbilder, egna anteckningar eller en app som sparar automatiskt. Dagar som redan är borta går inte att rädda, så ju tidigare du börjar, desto längre blir historiken.

## En veckorutin som fungerar utan någon app

1. Välj en fast dag, till exempel varje måndag, och skapa en återkommande påminnelse.
2. På iPhone öppnar du **Inställningar > Skärmtid > Dagligt genomsnitt** (i iOS 26 och tidigare: **Visa all app- och webbplatsaktivitet**).
3. Tryck på **Vecka** och svep bakåt till den avslutade veckan.
4. Ta en skärmbild av diagrammet med totalen och det dagliga genomsnittet.
5. Rulla ned och ta en skärmbild av **Mest använda** och, om det är intressant för dig, **Väckningar** och **Notiser**.
6. Skriv in veckans total och dagliga genomsnitt i ett kalkylblad eller en anteckning, med en rad per vecka.
7. Lägg skärmbilderna i ett album i Bilder med namnet ”Skärmtid”, så att de inte kommer bort.

På Mac finns samma rapport i **Apple-menyn > Systeminställningar > Skärmtid > App- och webbplatsaktivitet**. Välj enheten i popupmenyn **Enhet** så att du alltid loggar samma sak.

Eftersom Apple sparar ungefär fyra veckor gör det inget om du missar en måndag. Missar du en hel månad blir luckan permanent.

## Alternativen jämförda

### Skärmbilder

Snabbt och komplett för det som syns på skärmen, men svårt att söka i eller summera senare. Bra som komplement till en logg.

### En manuell logg

Ett kalkylblad med datum, veckosumma, dagligt genomsnitt och dina tre mest använda appar. Lätt att summera per månad och år och göra diagram av. Bara det du skriver in sparas, så detaljerna per app blir oftast begränsade.

### Läsa databasen själv (Mac, avancerat)

På Mac ligger skärmtidsdata i systemdatabaser som [knowledgeC.db](/knowledgec-db-screen-time/). Med full skivtillgång för Terminal kan du kopiera den, läsa den med `sqlite3` och spara resultaten. Den innehåller bara samma få veckor, så du måste upprepa det regelbundet. Apple ändrar dessutom lagringen mellan macOS-versioner utan förvarning. [Exportera Skärmtid till CSV](/screen-time-csv-export/) visar hur du gör.

### En app som sparar varje dag

En Mac-app med full skivtillgång kan läsa samma skärmtidsdata och spara varje dag löpande. Du slipper komma ihåg det varje måndag och behåller detaljerna per app.

## Saker som kan skapa luckor i historiken

- **Att stänga av Skärmtid.** **Stäng av app- och webbplatsaktivitet** rensar historiken på enheten. Spara det du behöver först.
- **En ny enhet.** En ny iPhone eller Mac börjar oftast från noll i Skärmtid, även efter en återställning.
- **Att byta Apple-konto.** Att logga ut eller använda Skärmtid med ett annat konto kan nollställa rapporten.
- **Dela mellan enheter är avstängt.** Utan funktionen kan Mac inte se din iPhones användning. Allt du sparar via Mac omfattar då bara datorn.

iCloud-synkning av Skärmtid är ingen säkerhetskopia. Den delar samma senaste period mellan enheter och raderar äldre dagar i samma takt.

## Det här kan ”för alltid” inte omfatta

Du kan inte lägga till dagar från tiden innan du började spara. Behöver du äldre siffror kan du leta efter gamla skärmbilder i Bilder och Meddelanden. Se [skärmtid från flera månader tillbaka](/see-screen-time-from-months-ago/) för vad som går och inte går att återskapa.

## När Screen Time History är till hjälp

[Screen Time History](/) är en Mac-app för macOS 14 eller senare som läser samma skärmtidsdata och sparar varje dag från installationen. iPhone ingår när Dela mellan enheter är aktiverat. Historiken säkerhetskopieras till ditt eget iCloud och du kan exportera daglig tid per app för hela perioden. Appen kräver full skivtillgång och kan inte återskapa dagar som raderades före installationen.
