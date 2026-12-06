---
title: knowledgeC.db och Skärmtid på Mac – så fungerar det
description: knowledgeC.db är en SQLite-databas i macOS med appanvändning bakom Skärmtid. Så hittar och läser du den säkert och därför finns bara några veckor kvar.
question: Vad är knowledgeC.db och hur läser jag skärmtidsdata därifrån?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db är en SQLite-databas där macOS registrerar aktivitet, till exempel vilken app som användes och när.** Den användarspecifika kopian finns i `~/Library/Application Support/Knowledge/knowledgeC.db` och är en av källorna bakom Skärmtid. Du kan läsa den med det inbyggda verktyget `sqlite3` när Terminal har full skivtillgång, helst genom att arbeta med en kopia. Databasen är odokumenterad, omfattar ungefär samma fyra veckor som skärmtidsrapporten och på senare macOS-versioner har mycket användningsdata flyttats till ett nyare datalager som heter Biome.

## Här finns filen och det här innehåller den

Filen ligger i din användares Bibliotek, bredvid tillhörande filer med ändelserna `-wal` och `-shm` som innehåller de senaste skrivningarna. Huvudtabellen heter `ZOBJECT`. Varje rad är en händelse med starttid, sluttid och ett strömnamn som anger händelsetypen. Följande är relevanta för Skärmtid:

- `/app/usage`: vilken app som var i förgrunden. `ZVALUESTRING` innehåller paketidentifieraren, till exempel `com.apple.Safari`.
- `/app/webUsage`: webbplatstid registrerad för webbläsare.

`ZSTARTDATE` och `ZENDDATE` anges i Mac absolute time: sekunder sedan den 1 januari 2001. Lägg till 978307200 för att få Unix-tid. Kolumnen `ZSOURCE` pekar på tabellen `ZSOURCE`, som innehåller en enhetsidentifierare. På så sätt går det att skilja ut rader som synkats från andra enheter.

Det finns även en systemgemensam kopia under `/private/var/db/CoreDuet/Knowledge/` med striktare skydd. För din egen användning är det kopian i ditt Bibliotek du ska titta på.

## Så läser du den säkert

1. Öppna **Apple-menyn > Systeminställningar > Integritet och säkerhet > Full skivtillgång** och aktivera det för **Terminal**. Avsluta och öppna Terminal igen.
2. Kopiera databasen och dess tillhörande filer till en egen mapp: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Öppna kopian: `sqlite3 ~/kc/knowledgeC.db`
4. Lista strömmarna som din Mac registrerar: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Kontrollera datumintervallet: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Skriv `.quit` när du är klar och stäng av full skivtillgång för Terminal om du inte behöver behörigheten längre.

Varför kopiera först? Systemet använder originalfilen. Att läsa en kopia stör inte systemet och du riskerar inte att råka ändra något. Kopiera även filen `-wal`, annars kan de senaste posterna saknas.

En färdig fråga som sparar en kalkylbladsfil med tid per app och dag finns i [exportera Skärmtid till CSV](/screen-time-csv-export/).

## Begränsningar att känna till

- **Samma korta period.** Poster rensas i ungefär samma takt som Skärmtid, efter cirka fyra veckor. Databasen är inget dolt långtidsarkiv, och raderade dagar kan inte återskapas därifrån.
- **Biome.** Sedan macOS 13 och iOS 16 registrerar Apple mycket användningsdata i Biome, under `~/Library/Biome`, i ett odokumenterat format. Beroende på version kan `knowledgeC.db` innehålla mindre än skärmtidsrapporten visar, eller så kan vissa strömmar vara tomma.
- **Odokumenterat och föränderligt.** Apple kan ändra tabell- och strömnamn i vilken uppdatering som helst. En fråga som fungerar i dag kan sluta ge resultat efter en uppdatering.
- **Summorna stämmer inte alltid.** Skärmtid har egna regler för överlappande och mycket korta sessioner, så dina summor kan skilja sig från Apples rapport.
- **iPhone-data.** Användning på iPhone når bara Mac när Dela mellan enheter är aktiverat. Var uppgifterna lagras beror på macOS-versionen.

## Vanliga frågor

### Kan jag öppna knowledgeC.db utan full skivtillgång?

Nej. macOS skyddar mappen Knowledge, så Terminal eller andra appar får ”Operation not permitted” tills de har full skivtillgång. Det är det enda sättet macOS tillåter läsning av skärmtidsdata.

### Har knowledgeC.db äldre skärmtidsdata än Systeminställningar?

I praktiken nej. Den rensas i ungefär samma takt, så du brukar se några veckor, inte månader.

### Finns knowledgeC.db på iPhone?

iOS har liknande databaser, men de går inte att komma åt på en vanlig iPhone. Varken appar eller användare kan öppna dem, så Mac är det praktiska alternativet för att läsa uppgifterna.

### Kan jag radera eller redigera den?

Gör inte det. Att redigera systemdatabaser kan förstöra Skärmtid eller andra funktioner, och det finns inget att vinna på det. Arbeta bara med kopior.

## När Screen Time History är till hjälp

[Screen Time History](/) är en Mac-app som läser skärmtidsdata med full skivtillgång, så att du slipper skriva frågor och följa formatändringar själv. Den sparar varje dag från installationen, inklusive iPhone när Dela mellan enheter är aktiverat. Appen kan inte ta tillbaka dagar som systemet redan har raderat.
