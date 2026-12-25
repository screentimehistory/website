---
title: "Batterie et Temps d’écran : pourquoi les chiffres diffèrent sur iPhone"
description: Batterie mesure l’énergie consommée, Temps d’écran mesure le temps passé dans les apps. L’arrière-plan et les appareils inclus expliquent les écarts.
question: Pourquoi le temps affiché dans Batterie diffère-t-il de Temps d’écran ?
updated: 2026-12-02
related: screen-time-not-adding-up, screen-time-wrong, total-screen-time-all-devices, daily-average-screen-time-explained
faq: true
---
**Ils mesurent deux choses différentes.** **Réglages > Batterie** concerne l’énergie : la charge consommée par chaque app, y compris son activité en arrière-plan et lorsque l’écran est inactif. **Temps d’écran** concerne votre utilisation : combien de temps chaque app est restée affichée et utilisée, par jour et par semaine, éventuellement sur plusieurs appareils. Une app peut donc être en tête dans Batterie et presque absente de Temps d’écran (navigation ou musique, par exemple). Les totaux coïncident rarement. Pour savoir combien de temps vous passez sur votre téléphone, utilisez Temps d’écran.

## Où trouver chaque chiffre

### Batterie

1. Ouvrez **Réglages** et touchez **Batterie**.
2. Le graphique **Utilisation quotidienne** montre le niveau de batterie au fil de la journée ; touchez un jour pour le consulter.
3. Touchez **Voir toute l’utilisation de la batterie** pour voir la part de consommation de chaque app. Apple indique que cette liste couvre les huit derniers jours ([Consulter l’utilisation de la batterie sur votre iPhone](https://support.apple.com/102432)).
4. Touchez une app pour voir la répartition entre utilisation active et activité en arrière-plan ou à l’état inactif.

Apple a repensé cet écran sous iOS 26. Les versions précédentes présentent les onglets **Dernières 24 heures** et **10 derniers jours**, ainsi qu’un graphique d’activité avec les durées **Écran allumé** et **Écran éteint**. Les intitulés dépendent de votre version d’iOS.

### Temps d’écran

1. Ouvrez **Réglages > Temps d’écran** et touchez **Moyenne quotidienne** (sous iOS 26 et les versions antérieures : **Voir toute l’activité (apps et sites web)**).
2. Choisissez **Jour** ou **Semaine**. Vérifiez l’appareil sélectionné en haut : **Tous les appareils** ajoute votre iPad et votre Mac si Partager entre les appareils est activé.

## Pourquoi les chiffres ne correspondent pas

| Aspect | Batterie | Temps d’écran |
|---|---|---|
| Ce qui est mesuré | Énergie consommée par chaque app | Temps d’utilisation de chaque app à l’écran |
| Utilisation en arrière-plan | Comptée (musique, navigation, localisation, synchronisation) | Non comptée comme du temps dans l’app |
| Écran allumé sans app ouverte | Compté dans l’utilisation de l’écran | Partiellement, selon ce qui est affiché |
| Période | Jours glissants, environ 8 derniers jours pour la liste par app | Journées calendaires à partir de minuit, sur environ 4 semaines |
| Appareils | Cet iPhone uniquement | Cet iPhone, ou tous les appareils liés à votre compte Apple |
| Unité | Pourcentage de batterie (et durée par app) | Heures et minutes |

### Les causes concrètes des écarts

- **Apps en arrière-plan.** Spotify avec l’écran éteint, Plans qui vous guide dans votre poche, une app de sport qui suit une course : ces apps consomment de la batterie, mais peu ou pas de Temps d’écran. Consultez par exemple le temps d’écran de Spotify.
- **Des journées découpées différemment.** Les vues de Batterie et les journées de minuit à minuit de Temps d’écran ne couvrent pas exactement les mêmes heures. Si vous consultez Batterie tard le soir, une partie d’« aujourd’hui » peut correspondre à hier dans Temps d’écran.
- **« Tous les appareils » dans Temps d’écran.** Ce réglage inclut votre Mac et votre iPad, que Batterie ne prend jamais en compte. Sélectionnez uniquement votre iPhone pour comparer la même chose. En détail dans [le temps d’écran total sur tous les appareils](/total-screen-time-all-devices/).
- **Écran inactif.** Batterie peut inclure du temps où l’écran était allumé sans utilisation active, ou des apps qui travaillaient sans interaction. Apple ne définit pas précisément chaque intitulé. Sur les forums de la communauté Apple, les avis divergent sur ce que recouvre exactement l’écran inactif : ne le considérez pas comme une mesure précise.
- **Pourcentage et durée.** Un jeu utilisé 20 minutes peut consommer plus de batterie qu’une app de lecture utilisée deux heures. Une forte part de batterie ne signifie pas une longue durée d’utilisation.

## À quel chiffre se fier ?

- **Pour savoir combien vous utilisez votre téléphone :** Temps d’écran. Il est conçu pour cela, conserve environ quatre semaines et détaille les apps, les catégories, les activations et les notifications.
- **Pour savoir ce qui vide la batterie :** Batterie. Si une app rarement ouverte figure en tête, vérifiez son activité en arrière-plan et ses réglages de localisation. Le guide d’Apple est [Si votre batterie se décharge trop rapidement](https://support.apple.com/120745).
- **Pour vérifier la cohérence :** si les chiffres divergent énormément pour une app utilisée uniquement au premier plan (par exemple, une app sociale avec 3 heures dans Temps d’écran, mais 1 % de batterie), Temps d’écran peut mal compter. Consultez [Temps d’écran se trompe](/screen-time-wrong/) et [les durées de Temps d’écran ne s’additionnent pas](/screen-time-not-adding-up/).

## Ce qu’apporte Screen Time History

[Screen Time History](/) utilise les données Temps d’écran d’Apple, pas celles de la batterie. Cette app Mac conserve chaque journée de Temps d’écran dès son installation, y compris votre iPhone si Partager entre les appareils est activé, avec l’iPhone et le Mac affichés séparément. Vous pouvez ainsi examiner uniquement l’utilisation de l’iPhone sur plusieurs mois, au lieu des huit jours de Batterie ou des quatre semaines de Temps d’écran.

## Questions fréquentes

### Pourquoi Batterie affiche-t-il plus de temps d’écran que Temps d’écran ?

Généralement parce que Batterie compte du temps où l’écran est allumé sans utilisation d’app (écran verrouillé, écran inactif) et l’activité en arrière-plan, tandis que Temps d’écran compte le temps dans les apps. Le découpage différent des journées accentue l’écart.

### Pourquoi Temps d’écran affiche-t-il plus que Batterie ?

Le plus souvent, le rapport Temps d’écran est réglé sur **Tous les appareils**, ce qui ajoute l’iPad ou le Mac. Sélectionnez uniquement l’iPhone.

### Peut-on voir la durée d’écran allumé par jour dans Batterie ?

Selon votre version d’iOS, toucher un jour dans Batterie affiche son activité. Pour comparer des totaux quotidiens sur plusieurs semaines, la vue **Semaine** de Temps d’écran est plus pratique.
