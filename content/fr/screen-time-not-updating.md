---
title: Temps d’écran ne se met pas à jour : comment le débloquer
description: Temps d’écran peut rester figé après une mise à jour ou si la synchronisation tarde. Redémarre, mets l’appareil à jour et vérifie le partage entre appareils.
question: Pourquoi mon temps d’écran ne se met-il plus à jour ?
updated: 2026-12-01
related: screen-time-not-showing-apps, share-across-devices-not-working, screen-time-wrong, screen-time-reset-after-ios-update, screen-time-on-mac
schema: howto
---
**Il s’agit généralement d’un retard, pas d’une perte de données.** Sur l’appareil lui-même, Temps d’écran s’actualise normalement en quelques minutes. Mais le rapport peut se figer après une mise à jour, quand la batterie est faible ou quand l’usage d’un autre appareil n’a pas encore été synchronisé. Un redémarrage suffit dans la plupart des cas sur un seul appareil. Si les chiffres bloqués concernent un autre appareil — ton iPhone vu depuis le Mac, ou celui d’un enfant vu depuis l’appareil d’un parent — la cause est presque toujours la synchronisation, qui peut avoir plusieurs heures de retard.

## Relancer la mise à jour de Temps d’écran

1. Ferme complètement Réglages (ou Réglages Système sur Mac), puis rouvre l’app. Le rapport ne s’actualise pas toujours quand il est déjà ouvert.
2. Vérifie que **Activité dans les apps et sur les sites web** est toujours activé dans **Réglages** > **Temps d’écran**.
3. Redémarre l’appareil.
4. Installe les mises à jour disponibles dans **Réglages** > **Général** > **Mise à jour logicielle** (sur Mac : **Réglages Système** > **Général** > **Mise à jour de logiciels**).
5. Vérifie la date et l’heure : active **Réglage automatique** dans **Réglages** > **Général** > **Date et heure**.
6. Pour les données d’un autre appareil, connecte les deux au Wi-Fi, déverrouille-les et laisse-leur un peu de temps. Vérifie que **Partager entre les appareils** est activé dans les réglages de Temps d’écran sur les deux.

## Pourquoi Temps d’écran cesse de s’actualiser

### La synchronisation entre appareils tarde

L’usage des autres appareils passe par iCloud. Apple ne garantit aucun délai : en pratique, cela peut prendre de quelques minutes à de nombreuses heures. Un appareil en veille, hors ligne ou presque déchargé peut n’envoyer ses données que plus tard. C’est la raison la plus fréquente quand le Mac affiche encore le total de l’iPhone d’il y a plusieurs heures.

### Le mode économie d’énergie et les limites en arrière-plan

Le mode économie d’énergie réduit l’activité en arrière-plan, y compris certaines synchronisations. Des témoignages de la communauté suggèrent que la synchronisation de Temps d’écran peut ralentir quand il est activé. Apple ne le documente pas spécifiquement pour Temps d’écran : considère donc cela comme un facteur probable, pas confirmé.

### Juste après une mise à jour d’iOS ou de macOS

De nombreuses personnes signalent un rapport figé ou vide pendant environ une journée après une mise à jour majeure. Un redémarrage, et parfois simplement un peu de temps, suffit généralement à le rétablir. Quand un correctif existe, il arrive souvent dans une mise à jour mineure ultérieure : continue donc à les installer.

### Un changement de date, d’heure ou de fuseau horaire

Si l’horloge a changé brusquement, Temps d’écran peut classer l’usage dans la mauvaise journée, donnant l’impression que le total d’aujourd’hui ne bouge plus. Un voyage avec changement de fuseau horaire peut avoir le même effet pendant une journée.

### Le rapport d’un enfant reste bloqué

Avec le partage familial, l’appareil de l’enfant doit être en ligne et connecté au compte Apple de l’enfant pour que le parent voie les nouveaux chiffres. La première chose à essayer est de redémarrer l’appareil de l’enfant.

## En dernier recours

Si le rapport ne bouge plus depuis plusieurs jours :

- Déconnecte-toi de ton compte Apple, puis reconnecte-toi (Réglages > ton nom > **Déconnexion**). Cela peut réinitialiser Temps d’écran sur cet appareil.
- Désactive puis réactive **Activité dans les apps et sur les sites web**. Ce conseil revient souvent sur les forums de la communauté Apple et relance bien les rapports, mais supprime l’historique sur cet appareil.
- Contacte l’assistance Apple si aucune des deux méthodes ne fonctionne.

Avant d’essayer, fais des captures de tout ce que tu souhaites conserver. Si le rapport est vide plutôt que figé, consulte [Temps d’écran n’affiche rien](/screen-time-not-showing-apps/).

## Ce que Screen Time History apporte

[Screen Time History](/) lit les données de Temps d’écran présentes sur ton Mac : l’app affiche ce qu’Apple a enregistré et synchronisé, avec les mêmes délais. Les journées de l’iPhone apparaissent une fois synchronisées sur le Mac. Ce qu’elle ajoute, c’est la conservation des journées enregistrées, dès son installation. Une réinitialisation du Mac en dernier recours n’efface donc pas l’historique déjà sauvegardé dans l’app.
