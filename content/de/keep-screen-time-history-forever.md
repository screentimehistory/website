---
title: Bildschirmzeit-Verlauf dauerhaft speichern: So geht's
description: Die Bildschirmzeit löscht Tage nach etwa vier Wochen. Um sie dauerhaft zu behalten, sicherst du jede Woche vorher: per Bildschirmfoto, Liste oder einer App.
question: Wie speichere ich meinen Bildschirmzeit-Verlauf für immer?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Sichere sie, bevor Apple sie löscht.** Die Bildschirmzeit von Apple speichert nur etwa vier Wochen, und keine Einstellung bringt sie dazu, mehr zu behalten. „Für immer“ heißt also, die Daten mindestens alle paar Wochen woanders hin zu kopieren: per Bildschirmfoto, per Notiz oder mit einer App, die sie automatisch speichert. Tage, die schon weg sind, kann nichts mehr retten. Je früher du anfängst, desto länger wird dein Verlauf.

## Eine Wochenroutine, die ohne App funktioniert

1. Leg einen festen Tag fest, zum Beispiel jeden Montag, und stell eine wiederkehrende Erinnerung ein.
2. Öffne auf dem iPhone **Einstellungen > Bildschirmzeit > Durchschnitt/Tag** (bis iOS 26: **Alle App- & Website-Aktivitäten anzeigen**).
3. Tippe auf **Woche** und wische zurück zur gerade beendeten Woche.
4. Mach ein Bildschirmfoto vom Diagramm mit Summe und Tagesdurchschnitt.
5. Scroll nach unten und fotografiere **Am häufigsten verwendet** ab, und wenn sie dir wichtig sind, auch **Aktivierungen** und **Mitteilungen**.
6. Übertrag die Wochensumme und den Tagesdurchschnitt in eine Tabelle oder Notiz: eine Zeile pro Woche.
7. Verschieb die Bildschirmfotos in ein Album „Bildschirmzeit“ in Fotos, damit sie nicht verloren gehen.

Auf dem Mac findest du denselben Bericht unter **Apple-Menü > Systemeinstellungen > Bildschirmzeit > App- & Website-Aktivität**. Wähle das Gerät im Einblendmenü **Gerät**, damit deine Aufzeichnungen einheitlich bleiben.

Weil Apple ungefähr vier Wochen speichert, ist ein verpasster Montag kein Problem. Verpasst du einen ganzen Monat, bleibt eine dauerhafte Lücke.

## Deine Möglichkeiten im Vergleich

### Bildschirmfotos

Schnell und vollständig für das, was auf dem Bildschirm steht, aber später schwer zu durchsuchen oder zusammenzurechnen. Gut als Absicherung zu einer Liste.

### Eine eigene Liste

Eine Tabelle mit Datum, Wochensumme, Tagesdurchschnitt und deinen drei wichtigsten Apps. Lässt sich leicht nach Monat und Jahr summieren und als Diagramm darstellen. Sie enthält nur, was du eintippst, Details pro App sind also meist begrenzt.

### Die Datenbank selbst auslesen (Mac, für Fortgeschrittene)

Auf dem Mac liegen die Bildschirmzeit-Daten in Systemdatenbanken wie [knowledgeC.db](/knowledgec-db-screen-time/). Mit Festplattenvollzugriff für das Terminal kannst du sie kopieren, mit `sqlite3` abfragen und die Ergebnisse speichern. Sie enthält nur dieselben paar Wochen, du musst das also regelmäßig wiederholen, und Apple ändert die Speicherung zwischen macOS-Versionen ohne Ankündigung. [Bildschirmzeit als CSV exportieren](/screen-time-csv-export/) führt dich durch.

### Eine App, die jeden Tag speichert

Eine Mac-App mit Festplattenvollzugriff kann dieselben Bildschirmzeit-Daten lesen und jeden Tag speichern, sobald er passiert. Damit fällt das „jeden Montag dran denken“ weg, und die Details pro App bleiben erhalten.

## Was deinen Verlauf zerstören kann

- **Bildschirmzeit ausschalten.** **App- & Websiteaktivität deaktivieren** löscht den Verlauf auf diesem Gerät. Sichere vorher, was du brauchst.
- **Ein neues Gerät.** Ein neues iPhone oder ein neuer Mac startet die Bildschirmzeit meist bei null, selbst nach einer Wiederherstellung.
- **Apple Account wechseln.** Abmelden oder die Bildschirmzeit unter einem anderen Account nutzen, kann den Bericht zurücksetzen.
- **Geräteübergreifend teilen aus.** Ohne diese Option sieht dein Mac die iPhone-Nutzung nicht, und jedes Sichern auf dem Mac umfasst nur den Mac.

Die iCloud-Synchronisierung der Bildschirmzeit ist kein Backup. Sie teilt dasselbe kurze Zeitfenster zwischen den Geräten und löscht alte Tage nach demselben Zeitplan.

## Was „für immer“ nicht umfassen kann

Tage aus der Zeit, bevor du mit dem Sichern angefangen hast, kannst du nicht nachtragen. Brauchst du ältere Werte, such in Fotos und Nachrichten nach alten Bildschirmfotos. Was sich wiederherstellen lässt und was nicht, steht unter [Bildschirmzeit von vor Monaten](/see-screen-time-from-months-ago/).

## Wo Screen Time History hilft

[Screen Time History](/) ist eine Mac-App (macOS 14 oder neuer), die dieselben Bildschirmzeit-Daten liest und jeden Tag ab der Installation aufbewahrt, dein iPhone inklusive, wenn „Geräteübergreifend teilen“ aktiviert ist. Der Verlauf wird in deinem eigenen iCloud gesichert, und du kannst die tägliche Zeit pro App für den gesamten Zeitraum exportieren. Sie braucht Festplattenvollzugriff und kann keine Tage zurückholen, die vor der Installation gelöscht wurden.
