---
title: Screen Time History för Mac – funktioner och installation
description: Screen Time History är en Mac-app som sparar skärmtid längre än Apples fyra veckor, även för iPhone via Dela mellan enheter. Kom igång på några minuter.
question: Finns det en Mac-app som sparar skärmtidshistoriken?
updated: 2026-12-01
related: keep-screen-time-history-forever, screen-time-history-vs-apple-screen-time, mac-screen-time-history, share-across-devices-not-working, export-screen-time-data-mac
schema: howto
faq: true
---
**Ja. Screen Time History är en Mac-app som sparar din skärmtid varje dag så att den inte går förlorad efter Apples gräns på ungefär fyra veckor.** Den läser samma skärmtidsdata som din Mac redan registrerar och tar även med iPhone när Dela mellan enheter är aktiverat. Den kräver macOS 14 eller senare och full skivtillgång. Historiken börjar den dag du installerar appen. Dagar som Apple redan har raderat kan den inte ta tillbaka.

## Kom igång

1. Hämta appen från [nedladdningssidan](/) och öppna DMG-filen.
2. Dra **Screen Time History** till mappen **Program** och öppna appen därifrån.
3. Öppna **Apple-menyn** > **Systeminställningar** > **Integritet och säkerhet** > **Full skivtillgång**.
4. Slå på reglaget bredvid **Screen Time History**. Om appen saknas klickar du på lägg till-knappen (+) och väljer den i Program. Öppna appen igen om du blir ombedd.
5. På iPhone öppnar du **Inställningar** > **Skärmtid** > **Hantera Skärmtid** och aktiverar **Dela mellan enheter** (i iOS 26 och tidigare finns det direkt under **Inställningar** > **Skärmtid**).
6. På Mac öppnar du **Systeminställningar** > **Skärmtid** och aktiverar **Dela mellan enheter** även där. Båda enheterna måste använda samma Apple-konto.

Appen är attesterad av Apple och uppdaterar sig själv. Om uppgifterna från iPhone inte visas direkt, ge iCloud tid att synka eller se [Dela mellan enheter fungerar inte](/share-across-devices-not-working/).

## Det här visar appen

- **Totalsummor och dagliga genomsnitt** för valfri dag, vecka, månad eller år, med förändringen från föregående period.
- **Kategorier** och **mest använda appar** per dag eller period.
- **En värmekarta över dygnet**, med summor för natt, morgon, eftermiddag och kväll.
- **Väckningar** och **den första appen efter varje väckning**.
- **iPhone och Mac sida vid sida**, så att du ser vilken enhet tiden kommer från.
- **Export** av daglig tid per app för hela din sparade historik.

## Varför full skivtillgång behövs

macOS lagrar Skärmtid i skyddade systemdatabaser. Full skivtillgång är det enda sättet macOS låter en app läsa dem. Appen använder behörigheten för att läsa skärmtidsdata och kräver inget konto.

## Integritet

Det finns inget konto och ingen användningsanalys. Din sparade historik säkerhetskopieras till ditt eget iCloud, i appens mapp, och ingenting skickas till utvecklaren.

## Begränsningarna, utan omsvep

- **Historiken börjar på installationsdagen.** Dagar som Apple raderade före installationen kan inte återskapas, av den här appen eller någon annan. Ju tidigare du installerar, desto mer behåller du.
- **Mac krävs.** Appen körs på Mac med macOS 14 eller senare.
- **iPhone-data beror på Apples synkning.** Utan Dela mellan enheter på båda enheterna och samma Apple-konto ingår bara användningen på Mac. Fördröjningar i Apples synkning fördröjer också iPhone-data i appen.
- **Den visar det Apple registrerar.** Om Skärmtid räknar fel visar appen samma siffra. Se [varför Skärmtid kan visa fel](/screen-time-wrong/).
- **Den blockerar inte appar.** Det finns inga Tidsbegränsningar eller Skärmtidsschema (Skärmfri tid och Appbegränsningar i iOS 26 och tidigare) och ingen föräldrakontroll. Fortsätt använda Apples Skärmtid för det. Appen fungerar vid sidan av den. Se [Screen Time History jämfört med Apples Skärmtid](/screen-time-history-vs-apple-screen-time/) för en jämförelse sida vid sida.

## Vanliga frågor

### Fungerar appen utan Mac?

Nej. Den körs på Mac och läser skärmtidsdata där. Din iPhones uppgifter når appen via Dela mellan enheter.

### Ändrar appen mina inställningar för Skärmtid?

Nej. Den läser skärmtidsdata, blockerar eller begränsar inga appar och ersätter inte Apples kontroller. Apples Skärmtid fortsätter fungera som tidigare.

### Vad händer om jag installerar om macOS eller skaffar en ny Mac?

Din sparade historik säkerhetskopieras till ditt eget iCloud, i appens mapp, så den finns inte bara på en enda Mac-disk.

## När Screen Time History är till hjälp

Den här sidan handlar om själva [Screen Time History](/). Kort sagt: installera så tidigt du kan, aktivera Dela mellan enheter på iPhone och Mac, och från och med då sparas varje dags skärmtid för månads- och årsvyer, jämförelser och export, utan att vara beroende av Apples fyraveckorsperiod.
