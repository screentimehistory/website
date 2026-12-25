---
title: Bildschirmzeit stimmt nicht mit den App-Zeiten überein – warum?
description: App-Zeiten und Gesamtzeit der Bildschirmzeit stimmen selten genau überein. Websites, gleichzeitige Apps und Systembildschirme erklären die Unterschiede.
question: Warum ergeben meine App-Zeiten nicht die gesamte Bildschirmzeit?
updated: 2026-12-06
related: screen-time-by-app, screen-time-not-showing-apps, average-screen-time, screen-time-not-updating
faq: true
---
**Die App-Liste und die Gesamtzeit messen etwas unterschiedliche Dinge und stimmen deshalb fast nie genau überein.** Die Gesamtzeit gibt an, wie lange der Bildschirm genutzt wurde. Die App-Liste zählt, wie lange jede App auf dem Bildschirm zu sehen war. Mehrere Dinge sorgen für Unterschiede: Websites stehen als eigene Einträge neben dem Browser, in dem sie geöffnet waren, zwei Apps können gleichzeitig sichtbar sein und Zeit auf dem Home-Bildschirm, Sperrbildschirm oder anderen Systembildschirmen gehört zu keiner App. Wenn du ein einzelnes Gerät mit der Gesamtzeit aller Geräte vergleichst, kann der Unterschied mehrere Stunden betragen.

## Prüfe zuerst, ob du dasselbe vergleichst

1. Öffne **Einstellungen > Bildschirmzeit** und tippe auf **Durchschnitt/Tag** (unter iOS 26 und älter: **Alle App- & Website-Aktivitäten anzeigen**).
2. Prüfe, ob der Bericht **alle Geräte** oder ein einzelnes zeigt. Bei aktiviertem „Geräteübergreifend teilen“ kann die Gesamtzeit oben iPhone, iPad und Mac zusammenfassen. Tippe oben auf **Geräte**, sofern verfügbar, und wähle eines aus.
3. Wähle **Tag** statt **Woche** und für die Gesamtzeit und die App-Liste denselben Tag.
4. Scrolle zu **Am häufigsten verwendet** und tippe auf **Mehr anzeigen**, bis die Liste vollständig ist. Apps mit wenig Nutzung stehen erst unter den ersten Einträgen.

Öffne auf dem Mac **Systemeinstellungen > Bildschirmzeit > App- & Websiteaktivität** und wähle vor dem Vergleich im Einblendmenü **Gerät** ein einzelnes Gerät aus.

## Warum die App-Zeiten zusammen höher als die Gesamtzeit sind

### Websites werden in der Liste doppelt gezählt

Eine Website, die du in Safari oder einem anderen Browser besuchst, kann als eigener Eintrag erscheinen, etwa *youtube.com*. Gleichzeitig enthält auch der Browser-Eintrag diese Zeit. Wenn du beide addierst, zählst du dieselben Minuten doppelt.

### Zwei Apps sind gleichzeitig auf dem Bildschirm

Auf dem iPad mit Split View, Slide Over oder Stage Manager und auf dem Mac können mehrere Apps gleichzeitig sichtbar sein. Jede erhält Zeit für ihre Anzeige auf dem Bildschirm, die Gesamtzeit des Geräts scheint diesen Zeitraum aber nur einmal zu zählen. Bild-in-Bild auf dem iPhone kann einen ähnlichen Effekt haben.

### Verschiedene Geräte werden vermischt

Wenn die Liste alle Geräte zeigt, du sie aber mit der Gesamtzeit eines einzelnen Geräts vergleichst oder umgekehrt, können die Zahlen nicht übereinstimmen.

## Warum die App-Zeiten zusammen niedriger als die Gesamtzeit sind

### Zeit, die zu keiner App gehört

Entsperren, auf dem Home-Bildschirm scrollen, Mitteilungen auf dem Sperrbildschirm lesen, Kontrollzentrum, Spotlight und ähnliche Systembildschirme zählen alle zur Bildschirmzeit. Nichts davon erscheint als eine dir bekannte App. Deshalb bleibt die Summe der App-Zeiten unter der Gesamtzeit.

### Apps am Ende der Liste

Viele sehr kurze Nutzungen verschiedener Apps können zusammen viel Zeit ausmachen. Diese Apps erscheinen erst nach **Mehr anzeigen**.

### Noch nicht synchronisierte Nutzung

Bei der Nutzung anderer Geräte können sich die Gesamtzeit und die App-Liste zu unterschiedlichen Zeitpunkten aktualisieren. Warte etwas und prüfe erneut. Siehe [Bildschirmzeit aktualisiert nicht](/screen-time-not-updating/).

## Wenn die Gesamtzeit selbst falsch aussieht

Tippe in der Ansicht **Tag** unter **Am häufigsten verwendet** auf die betreffende App oder Website. Prüfe dann im Stundendiagramm, ob Nutzung angezeigt wird, während du geschlafen hast oder nicht da warst.

- **Eine App blieb auf dem Bildschirm geöffnet.** Ein Video, die Navigation oder ein offenes Rezept können weiterzählen, auch wenn du nicht hinsiehst. Prüfe unter **Einstellungen > Anzeige & Helligkeit > Automatische Sperre**, ob **Nie** eingestellt ist. Auch eine App im Vordergrund auf einem wachen Mac kann weitere Zeit sammeln.
- **Hintergrundaudio ist ein Sonderfall, den du prüfen solltest.** Musik oder Podcasts bei gesperrtem Bildschirm werden laut Community-Berichten normalerweise nicht gezählt. Manche sehen trotzdem Zeiten für Hintergrundaudio, CarPlay oder Apps mit Standortnutzung. Apple dokumentiert die genauen Grenzen nicht.
- **Nutzung wurde dem falschen Tag zugeordnet.** Reisen oder eine manuell geänderte Uhr können Nutzung auf einen benachbarten Tag verschieben. Aktiviere **Einstellungen > Allgemein > Datum & Uhrzeit > Automatisch einstellen**.

## Wenn es tatsächlich ein Fehler ist

Manchmal wächst ein Eintrag ununterbrochen weiter, oft ein Systemeintrag wie Einstellungen oder „Andere“. Die Gesamtzeit wächst mit, sogar über Nacht oder nach einem Update. In der Apple Community gibt es viele solche Diskussionen ([Beispiel](https://discussions.apple.com/thread/256311937)). Starte das Gerät neu und aktualisiere iOS oder macOS. Wenn das Problem bleibt, wird in der Community als letzter Versuch empfohlen, **App- & Websiteaktivität** aus- und wieder einzuschalten. Dabei wird allerdings der Verlauf auf diesem Gerät gelöscht. [Stimmt die Bildschirmzeit nicht?](/screen-time-not-adding-up/) beschreibt weitere Fälle, in denen die Gesamtzeit selbst falsch aussieht.

## Häufige Fragen

### Ergeben die Kategoriezeiten zusammen die Gesamtzeit?

Nicht immer. Eine App gehört zu einer Kategorie, Websites und Systemzeit werden aber anders behandelt. Deshalb müssen die Kategorien zusammen nicht die Gesamtzeit des Geräts ergeben.

### Warum passt mein Wochendurchschnitt nicht zu den angezeigten Tagen?

Der Tagesdurchschnitt ist die Gesamtzeit der Woche geteilt durch die bisher berücksichtigten Tage dieser Woche. Eine Woche mit einem sehr nutzungsintensiven oder einem fehlenden Tag wirkt deshalb im Vergleich zu „normalen“ Tagen unpassend. Siehe [Durchschnittliche Bildschirmzeit](/average-screen-time/).

### Warum habe ich viele Aktivierungen, aber wenig Gesamtzeit?

Eine Aktivierung zählt, wenn du das iPhone in die Hand nimmst und benutzt, auch nur kurz. Ein bloßer Blick auf die Uhrzeit im Sperrbildschirm zählt oft nicht. Viele kurze Blicke können viele Aktivierungen bei wenig Gesamtzeit ergeben. Siehe [iPhone-Aktivierungen](/iphone-pickups/).

### Welcher Zahl sollte ich vertrauen?

Nimm die Gesamtzeit des Geräts für die Frage „Wie lange war ich am Handy?“ und die App-Liste für „Womit habe ich die Zeit verbracht?“. Erwarte nur nicht, dass sich die Zahlen exakt addieren lassen.

## Wo Screen Time History hilft

[Screen Time History](/) zeigt dieselben Apple-Daten anders aufbereitet: iPhone und Mac nebeneinander statt zusammengefasst, die tägliche Zeit pro App und einen täglichen Export pro App. So lässt sich leichter erkennen, von welchem Gerät und welcher App eine Zahl stammt. Die App liest Apples Daten unverändert aus, korrigiert also nicht Apples Zählweise, und bewahrt Tage ab der Installation auf.
