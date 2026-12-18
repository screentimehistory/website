---
title: Zeigt Bildschirmzeit gelöschte Apps noch an?
description: Gelöschte Apps bleiben meist mit ihrer bisherigen Nutzungszeit in Bildschirmzeit sichtbar, teils ohne Symbol oder mit anderen gelöschten Apps zusammengefasst.
question: Werden gelöschte Apps in der Bildschirmzeit noch angezeigt?
updated: 2026-12-09
related: screen-time-not-showing-apps, delete-screen-time-one-app, hidden-apps-screen-time, screen-time-by-app, delete-screen-time-history
faq: true
---
**Meist ja: Wenn du eine App löschst, wird keine neue Nutzungszeit mehr erfasst. Die bereits erfasste Zeit bleibt aber in der Regel für die Tage erhalten, an denen du sie genutzt hast.** Je nach iOS-Version erscheint die gelöschte App ohne Symbol, unter ihrem Bundle-Namen oder zusammengefasst unter **Kürzlich gelöschte Apps**. Apple dokumentiert dieses Verhalten nicht. Manche Nutzer berichten auch, dass die Zeit nach dem Löschen verschwindet. Verlass dich deshalb auf keine der beiden Varianten. Die alten Einträge verschwinden mit dem restlichen Bericht nach etwa vier Wochen.

## Was du normalerweise siehst

Nach Nutzerberichten in der Apple Community und dem Aufbau des Berichts kommen folgende Anzeigen vor:

- **Der App-Name mit einem leeren oder allgemeinen Symbol** an den Tagen vor dem Löschen.
- **Ein Eintrag wie „Kürzlich gelöschte Apps“**, der in manchen Versionen die Zeiten entfernter Apps zusammenfasst. Ein Moderator der Apple Community beschrieb ihn als Nutzung von Apps, die kürzlich vom Gerät entfernt wurden ([Diskussion](https://discussions.apple.com/thread/251973223)).
- **Ein technischer Name**, etwa eine Bundle-ID in umgekehrter Domain-Schreibweise statt eines lesbaren Namens.
- **Gar nichts**, je nach Version und Bericht, besonders wenn die App schon länger gelöscht ist.
- **Websites, die die App geladen hat.** Innerhalb einer App geladene Webinhalte können weiter unter ihrer Domain aufgeführt werden, etwa Werbedomains wie [imasdk.googleapis.com](/imasdk-googleapis-screen-time/).

Die **Gesamtzeit** des Tages sinkt normalerweise nicht, wenn du eine App löschst. Die Zeit war schließlich trotzdem Bildschirmzeit. Verschwindet der Eintrag der App, wie manche Nutzer berichten, kann sich auch die Gesamtzeit ändern.

## Nach einer gelöschten App suchen

1. Öffne **Einstellungen > Bildschirmzeit** und tippe auf **Durchschnitt/Tag** (unter iOS 26 und älter: **Alle App- & Website-Aktivitäten anzeigen**).
2. Wähle **Tag** und gehe zu einem Tag zurück, an dem du die App genutzt hast.
3. Scrolle unter **Am häufigsten verwendet** nach unten und tippe so oft auf **Mehr anzeigen**, bis die Liste vollständig ist.
4. Suche nach dem App-Namen, einem leeren Symbol oder einem Eintrag **Kürzlich gelöscht**.

Auf dem Mac: Öffne **Systemeinstellungen > Bildschirmzeit > App- & Websiteaktivität**, wähle den Tag und sieh die Liste unter **Apps** durch.

## Kommt der Verlauf zurück, wenn du die App neu installierst?

Ob die vor dem Löschen erfasste Zeit nach einer Neuinstallation wieder der App zugeordnet wird, ist unterschiedlich. Die Berichte dazu widersprechen sich. Neue Nutzung wird ab der Neuinstallation wieder normal erfasst.

## Kannst du die Zeit einer gelöschten App entfernen?

Nicht einzeln. Bildschirmzeit kann den Verlauf einer einzelnen App nicht löschen. Du kannst warten, bis die betreffenden Tage aus dem Bericht fallen, oder **App- & Websiteaktivität** aus- und wieder einschalten. Dabei wird der gesamte Bildschirmzeit-Verlauf auf diesem Gerät gelöscht. Siehe [Bildschirmzeit für eine einzelne App löschen](/delete-screen-time-one-app/).

## Für Eltern

Ein Eintrag ohne Symbol oder eine Zeile für zuletzt gelöschte Apps im Bericht eines Kindes bedeutet, dass eine App an diesem Tag genutzt und später entfernt wurde. Bildschirmzeit verrät nicht, an welchem Tag sie gelöscht wurde oder von wem. Ausgeblendete Apps sind ein anderer Fall: Sie bleiben installiert und erscheinen weiterhin mit ihrem Namen. Siehe [Werden ausgeblendete Apps in Bildschirmzeit angezeigt?](/hidden-apps-screen-time/)

## Häufige Fragen

### Wird mit einer App auch ihre Bildschirmzeit gelöscht?

Es wird keine neue Zeit mehr erfasst, die bisherige bleibt aber meist erhalten, bis sie aus dem Bericht fällt. Einige Nutzer berichten, dass sie verschwindet. Einheitlich ist das Verhalten also nicht.

### Warum steht eine gelöschte App noch in meinen App-Limits?

Nutzer berichten, dass Limits für gelöschte Apps manchmal bestehen bleiben. Öffne das Limit und entferne die App daraus oder lösche das gesamte Limit. Wenn du die App vorher neu installierst, lässt es sich unter Umständen leichter bearbeiten.

### Zählen gelöschte Apps zur Gesamtzeit?

Ja, an den Tagen, an denen du sie genutzt hast. Das Löschen der App verringert die Gesamtzeit vergangener Tage nicht.

## Wo Screen Time History hilft

[Screen Time History](/) ist eine kostenlose Mac-App, die ab dem Tag der Installation täglich die Bildschirmzeit pro App von deinem Mac speichert, bei aktiviertem „Geräteübergreifend teilen“ auch von deinem iPhone. Sie benötigt macOS 14 oder neuer und Festplattenvollzugriff. Sie liest Apples eigene Daten. Wenn Apple die Zeit einer App entfernt, kann sie diese nicht wieder ergänzen. Auch Tage vor der Installation kann sie nicht wiederherstellen.
