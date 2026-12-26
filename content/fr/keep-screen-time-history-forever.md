---
title: Comment conserver son historique de temps d’écran sans limite ?
description: Apple supprime le temps d’écran après environ quatre semaines. Conserve-le avant avec des captures, un tableau ou une app Mac qui l’enregistre chaque jour.
question: Comment garder mon historique de temps d’écran pour toujours ?
updated: 2026-12-19
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac
schema: howto
---
**Enregistre les données avant qu’Apple les supprime.** Temps d’écran ne conserve qu’environ quatre semaines, et aucun réglage ne permet d’allonger cette durée. Garder l’historique « pour toujours », c’est donc le copier ailleurs au moins toutes les quelques semaines : en captures d’écran, dans des notes ou avec une app qui l’enregistre automatiquement. Rien ne peut sauvegarder les jours déjà disparus. Plus tu commences tôt, plus ton historique sera long.

## Une routine hebdomadaire sans aucune app supplémentaire

1. Choisis un jour fixe, par exemple le lundi, et crée un rappel récurrent.
2. Sur l’iPhone, ouvre **Réglages > Temps d’écran > Moyenne quotidienne** (sous iOS 26 et les versions antérieures : **Voir toute l’activité (apps et sites web)**).
3. Touche **Semaine** et balaie le graphique pour revenir à la semaine qui vient de se terminer.
4. Fais une capture du graphique avec le total et la moyenne quotidienne.
5. Fais défiler vers le bas et capture **Les plus utilisées**, puis **Activations** et **Notifications** si ces données t’intéressent.
6. Recopie le total de la semaine et la moyenne quotidienne dans un tableur ou une note : une ligne par semaine.
7. Range les captures dans un album Photos nommé « Temps d’écran » pour les retrouver facilement.

Sur Mac, le même rapport se trouve dans **menu Pomme > Réglages Système > Temps d’écran > Activité dans les apps et sur les sites web**. Choisis l’appareil dans le menu local **Appareil** pour garder des données comparables d’une semaine à l’autre.

Comme Apple conserve environ quatre semaines, rater un lundi n’est pas grave. Rater un mois entier laisse un trou définitif.

## Les différentes méthodes

### Les captures d’écran

Elles sont rapides à faire et conservent tout ce qui est visible à l’écran. En revanche, elles se prêtent mal aux recherches et aux calculs par la suite. C’est un bon complément à un tableau.

### Un suivi manuel

Un tableau avec la date, le total hebdomadaire, la moyenne quotidienne et tes trois apps les plus utilisées. Il permet facilement de calculer des totaux mensuels ou annuels et de tracer des graphiques. Il ne contient que ce que tu saisis : le détail par app reste donc généralement limité.

### Lire soi-même la base de données (Mac, niveau avancé)

Sur Mac, les données Temps d’écran se trouvent dans des bases système comme [knowledgeC.db](/knowledgec-db-screen-time/). En accordant l’Accès complet au disque à Terminal, tu peux copier la base, l’interroger avec `sqlite3` et enregistrer les résultats. Elle ne contient que les mêmes quelques semaines : il faut répéter l’opération régulièrement. Apple change aussi le stockage d’une version de macOS à l’autre sans prévenir. La page [Exporter les données Temps d’écran sur Mac](/export-screen-time-data-mac/) explique la méthode.

### Une app qui enregistre chaque jour

Une app Mac disposant de l’Accès complet au disque peut lire les mêmes données Temps d’écran et conserver chaque journée au fil du temps. Plus besoin de penser au relevé du lundi, et le détail par app est conservé.

## Ce qui peut interrompre ton historique

- **Désactiver Temps d’écran.** **Désactiver Activité dans les apps et sur les sites web** efface l’historique de l’appareil et désactive les rapports, Programme de temps d’écran et Temps accordés (sous iOS 26 et les versions antérieures : Temps d’arrêt et Limites d’app). Si tu réactives la fonction, le rapport repart de zéro. Une personne qui connaît ton code Temps d’écran, ou le responsable du groupe familial, peut aussi la désactiver. Enregistre d’abord ce que tu veux garder.
- **Un nouvel appareil.** Sur un nouvel iPhone ou Mac, Temps d’écran repart généralement de zéro, même après une restauration.
- **Un changement de compte Apple.** Se déconnecter ou utiliser Temps d’écran avec un autre compte peut réinitialiser le rapport.
- **Partager entre les appareils est désactivé.** Ton Mac ne peut alors pas voir l’utilisation de ton iPhone. Une sauvegarde faite depuis le Mac ne couvre donc que le Mac.

La synchronisation de Temps d’écran par iCloud n’est pas une sauvegarde. Elle partage la même courte période entre les appareils et supprime les anciens jours au même rythme.

## Ce qu’une sauvegarde de l’appareil ne conservera pas

Une sauvegarde iCloud ou sur ordinateur de ton iPhone ne permet pas de retrouver les anciens rapports de façon fiable, même si les limites sont transférées vers un nouveau téléphone. Time Machine copie les fichiers du Mac, mais restaurer les bases protégées de Temps d’écran n’est pas une méthode prise en charge pour rouvrir d’anciens rapports. Enregistre les semaines encore visibles avant d’effacer un appareil, de changer de compte ou d’installer une mise à jour majeure si tu as déjà rencontré des problèmes. Voir [Temps d’écran sur un nouvel iPhone](/screen-time-new-iphone/).

## Ajouter un journal et un objectif mesurable

Apple n’a pas de fonction de suivi des objectifs. Pour avoir un point de départ, conserve deux semaines complètes de moyennes quotidiennes, d’apps les plus utilisées et d’activations, en gardant la même sélection d’appareils. Choisis un ou deux objectifs : moins de 45 minutes par jour sur les apps de réseaux sociaux, 30 minutes de moins que ta moyenne actuelle, ou moins de 60 activations. Ce sont des exemples, pas des seuils de santé.

Copie cette fiche hebdomadaire dans une note ou un carnet :

```
Week of: ____
Device(s): iPhone / Mac / All Devices
Daily average: ____   Previous week: ____
Top 3 apps and time: ____
Pickups/day: ____   First app after pickup: ____
Heaviest time of day: ____
What happened this week: ____
Best use of screen time: ____
Time I'd rather have spent differently: ____
One thing to try next week: ____
Goal met: ____
```

Reste bref. Si tu testes un changement, ajoute un total quotidien et un mot comme « voyage » ou « échéance ». Chaque mois, relis quatre fiches : la moyenne a-t-elle changé ? Le temps s’est-il déplacé d’une app à l’autre ? Le changement a-t-il été utile ? Si tu rates presque toujours l’objectif, réduis-le ou change de méthode. Ne remplis pas les semaines oubliées de mémoire : laisse un trou quand Apple n’a plus les données. [Comprendre les statistiques Temps d’écran](/screen-time-stats-explained/) aide à lire les chiffres ; le défi de 30 jours propose un cadre.

## Si ton historique a déjà disparu

Ouvre **Réglages > Temps d’écran > Moyenne quotidienne** (sous iOS 26 et les versions antérieures : **Voir toute l’activité (apps et sites web)**), ou **Réglages Système > Temps d’écran > Activité dans les apps et sur les sites web** sur Mac. Choisis **Semaine** et remonte dans les dates.

- **Seules les anciennes semaines manquent :** c’est l’expiration normale des données. Si tout manque avant une date précise, Temps d’écran a peut-être été réinitialisé ce jour-là.
- **Aujourd’hui ou cette semaine reste vide ou figé :** il peut s’agir d’un problème de rapport ou de synchronisation, plutôt que de données supprimées. Sur Mac, l’absence de l’iPhone dans le menu **Appareil** indique un problème de partage. Vérifie **Partager entre les appareils** sur chaque appareil et utilise le même compte Apple.
- **Le rapport s’est vidé après une mise à jour :** certaines personnes le signalent après des mises à jour majeures d’iOS ou de macOS, même si Apple ne le documente pas. Le rapport se remplit souvent au cours de la journée suivante ; les jours réellement supprimés restent perdus.
- **Des jours se sont décalés après un voyage ou un changement d’heure :** l’utilisation peut être rattachée à un autre jour plutôt qu’absente. Active **Réglages > Général > Date et heure > Réglage automatique** pour éviter les changements d’heure manuels.

L’assistance Apple n’a pas de copie séparée des données d’utilisation supprimées à restaurer. Une ancienne sauvegarde n’est pas non plus un moyen fiable de les récupérer.

## Ce que « pour toujours » ne peut pas inclure

Tu ne peux pas ajouter les jours antérieurs au début de tes sauvegardes. Si tu cherches des chiffres plus anciens, regarde dans Photos et Messages si tu as gardé des captures. Pour savoir ce qu’il est possible de retrouver, consulte [le temps d’écran d’il y a plusieurs mois](/see-screen-time-from-months-ago/).

## Ce que Screen Time History apporte

[Screen Time History](/) est une app Mac pour macOS 14 ou version ultérieure. Elle lit les mêmes données Temps d’écran et conserve chaque journée à partir de son installation, y compris l’iPhone si Partager entre les appareils est activé. L’historique est sauvegardé dans ton propre iCloud, et tu peux exporter le temps quotidien par app pour toute la période. L’Accès complet au disque est nécessaire. L’app ne peut pas récupérer les jours supprimés avant son installation.

![Screen Time History affiche chaque journée enregistrée en octobre et novembre : 45 jours, pour un total de 246 h 3 min](/assets/shot-all-light.webp "Toutes les journées enregistrées dans une seule vue : déjà 45 jours, avec la moyenne quotidienne et le total.")
