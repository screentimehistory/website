---
title: Schermtijdgegevens exporteren van je iPhone
description: Je iPhone kan Schermtijd niet exporteren. Maak schermafbeeldingen, noteer de cijfers of synchroniseer ze via Deel op alle apparaten naar een Mac.
question: Hoe exporteer ik Schermtijdgegevens van mijn iPhone?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**Er is geen exportfunctie op de iPhone.** Schermtijd in iOS heeft geen knop om gegevens te exporteren, delen of downloaden. Apps kunnen de ruwe gegevens op de telefoon ook niet uitlezen. Je hebt twee praktische mogelijkheden: het rapport handmatig overnemen (met schermafbeeldingen of een logboek), of **Deel op alle apparaten** aanzetten zodat het iPhone-gebruik naar een Mac wordt gesynchroniseerd en je het daar kunt exporteren. In beide gevallen krijg je hooguit de laatste vier weken of daaromtrent, want meer bewaart Apple niet.

## Manier 1: het rapport handmatig overnemen

1. Open **Instellingen > Schermtijd** en tik op **Gemiddelde per dag** (in iOS 26 en ouder: **Bekijk alle app- en websiteactiviteit**).
2. Tik op **Week** (of **Dag** voor afzonderlijke dagen).
3. Maak een schermafbeelding van de grafiek met het totaal en het daggemiddelde.
4. Scrol verder en maak zo nodig schermafbeeldingen van **Meest gebruikt**, **Activeringen**, de eerste app die je na een activering gebruikt en **Meldingen**. Tik eerst onder Meest gebruikt op **Toon meer** om de volledige lijst met apps te zien.
5. Veeg terug naar eerdere weken en herhaal dit voor elke gewenste week.
6. Heb je de cijfers in een spreadsheet nodig? Neem ze over uit de schermafbeeldingen. Met Livetekst kun je tekst in een schermafbeelding selecteren en kopiëren, wat dit sneller maakt.

Dit werkt op elke iPhone, zonder computer. Je kunt de schermafbeeldingen rechtstreeks vanuit Foto's delen. Het kost veel tijd als je voor veel dagen gegevens per app wilt overnemen.

## Manier 2: synchroniseren met een Mac en daar exporteren

Als je op een Mac bent ingelogd met dezelfde Apple Account, kun je daar de Schermtijd van je iPhone bekijken:

1. Open op de iPhone **Instellingen > Schermtijd > Beheer schermtijd** en zet **Deel op alle apparaten** aan (in iOS 26 en ouder staat dit direct onder **Instellingen > Schermtijd**).
2. Open op de Mac **Apple-menu > Systeeminstellingen > Schermtijd** en zet **Deel op alle apparaten** onderaan het paneel aan.
3. Geef de synchronisatie even de tijd. Open daarna op de Mac **App- en websiteactiviteit** en kies je iPhone in het venstermenu **Apparaat**.

Zodra de iPhone-gegevens op de Mac staan, heb je meer mogelijkheden: lees ze met `sqlite3` uit de systeemdatabase of gebruik een Mac-app die Schermtijdgegevens uitleest. Zie [Schermtijdgegevens exporteren op de Mac](/export-screen-time-data-mac/) en de stapsgewijze uitleg voor [Schermtijd exporteren als CSV](/screen-time-csv-export/).

Verschijnt je iPhone nooit in het apparatenmenu? Zie [Deel op alle apparaten werkt niet](/share-across-devices-not-working/).

## Wat werkt niet?

- **iPhone-reservekopieën.** Een reservekopie via Finder of iCloud is geen leesbare Schermtijdexport. Terugzetten brengt oude rapporten ook niet terug.
- **Apps uit de App Store.** Met de Schermtijd-API's van Apple kunnen apps limieten instellen en bepaalde gebruiksgegevens in hun eigen schermen tonen. Ze krijgen echter geen ruwe gebruiksgeschiedenis die ze kunnen exporteren.

## Veelgestelde vragen

### Kan ik Schermtijd op mijn iPhone naar een CSV-bestand exporteren?

Nee. Schermtijd in iOS kan geen CSV of ander bestand exporteren. Wat op de telefoon het dichtst in de buurt komt, is de cijfers uit schermafbeeldingen in een spreadsheet overtypen.

### Hoever terug kan ik exporteren?

Alleen zover als Schermtijd nog laat zien: ongeveer vier weken. Oudere dagen zijn verwijderd en kunnen op geen enkele manier worden geëxporteerd.

### Heb ik een Mac nodig?

Alleen voor manier 2. Schermafbeeldingen en een handmatig logboek kun je volledig op je iPhone maken.

### Worden de gegevens van de iPhone van mijn kind naar mijn Mac gesynchroniseerd?

Niet betrouwbaar. Deel op alle apparaten synchroniseert apparaten met dezelfde Apple Account, terwijl een kind een eigen account gebruikt. Met Delen met gezin kun je het rapport van een kind bekijken, maar om de cijfers te bewaren zijn schermafbeeldingen van dat rapport de betrouwbare optie.

## Wat heb je aan Screen Time History?

[Screen Time History](/) is een Mac-app en gebruikt dus manier 2: als Deel op alle apparaten aanstaat, leest de app de iPhone-Schermtijd uit die naar de Mac wordt gesynchroniseerd. De app bewaart vanaf de installatie elke dag en kan de dagelijkse gebruiksduur per app voor de hele geschiedenis exporteren. Dagen die Apple vóór de installatie al had verwijderd, kan de app niet exporteren.
