---
title: Comment voir l’historique de Temps d’écran sur Mac
description: Sur Mac, l’historique se consulte dans Réglages Système > Temps d’écran, avec le menu Date. Il remonte à environ quatre semaines, pas davantage.
question: Comment consulter mon historique de Temps d’écran sur Mac ?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Ouvre Réglages Système > Temps d’écran > Activité dans les apps et sur les sites web, puis remonte le temps avec les flèches ou le menu local Date.** Tu peux consulter une journée ou une semaine entière, pour le Mac seul ou pour tous tes appareils. L’historique ne remonte qu’à environ quatre semaines : macOS supprime les journées plus anciennes. Aucun réglage, export ou exemplaire dans iCloud ne les conserve plus longtemps.

## Consulter les jours et semaines précédents sur Mac

1. Choisis **menu Pomme** > **Réglages Système**, puis clique sur **Temps d’écran** dans la barre latérale.
2. Clique sur **Activité dans les apps et sur les sites web**.
3. Dans le menu local **Appareil**, choisis ce Mac, ton iPhone ou **Tous les appareils**.
4. Utilise les **flèches gauche et droite** pour avancer ou reculer d’un jour, ou ouvre le **menu local Date** et choisis une semaine, par exemple **Semaine dernière**.
5. Sous le graphique, utilise le menu local **Afficher** pour passer des apps aux catégories, puis clique sur une app pour voir sa durée sur la période.
6. Clique sur **Aujourd’hui** pour revenir au jour en cours.

Pour l’historique des activations et des notifications, reviens au volet Temps d’écran et ouvre **Activations** ou **Notifications** : les commandes de date sont similaires.

Si ton iPhone n’apparaît pas dans le menu local **Appareil**, active **Partager entre les appareils** sur l’iPhone et le Mac. Les étapes sont dans [Temps d’écran sur Mac](/screen-time-on-mac/).

## Jusqu’où remonte l’historique, et pourquoi

Apple ne publie pas de durée précise, mais le rapport du Mac conserve à peu près les mêmes quatre semaines que l’iPhone. Quand une journée devient trop ancienne, elle disparaît de Réglages Système et de la base de données sous-jacente. Il n’y a pas de vue mensuelle ou annuelle : le rapport Apple seul ne permet donc pas de répondre à « combien ai-je utilisé mon Mac en mars ? ». Plus de détails : [jusqu’où remonte Temps d’écran](/see-screen-time-from-months-ago/).

## Où l’historique est stocké sur le disque

Sur Mac, les données de Temps d’écran sont dans des bases système, pas dans un fichier que tu peux simplement ouvrir. Historiquement, la principale est `knowledgeC.db`, dans `~/Library/Application Support/Knowledge/`. L’usage des apps se trouve dans la table `ZOBJECT`, sous des noms de flux comme `/app/usage`. Depuis macOS 13, Apple enregistre aussi une grande partie de ces données dans Biome (`~/Library/Biome`), dont les formats ne sont pas documentés et changent selon les versions.

Lire ces fichiers demande d’accorder l’accès complet au disque à Terminal ou à un autre outil. Si tu essaies, copie d’abord le fichier et interroge la copie. Les enregistrements couvrent la même courte période : tu ne retrouveras donc pas d’historique plus ancien par ce moyen. Consulte [knowledgeC.db et Temps d’écran](/knowledgec-db-screen-time/).

## Questions fréquentes

### Peut-on exporter l’historique de Temps d’écran depuis un Mac ?

Pas depuis Réglages Système : il n’y a pas de bouton d’export. Tu peux faire des captures d’écran, recopier les chiffres, interroger toi-même la base ou utiliser une app qui la lit. Consulte [exporter les données de Temps d’écran sur Mac](/export-screen-time-data-mac/).

### Pourquoi mon Mac affiche-t-il moins de jours que mon iPhone ?

Chaque appareil conserve sa propre période, à partir de l’activation de Temps d’écran sur cet appareil. Si tu as activé récemment Temps d’écran ou Partager entre les appareils sur le Mac, réinitialisé le Mac ou connecté un autre compte Apple, il aura moins de données à afficher.

### Une sauvegarde Time Machine conserve-t-elle l’ancien historique de Temps d’écran ?

Une sauvegarde Time Machine peut contenir des copies de ces bases système, mais Apple ne propose aucun moyen de restaurer l’historique de Temps d’écran à partir de celles-ci. Remplacer les bases système à la main peut causer des problèmes. Ne compte pas sur Time Machine pour conserver cet historique.

## Ce que Screen Time History apporte

[Screen Time History](/) est une app Mac qui lit ces mêmes données avec ton autorisation (accès complet au disque) et conserve chaque journée dès son installation. Tu disposes ainsi de vues par mois et par année, de moyennes quotidiennes, du temps par app et d’un export de tout ton historique. Si Partager entre les appareils est activé, ton iPhone est inclus. L’app ne peut pas restaurer les journées supprimées par macOS avant son installation.
