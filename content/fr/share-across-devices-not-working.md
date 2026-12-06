---
title: Partager entre les appareils ne fonctionne pas dans Temps d’écran
description: Le partage de Temps d’écran exige le même compte Apple et l’option activée sur chaque appareil. Vérifie ces réglages, puis laisse le temps à la synchronisation.
question: Pourquoi Partager entre les appareils ne fonctionne-t-il pas dans Temps d’écran ?
updated: 2026-12-01
related: screen-time-on-mac, screen-time-not-updating, screen-time-not-showing-apps, mac-screen-time-history, screen-time-wrong
schema: howto
---
**Vérifie d’abord deux choses : le même compte Apple et l’option activée sur chaque appareil.** Partager entre les appareils ne regroupe que les appareils connectés au même compte Apple. Apple précise que l’option doit être activée séparément sur chacun des appareils à inclure. Si tout est correct, c’est généralement une question de délai : les données passent par iCloud et peuvent avoir plusieurs heures de retard, surtout si un appareil est en veille, hors ligne ou en mode économie d’énergie.

## Bien configurer Partager entre les appareils

1. Sur iPhone, ouvre **Réglages** et touche ton nom en haut. Note l’adresse e-mail du compte Apple.
2. Sur Mac, ouvre **Réglages Système** et clique sur ton nom en haut de la barre latérale. Vérifie qu’il s’agit du même compte Apple.
3. Sur iPhone, va dans **Réglages** > **Temps d’écran** > **Gérer le temps d’écran** et active **Partager entre les appareils** (sous iOS 26 et versions antérieures : fais défiler **Réglages** > **Temps d’écran** vers le bas).
4. Sur Mac, va dans **Réglages Système** > **Temps d’écran**, fais défiler vers le bas et active **Partager entre les appareils**.
5. Vérifie que **Activité dans les apps et sur les sites web** est activé sur les deux appareils.
6. Connecte les deux appareils au Wi-Fi, déverrouille-les et laisse-leur un peu de temps.
7. Sur Mac, ouvre **Activité dans les apps et sur les sites web** et cherche ton iPhone dans le menu local **Appareil**.

Répète les étapes 3 et 5 sur chaque iPad que tu veux inclure.

## Les problèmes les plus fréquents

### Des comptes Apple différents

Le cas classique : le Mac utilise un compte — un ancien compte, un compte professionnel ou celui d’un membre de la famille — et l’iPhone un autre. Temps d’écran ne peut pas les regrouper. Les appareils d’un enfant sont un cas à part : ils apparaissent pour le parent via le partage familial, pas via Partager entre les appareils.

### L’option n’est activée que sur un appareil

L’activer sur l’iPhone ne l’active pas sur le Mac. Le guide Apple précise bien qu’elle est nécessaire sur chaque appareil.

### Un retard de synchronisation

Il n’existe pas de calendrier de synchronisation fixe. Un Mac peut afficher l’usage de l’iPhone de plus tôt dans la journée, ou ne montrer le total d’hier qu’aujourd’hui. Si l’iPhone apparaît dans le menu local **Appareil** avec des chiffres anciens, laisse-lui du temps avant de modifier quoi que ce soit. Les appareils verrouillés, en veille ou en mode économie d’énergie ont tendance à se synchroniser plus tard. Ce dernier point vient de témoignages de la communauté, pas de la documentation Apple.

### Des versions logicielles trop éloignées

Des versions d’iOS et de macOS très différentes peuvent avoir des comportements incohérents. Mettre les deux appareils à jour vers les versions actuelles est la solution la plus simple.

### Un problème avec iCloud

Si iCloud lui-même a un problème sur un appareil — une demande de connexion en attente ou de nouvelles conditions à accepter dans Réglages — la synchronisation de Temps d’écran peut aussi se bloquer. Cherche les alertes sous ton nom dans Réglages et Réglages Système.

## Si la synchronisation ne fonctionne toujours pas

Ces conseils reviennent souvent sur les forums de la communauté Apple, mais ne sont pas des étapes officielles d’Apple :

- Désactive **Partager entre les appareils** sur les deux appareils, redémarre-les, puis réactive l’option.
- Déconnecte-toi du compte Apple sur le Mac, puis reconnecte-toi. Cela peut réinitialiser Temps d’écran sur le Mac.
- En dernier recours, désactive puis réactive l’activité dans les apps et sur les sites web. Cela supprime l’historique de cet appareil : garde d’abord des captures d’écran.

N’oublie pas que les données synchronisées suivent la limite d’environ quatre semaines d’Apple. Partager entre les appareils n’est pas une archive à long terme ; consulte [l’historique de Temps d’écran sur Mac](/mac-screen-time-history/).

## Ce que Screen Time History apporte

[Screen Time History](/) dépend de Partager entre les appareils pour inclure ton iPhone : l’app lit l’usage de l’iPhone synchronisé sur le Mac. Cette synchronisation doit donc fonctionner d’abord. Une fois rétablie, l’app conserve chaque journée synchronisée dès son installation, avec iPhone et Mac côte à côte, au lieu de les perdre au bout d’environ quatre semaines.
