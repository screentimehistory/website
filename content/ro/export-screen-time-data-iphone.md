---
title: Cum exporți datele din Timp de utilizare de pe iPhone
description: iPhone-ul nu poate exporta Timp de utilizare. Salvează capturi, notează datele sau sincronizează-le cu un Mac prin Partajare între dispozitive.
question: Cum export datele din Timp de utilizare de pe iPhone?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**Pe iPhone nu există o opțiune de export.** Funcția Timp de utilizare din iOS nu are buton de export, partajare sau descărcare, iar aplicațiile nu îi pot citi datele brute de pe telefon. Ai două variante practice: copiezi manual raportul, prin capturi de ecran sau notițe, ori activezi **Partajare între dispozitive** pentru a sincroniza utilizarea iPhone-ului cu un Mac, apoi extragi datele de acolo. În ambele cazuri ai acces doar la ultimele aproximativ patru săptămâni, fiindcă atât păstrează Apple.

## Varianta 1: copiază manual raportul

1. Deschide **Configurări > Timp de utilizare** și apasă **Medie zilnică** (în iOS 26 și versiunile anterioare: **Afișați activitatea (aplicații/site‑uri web)**).
2. Apasă **Săptămână** (sau **Zi** pentru zile individuale).
3. Fă o captură de ecran cu graficul, totalul și media zilnică.
4. Derulează și salvează, după nevoie, capturi cu **cele mai utilizate aplicații**, **Accesări**, **aplicațiile folosite primele după accesare** și **Notificări**. Extinde mai întâi lista celor mai utilizate aplicații dacă nu este afișată complet.
5. Glisează înapoi la săptămânile anterioare și repetă pentru fiecare săptămână dorită.
6. Dacă ai nevoie de valori într-o foaie de calcul, transcrie-le din capturi. Text live îți permite să selectezi și să copiezi textul dintr-o captură, ceea ce grăbește lucrurile.

Metoda funcționează pe orice iPhone, fără computer, iar capturile se pot partaja direct din Poze. Durează însă mult dacă vrei detalii pentru fiecare aplicație pe multe zile.

## Varianta 2: sincronizează cu un Mac și exportă de acolo

Dacă ai un Mac conectat la același cont Apple, datele Timp de utilizare ale iPhone-ului pot apărea pe el:

1. Pe iPhone, deschide **Configurări > Timp de utilizare > Gestionați timpul de utilizare** și activează **Partajare între dispozitive** (în iOS 26 și versiunile anterioare se află direct în **Configurări > Timp de utilizare**).
2. Pe Mac, deschide **meniul Apple > Configurări sistem > Timp de utilizare** și activează **Partajare între dispozitive** în partea de jos a panoului.
3. Așteaptă puțin să se sincronizeze, apoi deschide pe Mac **Activitate aplicații și site‑uri web** și alege iPhone-ul din meniul pop-up **Dispozitiv**.

După ce datele iPhone-ului au ajuns pe Mac, ai mai multe opțiuni: le citești din baza de date a sistemului cu `sqlite3` sau folosești o aplicație pentru Mac care citește datele Timp de utilizare. Vezi [exportarea datelor pe Mac](/export-screen-time-data-mac/) și ghidul pas cu pas pentru [exportul CSV](/screen-time-csv-export/).

Dacă iPhone-ul nu apare deloc în meniul dispozitivelor, vezi [Partajare între dispozitive nu funcționează](/share-across-devices-not-working/).

## Ce nu funcționează

- **Backupurile iPhone-ului.** Un backup din Finder sau iCloud nu este un export lizibil al datelor Timp de utilizare, iar restaurarea lui nu readuce rapoartele vechi.
- **Aplicațiile din App Store.** API-urile Apple pentru Timp de utilizare permit aplicațiilor să stabilească limite și să afișeze o parte din utilizare în propriile ecrane, dar nu le oferă istoricul brut pentru export.

## Întrebări frecvente

### Pot exporta Timp de utilizare într-un fișier CSV de pe iPhone?

Nu. Timp de utilizare din iOS nu oferă export CSV sau în alt format. Cea mai apropiată variantă pe telefon este să transcrii valorile din capturi într-o foaie de calcul.

### Cât de vechi pot fi datele exportate?

Doar atât cât încă afișează Timp de utilizare, adică aproximativ patru săptămâni. Zilele mai vechi sunt șterse și nicio metodă nu le poate exporta.

### Am nevoie de un Mac?

Doar pentru varianta 2. Capturile de ecran și evidența manuală se pot face doar cu iPhone-ul.

### Datele iPhone-ului copilului meu se vor sincroniza cu Mac-ul meu?

Nu în mod fiabil. Partajare între dispozitive sincronizează dispozitivele conectate la același cont Apple, iar un copil are propriul cont. Partajare familială îți permite să vezi raportul copilului, dar pentru a păstra valorile, capturile acelui raport sunt varianta de încredere.

## Cum te ajută Screen Time History

[Screen Time History](/) este o aplicație pentru Mac, deci folosește varianta 2: cu Partajare între dispozitive activată, citește datele Timp de utilizare ale iPhone-ului sincronizate cu Mac-ul, păstrează fiecare zi de la instalare și poate exporta timpul zilnic pe aplicații pentru întregul istoric. Nu poate exporta zilele șterse de Apple înainte de instalare.
