---
title: Exporter les données Temps d’écran de son iPhone
description: L’iPhone n’a pas d’export Temps d’écran. Fais des captures ou un relevé à la main, ou synchronise-le sur un Mac avec Partager entre les appareils et exporte de là.
question: Comment exporter les données Temps d’écran de mon iPhone ?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**Il n’y a aucune option d’export sur iPhone.** Temps d’écran sous iOS n’a pas de bouton d’export, de partage ou de téléchargement, et les apps ne peuvent pas lire ses données brutes sur le téléphone. Tu as deux solutions pratiques : recopier le rapport à la main (captures d’écran ou relevé), ou activer **Partager entre les appareils** pour que l’utilisation de l’iPhone se synchronise sur un Mac, et récupérer les données sur le Mac. Dans les deux cas, tu n’obtiens qu’environ les quatre dernières semaines, car c’est tout ce qu’Apple conserve.

## Solution 1 : recopier le rapport à la main

1. Ouvre **Réglages > Temps d’écran** et touche **Moyenne quotidienne** (sous iOS 26 et versions antérieures : **Voir toute l’activité (apps et sites web)**).
2. Touche **Semaine** (ou **Jour** pour un jour précis).
3. Fais une capture d’écran du graphique avec le total et la moyenne quotidienne.
4. Fais défiler et capture **Plus utilisées**, **Activations**, **Première utilisation après activation** et **Notifications** selon tes besoins. Touche d’abord **Afficher plus** sous Plus utilisées pour voir la liste complète des apps.
5. Remonte aux semaines précédentes et recommence pour chaque semaine qui t’intéresse.
6. Si tu veux les chiffres dans un tableur, recopie-les depuis les captures. Texte en direct te permet de sélectionner et copier le texte d’une capture d’écran, ce qui accélère les choses.

Ça marche sur n’importe quel iPhone, sans ordinateur, et tu peux partager les captures directement depuis Photos. C’est en revanche long si tu veux le détail par app sur beaucoup de jours.

## Solution 2 : synchroniser sur un Mac et exporter depuis le Mac

Si tu as un Mac connecté au même compte Apple, le temps d’écran de ton iPhone peut s’y afficher :

1. Sur l’iPhone, ouvre **Réglages > Temps d’écran > Gérer le temps d’écran** et active **Partager entre les appareils** (sous iOS 26 et versions antérieures, l’option se trouve directement dans **Réglages > Temps d’écran**).
2. Sur le Mac, ouvre **menu Pomme > Réglages Système > Temps d’écran** et active **Partager entre les appareils** dans la partie basse de la fenêtre.
3. Laisse le temps à la synchronisation de se faire, puis sur le Mac ouvre **Activité dans les apps et sur les sites web** et choisis ton iPhone dans le menu local **Appareil**.

Une fois les données de l’iPhone sur le Mac, tu as plus d’options : les lire dans la base de données système avec `sqlite3`, ou utiliser une app Mac qui lit les données Temps d’écran. Voir [exporter les données Temps d’écran sur Mac](/export-screen-time-data-mac/) et le pas-à-pas [export CSV du temps d’écran](/screen-time-csv-export/).

Si l’iPhone n’apparaît jamais dans le menu des appareils, voir [Partager entre les appareils ne fonctionne pas](/share-across-devices-not-working/).

## Ce qui ne marche pas

- **Les sauvegardes de l’iPhone.** Une sauvegarde Finder ou iCloud n’est pas un export lisible de Temps d’écran, et la restaurer ne fait pas revenir les anciens rapports.
- **Les apps de l’App Store.** Les API Temps d’écran d’Apple permettent aux apps de fixer des limites et d’afficher une partie de l’utilisation dans leurs propres écrans, mais elles ne leur donnent pas l’historique brut d’utilisation à exporter.

## Questions fréquentes

### Peut-on exporter Temps d’écran en CSV depuis l’iPhone ?

Non. Temps d’écran sous iOS ne propose aucun export, ni CSV ni autre format de fichier. Le mieux que tu puisses faire sur le téléphone, c’est recopier les chiffres dans un tableur à partir de captures d’écran.

### Jusqu’à quand peut-on remonter ?

Uniquement aussi loin que Temps d’écran affiche encore, soit environ quatre semaines. Les jours plus anciens sont supprimés et aucune méthode ne permet de les exporter.

### Faut-il un Mac ?

Seulement pour la solution 2. Les captures d’écran et le relevé manuel fonctionnent avec l’iPhone seul.

### Les données de l’iPhone de mon enfant se synchroniseront-elles sur mon Mac ?

Pas de façon fiable. Partager entre les appareils synchronise les appareils connectés au même compte Apple, et ton enfant utilise le sien. Le partage familial te permet de consulter le rapport de ton enfant, mais pour garder ses chiffres, des captures d’écran de ce rapport restent la solution fiable.

## Ce que Screen Time History apporte

[Screen Time History](/) est une app Mac, donc elle suit la solution 2 : avec Partager entre les appareils activé, elle lit les données Temps d’écran de l’iPhone synchronisées sur le Mac, conserve chaque jour à partir de son installation et peut exporter le temps quotidien par app sur tout l’historique. Elle ne peut pas exporter les jours qu’Apple a supprimés avant son installation.
