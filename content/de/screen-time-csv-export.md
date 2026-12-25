---
title: Bildschirmzeit als CSV exportieren – geht das?
description: Apple bietet keinen CSV-Export der Bildschirmzeit. Auf dem Mac kannst du mit sqlite3 eine CSV aus knowledgeC.db erstellen; am iPhone bleibt manuelles Erfassen.
question: Wie exportiere ich Bildschirmzeit-Daten als CSV-Datei?
updated: 2026-12-01
related: export-screen-time-data-iphone
schema: howto
---
**Nicht direkt aus Apples Bildschirmzeit: Sie bietet weder CSV noch einen anderen Export.** Auf dem Mac kannst du selbst eine CSV erstellen, indem du die Systemdatenbank `knowledgeC.db` mit dem mitgelieferten Werkzeug `sqlite3` abfragst. Dafür braucht Terminal Festplattenvollzugriff. Die Daten umfassen nur etwa die letzten vier Wochen und stimmen möglicherweise nicht genau mit Apples Bericht überein. Ohne Mac bleibt nur, die Zahlen von Screenshots in eine Tabelle zu übertragen.

## Auf dem Mac eine CSV aus knowledgeC.db erstellen

1. Öffne **Apple-Menü > Systemeinstellungen > Datenschutz & Sicherheit > Festplattenvollzugriff** und aktiviere ihn für **Terminal**. Falls Terminal fehlt, füge es über **+** hinzu. Beende Terminal anschließend und öffne es erneut.
2. Erstelle einen Arbeitsordner: `mkdir -p ~/Desktop/screentime-copy`
3. Kopiere die Datenbank samt Begleitdateien, damit du nie am Original arbeitest: `cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/Desktop/screentime-copy/`
4. Prüfe, ob sich die Kopie öffnen lässt: `sqlite3 ~/Desktop/screentime-copy/knowledgeC.db ".tables"` sollte unter anderem die Tabellen `ZOBJECT` und `ZSOURCE` auflisten.
5. Führe die folgende Abfrage mit CSV-Ausgabe aus und leite sie in eine Datei auf deinem Schreibtisch um.
6. Öffne `screen-time.csv` in Numbers oder Excel.
7. Deaktiviere den Festplattenvollzugriff für Terminal wieder, wenn du ihn nicht mehr brauchst.

Die Abfrage addiert die App-Nutzung pro Tag und App. Die Zeitstempel dieser Datenbank verwenden die absolute Mac-Zeit, also Sekunden seit dem 1. Januar 2001. Durch Addition von 978307200 erhältst du die übliche Unix-Zeit:

```
sqlite3 -header -csv ~/Desktop/screentime-copy/knowledgeC.db "
SELECT
  date(o.ZSTARTDATE + 978307200, 'unixepoch', 'localtime') AS day,
  o.ZVALUESTRING AS app,
  ROUND(SUM(o.ZENDDATE - o.ZSTARTDATE) / 60.0, 1) AS minutes,
  s.ZDEVICEID AS device
FROM ZOBJECT o
LEFT JOIN ZSOURCE s ON o.ZSOURCE = s.Z_PK
WHERE o.ZSTREAMNAME = '/app/usage'
GROUP BY day, app, device
ORDER BY day, minutes DESC;
" > ~/Desktop/screen-time.csv
```

`app` ist die Bundle-ID, zum Beispiel `com.apple.Safari`. `device` unterscheidet Zeilen verschiedener Geräte, sofern deren Daten vorhanden sind. Website-Nutzung steht in einem separaten Stream, `/app/webUsage`, den du auf dieselbe Weise abfragen kannst.

## Das Ergebnis richtig einordnen

- **Der Zeitraum ist kurz.** Die Datenbank wird ungefähr im gleichen Rhythmus wie der Bericht bereinigt. Du bekommst also etwa vier Wochen. Führe die Abfrage regelmäßig erneut aus und bewahre jede CSV auf, wenn du einen längeren Verlauf möchtest.
- **Die Werte können von der Bildschirmzeit abweichen.** Seit macOS 13 speichert Apple viele Nutzungsdaten auch in einem neueren Speicher namens Biome (`~/Library/Biome`), dessen Format undokumentiert ist. Je nach macOS-Version fehlen in `knowledgeC.db` möglicherweise Daten. Außerdem werden überlappende oder sehr kurze Sitzungen anders gezählt als in Apples Bericht.
- **Die Abfrage kann irgendwann nicht mehr funktionieren.** Apple dokumentiert diese Tabellen nicht. Ein Update kann sie umbenennen oder leeren. Liefert die Abfrage nichts, prüfe mit `SELECT DISTINCT ZSTREAMNAME FROM ZOBJECT;`, welche Streams deine Version speichert.
- **„Operation not permitted“** bedeutet, dass Terminal noch keinen Festplattenvollzugriff hat oder nach der Freigabe nicht neu gestartet wurde.

Mehr zur Datei findest du unter [knowledgeC.db und Bildschirmzeit](/knowledgec-db-screen-time/).

## Ohne Mac: Screenshots und ein manuelles Protokoll

Auf dem iPhone gibt es keine Datei, die du abfragen kannst. Stattdessen:

- Öffne **Einstellungen > Bildschirmzeit > Durchschnitt/Tag** (bis iOS 26: **Alle App- & Website-Aktivitäten anzeigen**) und mache Screenshots jeder Ansicht **Woche** oder **Tag** sowie der Liste **Am häufigsten verwendet**.
- Erstelle eine Tabelle mit Spalten für Datum, App und Minuten und trage die Werte ein. Mit Live Text kannst du Zahlen direkt aus einem Screenshot kopieren.
- Speichere die Datei aus Numbers (**Ablage > Exportieren > CSV**) oder Google Tabellen als CSV.

Für tägliche Werte pro App ist das mühsam, für Wochensummen aber machbar. Du kannst auch **Geräteübergreifend teilen** aktivieren, damit die iPhone-Nutzung auf einem Mac ankommt, und dann die Methode oben verwenden. Siehe [Daten vom iPhone exportieren](/export-screen-time-data-iphone/).

## Wo Screen Time History hilft

[Screen Time History](/) ist eine Mac-App, die dieselben Bildschirmzeit-Daten mit Festplattenvollzugriff ausliest. Du brauchst also weder Terminal noch SQL. Sie bewahrt jeden Tag ab der Installation auf, bei aktiviertem „Geräteübergreifend teilen“ auch für dein iPhone, und exportiert die tägliche Nutzungszeit pro App für den gesamten Verlauf. Tage, die Apple vor der Installation gelöscht hat, kann sie nicht exportieren.
