---
title: "Temps d’écran Safari : voir la durée par site sur iPhone et Mac"
description: Temps d’écran affiche Safari et les sites visités par domaine. Consultez la durée par site sur iPhone et Mac, et limitez un site sans bloquer les autres.
question: Comment voir le temps passé sur chaque site web dans Safari ?
updated: 2026-12-02
related: screen-time-website-history, mac-screen-time-by-app, screen-time-by-app, screen-time-limits-vs-tracking, screen-time-not-showing-apps
schema: howto
---
**Temps d’écran comptabilise Safari de deux façons : comme app Safari et par site visité, sous son nom de domaine.** Sur iPhone, ouvrez **Réglages** > **Temps d’écran** > **Moyenne quotidienne** (sous iOS 26 et les versions antérieures : **Voir toute l’activité (apps et sites web)**), puis parcourez **Les plus utilisées** : des sites comme `youtube.com` ou `nytimes.com` apparaissent à côté des apps. Sur Mac, ouvrez **Réglages Système** > **Temps d’écran** > **Activité dans les apps et sur les sites web**, puis cliquez sur **Sites web** pour n’afficher que les sites.

## Voir la durée par site sur iPhone ou iPad

1. Ouvrez **Réglages** > **Temps d’écran**.
2. Touchez **Moyenne quotidienne** (sous iOS 26 et les versions antérieures : **Voir toute l’activité (apps et sites web)**).
3. Choisissez **Jour** ou **Semaine**.
4. Descendez jusqu’à **Les plus utilisées**. Les sites apparaissent par domaine parmi les apps. Touchez **Afficher plus** pour voir les moins utilisés.
5. Touchez un site pour voir ses barres quotidiennes et la catégorie dans laquelle il est compté.

Si vous voulez seulement le total de Safari, touchez **Safari** dans cette même liste. La ligne Safari regroupe toute la navigation dans Safari : elle est donc souvent en tête même si aucun site ne l’est à lui seul.

## Voir la durée par site sur Mac

1. Choisissez **menu Pomme > Réglages Système**, puis **Temps d’écran**.
2. Cliquez sur **Activité dans les apps et sur les sites web**.
3. Cliquez sur **Sites web** en haut de la liste (à côté d’**Apps** et de **Catégories**).
4. Utilisez les flèches pour choisir un jour ou une semaine, et le menu local **Appareil** pour sélectionner **Ce Mac**, un autre appareil ou **Tous les appareils**.

La vue Sites web du Mac est la façon la plus claire de voir votre navigation sous forme de classement. Survolez un site pour ajouter une limite directement depuis sa ligne. Le guide d’Apple : [Consulter l’activité dans les apps et sur les sites web sur Mac](https://support.apple.com/guide/mac-help/view-app-website-activity-settings-screen-mchle37ec855/mac).

## Ce qui est compté comme un site web

- **Des domaines, pas des pages.** Tout `wikipedia.org` tient sur une ligne. Vous ne verrez ni les titres des pages ni leurs URL.
- **Les sous-domaines**, comme `mail.google.com` et `docs.google.com`, peuvent apparaître sur des lignes séparées.
- **Les apps web ajoutées au Dock ou à l’écran d’accueil** sont comptées comme des sites ou comme de petites apps distinctes, selon la version du système.
- **Les pages ouvertes dans d’autres apps.** Un lien ouvert dans le navigateur intégré d’Instagram ou de Mail compte généralement dans cette app, pas dans Safari.

Pour comprendre ce que cette liste révèle ou non de votre navigation, consultez [l’historique des sites web dans Temps d’écran](/screen-time-website-history/).

## Limiter un site dans Safari

### Une durée quotidienne pour un seul site

1. **Réglages** > **Temps d’écran** > **Temps accordés** (sous iOS 26 et les versions antérieures : **Limites d’app**). Sur Mac : **Réglages Système** > **Temps d’écran** > **Temps accordés** (sous macOS 26 et les versions antérieures : **Limites d’app**).
2. Ajoutez une limite et ouvrez **Sites web**. Choisissez un site déjà visité ou ajoutez un domaine.
3. Définissez une durée quotidienne.

Quand le temps est écoulé, Safari affiche une page de limite pour ce site ; les autres continuent de fonctionner.

### Bloquer complètement des sites (pour les enfants)

Dans **Contenu et confidentialité** > **App Store, contenu multimédia, Web et jeux** > **Contenu web**, choisissez **Limiter les sites web pour adultes** ou **Sites web autorisés uniquement** (les intitulés varient légèrement selon la version). Pour un enfant dans le partage familial, faites ce réglage depuis votre propre appareil avec un code Temps d’écran. Sous iOS 27 et macOS 27, Apple ajoute aussi **Demander l’autorisation de naviguer**, qui permet à l’enfant de demander l’accès à un site pour que vous l’approuviez ([Assistance Apple](https://support.apple.com/127512)).

## Pourquoi le total de Safari ne correspond pas à la somme des sites

- **Les nouveaux onglets, la page de démarrage et la recherche** comptent dans Safari, mais pas dans un site particulier.
- **Les visites très courtes** peuvent ne pas avoir leur propre ligne tout en s’ajoutant au total de Safari.
- **La navigation privée** n’est pas toujours présentée de manière cohérente site par site.
- **Les autres navigateurs** fonctionnent différemment : Chrome, Firefox et les autres apparaissent comme apps. Sur Mac, leurs durées par site peuvent ne pas apparaître du tout. Consultez le temps d’écran dans Chrome.

## Suivre les sites web sur plusieurs mois

Temps d’écran conserve environ quatre semaines de la liste des sites web. Pour savoir si un site d’actualité ou un forum prend moins de temps ce trimestre que le précédent, il faut enregistrer les données. [Screen Time History](/) est une app Mac qui conserve chaque journée des données Temps d’écran d’Apple dès son installation, sites web compris, pour votre Mac et pour votre iPhone via Partager entre les appareils, avec un export par jour. Elle ne bloque pas les sites et ne peut pas récupérer les journées déjà supprimées par Apple.

## Questions fréquentes

### Temps d’écran affiche-t-il l’historique de Safari ?

Non. Il affiche la durée par domaine. L’historique de Safari (Cmd-Y sur Mac) montre les pages, mais pas le temps passé dessus.

### Pourquoi Safari est-il mon app la plus utilisée alors qu’aucun site n’a une durée élevée ?

Votre navigation est répartie entre de nombreux sites, ou vous passez beaucoup de temps sur la page de démarrage et la recherche. La ligne Safari regroupe l’ensemble.
