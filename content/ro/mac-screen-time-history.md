---
title: Cum vezi istoricul Timp de utilizare pe Mac
description: Pe Mac, istoricul este în Configurări sistem > Timp de utilizare > Activitate aplicații și site‑uri web și acoperă circa patru săptămâni.
question: Cum văd istoricul Timp de utilizare pe Mac?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Deschide Configurări sistem > Timp de utilizare > Activitate aplicații și site‑uri web, apoi mergi înapoi cu săgețile sau meniul pop-up Dată.** Poți vedea zile individuale sau săptămâni întregi, doar pentru Mac sau pentru toate dispozitivele. Istoricul ajunge doar cu aproximativ patru săptămâni în urmă: macOS șterge zilele mai vechi și nu există o configurare, un export sau o copie iCloud care să le păstreze mai mult.

## Vezi zilele și săptămânile anterioare pe Mac

1. Alege **meniul Apple** > **Configurări sistem** și fă clic pe **Timp de utilizare** în bara laterală.
2. Fă clic pe **Activitate aplicații și site‑uri web**.
3. Din meniul pop-up **Dispozitiv**, alege acest Mac, iPhone-ul sau **Toate dispozitivele**.
4. Folosește **săgețile stânga și dreapta** ca să te deplasezi cu câte o zi sau deschide **meniul pop-up Dată** și alege o săptămână, de exemplu **Săptămâna trecută**.
5. Sub grafic, folosește meniul pop-up **Afișați** pentru a trece de la aplicații la categorii și fă clic pe o aplicație ca să-i vezi timpul pentru perioada respectivă.
6. Fă clic pe **Astăzi** ca să revii la ziua curentă.

Pentru istoricul accesărilor și al notificărilor, revino la panoul Timp de utilizare și deschide **Accesări** sau **Notificări**. Au controale similare pentru dată.

Dacă iPhone-ul nu apare în meniul pop-up **Dispozitiv**, activează **Partajare între dispozitive** atât pe iPhone, cât și pe Mac. Vezi configurarea în [Timp de utilizare pe Mac](/screen-time-on-mac/).

## Cât de departe ajunge istoricul și de ce

Apple nu publică un număr exact, dar raportul de pe Mac păstrează aproximativ aceleași patru săptămâni ca pe iPhone. Când o zi devine prea veche, dispare atât din Configurări sistem, cât și din baza de date din spate. Nu există vizualizare lunară sau anuală, deci raportul Apple singur nu poate răspunde la întrebări precum „cât am folosit Mac-ul în martie?”. Mai multe detalii în [cât istoric păstrează Timp de utilizare](/see-screen-time-from-months-ago/).

## Unde este stocat istoricul pe disc

Datele Timp de utilizare de pe Mac sunt stocate în baze de date ale sistemului, nu într-un fișier pe care îl poți deschide direct. În mod tradițional, baza principală este `knowledgeC.db` din `~/Library/Application Support/Knowledge/`, cu utilizarea aplicațiilor în tabelul `ZOBJECT`, sub nume de fluxuri precum `/app/usage`. Din macOS 13, Apple înregistrează multe dintre aceste date și în Biome (`~/Library/Biome`), ale cărui formate sunt nedocumentate și se schimbă între versiuni.

Citirea acestor fișiere cere Acces complet la disc pentru Terminal sau alt instrument. Dacă încerci, copiază mai întâi fișierul și interoghează copia. Înregistrările acoperă aceeași perioadă scurtă, deci nu vei găsi astfel un istoric mai vechi. Vezi [knowledgeC.db și Timp de utilizare](/knowledgec-db-screen-time/).

## Întrebări frecvente

### Pot exporta istoricul Timp de utilizare de pe Mac?

Nu din Configurări sistem; nu există buton de export. Opțiunile sunt capturile de ecran, transcrierea valorilor, interogarea bazei de date sau o aplicație care o citește. Vezi [exportarea datelor Timp de utilizare pe Mac](/export-screen-time-data-mac/).

### De ce Mac-ul arată mai puține zile decât iPhone-ul?

Fiecare dispozitiv păstrează propriul interval, de când a fost activată funcția Timp de utilizare pe el. Dacă pe Mac ai activat recent Timp de utilizare sau Partajare între dispozitive, dacă l-ai resetat sau l-ai conectat la alt cont Apple, are mai puține date de afișat.

### Un backup Time Machine păstrează datele vechi din Timp de utilizare?

Un backup Time Machine poate include copii ale acestor baze de date ale sistemului, dar Apple nu oferă o metodă de restaurare a istoricului Timp de utilizare din el. Înlocuirea manuală a bazelor de date ale sistemului poate crea probleme. Nu te baza pe asta ca arhivă.

## Cum te ajută Screen Time History

[Screen Time History](/) este o aplicație pentru Mac care citește aceleași date cu permisiunea ta, prin Acces complet la disc, și păstrează fiecare zi de la instalare. Primești vizualizări lunare și anuale, medii zilnice, timp pe aplicații și exportul întregului istoric. Cu Partajare între dispozitive activată, este inclus și iPhone-ul. Nu poate restaura zilele șterse de macOS înainte de instalare.
