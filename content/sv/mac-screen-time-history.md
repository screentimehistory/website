---
title: Se skärmtidshistorik på Mac
description: På Mac finns historiken i Systeminställningar > Skärmtid > App- och webbplatsaktivitet. Välj datum i popupmenyn. Historiken går ungefär fyra veckor bakåt.
question: Hur ser jag min skärmtidshistorik på Mac?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Öppna Systeminställningar > Skärmtid > App- och webbplatsaktivitet och gå bakåt med pilarna eller datumpopupmenyn.** Du kan se enskilda dagar eller hela veckor, för bara Mac eller för alla dina enheter. Historiken går bara ungefär fyra veckor bakåt. Äldre dagar raderas av macOS och det finns ingen inställning, export eller iCloud-kopia som behåller dem längre.

## Visa tidigare dagar och veckor på Mac

1. Välj **Apple-menyn** > **Systeminställningar** och klicka på **Skärmtid** i sidofältet.
2. Klicka på **App- och webbplatsaktivitet**.
3. Använd popupmenyn **Enhet** för att välja den här datorn, din iPhone eller **Alla enheter**.
4. Använd **vänster- och högerpilarna** för att gå en dag i taget, eller öppna **datumpopupmenyn** och välj en vecka, till exempel **Senaste veckan**.
5. Under diagrammet kan du växla mellan appar och kategorier i popupmenyn **Visa**. Klicka på en app för att se dess tid under perioden.
6. Klicka på **Idag** för att gå tillbaka till dagens datum.

För historik över väckningar och notiser går du tillbaka till panelen Skärmtid och öppnar **Väckningar** eller **Notiser**. Där finns liknande datumreglage.

Om din iPhone saknas i popupmenyn **Enhet** aktiverar du **Dela mellan enheter** på både iPhone och Mac. Se [Skärmtid på Mac](/screen-time-on-mac/) för inställningarna.

## Hur långt bakåt historiken går och varför

Apple anger ingen siffra, men Mac-rapporten sparar ungefär samma fyra veckor som iPhone. När en dag blir för gammal försvinner den både från Systeminställningar och den bakomliggande databasen. Det finns ingen månads- eller årsvy. Frågor som ”hur mycket använde jag min Mac i mars?” kan därför inte besvaras med enbart Apples rapport. Läs mer om [hur långt bakåt Skärmtid går](/see-screen-time-from-months-ago/).

## Var historiken finns på disken

Skärmtidsdata på Mac lagras i systemdatabaser, inte i en fil du kan öppna direkt. Historiskt är huvudkällan `knowledgeC.db` i `~/Library/Application Support/Knowledge/`, med appanvändning i tabellen `ZOBJECT` under strömnamn som `/app/usage`. Sedan macOS 13 registrerar Apple också mycket av detta i Biome (`~/Library/Biome`), vars format är odokumenterade och ändras mellan versioner.

För att läsa filerna måste Terminal eller ett annat verktyg ha full skivtillgång. Om du vill prova bör du kopiera filen först och läsa kopian. Posterna täcker samma korta period, så det här avslöjar ingen äldre historik. Se [knowledgeC.db och Skärmtid](/knowledgec-db-screen-time/).

## Vanliga frågor

### Kan jag exportera skärmtidshistorik från min Mac?

Inte från Systeminställningar, där finns ingen exportknapp. Alternativen är skärmbilder, att skriva av siffrorna, att läsa databasen själv eller att använda en app som läser den. Se [exportera skärmtidsdata på Mac](/export-screen-time-data-mac/).

### Varför visar min Mac färre dagar än min iPhone?

Varje enhet behåller sin egen period från det att Skärmtid aktiverades där. Om Skärmtid eller Dela mellan enheter nyligen slogs på på Mac, eller om datorn nollställdes eller loggades in med ett annat Apple-konto, finns mindre att visa.

### Sparar en Time Machine-säkerhetskopia gammal skärmtid?

En Time Machine-säkerhetskopia kan innehålla kopior av systemdatabaserna, men Apple erbjuder inget sätt att återställa skärmtidshistorik från dem. Att byta ut systemdatabaser manuellt kan orsaka problem. Lita inte på det som historik.

## När Screen Time History är till hjälp

[Screen Time History](/) är en Mac-app som läser samma data med ditt tillstånd, genom full skivtillgång, och sparar varje dag från installationen. Du får månads- och årsvyer, dagliga genomsnitt, tid per app och export av hela historiken. iPhone ingår med Dela mellan enheter aktiverat. Appen kan inte återställa dagar som macOS raderade före installationen.
