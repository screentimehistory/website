---
title: Exporter les données Temps d’écran sur Mac
description: Temps d’écran sur Mac n’a pas de bouton d’export. Recopie le rapport, interroge la base système avec sqlite3 après l’Accès complet au disque, ou passe par une app.
question: Comment exporter les données Temps d’écran sur mon Mac ?
updated: 2026-12-01
related: export-screen-time-data-iphone, mac-screen-time-history
faq: true
---
**Réglages Système ne permet pas d’exporter Temps d’écran.** La fenêtre Temps d’écran du Mac n’a aucune option d’export, de partage ou d’enregistrement. Pour récupérer les données, tu peux recopier le rapport à la main, lire toi-même la base de données sous-jacente avec Terminal, ou utiliser une app qui lit les données Temps d’écran. Toutes ces méthodes ne donnent accès qu’à ce qu’Apple conserve encore, soit à peu près les quatre dernières semaines.

## Option 1 : recopier le rapport depuis Réglages Système

1. Choisis **menu Pomme > Réglages Système** et clique sur **Temps d’écran** dans la barre latérale.
2. Clique sur **Activité dans les apps et sur les sites web**.
3. Choisis un appareil, ou **Tous les appareils**, dans le menu local **Appareil**.
4. Utilise le menu local de date pour passer d’un jour à une semaine, et les flèches pour remonter dans le temps.
5. Utilise le menu local **Afficher** sous le graphique pour lister les apps ou les catégories.
6. Fais une capture d’écran (**Maj + Cmd + 4**, puis fais glisser sur la fenêtre) ou recopie les chiffres dans un tableur.

Les fenêtres **Notifications** et **Activations** de Temps d’écran se recopient de la même façon. La page d’Apple [Afficher les réglages « Activité dans les apps et sur les sites web » dans « Temps d’écran » sur Mac](https://support.apple.com/guide/mac-help/view-app-website-activity-settings-screen-mchle37ec855/mac) explique chaque commande.

Ça suffit pour quelques totaux hebdomadaires. Pour des chiffres par app sur de nombreux jours, ça devient long.

## Option 2 : lire la base de données toi-même (avancé)

macOS enregistre l’utilisation des apps dans des bases de données système, la plus connue étant `knowledgeC.db`, à l’emplacement `~/Library/Application Support/Knowledge/knowledgeC.db`. C’est un fichier SQLite, et macOS inclut l’outil en ligne de commande `sqlite3` : tu peux donc l’interroger et enregistrer le résultat.

Les grandes étapes :

- Donne l’Accès complet au disque à Terminal dans **Réglages Système > Confidentialité et sécurité > Accès complet au disque**. Sans ça, macOS empêche Terminal de lire le fichier.
- Copie la base de données (et les fichiers à côté dont le nom se termine par `-wal` et `-shm`) dans un dossier à toi. Ne travaille que sur la copie.
- Lance une requête qui additionne l’utilisation par app et par jour, et convertis les horodatages, qui comptent les secondes depuis le 1er janvier 2001.

Les commandes complètes, avec un exemple de requête, sont sur [export CSV du temps d’écran](/screen-time-csv-export/). La signification des tables est expliquée sur [knowledgeC.db et Temps d’écran](/knowledgec-db-screen-time/).

Connais les limites avant de commencer. Apple ne documente pas ces bases de données. Depuis macOS 13, une bonne partie des données d’utilisation est aussi enregistrée dans un stockage plus récent appelé Biome (sous `~/Library/Biome`), donc `knowledgeC.db` ne contient pas forcément tout ce qu’affiche le rapport Temps d’écran, et tes totaux peuvent ne pas correspondre exactement à ceux d’Apple. Le format peut changer à chaque mise à jour de macOS, et les enregistrements couvrent la même courte période que le rapport.

## Option 3 : une app qui lit les données Temps d’écran

Une app disposant de l’Accès complet au disque peut faire la lecture à ta place, enregistrer chaque jour et l’exporter plus tard. L’Accès complet au disque est indispensable, car c’est le seul moyen par lequel macOS laisse une app lire les données Temps d’écran.

## Inclure ton iPhone

Le Mac n’a l’utilisation de ton iPhone que si **Partager entre les appareils** est activé à la fois sur l’iPhone (**Réglages > Temps d’écran**) et sur le Mac (**Réglages Système > Temps d’écran**), avec le même compte Apple. L’iPhone apparaît alors dans le menu local **Appareil** et son utilisation est disponible sur le Mac. Voir [exporter depuis l’iPhone](/export-screen-time-data-iphone/).

## Questions fréquentes

### Est-ce risqué de donner l’Accès complet au disque à Terminal ?

Ça permet à tout ce que tu lances dans Terminal de lire des fichiers protégés : accorde-le seulement le temps nécessaire, puis désactive-le dans **Confidentialité et sécurité > Accès complet au disque**. Interroger une copie de la base ne modifie pas tes données Temps d’écran.

### Pourquoi je ne peux pas exporter des données plus anciennes ?

Parce qu’elles n’existent plus. Apple supprime les données Temps d’écran au bout d’environ quatre semaines, du rapport comme des enregistrements sous-jacents.

### Peut-on exporter Temps d’écran pour une seule app ?

Oui : avec la base de données, tu peux filtrer la requête sur l’identifiant de bundle de l’app. Dans Réglages Système, choisis l’app dans le menu local **Afficher** et recopie ses chiffres.

## Ce que Screen Time History apporte

[Screen Time History](/) est une app Mac pour macOS 14 ou version ultérieure qui lit les données Temps d’écran grâce à l’Accès complet au disque, conserve chaque jour à partir de son installation (iPhone compris si Partager entre les appareils est activé) et exporte le temps quotidien par app sur tout l’historique. Elle ne peut pas exporter les jours qu’Apple a supprimés avant que tu l’installes.
