---
title: Bildschirmzeit synchronisiert nicht? Geräteübergreifend teilen prüfen
description: „Geräteübergreifend teilen“ braucht denselben Apple Account und muss auf jedem Gerät aktiv sein. Stimmt beides, ist die Synchronisierung oft nur verzögert.
question: Warum funktioniert „Geräteübergreifend teilen“ bei der Bildschirmzeit nicht?
updated: 2026-12-01
related: screen-time-on-mac, screen-time-not-updating, screen-time-not-showing-apps, mac-screen-time-history, screen-time-wrong
schema: howto
---
**Prüfe zuerst zwei Dinge: denselben Apple Account und den Schalter auf jedem Gerät.** „Geräteübergreifend teilen“ fasst nur Geräte zusammen, die mit demselben Apple Account angemeldet sind. Laut Apple muss die Option auf jedem gewünschten Gerät einzeln aktiviert werden. Stimmt beides, liegt es meist an einer Verzögerung: Die Nutzung wird über iCloud synchronisiert und kann Stunden hinterherhinken, besonders wenn ein Gerät im Ruhezustand, offline oder im Stromsparmodus ist.

## Geräteübergreifend teilen richtig einrichten

1. Öffne auf dem iPhone **Einstellungen** und tippe oben auf deinen Namen. Notiere die E-Mail-Adresse des Apple Account.
2. Öffne auf dem Mac **Systemeinstellungen** und klicke oben in der Seitenleiste auf deinen Namen. Prüfe, ob es derselbe Apple Account ist.
3. Öffne auf dem iPhone **Einstellungen** > **Bildschirmzeit** > **Bildschirmzeit verwalten** und aktiviere **Geräteübergreifend teilen** (bis iOS 26: unter **Einstellungen** > **Bildschirmzeit** nach unten scrollen).
4. Öffne auf dem Mac **Systemeinstellungen** > **Bildschirmzeit**, scrolle nach unten und aktiviere **Geräteübergreifend teilen**.
5. Prüfe, ob **App- & Websiteaktivität** auf beiden Geräten aktiviert ist.
6. Verbinde beide Geräte mit WLAN, entsperre sie und lass ihnen etwas Zeit.
7. Öffne auf dem Mac **App- & Websiteaktivität** und sieh nach, ob dein iPhone im Einblendmenü **Gerät** steht.

Wiederhole die Schritte 3 und 5 auf jedem iPad, das du einbeziehen möchtest.

## Was häufig schiefläuft

### Unterschiedliche Apple Accounts

Der häufigste Unterschied: Auf dem Mac ist ein anderer Account angemeldet als auf dem iPhone – ein alter, ein beruflicher oder der eines Familienmitglieds. Die Bildschirmzeit kann sie nicht zusammenfassen. Kindergeräte sind ein eigener Fall: Sie erscheinen bei Eltern über die Familienfreigabe, nicht über „Geräteübergreifend teilen“.

### Der Schalter ist nur auf einem Gerät aktiviert

Wenn du ihn auf dem iPhone einschaltest, wird er nicht auch auf dem Mac eingeschaltet. Apples Anleitung sagt ausdrücklich, dass jedes Gerät die Option benötigt.

### Verzögerte Synchronisierung

Es gibt keinen festen Synchronisierungsrhythmus. Ein Mac zeigt vielleicht die iPhone-Nutzung von früher am Tag oder erst heute die gestrige Summe. Steht das iPhone im Einblendmenü **Gerät**, aber mit alten Zahlen, gib ihm Zeit, bevor du etwas änderst. Gesperrte Geräte, Geräte im Ruhezustand oder im Stromsparmodus synchronisieren tendenziell später. Der letzte Punkt stammt aus Community-Berichten, nicht aus Apples Dokumentation.

### Weit auseinanderliegende Softwareversionen

Sehr unterschiedliche iOS- und macOS-Versionen können sich uneinheitlich verhalten. Beide auf aktuelle Versionen zu bringen ist die einfachste Lösung.

### iCloud-Probleme

Hat iCloud selbst auf einem Gerät Probleme – etwa eine ausstehende Anmeldung oder neue Bedingungen, die du in den Einstellungen akzeptieren musst –, kann auch die Bildschirmzeit-Synchronisierung stehen bleiben. Prüfe Hinweise unter deinem Namen in Einstellungen und Systemeinstellungen.

## Wenn es weiterhin nicht synchronisiert

Diese Schritte werden häufig in Apples Community-Foren empfohlen, sind aber keine offiziellen Anweisungen von Apple:

- Schalte **Geräteübergreifend teilen** auf beiden Geräten aus, starte sie neu und schalte es wieder ein.
- Melde dich auf dem Mac vom Apple Account ab und wieder an. Das kann die Bildschirmzeit auf dem Mac zurücksetzen.
- Schalte als letzten Ausweg die App- & Websiteaktivität aus und wieder ein. Das löscht den Verlauf dieses Geräts. Sichere deshalb vorher Screenshots.

Denk daran: Auch synchronisierte Daten unterliegen Apples Grenze von etwa vier Wochen. „Geräteübergreifend teilen“ ist kein Langzeitarchiv. Siehe [Bildschirmzeit-Verlauf auf dem Mac](/mac-screen-time-history/).

## Wo Screen Time History hilft

[Screen Time History](/) ist für die iPhone-Daten auf „Geräteübergreifend teilen“ angewiesen: Die App liest die zum Mac synchronisierte iPhone-Nutzung. Diese Synchronisierung muss also zuerst funktionieren. Sobald sie das tut, bewahrt die App jeden synchronisierten Tag ab der Installation auf, iPhone und Mac nebeneinander, statt ihn nach etwa vier Wochen zu verlieren.
