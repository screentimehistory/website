---
title: Screen Time History auf dem Mac einrichten und nutzen
description: Screen Time History sichert deine Bildschirmzeit über vier Wochen hinaus, via Synchronisierung auch fürs iPhone. Die Mac-App ist rasch eingerichtet.
question: Gibt es eine Mac-App, die meinen Bildschirmzeit-Verlauf langfristig sichert?
updated: 2026-12-01
related: keep-screen-time-history-forever, screen-time-history-vs-apple-screen-time, mac-screen-time-history, share-across-devices-not-working, export-screen-time-data-mac
schema: howto
faq: true
---
**Ja, Screen Time History speichert auf dem Mac jeden Tag deiner Bildschirmzeit.** So bleiben die Werte erhalten, wenn sie nach ungefähr vier Wochen aus Apples Bericht verschwinden. Die App liest die Daten, die dein Mac bereits aufzeichnet. Mit «Geräteübergreifend teilen» kommt die iPhone-Nutzung dazu. Du brauchst macOS 14 oder neuer sowie Festplattenvollzugriff. Der Verlauf beginnt mit der Installation; zuvor von Apple gelöschte Tage kann die App nicht wiederherstellen.

## So richtest du die App ein

1. Lade die App von der [Downloadseite](/) und öffne die DMG-Datei.
2. Ziehe **Screen Time History** in deinen Ordner **Programme** und öffne die App von dort.
3. Öffne **Apple-Menü** > **Systemeinstellungen** > **Datenschutz & Sicherheit** > **Festplattenvollzugriff**.
4. Aktiviere den Schalter neben **Screen Time History**. Fehlt die App, klicke auf die Schaltfläche zum Hinzufügen (+) und wähle sie im Ordner «Programme» aus. Öffne die App erneut, falls sie dich dazu auffordert.
5. Öffne auf dem iPhone **Einstellungen** > **Bildschirmzeit** > **Bildschirmzeit verwalten** und aktiviere **Geräteübergreifend teilen** (bis iOS 26 direkt unter **Einstellungen** > **Bildschirmzeit**).
6. Öffne auf dem Mac **Systemeinstellungen** > **Bildschirmzeit** und aktiviere ebenfalls **Geräteübergreifend teilen**. Beide Geräte müssen denselben Apple Account verwenden.

Die App ist von Apple notarisiert und aktualisiert sich selbst. Erscheinen die iPhone-Daten nicht sofort, gib iCloud Zeit zum Synchronisieren oder lies [Geräteübergreifend teilen funktioniert nicht](/share-across-devices-not-working/).

## Welche Auswertungen du bekommst

- **Summen und Tagesdurchschnitte** für jeden Tag, jede Woche, jeden Monat oder jedes Jahr, mit der Veränderung zum vorherigen Zeitraum.
- **Kategorien** und **meistgenutzte Apps** pro Tag oder Zeitraum.
- **Eine Heatmap nach Tageszeit**, mit Summen für Nacht, Morgen, Nachmittag und Abend.
- **Aktivierungen** und die **erste verwendete App nach jeder Aktivierung**.
- **iPhone und Mac nebeneinander**, damit du siehst, von welchem Gerät die Zeit stammt.
- **Export** der täglichen Nutzungszeit pro App für deinen gesamten gespeicherten Verlauf.

## Weshalb Festplattenvollzugriff nötig ist

macOS speichert die Bildschirmzeit in geschützten Systemdatenbanken. Nur mit Festplattenvollzugriff erlaubt macOS einer App, sie zu lesen. Die App nutzt diese Berechtigung zum Lesen der Bildschirmzeit-Daten; ein Konto brauchst du nicht.

## Datenschutz

Es gibt kein Konto und keine Nutzungsanalyse. Dein gespeicherter Verlauf wird in deinem eigenen iCloud-Speicher im Ordner der App gesichert. An den Entwickler wird nichts gesendet.

## Was die App nicht kann

- **Der Verlauf beginnt am Installationstag.** Tage, die Apple vor der Installation gelöscht hat, lassen sich nicht wiederherstellen – weder von dieser App noch von anderen. Je früher du sie installierst, desto mehr bleibt erhalten.
- **Ein Mac ist nötig.** Die App läuft auf einem Mac mit macOS 14 oder neuer.
- **iPhone-Daten hängen von Apples Synchronisierung ab.** Ohne «Geräteübergreifend teilen» auf beiden Geräten und denselben Apple Account wird nur die Mac-Nutzung erfasst. Verzögerungen in Apples Synchronisierung verzögern auch die iPhone-Daten in der App.
- **Sie zeigt, was Apple aufzeichnet.** Zählt die Bildschirmzeit etwas falsch, zeigt die App denselben Wert. Siehe [Warum die Bildschirmzeit falsch sein kann](/screen-time-wrong/).
- **Sie blockiert keine Apps.** Es gibt weder Nutzungszeiten noch einen Zeitplan für Bildschirmzeit (bis iOS 26: Auszeit und App-Limits) und keine Kindersicherung. Verwende dafür weiterhin Apples Bildschirmzeit; diese App ergänzt sie. Einen direkten Vergleich findest du unter [Screen Time History im Vergleich zu Apples Bildschirmzeit](/screen-time-history-vs-apple-screen-time/).

## Häufige Fragen

### Funktioniert die App ohne Mac?

Nein. Sie läuft auf dem Mac und liest dort die Bildschirmzeit-Daten aus. Die Daten deines iPhone kommen über «Geräteübergreifend teilen» an.

### Ändert sie meine Bildschirmzeit-Einstellungen?

Nein. Sie liest Bildschirmzeit-Daten, blockiert oder begrenzt keine Apps und ersetzt Apples Steuerelemente nicht. Apples Bildschirmzeit funktioniert weiter wie bisher.

### Was passiert, wenn ich macOS neu installiere oder einen neuen Mac bekomme?

Dein gespeicherter Verlauf wird in deinem eigenen iCloud-Speicher im Ordner der App gesichert. Er liegt also nicht nur auf der Festplatte eines einzelnen Mac.

## Was Screen Time History dabei übernimmt

Diese Seite handelt von [Screen Time History](/) selbst. Kurz gesagt: Installiere die App möglichst früh und aktiviere «Geräteübergreifend teilen» auf iPhone und Mac. Ab dann bleibt jeder Tag der Bildschirmzeit für Monats- und Jahresansichten, Vergleiche und den Export erhalten – unabhängig von Apples Vier-Wochen-Fenster.
