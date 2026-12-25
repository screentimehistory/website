---
title: Bildschirmzeit am Mac exportieren: drei Möglichkeiten
description: Der Mac bietet keinen Bildschirmzeit-Export. Du kannst Werte von Hand sichern, die Datenbank mit sqlite3 auslesen oder eine passende App verwenden.
question: Wie kann ich meine Bildschirmzeit am Mac exportieren?
updated: 2026-12-01
related: 
faq: true
---
**Die Bildschirmzeit in den Systemeinstellungen hat keine Exportfunktion.** Auch Teilen oder Sichern ist dort nicht vorgesehen. Du kannst die Werte aus dem Bericht von Hand übernehmen, die Systemdatenbank im Terminal auslesen oder eine App dafür verwenden. Alle drei Möglichkeiten erfassen nur die Daten, die Apple noch aufbewahrt: ungefähr die letzten vier Wochen.

## Möglichkeit 1: Werte aus dem Bericht übernehmen

1. Wähle **Apple-Menü > Systemeinstellungen** und klicke in der Seitenleiste auf **Bildschirmzeit**.
2. Klicke auf **App- & Websiteaktivität**.
3. Wähle im Einblendmenü **Gerät** ein Gerät oder **Alle Geräte**.
4. Wechsle mit dem Einblendmenü **Datum** zwischen Tag und Woche und geh mit den Pfeiltasten zurück.
5. Lass dir mit dem Einblendmenü **Anzeigen** unter dem Diagramm Apps oder Kategorien auflisten.
6. Mach ein Bildschirmfoto (**Umschalt-Befehl-4**, dann über das Fenster ziehen) oder tippe die Zahlen in eine Tabelle.

Die Bereiche **Mitteilungen** und **Aktivierungen** in der Bildschirmzeit kannst du genauso übernehmen. Apples Seite [App- und Website-Aktivität in der Bildschirmzeit auf dem Mac anzeigen](https://support.apple.com/guide/mac-help/view-app-website-activity-settings-screen-mchle37ec855/mac) erklärt jedes Bedienelement.

Für ein paar Wochensummen reicht das. Für Werte pro App über viele Tage wird es mühsam.

## Möglichkeit 2: Datenbank im Terminal auslesen (für Fortgeschrittene)

macOS protokolliert die App-Nutzung in Systemdatenbanken, am bekanntesten `knowledgeC.db` unter `~/Library/Application Support/Knowledge/knowledgeC.db`. Das ist eine SQLite-Datei, und macOS bringt das Kommandozeilenwerkzeug `sqlite3` mit, du kannst sie also abfragen und das Ergebnis speichern.

Der Ablauf im Überblick:

- Gib dem Terminal Festplattenvollzugriff unter **Systemeinstellungen > Datenschutz & Sicherheit > Festplattenvollzugriff**. Ohne ihn verweigert macOS dem Terminal das Lesen der Datei.
- Kopiere die Datenbank (und die Dateien daneben, deren Namen auf `-wal` und `-shm` enden) in einen eigenen Ordner. Arbeite nur mit der Kopie.
- Führe eine Abfrage aus, die die Nutzung pro App und Tag summiert, und rechne die Zeitstempel um. Sie zählen Sekunden ab dem 1. Januar 2001.

Die vollständigen Befehle mit Beispielabfrage findest du unter [Bildschirmzeit als CSV exportieren](/screen-time-csv-export/). Was die Tabellen bedeuten, steht unter [knowledgeC.db und Bildschirmzeit](/knowledgec-db-screen-time/).

Beachte vor dem Start die Grenzen dieser Methode. Apple dokumentiert diese Datenbanken nicht. Seit macOS 13 landen ausserdem viele Nutzungsdaten in einem neueren Speicher namens Biome (unter `~/Library/Biome`), daher enthält `knowledgeC.db` vielleicht nicht alles, was der Bildschirmzeit-Bericht zeigt, und deine Summen stimmen womöglich nicht genau mit denen von Apple überein. Das Format kann sich mit jedem macOS-Update ändern, und die Einträge decken dasselbe kurze Zeitfenster ab wie der Bericht.

## Möglichkeit 3: eine App zum Auslesen verwenden

Eine App mit Festplattenvollzugriff kann das Auslesen für dich übernehmen, jeden Tag speichern und später exportieren. Festplattenvollzugriff ist nötig, weil macOS nur so überhaupt einer App erlaubt, Bildschirmzeit-Daten zu lesen.

## Auch die iPhone-Nutzung exportieren

Der Mac hat die Nutzung deines iPhone nur, wenn **Geräteübergreifend teilen** auf dem iPhone (**Einstellungen > Bildschirmzeit**) und auf dem Mac (**Systemeinstellungen > Bildschirmzeit**) aktiviert ist, mit demselben Apple Account. Dann erscheint das iPhone im Einblendmenü **Gerät**, und seine Nutzung ist auf dem Mac verfügbar. Siehe [Export vom iPhone](/export-screen-time-data-iphone/).

## Häufige Fragen

### Ist es sicher, dem Terminal Festplattenvollzugriff zu geben?

Damit kann alles, was du im Terminal ausführst, geschützte Dateien lesen. Erteil ihn also nur, solange du ihn brauchst, und schalte ihn danach unter **Datenschutz & Sicherheit > Festplattenvollzugriff** wieder aus. Eine Kopie der Datenbank abzufragen, verändert deine Bildschirmzeit-Daten nicht.

### Warum kann ich ältere Daten nicht exportieren?

Weil es sie nicht mehr gibt. Apple entfernt Bildschirmzeit-Daten nach etwa vier Wochen, aus dem Bericht und aus den zugrunde liegenden Einträgen.

### Kann ich die Bildschirmzeit nur für eine App exportieren?

Ja, beim Datenbank-Weg filterst du die Abfrage nach der Bundle-ID der App. In den Systemeinstellungen wählst du die App im Einblendmenü **Anzeigen** aus und übernimmst ihre Werte.

## Was Screen Time History dabei übernimmt

[Screen Time History](/) ist eine Mac-App für macOS 14 oder neuer, die Bildschirmzeit-Daten mit Festplattenvollzugriff liest, jeden Tag ab der Installation aufbewahrt (das iPhone inklusive, wenn «Geräteübergreifend teilen» aktiviert ist) und die tägliche Zeit pro App für den gesamten Verlauf exportiert. Tage, die Apple vor der Installation gelöscht hat, kann sie nicht exportieren.
