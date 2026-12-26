---
title: Bildschirmzeit-Verlauf dauerhaft speichern – so geht’s
description: Apple löscht die Bildschirmzeit nach etwa vier Wochen. Sichere sie vorher als Screenshot, in einer Tabelle oder automatisch mit einer Mac-App.
question: Wie kann ich meinen Bildschirmzeit-Verlauf dauerhaft speichern?
updated: 2026-12-19
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac
schema: howto
---
**Sichere die Daten, bevor Apple sie löscht.** Apples Bildschirmzeit bewahrt nur etwa vier Wochen auf. Eine Einstellung für einen längeren Verlauf gibt es nicht. „Für immer“ heißt deshalb: Die Daten mindestens alle paar Wochen an einem anderen Ort sichern, als Screenshot, als eigene Notizen oder mit einer App, die sie automatisch speichert. Bereits gelöschte Tage lassen sich nicht mehr sichern. Je früher du anfängst, desto länger wird dein Verlauf.

## Eine wöchentliche Routine ohne zusätzliche App

1. Lege einen festen Tag fest, zum Beispiel jeden Montag, und erstelle eine wiederkehrende Erinnerung.
2. Öffne auf dem iPhone **Einstellungen > Bildschirmzeit > Durchschnitt/Tag** (bis iOS 26: **Alle App- & Website-Aktivitäten anzeigen**).
3. Tippe auf **Woche** und wische zur gerade abgeschlossenen Woche zurück.
4. Mache einen Screenshot des Diagramms mit Gesamtzeit und Tagesdurchschnitt.
5. Scrolle nach unten und sichere **Meistverwendet** ebenfalls als Screenshot. Falls sie dich interessieren, sichere auch **Aktivierungen** und **Mitteilungen**.
6. Übertrage die Gesamtzeit und den Tagesdurchschnitt in eine Tabelle oder Notiz: eine Zeile pro Woche.
7. Lege die Screenshots in einem Album namens „Bildschirmzeit“ in Fotos ab, damit du sie wiederfindest.

Auf dem Mac findest du denselben Bericht unter **Apple-Menü > Systemeinstellungen > Bildschirmzeit > App- & Websiteaktivität**. Wähle im Einblendmenü **Gerät** immer dasselbe Gerät, damit deine Aufzeichnungen vergleichbar bleiben.

Da Apple ungefähr vier Wochen aufbewahrt, ist ein verpasster Montag kein Problem. Verpasst du einen ganzen Monat, bleibt eine dauerhafte Lücke.

## Die Möglichkeiten im Vergleich

### Screenshots

Schnell gemacht und vollständig für alles, was auf dem Bildschirm zu sehen ist. Später lassen sie sich aber schlecht durchsuchen oder zusammenrechnen. Gut als Ergänzung zu eigenen Aufzeichnungen.

### Eine manuelle Tabelle

Eine Tabelle mit Datum, Wochensumme, Tagesdurchschnitt und deinen drei meistgenutzten Apps. Daraus kannst du leicht Monats- und Jahressummen sowie Diagramme erstellen. Enthalten ist allerdings nur, was du selbst einträgst. Details zu einzelnen Apps bleiben deshalb meist begrenzt.

### Die Datenbank selbst auslesen (Mac, für Fortgeschrittene)

Auf dem Mac liegen Bildschirmzeitdaten in Systemdatenbanken wie [knowledgeC.db](/knowledgec-db-screen-time/). Mit Festplattenvollzugriff für Terminal kannst du sie kopieren, mit `sqlite3` abfragen und die Ergebnisse speichern. Auch sie enthalten nur dieselben wenigen Wochen. Du musst das also regelmäßig wiederholen. Zudem ändert Apple die Speicherung zwischen macOS-Versionen ohne Ankündigung. Eine Anleitung findest du unter [Bildschirmzeitdaten auf dem Mac exportieren](/export-screen-time-data-mac/).

### Eine App, die jeden Tag speichert

Eine Mac-App mit Festplattenvollzugriff kann dieselben Bildschirmzeitdaten lesen und jeden Tag fortlaufend speichern. Damit entfällt die Erinnerung am Montag, und die Details pro App bleiben erhalten.

## Was Lücken im Verlauf verursachen kann

- **Bildschirmzeit ausschalten.** **App- & Websiteaktivität deaktivieren** löscht den Verlauf auf diesem Gerät und schaltet Berichte, Zeitplan für Bildschirmzeit und Nutzungszeiten aus (bis iOS 26: Auszeit und App-Limits). Nach dem erneuten Einschalten beginnt der Bericht leer. Auch jemand mit deinem Bildschirmzeit-Code oder der Organisator einer Familiengruppe kann die Funktion ausschalten. Sichere vorher, was du behalten möchtest.
- **Ein neues Gerät.** Auf einem neuen iPhone oder Mac beginnt die Bildschirmzeit meist bei null, auch nach einer Wiederherstellung.
- **Ein anderer Apple Account.** Abmelden oder Bildschirmzeit mit einem anderen Account verwenden kann den Bericht zurücksetzen.
- **Geräteübergreifend teilen ist aus.** Dann kann dein Mac die iPhone-Nutzung nicht sehen. Eine Sicherung auf dem Mac erfasst deshalb nur den Mac.

iCloud-Synchronisierung der Bildschirmzeit ist kein Backup. Sie teilt denselben kurzen Zeitraum zwischen Geräten und löscht ältere Tage nach demselben Zeitplan.

## Was ein Gerätebackup nicht bewahrt

Ein iCloud- oder Computerbackup deines iPhone stellt alte Berichte nicht zuverlässig wieder her, selbst wenn Limits auf ein neues Telefon übertragen werden. Time Machine kopiert Mac-Dateien. Geschützte Bildschirmzeitdatenbanken wiederherzustellen ist aber kein unterstützter Weg, alte Berichte erneut zu öffnen. Sichere die sichtbaren Wochen, bevor du ein Gerät löschst, den Account wechselst oder ein großes Update installierst, falls du damit schon Probleme hattest. Mehr dazu unter [Bildschirmzeit auf einem neuen iPhone](/screen-time-new-iphone/).

## Ein kurzes Tagebuch und ein messbares Ziel

Apple bietet keine Funktion zum Verfolgen eigener Ziele. Sichere als Ausgangspunkt zwei vollständige Wochen mit Tagesdurchschnitt, meistgenutzten Apps und Aktivierungen. Verwende dabei immer dieselbe Geräteauswahl. Setze dir ein oder zwei Ziele, zum Beispiel weniger als 45 Minuten täglich für soziale Apps, 30 Minuten unter deinem aktuellen Durchschnitt oder weniger als 60 Aktivierungen. Das sind Beispiele, keine gesundheitlichen Grenzwerte.

Kopiere diese Wochenvorlage in eine Notiz oder ein Notizbuch:

```
Week of: ____
Device(s): iPhone / Mac / All Devices
Daily average: ____   Previous week: ____
Top 3 apps and time: ____
Pickups/day: ____   First app after pickup: ____
Heaviest time of day: ____
What happened this week: ____
Best use of screen time: ____
Time I'd rather have spent differently: ____
One thing to try next week: ____
Goal met: ____
```

Halte es kurz. Wenn du eine Veränderung ausprobierst, ergänze die tägliche Gesamtzeit und ein Stichwort wie „Reise“ oder „Abgabetermin“. Schau dir monatlich vier Einträge an: Hat sich der Durchschnitt verändert? Hat sich die Zeit zwischen Apps verschoben? Hat die Veränderung geholfen? Wenn du dein Ziel meistens verfehlst, setze es niedriger an oder probiere einen anderen Weg. Ergänze vergessene Wochen nicht aus dem Gedächtnis. Lass die Lücken stehen, wenn Apple die Daten nicht mehr hat. [Bildschirmzeit-Statistiken erklärt](/screen-time-stats-explained/) hilft dir, die Zahlen einzuordnen; die 30-Tage-Challenge gibt einen Ablauf vor.

## Wenn dein Verlauf schon verschwunden ist

Öffne **Einstellungen > Bildschirmzeit > Durchschnitt/Tag** (bis iOS 26: **Alle App- & Website-Aktivitäten anzeigen**) oder auf dem Mac **Systemeinstellungen > Bildschirmzeit > App- & Websiteaktivität**. Wähle **Woche** und gehe die Zeiträume rückwärts durch.

- **Nur ältere Wochen fehlen:** Die Daten sind regulär abgelaufen. Fehlt alles vor einem bestimmten Datum, wurde die Bildschirmzeit möglicherweise an diesem Tag zurückgesetzt.
- **Heute oder diese Woche bleibt leer oder unverändert:** Dahinter kann ein Berichts- oder Synchronisierungsproblem stecken statt gelöschter Daten. Fehlt das iPhone im Menü **Gerät** auf dem Mac, deutet das auf die geräteübergreifende Freigabe hin. Prüfe **Geräteübergreifend teilen** auf allen Geräten und verwende denselben Apple Account.
- **Nach einem Update ist der Bericht leer:** Manche Nutzer berichten nach großen iOS- oder macOS-Updates davon, Apple dokumentiert es jedoch nicht. Oft füllt sich der Bericht im Laufe des nächsten Tages wieder. Wirklich gelöschte Tage bleiben verschwunden.
- **Nach einer Reise oder Zeitumstellung sind Tage verschoben:** Die Nutzung wird möglicherweise einem anderen Tag zugeordnet, statt zu fehlen. Verwende **Einstellungen > Allgemein > Datum & Uhrzeit > Automatisch einstellen**, um manuelle Änderungen der Uhrzeit zu vermeiden.

Auch der Apple Support hat keine separate Kopie gelöschter Nutzungsdaten, die er wiederherstellen könnte. Ein altes Backup ist ebenfalls kein zuverlässiger Weg, sie zurückzuholen.

## Was „für immer“ nicht einschließen kann

Tage aus der Zeit vor deiner ersten Sicherung lassen sich nicht nachträglich hinzufügen. Falls du ältere Zahlen brauchst, suche in Fotos und Nachrichten nach alten Screenshots. Was sich noch finden lässt und was nicht, erklärt [Bildschirmzeit von vor mehreren Monaten](/see-screen-time-from-months-ago/).

## Wo Screen Time History hilft

[Screen Time History](/) ist eine Mac-App für macOS 14 oder neuer. Sie liest dieselben Bildschirmzeitdaten und bewahrt jeden Tag ab der Installation auf. Bei aktiviertem Geräteübergreifend teilen ist auch dein iPhone dabei. Der Verlauf wird in deiner eigenen iCloud gesichert, und du kannst die tägliche Nutzungszeit pro App für den gesamten Zeitraum exportieren. Die App braucht Festplattenvollzugriff und kann keine Tage zurückholen, die vor ihrer Installation gelöscht wurden.

![Screen Time History zeigt alle gespeicherten Tage aus Oktober und November: 45 Tage mit insgesamt 246 Std. 3 Min.](/assets/shot-all-light.webp "Alle gespeicherten Tage in einer Ansicht: bisher 45 Tage mit Tagesdurchschnitt und Gesamtzeit.")
