---
title: Skärmtid uppdateras inte – orsaker och lösningar
description: Skärmtid kan fastna efter en uppdatering, med strömsparläge eller vid långsam synkning. Starta om, uppdatera och kontrollera Dela mellan enheter.
question: Varför uppdateras inte min skärmtid?
updated: 2026-12-01
related: screen-time-not-showing, share-across-devices-not-working, screen-time-wrong, screen-time-reset-after-ios-update, screen-time-on-mac
schema: howto
---
**Det är oftast en fördröjning, inte förlorade data.** Skärmtid på själva enheten uppdateras normalt inom några minuter. Rapporten kan däremot frysa efter en programuppdatering, när enheten har låg batterinivå eller när användning från en annan enhet ännu inte har synkats. En omstart löser de flesta fall på en enskild enhet. Om siffrorna som fastnat gäller en annan enhet, som din iPhone sedd på Mac eller barnets telefon sedd på förälderns enhet, är orsaken nästan alltid synkning. Den kan släpa efter i timmar.

## Få Skärmtid att uppdateras igen

1. Stäng Inställningar helt, eller Systeminställningar på Mac, och öppna igen. Rapporten uppdateras inte alltid medan den redan är öppen.
2. Kontrollera att **App- och webbplatsaktivitet** fortfarande är aktiverat i **Inställningar** > **Skärmtid**.
3. Starta om enheten.
4. Installera väntande uppdateringar i **Inställningar** > **Allmänt** > **Programuppdatering** (Mac: **Systeminställningar** > **Allmänt** > **Programuppdatering**).
5. Se till att datum och tid stämmer. Aktivera **Ställ in automatiskt** i **Inställningar** > **Allmänt** > **Datum och tid**.
6. För en annan enhets data: anslut båda till Wi-Fi, lås upp dem och låt dem ligga en stund. Kontrollera att **Dela mellan enheter** är aktiverat i Skärmtid på båda.

## Varför Skärmtid slutar uppdateras

### Synkningen mellan enheter går långsamt

Användning från andra enheter går via iCloud. Apple lovar ingen viss tid och i praktiken kan det ta från minuter till många timmar. En enhet som sover, är frånkopplad eller har låg batterinivå kanske skickar sina uppgifter senare. Det är den vanligaste orsaken till att Mac visar din iPhones totalsumma från flera timmar tillbaka.

### Strömsparläge och begränsad bakgrundsaktivitet

Strömsparläge minskar bakgrundsaktiviteten, inklusive viss synkning. Användaruppgifter tyder på att synkningen av Skärmtid kan gå långsammare när läget är på. Apple dokumenterar inte detta för just Skärmtid, så se det som en trolig faktor snarare än en bekräftad orsak.

### Direkt efter en iOS- eller macOS-uppdatering

Användare rapporterar ofta en frusen eller tom rapport under något dygn efter en större uppdatering. En omstart, och ibland bara lite tid, brukar få tillbaka den. Om en rättning kommer brukar den ingå i en senare mindre uppdatering, så fortsätt installera dem.

### Ändrat datum, klockslag eller tidszon

Om klockan hoppat kan Skärmtid lägga användningen på fel dag. Då ser det ut som om dagens siffror står still. En resa mellan tidszoner kan ge samma effekt under en dag.

### Barnets rapport har fastnat

För Familjedelning måste barnets enhet vara uppkopplad och inloggad med barnets Apple-konto för att föräldern ska se nya siffror. Det första att prova är att starta om barnets enhet.

## Sista utvägar

Om rapporten stått still i flera dagar:

- Logga ut från ditt Apple-konto och in igen: Inställningar > ditt namn > **Logga ut**. Det kan nollställa Skärmtid på enheten.
- Slå av och på **App- och webbplatsaktivitet**. Det är ett vanligt råd i Apples användarforum och startar om rapporteringen, men raderar historiken på enheten.
- Kontakta Apple-supporten om inget av detta hjälper.

Spara skärmbilder av allt du vill behålla innan du provar. För en rapport som är tom snarare än frusen, se [Skärmtid visar ingenting](/screen-time-not-showing/).

## När Screen Time History är till hjälp

[Screen Time History](/) läser skärmtidsdata på din Mac och visar alltså det Apple har registrerat och synkat. Samma fördröjningar gäller: iPhone-dagar visas när de har synkats till Mac. Det appen tillför är att registrerade dagar sparas från installationsdagen. En nollställning som sista utväg på Mac raderar därför inte den historik som redan sparats.
