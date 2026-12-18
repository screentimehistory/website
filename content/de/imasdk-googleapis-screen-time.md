---
title: "imasdk.googleapis.com in Bildschirmzeit: Was steckt dahinter?"
description: imasdk.googleapis.com und doubleclick.net sind Google-Werbedomains, die Apps laden. Ihr Auftauchen in Bildschirmzeit ist kein Hinweis auf einen Hack.
question: Was bedeutet imasdk.googleapis.com in meiner Bildschirmzeit?
updated: 2026-12-09
related: screen-time-website-history, safari-screen-time, screen-time-not-showing-apps, is-screen-time-accurate, delete-screen-time-one-app, why-is-my-screen-time-so-high
faq: true
---
**imasdk.googleapis.com ist eine Google-Domain, über die Apps Videowerbung laden. Sie erscheint in Bildschirmzeit, wenn eine App oder ein Spiel dir Werbung in einer eingebetteten Webansicht zeigt.** „IMA SDK“ steht für Googles Softwarepaket „Interactive Media Ads“, mit dem viele kostenlose Apps und Spiele Werbung abspielen. Bildschirmzeit erkennt die geladene Werbung als Website und führt die Domain neben deinen Apps auf. Das bedeutet nicht, dass dein iPhone gehackt wurde oder du die Seite selbst geöffnet hast. Andere Werbe- und Sicherheitsdomains wie googleads.g.doubleclick.net, adx.doubleclick.net und recaptcha.net erscheinen auf dieselbe Weise.

## Warum eine Werbedomain einen eigenen Bildschirmzeit-Eintrag bekommt

Bildschirmzeit führt Websites nach Domain auf. Dabei erfasst sie auch Webinhalte, die eine App innerhalb der App öffnet, nicht nur Seiten, die du in Safari aufrufst. Wenn ein Spiel einen 30-sekündigen Werbespot zeigt, wird dieser meist innerhalb des Spiels von Googles Werbeservern geladen. Bildschirmzeit kann diese Zeit unter der Werbedomain statt unter dem Spiel oder zusätzlich zum Spiel erfassen.

Häufige Domains, nach denen gefragt wird:

| Domain in Bildschirmzeit | Was meist dahintersteckt |
|---|---|
| imasdk.googleapis.com | Googles Videowerbe-Softwarepaket, das Apps und Spiele verwenden |
| googleads.g.doubleclick.net | Auslieferung von Google-Werbung |
| adx.doubleclick.net | Googles Werbebörse |
| recaptcha.net | Googles „Ich bin kein Roboter“-Prüfung, die Apps und Websites bei der Anmeldung laden |

Apple und Google dokumentieren nicht, wie diese Einträge gezählt werden. Das Folgende basiert auf Nutzerberichten in der Apple Community und unserer Einschätzung, wie der Bericht funktioniert.

## Warum dort viel Zeit stehen kann

Häufig sehen Nutzer bei einer dieser Domains eine Stunde oder mehr, manchmal nach eigener Aussage auch dann, wenn das Handy unbenutzt dalag. Genannte Gründe sind:

- **Werbung gegen Belohnungen.** In Spielen, die Münzen oder Leben für das Ansehen von Werbung vergeben, kann sich über den Tag viel Werbezeit ansammeln.
- **Offen gebliebene Werbung.** Eine Werbeanzeige, die beim Weglegen des Handys geöffnet bleibt, zählt weiter, bis der Bildschirm gesperrt wird.
- **Zählfehler.** Manche Nutzer berichten, dass Werbedomains Zeit sammeln, obwohl der Bildschirm ausgeschaltet war. Wenn das Stundendiagramm Nutzung zeigt, während du geschlafen hast, behandle es als Zählproblem wie unter [Wie genau ist Bildschirmzeit?](/is-screen-time-accurate/)

## Die App dahinter finden

1. Öffne **Einstellungen > Bildschirmzeit** und tippe auf **Durchschnitt/Tag** (unter iOS 26 und älter: **Alle App- & Website-Aktivitäten anzeigen**).
2. Wähle **Tag** und einen Tag, an dem die Domain erscheint.
3. Tippe unter **Am häufigsten verwendet** auf die Domain, um zu sehen, in welchen Stunden sie genutzt wurde.
4. Vergleiche diese Stunden mit den gleichzeitig verwendeten Apps. Die wahrscheinlichste Quelle ist das Spiel oder die kostenlose App, die du zu dieser Zeit geöffnet hattest.
5. Wenn du es prüfen möchtest, verzichte einen Tag auf diese App und schau nach, ob die Domain verschwindet.

## Kannst du den Eintrag entfernen oder verhindern?

Du kannst nicht eine einzelne Website-Zeile aus Bildschirmzeit löschen. Den Bericht kannst du nur durch vollständiges Zurücksetzen leeren. Siehe [Bildschirmzeit für eine einzelne App löschen](/delete-screen-time-one-app/). Um neue Einträge zu verhindern, sind diese Möglichkeiten praktikabel:

- Nutze die App weniger oder wechsle zu einer werbefreien Version, falls der Entwickler eine anbietet.
- Wenn das Spiel offline funktioniert, spiele im Flugmodus. Ohne Verbindung kann die meiste Werbung nicht geladen werden.
- Lege ein Limit für die App selbst statt für die Domain fest. Dann endet auch die Werbezeit innerhalb der App mit deren Nutzung.

Die Domain in den Website-Beschränkungen von Bildschirmzeit zu sperren, ist keine verlässliche Lösung. Apps könnten nicht mehr laden, und die Zeit wurde ohnehin in der App verbracht.

## Ist das ein Zeichen für Schadsoftware oder Tracking?

Für sich genommen nicht. Es sind gewöhnliche Google-Dienste, die viele Apps laden. Wenn du dir wegen Accountzugriffen Sorgen machst, prüfe unter **Einstellungen > [dein Name]**, ob du alle Geräte kennst. Sorge außerdem für ein starkes Apple-Account-Passwort und aktivierte Zwei-Faktor-Authentifizierung. Eine Google-Domain in Bildschirmzeit ist kein Beleg dafür, dass jemand anderes dein iPhone benutzt.

## Häufige Fragen

### Warum erscheint googleads.g.doubleclick.net in Bildschirmzeit?

Aus demselben Grund: Eine App hat eine Google-Anzeige in einer Webansicht geladen. Bildschirmzeit erfasst die Domain wie eine Website. Die Quelle ist die App, die du zu dieser Stunde benutzt hast.

### Zählt Werbezeit zu meiner gesamten Bildschirmzeit?

Ja, wenn der Bildschirm eingeschaltet war. Zeit, die du mit dem Ansehen von Werbung verbringst, ist Bildschirmzeit. Sie kann unter der Domain, der App oder beiden stehen. Das ist einer der Gründe, warum [App-Zeiten nicht die Gesamtzeit ergeben](/screen-time-not-adding-up/).

### Erscheint das auch auf dem iPhone eines Kindes?

Ja. Eltern entdecken es häufig im Bericht ihres Kindes. Meist deutet es auf kostenlose Spiele mit Videowerbung hin, nicht darauf, dass das Kind Google besucht hat.

### Verschwindet der Eintrag von selbst?

Ja, zusammen mit dem restlichen Apple-Bericht. Bildschirmzeit bewahrt etwa vier Wochen Verlauf auf. Sobald die App keine Werbung mehr lädt, fallen alte Einträge mit der Zeit aus dem Bericht.
