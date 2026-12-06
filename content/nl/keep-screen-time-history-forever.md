---
title: Je Schermtijdgeschiedenis voor altijd bewaren
description: Schermtijd verwijdert dagen na ongeveer vier weken. Bewaar elke week op tijd met een schermafbeelding, een logboek of een app die alles dagelijks opslaat.
question: Hoe bewaar ik mijn Schermtijdgeschiedenis voor altijd?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Sla je gegevens op voordat Apple ze verwijdert.** Schermtijd van Apple bewaart maar ongeveer vier weken en er is geen instelling om dat te verlengen. 'Voor altijd' bewaren betekent dus dat je de gegevens minstens eens in de paar weken ergens anders opslaat: als schermafbeelding, door ze te noteren of met een app die dat automatisch doet. Dagen die al weg zijn, kun je niet meer bewaren. Hoe eerder je begint, hoe langer je geschiedenis wordt.

## Een wekelijkse routine zonder extra app

1. Kies een vaste dag, bijvoorbeeld elke maandag, en stel een herhalende herinnering in.
2. Open op je iPhone **Instellingen > Schermtijd > Gemiddelde per dag** (in iOS 26 en ouder: **Bekijk alle app- en websiteactiviteit**).
3. Tik op **Week** en veeg terug naar de net afgelopen week.
4. Maak een schermafbeelding van de grafiek met het totaal en het daggemiddelde.
5. Scrol omlaag en maak een schermafbeelding van **Meest gebruikt** en, als je die belangrijk vindt, van **Activeringen** en **Meldingen**.
6. Neem het weektotaal en het daggemiddelde over in een spreadsheet of notitie: één rij per week.
7. Zet de schermafbeeldingen in een Foto's-album met de naam 'Schermtijd', zodat je ze terug kunt vinden.

Op een Mac staat hetzelfde rapport onder **Apple-menu > Systeeminstellingen > Schermtijd > App- en websiteactiviteit**. Kies het apparaat in het venstermenu **Apparaat**, zodat je steeds hetzelfde bijhoudt.

Omdat Apple ongeveer vier weken bewaart, is één maandag overslaan niet erg. Een hele maand overslaan laat een blijvend gat achter.

## Je mogelijkheden op een rij

### Schermafbeeldingen

Snel en volledig voor wat er op het scherm staat, maar later lastig te doorzoeken of op te tellen. Handig als aanvulling op een logboek.

### Een handmatig logboek

Een spreadsheet met de datum, het weektotaal, het daggemiddelde en je drie meestgebruikte apps. Je kunt de cijfers makkelijk per maand en jaar optellen en in grafieken zetten. Het bevat alleen wat je invoert, dus de details per app zijn meestal beperkt.

### Zelf de database uitlezen (Mac, voor gevorderden)

Op een Mac staan Schermtijdgegevens in systeemdatabases zoals [knowledgeC.db](/knowledgec-db-screen-time/). Met Volledige schijftoegang voor Terminal kun je die kopiëren, bevragen met `sqlite3` en de resultaten opslaan. De database bevat alleen dezelfde paar weken, dus je moet dit regelmatig herhalen. Bovendien wijzigt Apple de opslag tussen macOS-versies zonder aankondiging. [Schermtijd exporteren als CSV](/screen-time-csv-export/) legt de stappen uit.

### Een app die elke dag opslaat

Een Mac-app met Volledige schijftoegang kan dezelfde Schermtijdgegevens lezen en elke dag direct opslaan. Zo hoef je er niet elke maandag aan te denken en blijven de details per app bewaard.

## Waardoor kunnen er gaten in je geschiedenis ontstaan?

- **Schermtijd uitzetten.** **Schakel 'App- en websiteactiviteit' uit** wist de geschiedenis op dat apparaat. Sla eerst op wat je nodig hebt.
- **Een nieuw apparaat.** Een nieuwe iPhone of Mac begint meestal met een lege Schermtijdgeschiedenis, ook na het terugzetten van een reservekopie.
- **Een andere Apple Account.** Uitloggen of Schermtijd met een ander account gebruiken, kan het rapport resetten.
- **Deel op alle apparaten staat uit.** Zonder die optie kan je Mac het iPhone-gebruik niet zien. Alles wat je via de Mac bewaart, gaat dan alleen over de Mac.

Schermtijd synchroniseren via iCloud is geen reservekopie. Het deelt dezelfde recente periode tussen apparaten en verwijdert oude dagen volgens hetzelfde schema.

## Wat kun je niet 'voor altijd' bewaren?

Je kunt geen dagen toevoegen van voordat je begon met opslaan. Heb je oudere cijfers nodig? Zoek dan in Foto's en Berichten naar oude schermafbeeldingen. Zie [schermtijd van maanden geleden](/see-screen-time-from-months-ago/) voor wat wel en niet terug te halen is.

## Wat heb je aan Screen Time History?

[Screen Time History](/) is een Mac-app (macOS 14 of nieuwer) die dezelfde Schermtijdgegevens uitleest en vanaf de installatie elke dag bewaart, ook van je iPhone als Deel op alle apparaten aanstaat. Van de geschiedenis wordt een reservekopie gemaakt in je eigen iCloud. Je kunt de dagelijkse gebruiksduur per app voor de hele periode exporteren. De app heeft Volledige schijftoegang nodig en kan dagen die vóór de installatie zijn verwijderd niet terughalen.
