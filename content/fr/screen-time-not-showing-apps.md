---
title: "Temps d’écran n’affiche pas les apps : causes et solutions"
description: Des apps manquent dans Temps d’écran ? Vérifiez la liste complète, l’appareil sélectionné et la synchronisation avant de réinitialiser le suivi.
question: Pourquoi Temps d’écran n’affiche-t-il pas mes applications ?
updated: 2026-12-02
related: screen-time-by-app, screen-time-not-adding-up, screen-time-not-updating, screen-time-not-working
schema: howto
---
**Le plus souvent, les apps sont bien présentes, mais masquées par l’affichage de la liste.** Temps d’écran n’affiche que les premières apps tant que vous ne touchez pas **Afficher plus**. Le rapport peut aussi être limité à un seul appareil, et certaines durées sont attribuées à des sites web ou à des éléments du système plutôt qu’à une app. Si un total apparaît mais que la liste des apps est entièrement vide, le suivi est généralement bloqué : un redémarrage et une mise à jour suffisent souvent. Si tout le rapport est vide, commencez plutôt par [Temps d’écran ne s’affiche pas](/screen-time-not-showing-apps/).

## Retrouver les apps qui semblent manquer

### Sur iPhone ou iPad

1. Ouvrez **Réglages > Temps d’écran** et touchez **Moyenne quotidienne** (sous iOS 26 et les versions antérieures : **Voir toute l’activité (apps et sites web)**).
2. Choisissez **Jour** ou **Semaine**, puis la date qui vous intéresse.
3. Si vous avez plusieurs appareils, touchez **Appareils** en haut et choisissez celui sur lequel vous utilisez l’app, ou tous les appareils.
4. Descendez jusqu’à **Les plus utilisées** et touchez **Afficher plus** jusqu’à la fin de la liste.
5. Touchez **Afficher les catégories** pour afficher les catégories, puis une catégorie pour voir les apps qu’elle contient. Touchez à nouveau la commande pour revenir aux apps.

### Sur Mac

1. Choisissez **menu Pomme > Réglages Système > Temps d’écran**, puis cliquez sur **Activité dans les apps et sur les sites web**.
2. Choisissez l’appareil dans le menu local **Appareil**, ou **Tous les appareils**.
3. Cliquez sur **Apps** (et non sur **Catégories**) et parcourez la liste.

## Pourquoi certaines apps n’apparaissent pas

### La liste n’est pas affichée en entier

Seules les apps les plus utilisées apparaissent au départ. Une app utilisée quelques minutes peut se trouver bien plus bas.

### Vous consultez un autre appareil

Si le Mac affiche votre iPhone, ou l’inverse, la liste ne contient que les apps utilisées sur l’appareil sélectionné. Les apps utilisées sur un iPad n’apparaissent pas quand l’iPhone est sélectionné.

### La durée est attribuée à un site web ou à un écran du système

Une vidéo regardée dans Safari apparaît sous le nom du site, pas sous celui d’une app. Le temps passé sur l’écran d’accueil ou l’écran verrouillé n’est attribué à aucune app. C’est aussi pour cela que [la somme des durées par app ne correspond pas au total](/screen-time-not-adding-up/).

### La journée n’est pas terminée ou la synchronisation n’a pas eu lieu

Sur votre propre appareil, les apps apparaissent normalement en quelques minutes. Pour un autre appareil, la liste arrive avec la synchronisation, qui peut prendre plusieurs heures. Consultez [Temps d’écran ne se synchronise pas](/screen-time-not-syncing/).

### L’app a été supprimée

L’utilisation d’une app supprimée peut disparaître de la liste ou s’afficher sans icône. Cela dépend de la version d’iOS, et Apple ne documente pas ce comportement.

## Un total s’affiche, mais la liste des apps est vide

Ce problème de rapport est signalé sur les forums Apple, souvent après une mise à jour. Essayez, dans cet ordre :

1. **Redémarrez l’appareil.**
2. **Installez les mises à jour** dans **Réglages > Général > Mise à jour logicielle** (sur Mac : **Réglages Système > Général > Mise à jour de logiciels**).
3. **Vérifiez que l’activité dans les apps et sur les sites web est activée** dans **Réglages > Temps d’écran**.
4. **Désactivez puis réactivez Partager entre les appareils** si les apps manquantes proviennent d’un autre appareil.
5. En dernier recours, **désactivez puis réactivez l’activité dans les apps et sur les sites web**. Cela supprime l’historique Temps d’écran et les limites de l’appareil. Lisez [Pourquoi Temps d’écran s’est-il réinitialisé ?](/screen-time-reset/) avant de le faire.

## Des apps manquent lors de la création d’une limite

Quand vous ajoutez un temps accordé (une limite d’app sous iOS 26 et les versions antérieures), le sélecteur présente les catégories et les apps installées sur cet appareil. Une app installée uniquement sur un autre appareil n’y figure pas. Installez-la d’abord, ou définissez la limite sur l’appareil où elle est installée.

## Questions fréquentes

### Pourquoi « Autres » apparaît-il à la place du nom des apps ?

Certaines utilisations ne sont pas rattachées à une app identifiable. Si « Autres » augmente sans raison, il s’agit d’un bug connu : redémarrez et mettez l’appareil à jour. Consultez [Temps d’écran se trompe-t-il ?](/screen-time-wrong/).

### Puis-je voir les apps utilisées il y a une semaine ?

Oui, sur environ quatre semaines. Revenez en arrière dans la vue **Semaine** ou **Jour**. Apple supprime les journées plus anciennes.

## Ce qu’apporte Screen Time History

[Screen Time History](/) présente vos apps les plus utilisées pour chaque jour, semaine, mois ou année depuis son installation, sur votre Mac et sur votre iPhone lorsque Partager entre les appareils est activé. Il propose aussi un export quotidien par app. Il lit les données d’Apple : si Apple n’a pas enregistré une app, il ne peut pas non plus l’afficher.
