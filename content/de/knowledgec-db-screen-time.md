---
title: knowledgeC.db und Bildschirmzeit auf dem Mac erklärt
description: knowledgeC.db speichert App-Nutzung für die Bildschirmzeit auf dem Mac. So liest du die Daten sicher aus und erfährst, warum sie nur wenige Wochen umfassen.
question: Was ist knowledgeC.db und wie lese ich daraus Bildschirmzeit-Daten aus?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db ist eine SQLite-Datenbank, in der macOS Aktivitäten speichert, etwa welche App wann verwendet wurde.** Die Kopie für dein Benutzerkonto liegt unter `~/Library/Application Support/Knowledge/knowledgeC.db` und ist eine der Datenquellen der Bildschirmzeit. Du kannst sie mit dem mitgelieferten Werkzeug `sqlite3` auslesen, sobald Terminal Festplattenvollzugriff hat – am besten arbeitest du mit einer Kopie. Die Datenbank ist undokumentiert und umfasst ungefähr dieselben vier Wochen wie der Bildschirmzeit-Bericht. Auf neueren macOS-Versionen liegen viele Nutzungsdaten inzwischen in einem neueren Speicher namens Biome.

## Wo die Datei liegt und was sie enthält

Die Datei liegt in deiner Benutzer-Library, neben Begleitdateien mit den Endungen `-wal` und `-shm`, die neuere Schreibvorgänge enthalten. Die Haupttabelle heißt `ZOBJECT`. Jede Zeile enthält ein Ereignis mit Start- und Endzeit und einem „Stream“-Namen, der die Art des Ereignisses angibt. Für die Bildschirmzeit sind diese relevant:

- `/app/usage`: welche App im Vordergrund war; `ZVALUESTRING` enthält ihre Bundle-ID, zum Beispiel `com.apple.Safari`.
- `/app/webUsage`: für Browser aufgezeichnete Nutzungszeit von Websites.

`ZSTARTDATE` und `ZENDDATE` verwenden die absolute Mac-Zeit: Sekunden seit dem 1. Januar 2001. Addiere 978307200, um die Unix-Zeit zu erhalten. Die Spalte `ZSOURCE` verweist auf die Tabelle `ZSOURCE`, die unter anderem eine Gerätekennung enthält. So lassen sich von anderen Geräten synchronisierte Zeilen unterscheiden.

Eine systemweite Kopie liegt unter `/private/var/db/CoreDuet/Knowledge/` und ist strenger geschützt. Für deine eigene Nutzung ist die Datei in deiner Library die richtige Anlaufstelle.

## So liest du die Daten sicher aus

1. Öffne **Apple-Menü > Systemeinstellungen > Datenschutz & Sicherheit > Festplattenvollzugriff** und aktiviere ihn für **Terminal**. Beende Terminal und öffne es erneut.
2. Kopiere die Datenbank samt Begleitdateien in einen eigenen Ordner: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Öffne die Kopie: `sqlite3 ~/kc/knowledgeC.db`
4. Lass dir die auf deinem Mac aufgezeichneten Streams anzeigen: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Prüfe den Zeitraum: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Gib zum Schluss `.quit` ein und deaktiviere den Festplattenvollzugriff für Terminal, wenn du ihn nicht mehr brauchst.

Warum zuerst kopieren? Das System verwendet die Originaldatei laufend. Wenn du eine Kopie liest, störst du es nicht und änderst auch nicht versehentlich etwas. Kopiere die Datei mit der Endung `-wal` mit, sonst fehlen möglicherweise die neuesten Einträge.

Eine fertige Abfrage, die die Nutzung pro App und Tag in eine Tabellendatei schreibt, findest du unter [Bildschirmzeit als CSV exportieren](/screen-time-csv-export/).

## Diese Grenzen solltest du kennen

- **Derselbe kurze Zeitraum.** Einträge werden ungefähr im gleichen Rhythmus wie in der Bildschirmzeit gelöscht, nach etwa vier Wochen. Die Datenbank ist kein verstecktes Langzeitarchiv; gelöschte Tage lassen sich daraus nicht wiederherstellen.
- **Biome.** Seit macOS 13 und iOS 16 speichert Apple viele Nutzungsdaten in Biome unter `~/Library/Biome`, in einem undokumentierten Format. Je nach Version kann `knowledgeC.db` weniger enthalten als der Bildschirmzeit-Bericht, oder einzelne Streams können leer sein.
- **Undokumentiert und veränderlich.** Apple kann Tabellen- und Stream-Namen mit jedem Update ändern. Eine Abfrage, die heute funktioniert, liefert danach möglicherweise nichts mehr.
- **Summen stimmen nicht immer überein.** Die Bildschirmzeit behandelt überlappende und sehr kurze Sitzungen nach eigenen Regeln. Deine Summen können deshalb vom Apple-Bericht abweichen.
- **iPhone-Daten.** Die iPhone-Nutzung kommt nur bei aktiviertem „Geräteübergreifend teilen“ auf dem Mac an. Wo sie gespeichert wird, hängt von der macOS-Version ab.

## Häufige Fragen

### Kann ich knowledgeC.db ohne Festplattenvollzugriff öffnen?

Nein. macOS schützt den Knowledge-Ordner. Terminal oder jede andere App erhält deshalb die Meldung „Operation not permitted“, solange kein Festplattenvollzugriff erteilt wurde. Nur mit dieser Berechtigung erlaubt macOS das Lesen der Bildschirmzeit-Daten.

### Enthält knowledgeC.db ältere Bildschirmzeit-Daten als die Systemeinstellungen?

In der Praxis nicht. Die Datenbank wird ungefähr im gleichen Rhythmus bereinigt. Du findest darin also meist ein paar Wochen, keine Monate.

### Gibt es knowledgeC.db auch auf dem iPhone?

iOS hat ähnliche Datenbanken, auf einem normalen iPhone sind sie aber nicht zugänglich. Weder Apps noch du selbst können sie öffnen. Der Mac ist daher der praktikable Weg, diese Daten auszulesen.

### Kann ich die Datei löschen oder bearbeiten?

Lass das lieber. Änderungen an Systemdatenbanken können die Bildschirmzeit oder andere Funktionen beschädigen, ohne dir einen Vorteil zu bringen. Arbeite nur mit Kopien.

## Wo Screen Time History hilft

[Screen Time History](/) ist eine Mac-App, die Bildschirmzeit-Daten mit Festplattenvollzugriff ausliest. Du musst also keine eigenen Abfragen schreiben oder Formatänderungen verfolgen. Sie bewahrt jeden Tag ab der Installation auf, auch die iPhone-Nutzung bei aktiviertem „Geräteübergreifend teilen“. Bereits vom System gelöschte Tage kann sie nicht zurückholen.
