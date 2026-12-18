---
title: "AuthKitUIService in Bildschirmzeit: Was ist das und warum so viele Stunden?"
description: AuthKitUIService gehört zu Apples Anmeldefenstern auf dem iPhone, nicht zu einer installierten App. Stundenlange Einträge deuten meist auf Zählfehler hin.
question: Was bedeutet AuthKitUIService in der Bildschirmzeit meines iPhones?
updated: 2026-12-11
related: user-authentication-screen-time, screen-time-24-hours, is-screen-time-accurate, why-is-my-screen-time-so-high, screen-time-not-adding-up, imasdk-googleapis-screen-time
faq: true
---
**AuthKitUIService ist ein Bestandteil von iOS, keine von jemandem installierte App. Der Name verweist auf Apples Anmeldesystem: Der Dienst zeigt Fenster an, in denen du deinen Apple Account bestätigst, etwa Passwortabfragen und Anmeldedialoge.** Apple dokumentiert nicht, warum er in Bildschirmzeit auftaucht. Viele iPhone-Nutzer berichten aber seit iOS 18 von solchen Einträgen, manchmal mit Minuten, manchmal mit Stunden ([Apple Community](https://discussions.apple.com/thread/255827083)). Ein paar Minuten sind normal. Stunden bedeuten meist, dass Bildschirmzeit etwas falsch zuordnet. Üblicherweise helfen ein iOS-Update oder ein Neustart.

## Wo du den Eintrag findest

Er erscheint in der App-Liste deines Bildschirmzeit-Berichts, meist mit einem leeren oder allgemeinen Symbol:

- **iOS 27:** Einstellungen > Bildschirmzeit > **Durchschnitt/Tag**, dann zur App-Liste scrollen.
- **iOS 26 und älter:** Einstellungen > Bildschirmzeit > **Alle App- & Website-Aktivitäten anzeigen**.

Möglicherweise siehst du auch ähnliche Systemeinträge wie **Authentication Services UI** oder **FamilyControlsAuthenticationUI**. Auch das sind Systemfenster, keine versteckten Apps.

## Was die verwandten Einträge vermutlich bedeuten

| Eintrag | Was vermutlich dahintersteckt |
|---|---|
| AuthKitUIService | Anmelde- und Passwortdialoge für den Apple Account |
| Authentication Services UI | Anmeldedialoge, die Apps über iOS öffnen, etwa „Mit Apple anmelden“ oder Passkeys |
| FamilyControlsAuthenticationUI | Die Berechtigungsabfrage, wenn du einer App die Nutzung der Bildschirmzeit-Funktionen erlaubst. Ein Entwickler berichtet, dass der Eintrag bei persönlichen Accounts erscheint, nachdem einer App diese Erlaubnis gegeben wurde ([Apple Developer Forums](https://developer.apple.com/forums/thread/719587)) |
| User Authentication | Fenster für Face ID, Touch ID und den Gerätecode; siehe [User Authentication in Bildschirmzeit](/user-authentication-screen-time/) |

Apple hat keine Liste veröffentlicht. Verstehe die Tabelle deshalb als naheliegende Deutung der Namen und Nutzerberichte, nicht als offizielle Definitionen.

## Warum dort Stunden stehen können

Nutzer berichten von einigen Mustern:

- **Die Zeit entspricht der einer anderen App.** Ein Nutzer bemerkte, dass die Zeit von AuthKitUIService fast genau mit der einer anderen App übereinstimmte ([Apple Community](https://discussions.apple.com/thread/256039077)). Das spricht dafür, dass die Zeit dem falschen Eintrag zugerechnet wird, nicht dafür, dass ein Anmeldefenster stundenlang offen war.
- **Eine hängengebliebene Abfrage.** Ein im Hintergrund offen gebliebener Anmeldedialog kann weiter Zeit erfassen, etwa eine Apple-Account-Passwortabfrage, die du weggeklickt hast.
- **Ein Fehler in einer bestimmten iOS-Version.** Eine Antwort in der Apple Community bezeichnete es als wahrscheinlichen Fehler und empfahl ein iOS-Update ([Apple Community](https://discussions.apple.com/thread/255827083)). Manche Nutzer sehen den Dienst auch unter Batterie mit hoher Nutzung ([Apple Community](https://discussions.apple.com/thread/256059429)).

## Was du tun kannst

1. **Aktualisiere iOS** unter Einstellungen > Allgemein > Softwareupdate.
2. **Starte das iPhone neu.**
3. **Erledige offene Anmeldeabfragen.** Öffne Einstellungen und tippe auf deinen Namen. Wenn nach deinem Apple-Account-Passwort gefragt wird, gib es ein. Prüfe, ob in Einstellungen ein Hinweis „Apple Account-Einstellungen aktualisieren“ steht.
4. **Vergleiche die Zeit mit den anderen Apps.** Hat AuthKitUIService dieselbe Zeit wie eine andere App, gehört die tatsächliche Nutzung vermutlich zu dieser App.
5. **Wenn nach einem Update weiterhin Stunden angezeigt werden:** Nutzer berichten, dass Aus- und Einschalten von **Geräteübergreifend teilen** geholfen hat. Nicht bei allen blieb der Erfolg bestehen.

Du kannst den Eintrag nicht einzeln ausblenden oder löschen. Bildschirmzeit bietet kein Löschen pro App. Siehe [Eine einzelne App aus Bildschirmzeit löschen](/delete-screen-time-one-app/).

## Ist das ein Virus oder meldet sich jemand an?

Dafür gibt es keinen Hinweis. Es ist der Name eines integrierten Prozesses. Ihn zu sehen bedeutet nicht, dass sich jemand anderes bei deinem Account anmeldet. Wenn du dir Sorgen machst, prüfe die unter Einstellungen > dein Name aufgeführten Geräte und ändere dein Apple-Account-Passwort, falls du ein unbekanntes Gerät findest.

## Häufige Fragen

### Zählt AuthKitUIService zu meiner gesamten Bildschirmzeit?

Ja, der Eintrag erhöht die Tagesgesamtzeit wie jeder andere. Zeigt er Stunden an, ist wahrscheinlich auch deine Gesamtzeit zu hoch. Siehe [Warum die Bildschirmzeit nicht aufgeht](/screen-time-not-adding-up/).

### Warum erscheint der Eintrag auch auf meinem Mac?

Bei aktiviertem „Geräteübergreifend teilen“ erscheinen Einträge eines Geräts im gemeinsamen Bericht. Stelle den Gerätefilter auf ein einzelnes Gerät, um zu sehen, woher der Eintrag stammt.

### Wird Apple das beheben?

Apple hat sich nicht öffentlich dazu geäußert. Nach manchen Updates werden die Berichte seltener, nach anderen tauchen sie wieder auf.

## Wo Screen Time History hilft

Wenn ein Systemeintrag manche Tage immer wieder aufbläht, hilft ein Blick über Monate statt nur auf die letzten Wochen. [Screen Time History](/) ist eine kostenlose Mac-App, die ab dem Tag der Installation jeden Tag deiner Bildschirmzeit vom Mac speichert, bei aktiviertem „Geräteübergreifend teilen“ auch vom iPhone. Die Gesamtzeiten pro App lassen sich exportieren. Apples Zahlen korrigieren oder Tage vor der Installation wiederherstellen kann sie nicht.
