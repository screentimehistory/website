---
title: Bildschirmzeit-Daten vom iPhone exportieren: Was möglich ist
description: Das iPhone hat keinen Export für die Bildschirmzeit. Du kannst den Bericht abfotografieren oder abtippen oder ihn per „Geräteübergreifend teilen“ zum Mac holen.
question: Wie exportiere ich Bildschirmzeit-Daten von meinem iPhone?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**Auf dem iPhone gibt es keine Exportfunktion.** Die Bildschirmzeit in iOS hat keine Taste zum Exportieren, Teilen oder Herunterladen, und Apps können die Rohdaten auf dem Handy nicht auslesen. Praktisch bleiben dir zwei Wege: den Bericht von Hand übernehmen (Bildschirmfotos oder eine Liste) oder **Geräteübergreifend teilen** aktivieren, damit die iPhone-Nutzung auf einen Mac synchronisiert wird, und die Daten dort herausholen. So oder so bekommst du nur etwa die letzten vier Wochen, denn mehr speichert Apple nicht.

## Weg 1: den Bericht von Hand übernehmen

1. Öffne **Einstellungen > Bildschirmzeit** und tippe auf **Durchschnitt/Tag** (bis iOS 26: **Alle App- & Website-Aktivitäten anzeigen**).
2. Tippe auf **Woche** (oder **Tag** für einzelne Tage).
3. Mach ein Bildschirmfoto vom Diagramm mit der Summe und dem Tagesdurchschnitt.
4. Scroll weiter und fotografiere je nach Bedarf **Am häufigsten verwendet**, **Aktivierungen**, **Zuerst verwendet nach Aktivierung** und **Mitteilungen** ab. Tippe vorher unter „Am häufigsten verwendet“ auf **Mehr anzeigen**, damit du die vollständige App-Liste siehst.
5. Wische zu früheren Wochen zurück und wiederhole das für jede Woche, die du brauchst.
6. Brauchst du die Zahlen in einer Tabelle, tipp sie aus den Bildschirmfotos ab. Mit Live Text kannst du Text in einem Bildschirmfoto auswählen und kopieren, das geht schneller.

Das klappt auf jedem iPhone, braucht keinen Computer, und du kannst die Bildschirmfotos direkt aus Fotos teilen. Willst du Details pro App für viele Tage, wird es allerdings mühsam.

## Weg 2: auf einen Mac synchronisieren und dort exportieren

Hast du einen Mac, der mit demselben Apple Account angemeldet ist, kann die Bildschirmzeit deines iPhone dort erscheinen:

1. Öffne auf dem iPhone **Einstellungen > Bildschirmzeit > Bildschirmzeit verwalten** und aktiviere **Geräteübergreifend teilen** (bis iOS 26 direkt unter **Einstellungen > Bildschirmzeit**).
2. Öffne auf dem Mac **Apple-Menü > Systemeinstellungen > Bildschirmzeit** und aktiviere im unteren Bereich **Geräteübergreifend teilen**.
3. Gib der Synchronisierung etwas Zeit, öffne dann auf dem Mac **App- & Website-Aktivität** und wähle dein iPhone im Einblendmenü **Gerät** aus.

Sind die iPhone-Daten auf dem Mac, hast du mehr Möglichkeiten: Du liest sie mit `sqlite3` aus der Systemdatenbank aus oder nutzt eine Mac-App, die Bildschirmzeit-Daten liest. Siehe [Bildschirmzeit-Daten auf dem Mac exportieren](/export-screen-time-data-mac/) und die Schritt-für-Schritt-Anleitung [Bildschirmzeit als CSV exportieren](/screen-time-csv-export/).

Taucht das iPhone im Gerätemenü nie auf, lies [Geräteübergreifend teilen funktioniert nicht](/share-across-devices-not-working/).

## Was nicht funktioniert

- **iPhone-Backups.** Ein Backup im Finder oder in iCloud ist kein lesbarer Bildschirmzeit-Export, und das Wiederherstellen bringt alte Berichte nicht zurück.
- **Apps aus dem App Store.** Mit den Bildschirmzeit-Schnittstellen von Apple können Apps Limits setzen und manche Nutzungswerte in ihren eigenen Ansichten zeigen, aber sie bekommen keinen Rohverlauf, den sie exportieren könnten.

## Häufige Fragen

### Kann ich die Bildschirmzeit vom iPhone als CSV-Datei exportieren?

Nein. Die Bildschirmzeit in iOS kennt keinen CSV- oder anderen Dateiexport. Am nächsten kommst du auf dem Handy, indem du die Zahlen aus Bildschirmfotos in eine Tabelle abtippst.

### Wie weit zurück kann ich exportieren?

Nur so weit, wie die Bildschirmzeit noch anzeigt, also etwa vier Wochen. Ältere Tage sind gelöscht, und keine Methode kann sie exportieren.

### Brauche ich einen Mac?

Nur für Weg 2. Bildschirmfotos und eine eigene Liste funktionieren allein mit dem iPhone.

### Werden die iPhone-Daten meines Kindes auf meinen Mac synchronisiert?

Nicht zuverlässig. „Geräteübergreifend teilen“ synchronisiert Geräte, die mit demselben Apple Account angemeldet sind, und ein Kind hat seinen eigenen. Über die Familienfreigabe kannst du den Bericht deines Kindes ansehen, aber um seine Werte aufzubewahren, sind Bildschirmfotos dieses Berichts der verlässliche Weg.

## Wo Screen Time History hilft

[Screen Time History](/) ist eine Mac-App und geht daher Weg 2: Mit „Geräteübergreifend teilen“ liest sie die iPhone-Daten der Bildschirmzeit, die auf den Mac synchronisiert werden, bewahrt jeden Tag ab der Installation auf und kann die tägliche Zeit pro App für den gesamten Verlauf exportieren. Tage, die Apple vor der Installation gelöscht hat, kann sie nicht exportieren.
