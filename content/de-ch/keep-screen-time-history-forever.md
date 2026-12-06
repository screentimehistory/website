---
title: Bildschirmzeit-Verlauf langfristig sichern statt verlieren
description: Nach etwa vier Wochen löscht Apple ältere Bildschirmzeit-Daten. Sichere sie vorher als Bildschirmfoto, in einer Liste oder automatisch mit einer App.
question: Wie kann ich meine Bildschirmzeit dauerhaft aufbewahren?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Du musst die Daten sichern, bevor Apple sie entfernt.** Die Bildschirmzeit behält nur ungefähr vier Wochen; eine längere Aufbewahrung lässt sich nicht einstellen. Für einen dauerhaften Verlauf kopierst du die Werte deshalb spätestens alle paar Wochen an einen anderen Ort: als Bildschirmfoto, als Notiz oder automatisch mit einer App. Bereits gelöschte Tage lassen sich nicht zurückholen. Je eher du beginnst, desto weiter reicht dein eigener Verlauf später zurück.

## Jede Woche sichern – auch ohne zusätzliche App

1. Leg einen festen Tag fest, zum Beispiel jeden Montag, und stell eine wiederkehrende Erinnerung ein.
2. Öffne auf dem iPhone **Einstellungen > Bildschirmzeit > Durchschnitt/Tag** (bis iOS 26: **Alle App- & Website-Aktivitäten anzeigen**).
3. Tippe auf **Woche** und wische zurück zur gerade beendeten Woche.
4. Mach ein Bildschirmfoto vom Diagramm mit Summe und Tagesdurchschnitt.
5. Scroll nach unten und fotografiere **Am häufigsten verwendet** ab, und wenn sie dir wichtig sind, auch **Aktivierungen** und **Mitteilungen**.
6. Übertrag die Wochensumme und den Tagesdurchschnitt in eine Tabelle oder Notiz: eine Zeile pro Woche.
7. Verschieb die Bildschirmfotos in ein Album «Bildschirmzeit» in Fotos, damit sie nicht verloren gehen.

Auf dem Mac findest du denselben Bericht unter **Apple-Menü > Systemeinstellungen > Bildschirmzeit > App- & Websiteaktivität**. Wähle das Gerät im Einblendmenü **Gerät**, damit deine Aufzeichnungen einheitlich bleiben.

Weil Apple ungefähr vier Wochen speichert, ist ein verpasster Montag kein Problem. Verpasst du einen ganzen Monat, bleibt eine dauerhafte Lücke.

## Welche Art der Sicherung passt für dich?

### Bildschirmfotos

Schnell und vollständig für das, was auf dem Bildschirm steht, aber später schwer zu durchsuchen oder zusammenzurechnen. Gut als Absicherung zu einer Liste.

### Eine selbst geführte Liste

Eine Tabelle mit Datum, Wochensumme, Tagesdurchschnitt und deinen drei wichtigsten Apps. Lässt sich leicht nach Monat und Jahr summieren und als Diagramm darstellen. Sie enthält nur, was du eintippst, Details pro App sind also meist begrenzt.

### Die Datenbank selbst auslesen (Mac, für Fortgeschrittene)

Auf dem Mac liegen die Bildschirmzeit-Daten in Systemdatenbanken wie [knowledgeC.db](/knowledgec-db-screen-time/). Mit Festplattenvollzugriff für das Terminal kannst du sie kopieren, mit `sqlite3` abfragen und die Ergebnisse speichern. Sie enthält nur dieselben paar Wochen, du musst das also regelmässig wiederholen, und Apple ändert die Speicherung zwischen macOS-Versionen ohne Ankündigung. Die Anleitung [Bildschirmzeit als CSV exportieren](/screen-time-csv-export/) zeigt dir die einzelnen Schritte.

### Eine App, die jeden Tag speichert

Eine Mac-App mit Festplattenvollzugriff kann dieselben Bildschirmzeit-Daten lesen und jeden Tag speichern, sobald er passiert. Damit fällt das «jeden Montag dran denken» weg, und die Details pro App bleiben erhalten.

## Wodurch Lücken im Verlauf entstehen können

- **Bildschirmzeit ausschalten.** **App- & Websiteaktivität deaktivieren** löscht den Verlauf auf diesem Gerät. Sichere vorher, was du brauchst.
- **Ein neues Gerät.** Ein neues iPhone oder ein neuer Mac startet die Bildschirmzeit meist bei null, selbst nach einer Wiederherstellung.
- **Apple Account wechseln.** Abmelden oder die Bildschirmzeit unter einem anderen Account nutzen, kann den Bericht zurücksetzen.
- **Geräteübergreifend teilen aus.** Ohne diese Option sieht dein Mac die iPhone-Nutzung nicht, und jedes Sichern auf dem Mac umfasst nur den Mac.

Die iCloud-Synchronisierung der Bildschirmzeit ist kein Backup. Sie teilt dasselbe kurze Zeitfenster zwischen den Geräten und löscht alte Tage nach demselben Zeitplan.

## Was «für immer» nicht umfassen kann

Tage aus der Zeit, bevor du mit dem Sichern angefangen hast, kannst du nicht nachtragen. Brauchst du ältere Werte, such in Fotos und Nachrichten nach alten Bildschirmfotos. Was sich wiederherstellen lässt und was nicht, steht unter [Bildschirmzeit von vor Monaten](/see-screen-time-from-months-ago/).

## Was Screen Time History dabei übernimmt

[Screen Time History](/) ist eine Mac-App (macOS 14 oder neuer), die dieselben Bildschirmzeit-Daten liest und jeden Tag ab der Installation aufbewahrt, dein iPhone inklusive, wenn «Geräteübergreifend teilen» aktiviert ist. Der Verlauf wird in deinem eigenen iCloud-Speicher gesichert, und du kannst die tägliche Zeit pro App für den gesamten Zeitraum exportieren. Sie braucht Festplattenvollzugriff und kann keine Tage zurückholen, die vor der Installation gelöscht wurden.
