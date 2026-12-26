---
title: Screen Time History für Mac – Funktionen und Einrichtung
description: Screen Time History speichert deine Bildschirmzeit über Apples vier Wochen hinaus. Mit Geräteübergreifend teilen ist auch die iPhone-Nutzung dabei.
question: Gibt es eine Mac-App, die den Bildschirmzeit-Verlauf speichert?
updated: 2026-12-19
related: keep-screen-time-history-forever, screen-time-history-vs-apple-screen-time, screen-time-on-mac, screen-time-not-syncing, export-screen-time-data-mac
schema: howto
---
**Ja: Screen Time History ist eine Mac-App, die deine Bildschirmzeit täglich speichert, damit sie nicht nach Apples ungefähr vier Wochen verloren geht.** Sie liest dieselben Bildschirmzeitdaten, die dein Mac ohnehin erfasst. Wenn Geräteübergreifend teilen aktiviert ist, ist auch dein iPhone dabei. Du brauchst macOS 14 oder neuer und musst Festplattenvollzugriff erlauben. Die App bewahrt den Verlauf ab dem Tag der Installation auf. Tage, die Apple bereits gelöscht hat, kann sie nicht zurückholen.

## So richtest du die App ein

1. Lade die App von der [Downloadseite](/) und öffne die DMG-Datei.
2. Ziehe **Screen Time History** in den Ordner **Programme** und öffne die App von dort.
3. Öffne **Apple-Menü** > **Systemeinstellungen** > **Datenschutz & Sicherheit** > **Festplattenvollzugriff**.
4. Aktiviere den Schalter neben **Screen Time History**. Falls die App nicht aufgeführt ist, klicke auf Hinzufügen (+) und wähle sie aus dem Ordner Programme aus. Öffne die App erneut, falls sie dich dazu auffordert.
5. Öffne auf dem iPhone **Einstellungen** > **Bildschirmzeit** > **Bildschirmzeit verwalten** und aktiviere **Geräteübergreifend teilen** (bis iOS 26 findest du die Option direkt unter **Einstellungen** > **Bildschirmzeit**).
6. Öffne auf dem Mac **Systemeinstellungen** > **Bildschirmzeit** und aktiviere dort ebenfalls **Geräteübergreifend teilen**. Beide Geräte müssen denselben Apple Account verwenden.

Die App ist von Apple notarisiert und aktualisiert sich selbst. Falls deine iPhone-Daten nicht sofort erscheinen, gib iCloud etwas Zeit zur Synchronisierung. Weitere Hilfe findest du unter [Geräteübergreifend teilen funktioniert nicht](/screen-time-not-syncing/).

## Was die App anzeigt

- **Gesamtzeiten und Tagesdurchschnitte** für beliebige Tage, Wochen, Monate oder Jahre, jeweils mit der Veränderung gegenüber dem vorherigen Zeitraum.
- **Kategorien** und **meistgenutzte Apps** pro Tag oder Zeitraum.
- **Eine Heatmap nach Tageszeit**, mit Gesamtzeiten für Nacht, Vormittag, Nachmittag und Abend.
- **Aktivierungen** und die **erste App, die nach jeder Aktivierung verwendet wurde**.
- **iPhone und Mac nebeneinander**, damit du siehst, von welchem Gerät die Nutzungszeit stammt.
- **Export** der täglichen Nutzungszeit pro App für deinen gesamten gespeicherten Verlauf.

## Warum Festplattenvollzugriff nötig ist

macOS speichert die Bildschirmzeit in geschützten Systemdatenbanken. Festplattenvollzugriff ist der einzige Weg, auf dem macOS einer App das Lesen dieser Daten erlaubt. Die App nutzt diesen Zugriff, um Bildschirmzeitdaten zu lesen. Ein Konto brauchst du dafür nicht.

## Datenschutz

Es gibt kein Konto und keine Nutzungsanalyse. Dein gespeicherter Verlauf wird im Ordner der App in deiner eigenen iCloud gesichert. An den Entwickler wird nichts gesendet.

## Die Grenzen der App

- **Der Verlauf beginnt am Tag der Installation.** Tage, die Apple vorher gelöscht hat, kann weder diese App noch jemand anderes wiederherstellen. Je früher du sie installierst, desto mehr bleibt erhalten.
- **Ein Mac ist erforderlich.** Die App läuft auf einem Mac mit macOS 14 oder neuer.
- **iPhone-Daten hängen von Apples Synchronisierung ab.** Nur wenn Geräteübergreifend teilen auf beiden Geräten aktiviert ist und beide denselben Apple Account verwenden, wird auch die iPhone-Nutzung erfasst. Andernfalls enthält der Verlauf nur die Mac-Nutzung. Verzögerungen bei Apple verzögern auch die Anzeige der iPhone-Daten in der App.
- **Sie zeigt, was Apple erfasst.** Wenn Bildschirmzeit etwas falsch zählt, zeigt die App dieselbe Zahl. Mehr dazu unter [warum Bildschirmzeit falsch sein kann](/screen-time-not-adding-up/).
- **Sie blockiert keine Apps.** Es gibt weder Nutzungszeiten noch einen Zeitplan für Bildschirmzeit (bis iOS 26: Auszeit und App-Limits) und keine Kindersicherung. Nutze dafür weiterhin Apples Bildschirmzeit. Diese App läuft ergänzend dazu. Einen direkten Vergleich findest du unter [Screen Time History und Apples Bildschirmzeit](/screen-time-history-vs-apple-screen-time/).

## Welcher Tracker zu deinem Bedarf passt

| Was du brauchst | Was dazu passt |
|---|---|
| Aktuelle App-Nutzung und Limits | Apples integrierte Bildschirmzeit |
| Projekte, Kunden oder abrechenbare Stunden | Ein Zeiterfassungstool für die Arbeit am Computer |
| Strengere Sperren | Eine App zum Blockieren |
| Monate und Jahre von Apples Bildschirmzeit | Screen Time History |

Zeiterfassungstools können aktive Fenster protokollieren und Leerlauf erkennen. Ihre Gesamtzeiten können deshalb von Apples Bildschirmnutzungszeit abweichen. Screen Time History erfasst keine Fenstertitel. Für ein manuelles Archiv kannst du den Wochenbericht als Screenshot sichern oder die Summen abschreiben, bevor Apple sie löscht. Siehe [Bildschirmzeitdaten auf dem Mac exportieren](/export-screen-time-data-mac/).

Prüfe vor der Installation eines Trackers, ob und wie er das iPhone erfasst, wo er die Daten speichert, warum er Berechtigungen braucht und ob du Daten exportieren kannst. Zwei Sperr-Apps für dieselben Apps können gleichzeitig Zugriffsabfragen auslösen. Eine App, die nur den Verlauf liest, kann neben Apples Limits laufen, ohne sie zu verändern.
