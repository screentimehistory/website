---
title: Garder son historique Temps d’écran pour toujours (iPhone et Mac)
description: Temps d’écran efface les jours après environ quatre semaines. Pour les garder, enregistre chaque semaine avant : capture d’écran, relevé simple ou app qui sauvegarde chaque jour.
question: Comment garder mon historique Temps d’écran pour toujours ?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Enregistre-le avant qu’Apple ne le supprime.** Temps d’écran d’Apple ne garde qu’environ quatre semaines, et aucun réglage ne permet d’en garder plus. « Pour toujours » veut donc dire copier les données ailleurs au moins une fois toutes les quelques semaines : par capture d’écran, en les notant ou avec une app qui les enregistre automatiquement. Rien ne peut sauver les jours déjà disparus : plus tu commences tôt, plus ton historique sera long.

## Une routine hebdomadaire qui marche sans aucune app

1. Choisis un jour fixe, par exemple chaque lundi, et crée un rappel récurrent.
2. Sur iPhone, ouvre **Réglages > Temps d’écran > Moyenne quotidienne** (sous iOS 26 et versions antérieures : **Voir toute l’activité (apps et sites web)**).
3. Touche **Semaine** et remonte jusqu’à la semaine qui vient de se terminer.
4. Fais une capture d’écran du graphique avec le total et la moyenne quotidienne.
5. Fais défiler vers le bas et capture **Plus utilisées** et, si elles t’intéressent, **Activations** et **Notifications**.
6. Recopie le total et la moyenne quotidienne de la semaine dans un tableur ou une note : une ligne par semaine.
7. Range les captures dans un album Photos nommé « Temps d’écran » pour ne pas les perdre.

Sur Mac, le même rapport se trouve dans **menu Pomme > Réglages Système > Temps d’écran > Activité dans les apps et sur les sites web**. Choisis l’appareil dans le menu local **Appareil** pour que ton relevé reste cohérent.

Comme Apple garde environ quatre semaines, rater un lundi n’est pas grave. Rater un mois entier laisse un trou définitif.

## Tes options, comparées

### Les captures d’écran

Rapides et complètes pour ce qui est à l’écran, mais difficiles à rechercher ou à additionner ensuite. Bien comme sauvegarde en plus d’un relevé.

### Un relevé manuel

Un tableur avec la date, le total de la semaine, la moyenne quotidienne et tes trois apps les plus utilisées. Facile à totaliser par mois et par année et à mettre en graphique. Il ne contient que ce que tu saisis, donc le détail par app est souvent limité.

### Lire la base de données toi-même (Mac, avancé)

Sur Mac, les données Temps d’écran se trouvent dans des bases de données système comme [knowledgeC.db](/knowledgec-db-screen-time/). En donnant l’Accès complet au disque à Terminal, tu peux la copier, l’interroger avec `sqlite3` et enregistrer les résultats. Elle ne contient que les mêmes quelques semaines, donc il faut le refaire régulièrement, et Apple modifie le stockage d’une version de macOS à l’autre sans prévenir. [Export CSV du temps d’écran](/screen-time-csv-export/) explique la marche à suivre.

### Une app qui enregistre chaque jour

Une app Mac disposant de l’Accès complet au disque peut lire les mêmes données Temps d’écran et enregistrer chaque jour au fur et à mesure. Plus besoin de penser à chaque lundi, et tu gardes le détail par app.

## Ce qui peut casser ton historique

- **Désactiver Temps d’écran.** **Désactiver Activité dans les apps et sur les sites web** efface l’historique sur cet appareil. Enregistre d’abord ce dont tu as besoin.
- **Un nouvel appareil.** Un nouvel iPhone ou un nouveau Mac fait généralement repartir Temps d’écran de zéro, même après une restauration.
- **Changer de compte Apple.** Te déconnecter, ou utiliser Temps d’écran avec un autre compte, peut réinitialiser le rapport.
- **Partager entre les appareils désactivé.** Sans cette option, ton Mac ne voit pas l’utilisation de ton iPhone, donc tout enregistrement fait depuis le Mac ne couvre que le Mac.

La synchronisation iCloud de Temps d’écran n’est pas une sauvegarde. Elle partage la même fenêtre récente entre les appareils et supprime les anciens jours au même rythme.

## Ce que « pour toujours » ne peut pas inclure

Tu ne peux pas ajouter les jours antérieurs au moment où tu as commencé à enregistrer. Si tu as besoin de chiffres plus anciens, cherche d’anciennes captures d’écran dans Photos et Messages. Pour savoir ce qui peut ou non être récupéré, voir [temps d’écran d’il y a plusieurs mois](/see-screen-time-from-months-ago/).

## Ce que Screen Time History apporte

[Screen Time History](/) est une app Mac (macOS 14 ou version ultérieure) qui lit les mêmes données Temps d’écran et conserve chaque jour à partir de son installation, y compris ton iPhone si Partager entre les appareils est activé. L’historique est sauvegardé dans ton propre iCloud, et tu peux exporter le temps quotidien par app sur toute la période. Elle a besoin de l’Accès complet au disque et ne peut pas récupérer les jours supprimés avant son installation.
