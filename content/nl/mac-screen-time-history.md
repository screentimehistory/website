---
title: Schermtijdgeschiedenis bekijken op de Mac
description: Je Schermtijdgeschiedenis staat op de Mac onder Systeeminstellingen > Schermtijd > App- en websiteactiviteit. Je kunt ongeveer vier weken terugkijken.
question: Hoe bekijk ik mijn Schermtijdgeschiedenis op de Mac?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Open Systeeminstellingen > Schermtijd > App- en websiteactiviteit en ga terug met de pijlen of het venstermenu Datum.** Je kunt afzonderlijke dagen of hele weken bekijken, alleen voor de Mac of voor al je apparaten. De geschiedenis gaat maar ongeveer vier weken terug. Oudere dagen worden door macOS verwijderd. Geen instelling, export of iCloud-kopie bewaart ze automatisch langer.

## Eerdere dagen en weken bekijken op de Mac

1. Kies **Apple-menu** > **Systeeminstellingen** en klik op **Schermtijd** in de navigatiekolom.
2. Klik op **App- en websiteactiviteit**.
3. Kies deze Mac, je iPhone of **Alle apparaten** in het venstermenu **Apparaat**.
4. Ga met de **pijlen naar links en rechts** steeds één dag verder of terug, of open het **venstermenu Datum** en kies een week, zoals **Vorige week**.
5. Wissel onder de grafiek met het venstermenu **Toon** tussen apps en categorieën. Klik op een app om de gebruiksduur voor die periode te zien.
6. Klik op **Vandaag** om terug te gaan naar de huidige dag.

Voor de geschiedenis van activeringen en meldingen ga je terug naar het Schermtijd-paneel en open je **Activeringen** of **Meldingen**. Die hebben vergelijkbare datumkiezers.

Staat je iPhone niet in het venstermenu **Apparaat**? Zet dan **Deel op alle apparaten** aan op zowel de iPhone als de Mac. Zie [Schermtijd op de Mac](/screen-time-on-mac/) voor het instellen.

## Hoever kun je terug, en waarom?

Apple noemt geen exacte termijn, maar het Mac-rapport bewaart grofweg dezelfde vier weken als de iPhone. Zodra een dag te oud wordt, verdwijnt die uit Systeeminstellingen én uit de onderliggende database. Er is geen maand- of jaarweergave. Vragen als 'hoeveel gebruikte ik mijn Mac in maart?' kun je dus niet beantwoorden met alleen het Apple-rapport. Meer uitleg: [hoever je terug kunt kijken in Schermtijd](/see-screen-time-from-months-ago/).

## Waar staat de geschiedenis op de schijf?

Schermtijdgegevens op een Mac staan in systeemdatabases, niet in een bestand dat je zomaar kunt openen. Van oudsher is de belangrijkste `knowledgeC.db` in `~/Library/Application Support/Knowledge/`, met appgebruik in de tabel `ZOBJECT` onder streamnamen zoals `/app/usage`. Sinds macOS 13 legt Apple ook veel hiervan vast in Biome (`~/Library/Biome`). De formaten daarvan zijn niet gedocumenteerd en veranderen tussen versies.

Om deze bestanden te lezen, moet je Terminal of een ander hulpmiddel Volledige schijftoegang geven. Als je het probeert, kopieer het bestand dan eerst en voer query's uit op de kopie. De records beslaan dezelfde korte periode. Je ontdekt dus geen oudere geschiedenis. Zie [knowledgeC.db en Schermtijd](/knowledgec-db-screen-time/).

## Veelgestelde vragen

### Kan ik de Schermtijdgeschiedenis van mijn Mac exporteren?

Niet vanuit Systeeminstellingen; daar is geen exportknop. Je opties zijn schermafbeeldingen, cijfers handmatig overnemen, zelf de database bevragen of een app gebruiken die haar uitleest. Zie [Schermtijdgegevens exporteren op de Mac](/export-screen-time-data-mac/).

### Waarom toont mijn Mac minder dagen dan mijn iPhone?

Elk apparaat bewaart zijn eigen periode vanaf het moment dat Schermtijd erop is ingeschakeld. Als Schermtijd of Deel op alle apparaten pas onlangs op de Mac is aangezet, de Mac is gereset of er met een andere Apple Account is ingelogd, heeft de Mac minder om te tonen.

### Bewaart een Time Machine-reservekopie oude Schermtijd?

Een Time Machine-reservekopie kan kopieën van deze systeemdatabases bevatten. Apple biedt echter geen manier om daaruit je Schermtijdgeschiedenis terug te zetten en handmatig systeemdatabases vervangen kan problemen veroorzaken. Vertrouw er niet op als geschiedenisarchief.

## Wat heb je aan Screen Time History?

[Screen Time History](/) is een Mac-app die deze gegevens met jouw toestemming (Volledige schijftoegang) uitleest en vanaf de installatie elke dag bewaart. Zo krijg je maand- en jaarweergaven, daggemiddelden, gebruiksduur per app en een export van je volledige geschiedenis. Als Deel op alle apparaten aanstaat, telt je iPhone ook mee. Dagen die macOS vóór de installatie al had verwijderd, kan de app niet herstellen.
