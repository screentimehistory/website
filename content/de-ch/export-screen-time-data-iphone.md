---
title: Bildschirmzeit vom iPhone exportieren – welche Wege gibt es?
description: Auf dem iPhone gibt es keinen Bildschirmzeit-Export. Sichere den Bericht als Bildschirmfoto oder synchronisiere die Daten zum Exportieren auf einen Mac.
question: Wie bekomme ich die Bildschirmzeit-Daten von meinem iPhone als Datei?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**Direkt auf dem iPhone lässt sich die Bildschirmzeit nicht exportieren.** iOS bietet dafür weder eine Export- noch eine Teilen- oder Downloadtaste. Auch Apps können auf dem Smartphone nicht auf die Rohdaten zugreifen. Du kannst den Bericht als Bildschirmfotos oder eigene Liste festhalten. Alternativ aktivierst du **Geräteübergreifend teilen**, synchronisierst die iPhone-Nutzung auf einen Mac und liest sie dort aus. Beide Wege reichen nur ungefähr vier Wochen zurück, weil Apple ältere Tage löscht.

## Möglichkeit 1: Bildschirmfotos oder eigene Liste

1. Öffne **Einstellungen > Bildschirmzeit** und tippe auf **Durchschnitt/Tag** (bis iOS 26: **Alle App- & Website-Aktivitäten anzeigen**).
2. Tippe auf **Woche** (oder **Tag** für einzelne Tage).
3. Mach ein Bildschirmfoto vom Diagramm mit der Summe und dem Tagesdurchschnitt.
4. Scrolle weiter und mache bei Bedarf Bildschirmfotos von **Am häufigsten verwendet**, **Aktivierungen**, **Zuerst verwendet nach Aktivierung** und **Mitteilungen**. Tippe vorher unter «Am häufigsten verwendet» auf **Mehr anzeigen**, damit du die vollständige App-Liste siehst.
5. Wische zu früheren Wochen zurück und wiederhole das für jede Woche, die du brauchst.
6. Brauchst du die Zahlen in einer Tabelle, tipp sie aus den Bildschirmfotos ab. Mit Live Text kannst du Text in einem Bildschirmfoto auswählen und kopieren, das geht schneller.

Das klappt auf jedem iPhone, braucht keinen Computer, und du kannst die Bildschirmfotos direkt aus Fotos teilen. Willst du Details pro App für viele Tage, wird es allerdings mühsam.

## Möglichkeit 2: auf dem Mac exportieren

Hast du einen Mac, der mit demselben Apple Account angemeldet ist, kann die Bildschirmzeit deines iPhone dort erscheinen:

1. Öffne auf dem iPhone **Einstellungen > Bildschirmzeit > Bildschirmzeit verwalten** und aktiviere **Geräteübergreifend teilen** (bis iOS 26 direkt unter **Einstellungen > Bildschirmzeit**).
2. Öffne auf dem Mac **Apple-Menü > Systemeinstellungen > Bildschirmzeit** und aktiviere im unteren Bereich **Geräteübergreifend teilen**.
3. Gib der Synchronisierung etwas Zeit, öffne dann auf dem Mac **App- & Websiteaktivität** und wähle dein iPhone im Einblendmenü **Gerät** aus.

Sind die iPhone-Daten auf dem Mac, hast du mehr Möglichkeiten: Du liest sie mit `sqlite3` aus der Systemdatenbank aus oder nutzt eine Mac-App, die Bildschirmzeit-Daten liest. Siehe [Bildschirmzeit-Daten auf dem Mac exportieren](/export-screen-time-data-mac/) und die Schritt-für-Schritt-Anleitung [Bildschirmzeit als CSV exportieren](/screen-time-csv-export/).

Taucht das iPhone im Gerätemenü nie auf, lies [Geräteübergreifend teilen funktioniert nicht](/share-across-devices-not-working/).

## Was nicht funktioniert

- **iPhone-Backups.** Ein Backup im Finder oder in iCloud ist kein lesbarer Bildschirmzeit-Export, und das Wiederherstellen bringt alte Berichte nicht zurück.
- **Apps aus dem App Store.** Mit den Bildschirmzeit-Schnittstellen von Apple können Apps Limits setzen und manche Nutzungswerte in ihren eigenen Ansichten zeigen, aber sie bekommen keinen Rohverlauf, den sie exportieren könnten.

## Häufige Fragen

### Kann ich die Bildschirmzeit vom iPhone als CSV-Datei exportieren?

Nein. Die Bildschirmzeit in iOS kennt keinen CSV- oder anderen Dateiexport. Auf dem iPhone bleibt dir nur, die Zahlen aus Bildschirmfotos in eine Tabelle zu übertragen.

### Wie weit zurück kann ich exportieren?

Nur so weit, wie die Bildschirmzeit noch anzeigt, also etwa vier Wochen. Ältere Tage sind gelöscht, und keine Methode kann sie exportieren.

### Brauche ich einen Mac?

Nur für Weg 2. Bildschirmfotos und eine eigene Liste funktionieren allein mit dem iPhone.

### Werden die iPhone-Daten meines Kindes auf meinen Mac synchronisiert?

Nicht zuverlässig. «Geräteübergreifend teilen» synchronisiert Geräte, die mit demselben Apple Account angemeldet sind, und ein Kind hat seinen eigenen. Über die Familienfreigabe kannst du den Bericht deines Kindes ansehen, aber um seine Werte aufzubewahren, sind Bildschirmfotos dieses Berichts der verlässliche Weg.

## Was Screen Time History dabei übernimmt

[Screen Time History](/) ist eine Mac-App und geht daher Weg 2: Mit «Geräteübergreifend teilen» liest sie die iPhone-Daten der Bildschirmzeit, die auf den Mac synchronisiert werden, bewahrt jeden Tag ab der Installation auf und kann die tägliche Zeit pro App für den gesamten Verlauf exportieren. Tage, die Apple vor der Installation gelöscht hat, kann sie nicht exportieren.
