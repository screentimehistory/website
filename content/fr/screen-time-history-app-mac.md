---
title: Screen Time History pour Mac : à quoi sert l’app et comment l’installer
description: Screen Time History est une app Mac qui garde ton temps d’écran au-delà des 4 semaines d’Apple, iPhone compris. L’installation prend quelques minutes.
question: Existe-t-il une app Mac pour garder l’historique du temps d’écran ?
updated: 2026-12-01
related: keep-screen-time-history-forever, screen-time-history-vs-apple-screen-time, mac-screen-time-history, share-across-devices-not-working, export-screen-time-data-mac
schema: howto
faq: true
---
**Oui : Screen Time History est une app Mac qui enregistre ton temps d’écran chaque jour, pour qu’il ne soit pas perdu après la limite d’environ quatre semaines d’Apple.** Elle lit les données « Temps d’écran » que ton Mac enregistre déjà et, avec « Partager entre les appareils » activé, elle inclut aussi ton iPhone. Elle nécessite macOS 14 ou une version ultérieure et l’accès complet au disque. Elle conserve l’historique à partir du jour de son installation ; elle ne peut pas récupérer les jours qu’Apple a déjà supprimés.

## Installation

1. Télécharge l’app depuis la [page de téléchargement](/) et ouvre le fichier DMG.
2. Fais glisser **Screen Time History** dans ton dossier **Applications**, puis ouvre-la depuis ce dossier.
3. Ouvre **menu Pomme** > **Réglages Système** > **Confidentialité et sécurité** > **Accès complet au disque**.
4. Active l’interrupteur à côté de **Screen Time History**. Si elle n’apparaît pas, clique sur le bouton d’ajout (+) et choisis-la dans Applications. Rouvre l’app si elle te le demande.
5. Sur ton iPhone, ouvre **Réglages** > **Temps d’écran** > **Gérer le temps d’écran** et active **Partager entre les appareils** (sous iOS 26 et versions antérieures, l’option se trouve directement dans **Réglages** > **Temps d’écran**).
6. Sur le Mac, ouvre **Réglages Système** > **Temps d’écran** et active également **Partager entre les appareils**. Les deux appareils doivent utiliser le même compte Apple.

L’app est notariée par Apple et se met à jour toute seule. Si les données de ton iPhone n’apparaissent pas tout de suite, laisse à iCloud le temps de synchroniser, ou consulte [Partager entre les appareils ne fonctionne pas](/share-across-devices-not-working/).

## Ce qu’elle affiche

- **Totaux et moyennes quotidiennes** pour n’importe quel jour, semaine, mois ou année, avec l’évolution par rapport à la période précédente.
- **Catégories** et **apps les plus utilisées** par jour ou par période.
- **Une carte de chaleur par moment de la journée**, avec des totaux pour la nuit, le matin, l’après-midi et le soir.
- **Les activations** et **la première app utilisée après chaque activation**.
- **iPhone et Mac côte à côte**, pour voir de quel appareil vient le temps.
- **Exportation** du temps quotidien par app pour tout ton historique enregistré.

## Pourquoi elle a besoin de l’accès complet au disque

macOS stocke les données « Temps d’écran » dans des bases de données système protégées. L’accès complet au disque est le seul moyen que macOS offre à une app pour les lire. L’app utilise cet accès pour lire les données « Temps d’écran » ; elle ne nécessite aucun compte.

## Confidentialité

Pas de compte, pas d’analytics. Ton historique enregistré est sauvegardé dans ton propre iCloud, dans le dossier de l’app, et rien n’est envoyé au développeur.

## Les limites, en toute transparence

- **L’historique commence le jour de l’installation.** Les jours qu’Apple a supprimés avant l’installation ne peuvent être récupérés, ni par cette app ni par une autre. Plus tôt tu l’installes, plus tu en gardes.
- **Un Mac est indispensable.** Elle fonctionne sur un Mac sous macOS 14 ou version ultérieure.
- **Les données de l’iPhone dépendent de la synchronisation d’Apple.** Sans « Partager entre les appareils » activé sur les deux appareils et le même compte Apple, seule l’utilisation du Mac est prise en compte. Les retards de synchronisation côté Apple retardent aussi les données iPhone dans l’app.
- **Elle affiche ce qu’Apple enregistre.** Si « Temps d’écran » compte mal quelque chose, l’app affiche le même chiffre. Voir [pourquoi Temps d’écran peut se tromper](/screen-time-wrong/).
- **Elle ne bloque pas les apps.** Pas de temps accordés ni de programme de temps d’écran (temps d’arrêt et limites d’app sous iOS 26 et versions antérieures), et pas de contrôle parental. Continue d’utiliser « Temps d’écran » d’Apple pour cela ; cette app fonctionne à côté. Pour une comparaison détaillée, voir [Screen Time History ou Temps d’écran d’Apple](/screen-time-history-vs-apple-screen-time/).

## Questions fréquentes

### Est-ce qu’elle fonctionne sans Mac ?

Non. Elle tourne sur le Mac et y lit les données « Temps d’écran ». Les données de ton iPhone lui parviennent via « Partager entre les appareils ».

### Est-ce qu’elle modifie mes réglages Temps d’écran ?

Non. Elle lit les données « Temps d’écran » ; elle ne bloque ni ne limite aucune app et ne remplace pas les contrôles d’Apple. « Temps d’écran » d’Apple continue de fonctionner comme avant.

### Que se passe-t-il si je réinstalle macOS ou change de Mac ?

Ton historique enregistré est sauvegardé dans ton propre iCloud, dans le dossier de l’app : il n’est donc pas stocké uniquement sur le disque d’un seul Mac.

## Ce que Screen Time History apporte

Cette page présente [Screen Time History](/) elle-même. En bref : installe-la le plus tôt possible, active « Partager entre les appareils » sur l’iPhone et le Mac, et à partir de là chaque jour de temps d’écran est conservé pour les vues par mois et par année, les comparaisons et l’exportation, sans dépendre de la fenêtre de quatre semaines d’Apple.
