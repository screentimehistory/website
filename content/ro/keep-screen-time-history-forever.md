---
title: Cum păstrezi permanent istoricul Timp de utilizare
description: Timp de utilizare șterge zilele după circa patru săptămâni. Ca să păstrezi istoricul, salvează săptămânal capturi, notează datele sau folosește o aplicație.
question: Cum păstrez pentru totdeauna istoricul Timp de utilizare?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Salvează-l înainte ca Apple să-l șteargă.** Funcția Timp de utilizare de la Apple păstrează doar aproximativ patru săptămâni și nu există o configurare care să prelungească perioada. Așadar, „pentru totdeauna” înseamnă să copiezi datele în altă parte cel puțin o dată la câteva săptămâni: prin capturi de ecran, notițe sau o aplicație care le stochează automat. Nimic nu poate salva zilele deja dispărute, deci cu cât începi mai devreme, cu atât vei avea un istoric mai lung.

## O rutină săptămânală care nu cere nicio aplicație

1. Alege o zi fixă, de exemplu fiecare luni, și setează un memento repetitiv.
2. Pe iPhone, deschide **Configurări > Timp de utilizare > Medie zilnică** (în iOS 26 și versiunile anterioare: **Afișați activitatea (aplicații/site‑uri web)**).
3. Apasă **Săptămână** și glisează înapoi la săptămâna tocmai încheiată.
4. Fă o captură cu graficul, totalul și media zilnică.
5. Derulează și salvează capturi cu **cele mai utilizate aplicații** și, dacă te interesează, **Accesări** și **Notificări**.
6. Copiază totalul și media zilnică într-o foaie de calcul sau o notiță: un rând pe săptămână.
7. Mută capturile într-un album din Poze numit „Timp de utilizare”, ca să nu se piardă printre celelalte.

Pe Mac, același raport este în **meniul Apple > Configurări sistem > Timp de utilizare > Activitate aplicații și site‑uri web**. Alege dispozitivul din meniul pop-up **Dispozitiv** pentru a păstra o evidență consecventă.

Cum Apple păstrează aproximativ patru săptămâni, nu este o problemă dacă sari peste o zi de luni. Dacă ratezi o lună întreagă, rămâne însă un gol permanent.

## Opțiunile tale, comparate

### Capturi de ecran

Sunt rapide și păstrează tot ce se vede pe ecran, dar ulterior sunt greu de căutat sau de adunat. Sunt bune ca rezervă pentru o evidență scrisă.

### O evidență manuală

O foaie de calcul cu data, totalul săptămânal, media zilnică și primele trei aplicații. Este ușor să aduni valorile pe luni și ani și să faci grafice. Păstrează doar ce introduci, deci detaliile pe aplicații sunt de obicei limitate.

### Citirea bazei de date (Mac, avansat)

Pe Mac, datele Timp de utilizare se află în baze de date ale sistemului, precum [knowledgeC.db](/knowledgec-db-screen-time/). Cu Acces complet la disc pentru Terminal, poți copia baza și o poți interoga cu `sqlite3`, apoi salva rezultatele. Conține doar aceleași câteva săptămâni, așa că trebuie să repeți operația regulat, iar Apple schimbă stocarea între versiunile macOS fără avertisment. [Exportul CSV al datelor Timp de utilizare](/screen-time-csv-export/) explică pașii.

### O aplicație care salvează fiecare zi

O aplicație pentru Mac cu Acces complet la disc poate citi aceleași date Timp de utilizare și poate stoca fiecare zi pe măsură ce trece. Nu mai depinzi de „să nu uit lunea” și păstrezi detaliile pe aplicații.

## Ce poate întrerupe istoricul

- **Dezactivarea funcției Timp de utilizare.** **Dezactivați Activitate aplicații și site‑uri web** șterge istoricul de pe acel dispozitiv. Salvează mai întâi ce îți trebuie.
- **Un dispozitiv nou.** Un iPhone sau Mac nou pornește de obicei Timp de utilizare de la zero, chiar și după o restaurare.
- **Schimbarea contului Apple.** Ieșirea din cont sau folosirea altui cont pentru Timp de utilizare poate reseta raportul.
- **Partajare între dispozitive dezactivată.** Fără ea, Mac-ul nu vede utilizarea iPhone-ului, deci orice salvare făcută pe Mac acoperă doar Mac-ul.

Sincronizarea prin iCloud a funcției Timp de utilizare nu este un backup. Partajează același interval recent între dispozitive și șterge zilele vechi în același ritm.

## Ce nu poate include „pentru totdeauna”

Nu poți adăuga zile de dinainte să începi să salvezi. Dacă ai nevoie de valori mai vechi, caută capturi în Poze și Mesaje. Pentru ce se poate recupera și ce nu, vezi [timpul de utilizare de acum câteva luni](/see-screen-time-from-months-ago/).

## Cum te ajută Screen Time History

[Screen Time History](/) este o aplicație pentru Mac, cu macOS 14 sau o versiune ulterioară, care citește aceleași date Timp de utilizare și păstrează fiecare zi de la instalare, inclusiv iPhone-ul când Partajare între dispozitive este activată. Istoricul este salvat ca backup în propriul tău iCloud și poți exporta timpul zilnic pe aplicații pentru întreaga perioadă. Are nevoie de Acces complet la disc și nu poate recupera zilele șterse înainte de instalare.
