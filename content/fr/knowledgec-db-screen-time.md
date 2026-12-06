---
title: knowledgeC.db et Temps d’écran sur Mac, comment ça marche ?
description: knowledgeC.db enregistre l’usage des apps sur Mac pour Temps d’écran. Voici où la trouver, comment la lire sans risque et pourquoi elle garde si peu de données.
question: Qu’est-ce que knowledgeC.db et comment y lire les données de Temps d’écran ?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db est une base SQLite où macOS enregistre des activités, notamment l’app utilisée et le moment de son utilisation.** La copie propre à ton compte se trouve dans `~/Library/Application Support/Knowledge/knowledgeC.db`. C’est l’une des sources de Temps d’écran. Tu peux la lire avec l’outil intégré `sqlite3`, après avoir accordé l’accès complet au disque à Terminal, de préférence en travaillant sur une copie. Elle n’est pas documentée et couvre à peu près les mêmes quatre semaines que le rapport Temps d’écran. Sur les versions récentes de macOS, une grande partie des données d’utilisation a été déplacée vers un nouveau système de stockage appelé Biome.

## Où elle se trouve et ce qu’elle contient

Le fichier est dans la bibliothèque de ton compte, à côté de fichiers annexes se terminant par `-wal` et `-shm`, qui contiennent les écritures récentes. La table principale est `ZOBJECT`. Chaque ligne correspond à un événement, avec une heure de début, une heure de fin et un nom de flux qui indique le type d’événement. Ceux qui concernent Temps d’écran :

- `/app/usage` : l’app au premier plan, dont l’identifiant de bundle figure dans `ZVALUESTRING` (par exemple `com.apple.Safari`).
- `/app/webUsage` : le temps passé sur les sites web enregistré pour les navigateurs.

`ZSTARTDATE` et `ZENDDATE` utilisent le temps absolu Mac : le nombre de secondes depuis le 1er janvier 2001. Ajoute 978307200 pour obtenir un horodatage Unix. La colonne `ZSOURCE` renvoie à la table `ZSOURCE`, qui contient un identifiant d’appareil : on peut ainsi distinguer les lignes synchronisées depuis d’autres appareils.

Il existe aussi une copie commune au système dans `/private/var/db/CoreDuet/Knowledge/`, protégée plus strictement. Pour ton propre usage, consulte celle de ta bibliothèque.

## Comment la lire sans risque

1. Ouvre **menu Pomme > Réglages Système > Confidentialité et sécurité > Accès complet au disque** et active l’accès pour **Terminal**. Quitte Terminal, puis rouvre-le.
2. Copie la base et ses fichiers annexes dans un dossier à toi : `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Ouvre la copie : `sqlite3 ~/kc/knowledgeC.db`
4. Liste les flux enregistrés par ton Mac : `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Vérifie la période couverte : `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Tape `.quit` quand tu as terminé et désactive l’accès complet au disque pour Terminal si tu n’en as plus besoin.

Pourquoi faire une copie d’abord ? Le système utilise le fichier d’origine. Lire une copie ne peut pas perturber son fonctionnement et tu ne risques pas de le modifier par erreur. Copie aussi le fichier `-wal`, sinon les enregistrements les plus récents peuvent manquer.

Pour une requête prête à l’emploi qui crée un fichier pour tableur avec les durées par app et par jour, consulte [exporter Temps d’écran en CSV](/screen-time-csv-export/).

## Les limites à connaître

- **Toujours une courte période.** Les enregistrements sont supprimés à peu près au même rythme que dans Temps d’écran, soit environ quatre semaines. La base n’est pas une archive cachée à long terme et ne permet pas de récupérer les journées supprimées.
- **Biome.** Depuis macOS 13 et iOS 16, Apple enregistre une grande partie des données d’utilisation dans Biome, sous `~/Library/Biome`, dans un format non documenté. Selon ta version, `knowledgeC.db` peut contenir moins de données que le rapport Temps d’écran, ou certains flux peuvent être vides.
- **Un format non documenté qui évolue.** Apple peut changer les noms des tables et des flux lors de n’importe quelle mise à jour. Une requête qui fonctionne aujourd’hui peut ne plus rien renvoyer après une mise à jour.
- **Des totaux parfois différents.** Temps d’écran applique ses propres règles aux sessions qui se chevauchent et aux sessions très courtes. Tes sommes peuvent donc différer du rapport Apple.
- **Les données de l’iPhone.** Elles n’arrivent sur le Mac que si Partager entre les appareils est activé, et leur emplacement dépend de la version de macOS.

## Questions fréquentes

### Peut-on ouvrir knowledgeC.db sans l’accès complet au disque ?

Non. macOS protège le dossier Knowledge : Terminal, comme toute autre app, reçoit le message « Operation not permitted » tant que l’accès complet au disque n’est pas accordé. C’est la seule façon autorisée par macOS de lire les données de Temps d’écran.

### knowledgeC.db contient-elle un historique plus ancien que Réglages Système ?

En pratique, non. Le nettoyage suit à peu près le même calendrier : tu y trouveras généralement quelques semaines, pas plusieurs mois.

### Existe-t-il une base knowledgeC.db sur iPhone ?

iOS possède des bases similaires, mais elles ne sont pas accessibles sur un iPhone standard. Ni les apps ni les utilisateurs ne peuvent les ouvrir. Le Mac est donc l’endroit où il est possible de lire ces données en pratique.

### Peut-on la supprimer ou la modifier ?

Évite de le faire. Modifier les bases du système peut perturber Temps d’écran ou d’autres fonctions, sans rien t’apporter. Travaille uniquement sur des copies.

## Ce que Screen Time History apporte

[Screen Time History](/) est une app Mac qui lit les données de Temps d’écran avec l’accès complet au disque. Tu n’as donc pas à écrire de requêtes ni à suivre les changements de format. Elle conserve chaque journée dès son installation, y compris celles de l’iPhone si Partager entre les appareils est activé, mais ne peut pas récupérer les journées déjà supprimées par le système.
