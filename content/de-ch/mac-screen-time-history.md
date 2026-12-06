---
title: Frühere Bildschirmzeit auf dem Mac anschauen
description: Den Bildschirmzeit-Verlauf am Mac findest du in den Systemeinstellungen. Über die Datumsauswahl gehst du zurück, allerdings nur etwa vier Wochen.
question: Wo kann ich auf dem Mac frühere Bildschirmzeit anschauen?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Öffne Systemeinstellungen > Bildschirmzeit > App- & Websiteaktivität und wähle ein früheres Datum.** Mit den Pfeilen oder dem Einblendmenü für das Datum kannst du einzelne Tage und ganze Wochen anschauen – nur für den Mac oder für alle deine Geräte. Nach ungefähr vier Wochen löscht macOS ältere Tage. Weder eine Einstellung noch ein Export oder eine iCloud-Kopie innerhalb von Apples Bildschirmzeit bewahrt sie länger auf.

## So rufst du frühere Tage und Wochen auf

1. Wähle **Apple-Menü** > **Systemeinstellungen** und klicke in der Seitenleiste auf **Bildschirmzeit**.
2. Klicke auf **App- & Websiteaktivität**.
3. Wähle im Einblendmenü **Gerät** diesen Mac, dein iPhone oder **Alle Geräte**.
4. Gehe mit dem **Links- und Rechtspfeil** tageweise vor oder zurück. Oder öffne das **Einblendmenü «Datum»** und wähle eine Woche, etwa **Letzte Woche**.
5. Wechsle unter dem Diagramm im Einblendmenü **Anzeigen** zwischen Apps und Kategorien. Klicke auf eine App, um ihre Nutzungszeit für den Zeitraum zu sehen.
6. Klicke auf **Heute**, um zum aktuellen Tag zurückzukehren.

Für den Verlauf der Aktivierungen und Mitteilungen gehst du zur Übersicht der Bildschirmzeit zurück und öffnest **Aktivierungen** oder **Mitteilungen**. Dort gibt es eine ähnliche Datumsauswahl.

Fehlt dein iPhone im Einblendmenü **Gerät**, aktiviere auf dem iPhone und auf dem Mac **Geräteübergreifend teilen**. Die Einrichtung erklärt [Bildschirmzeit auf dem Mac](/screen-time-on-mac/).

## Wie weit der Verlauf zurückreicht – und warum

Apple nennt keine feste Dauer, aber der Mac-Bericht bewahrt ungefähr dieselben vier Wochen wie das iPhone auf. Sobald ein Tag zu alt ist, verschwindet er aus den Systemeinstellungen und aus der zugrunde liegenden Datenbank. Eine Monats- oder Jahresansicht gibt es nicht. Fragen wie «Wie viel habe ich meinen Mac im März benutzt?» lassen sich mit Apples Bericht allein deshalb nicht beantworten. Mehr dazu: [Wie weit reicht die Bildschirmzeit zurück?](/see-screen-time-from-months-ago/)

## Wo macOS den Verlauf ablegt

Bildschirmzeit-Daten liegen auf dem Mac in Systemdatenbanken, nicht in einer Datei, die du einfach öffnen kannst. Lange war die wichtigste davon `knowledgeC.db` unter `~/Library/Application Support/Knowledge/`. Darin steht die App-Nutzung in der Tabelle `ZOBJECT` unter Stream-Namen wie `/app/usage`. Seit macOS 13 zeichnet Apple viele dieser Daten auch in Biome (`~/Library/Biome`) auf. Die Formate sind undokumentiert und ändern sich zwischen den Versionen.

Um diese Dateien zu lesen, musst du Terminal oder einem anderen Werkzeug Festplattenvollzugriff erteilen. Wenn du es versuchst, kopiere die Datei zuerst und frage nur die Kopie ab. Die Einträge umfassen denselben kurzen Zeitraum, du findest dadurch also keinen älteren Verlauf. Siehe [knowledgeC.db und Bildschirmzeit](/knowledgec-db-screen-time/).

## Häufige Fragen

### Kann ich den Bildschirmzeit-Verlauf vom Mac exportieren?

Nicht aus den Systemeinstellungen; dort gibt es keine Exportfunktion. Möglich sind Screenshots, das manuelle Abschreiben der Zahlen, eigene Datenbankabfragen oder eine App, die die Daten ausliest. Siehe [Bildschirmzeit-Daten auf dem Mac exportieren](/export-screen-time-data-mac/).

### Warum zeigt mein Mac weniger Tage als mein iPhone?

Jedes Gerät bewahrt seinen eigenen Zeitraum auf, beginnend mit dem Einschalten der Bildschirmzeit auf diesem Gerät. Wurden Bildschirmzeit oder «Geräteübergreifend teilen» auf dem Mac erst kürzlich aktiviert, wurde der Mac zurückgesetzt oder mit einem anderen Apple Account angemeldet, hat er weniger anzuzeigen.

### Bewahrt ein Time-Machine-Backup alte Bildschirmzeit-Daten auf?

Ein Time-Machine-Backup kann Kopien dieser Systemdatenbanken enthalten. Apple bietet aber keine Möglichkeit, daraus den Bildschirmzeit-Verlauf wiederherzustellen. Systemdatenbanken von Hand auszutauschen kann Probleme verursachen. Als verlässliches Archiv eignet sich ein solches Backup deshalb nicht.

## Was Screen Time History dabei übernimmt

[Screen Time History](/) ist eine Mac-App, die diese Daten mit deiner Erlaubnis (Festplattenvollzugriff) ausliest und jeden Tag ab der Installation aufbewahrt. So bekommst du Monats- und Jahresansichten, Tagesdurchschnitte, Nutzungszeiten pro App und einen Export deines gesamten gespeicherten Verlaufs. Bei aktiviertem «Geräteübergreifend teilen» ist dein iPhone dabei. Tage, die macOS vor der Installation gelöscht hat, kann die App nicht wiederherstellen.
