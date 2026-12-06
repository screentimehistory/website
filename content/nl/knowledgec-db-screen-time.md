---
title: knowledgeC.db en Schermtijd op de Mac uitgelegd
description: knowledgeC.db is een SQLite-database waarin macOS appgebruik vastlegt. Lees waar het bestand staat, hoe je het veilig uitleest en waarom het maar weken bevat.
question: Wat is knowledgeC.db en hoe lees ik er Schermtijdgegevens uit?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db is een SQLite-database waarin macOS activiteit vastlegt, zoals welke app wanneer werd gebruikt.** De gebruikersversie staat op `~/Library/Application Support/Knowledge/knowledgeC.db` en is een van de bronnen achter Schermtijd. Je kunt het bestand met het ingebouwde programma `sqlite3` lezen zodra Terminal Volledige schijftoegang heeft. Werk bij voorkeur met een kopie. De database is niet gedocumenteerd en bevat ongeveer dezelfde vier weken als het Schermtijdrapport. In recente macOS-versies is bovendien veel gebruiksdata verhuisd naar een nieuwere opslag: Biome.

## Waar staat het bestand en wat zit erin?

Het bestand staat in de bibliotheekmap van je gebruiker, naast bijbehorende bestanden die eindigen op `-wal` en `-shm`. Die bevatten recente schrijfacties. De belangrijkste tabel is `ZOBJECT`. Elke rij is een gebeurtenis met een begin- en eindtijd en een 'stream'-naam die het type gebeurtenis aangeeft. Voor Schermtijd zijn deze relevant:

- `/app/usage`: welke app op de voorgrond stond. `ZVALUESTRING` bevat de bundle-ID, bijvoorbeeld `com.apple.Safari`.
- `/app/webUsage`: gebruikstijd van websites, vastgelegd voor browsers.

`ZSTARTDATE` en `ZENDDATE` gebruiken Mac absolute time: seconden sinds 1 januari 2001. Tel er 978307200 bij op om Unix-tijd te krijgen. De kolom `ZSOURCE` verwijst naar de tabel `ZSOURCE`, die een apparaat-ID bevat. Daarmee kun je rijen die van andere apparaten zijn gesynchroniseerd van elkaar onderscheiden.

Er is ook een systeembrede versie onder `/private/var/db/CoreDuet/Knowledge/`, die strenger beveiligd is. Voor je eigen gebruik moet je de versie in je bibliotheekmap hebben.

## Zo lees je de database veilig uit

1. Open **Apple-menu > Systeeminstellingen > Privacy en beveiliging > Volledige schijftoegang** en zet de toegang aan voor **Terminal**. Sluit Terminal af en open het opnieuw.
2. Kopieer de database en de bijbehorende bestanden naar een eigen map: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Open de kopie: `sqlite3 ~/kc/knowledgeC.db`
4. Vraag op welke streams je Mac vastlegt: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Controleer het datumbereik: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Typ `.quit` als je klaar bent en zet Volledige schijftoegang voor Terminal uit als je die niet meer nodig hebt.

Waarom eerst kopiëren? Het systeem gebruikt het oorspronkelijke bestand. Een kopie lezen kan dat niet verstoren en voorkomt dat je per ongeluk iets wijzigt. Kopieer ook het `-wal`-bestand, anders kunnen de recentste records ontbreken.

Voor een kant-en-klare query die gegevens per app per dag naar een spreadsheetbestand schrijft, zie [Schermtijd exporteren als CSV](/screen-time-csv-export/).

## Beperkingen om rekening mee te houden

- **Dezelfde korte periode.** Records worden volgens ongeveer hetzelfde schema als Schermtijd verwijderd: na zo'n vier weken. De database is geen verborgen langetermijnarchief en verwijderde dagen kun je er niet uit terughalen.
- **Biome.** Sinds macOS 13 en iOS 16 legt Apple veel gebruiksdata vast in Biome, onder `~/Library/Biome`, in een niet-gedocumenteerd formaat. Afhankelijk van je versie bevat `knowledgeC.db` mogelijk minder dan het Schermtijdrapport of zijn sommige streams leeg.
- **Niet gedocumenteerd en veranderlijk.** Apple kan tabel- en streamnamen bij elke update wijzigen. Een query die vandaag werkt, kan na een update niets meer opleveren.
- **Totalen komen niet altijd overeen.** Schermtijd past eigen regels toe op overlappende en heel korte sessies. Daardoor kunnen je sommen afwijken van het Apple-rapport.
- **iPhone-gegevens.** iPhone-gebruik bereikt de Mac alleen als Deel op alle apparaten aanstaat. Waar het wordt opgeslagen, hangt af van de macOS-versie.

## Veelgestelde vragen

### Kan ik knowledgeC.db openen zonder Volledige schijftoegang?

Nee. macOS beveiligt de map Knowledge, waardoor Terminal (of elke andere app) de melding 'Operation not permitted' krijgt totdat Volledige schijftoegang is verleend. Dat is de enige manier waarop macOS toestaat Schermtijdgegevens te lezen.

### Bevat knowledgeC.db oudere Schermtijdgegevens dan Systeeminstellingen?

In de praktijk niet. De database wordt volgens ongeveer hetzelfde schema opgeschoond, dus je ziet meestal een paar weken, geen maanden.

### Staat er ook een knowledgeC.db op de iPhone?

iOS heeft vergelijkbare databases, maar op een gewone iPhone zijn die niet toegankelijk. Apps en gebruikers kunnen ze niet openen. Daarom is de Mac de praktische plek om deze gegevens uit te lezen.

### Kan ik het bestand verwijderen of aanpassen?

Doe dat niet. Systeemdatabases aanpassen kan Schermtijd of andere functies verstoren en levert niets op. Werk alleen met kopieën.

## Wat heb je aan Screen Time History?

[Screen Time History](/) is een Mac-app die Schermtijdgegevens uitleest met Volledige schijftoegang. Je hoeft dus niet zelf query's te schrijven of wijzigingen in het formaat bij te houden. De app bewaart vanaf de installatie elke dag, ook van je iPhone als Deel op alle apparaten aanstaat, en kan dagen die het systeem al heeft verwijderd niet terughalen.
