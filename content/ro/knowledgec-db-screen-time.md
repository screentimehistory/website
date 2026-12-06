---
title: Ce este knowledgeC.db și ce legătură are cu Timp de utilizare?
description: knowledgeC.db este o bază SQLite din macOS care înregistrează utilizarea aplicațiilor. Află unde se află, cum o citești și de ce păstrează puțin istoric.
question: Ce este knowledgeC.db și cum citesc din ea datele Timp de utilizare?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db este o bază de date SQLite în care macOS înregistrează activități, de exemplu ce aplicație era folosită și când.** Copia fiecărui utilizator se află la `~/Library/Application Support/Knowledge/knowledgeC.db` și este una dintre sursele funcției Timp de utilizare. O poți citi cu instrumentul inclus `sqlite3`, după ce acorzi Terminalului Acces complet la disc, de preferat lucrând pe o copie. Nu este documentată, acoperă aproximativ aceleași patru săptămâni ca raportul Timp de utilizare, iar în versiunile recente de macOS multe date au fost mutate într-un sistem mai nou, numit Biome.

## Unde se află și ce conține

Fișierul se află în dosarul Library al utilizatorului, alături de fișiere auxiliare cu terminațiile `-wal` și `-shm`, care conțin scrieri recente. Tabelul principal este `ZOBJECT`. Fiecare rând este un eveniment cu o oră de început, una de sfârșit și un nume de „flux” care indică tipul evenimentului. Fluxurile relevante pentru Timp de utilizare sunt:

- `/app/usage`: aplicația aflată în prim-plan, cu identificatorul pachetului în `ZVALUESTRING`, de exemplu `com.apple.Safari`.
- `/app/webUsage`: timpul petrecut pe site-uri web, înregistrat pentru browsere.

`ZSTARTDATE` și `ZENDDATE` sunt exprimate în timpul absolut Mac: secunde de la 1 ianuarie 2001. Adaugă 978307200 pentru a obține timpul Unix. Coloana `ZSOURCE` trimite la tabelul `ZSOURCE`, care include un identificator de dispozitiv, astfel încât rândurile sincronizate de pe alte dispozitive pot fi diferențiate.

Există și o copie la nivel de sistem în `/private/var/db/CoreDuet/Knowledge/`, protejată mai strict. Pentru utilizarea proprie, consultă copia din Library-ul tău.

## Cum o citești în siguranță

1. Deschide **meniul Apple > Configurări sistem > Intimitate și securitate > Acces complet la disc** și activează permisiunea pentru **Terminal**. Închide și redeschide Terminal.
2. Copiază baza de date și fișierele auxiliare într-un dosar propriu: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Deschide copia: `sqlite3 ~/kc/knowledgeC.db`
4. Afișează fluxurile înregistrate de Mac: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Verifică intervalul de date: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Scrie `.quit` când ai terminat și dezactivează Acces complet la disc pentru Terminal dacă nu mai ai nevoie de el.

De ce copiezi mai întâi: fișierul original este folosit de sistem. Citirea unei copii nu îl poate perturba și nu riști să modifici ceva din greșeală. Copiază și fișierul `-wal`, altfel pot lipsi cele mai recente înregistrări.

Pentru o interogare gata de folosit care calculează timpul pe aplicație și zi și îl scrie într-un fișier pentru foi de calcul, vezi [exportul CSV al datelor Timp de utilizare](/screen-time-csv-export/).

## Limite de care să ții cont

- **Aceeași perioadă scurtă.** Înregistrările sunt eliminate aproximativ în același ritm ca în Timp de utilizare, după circa patru săptămâni. Baza de date nu este o arhivă ascunsă pe termen lung, iar zilele șterse nu pot fi recuperate din ea.
- **Biome.** Din macOS 13 și iOS 16, Apple înregistrează multe date de utilizare în Biome, sub `~/Library/Biome`, într-un format nedocumentat. În funcție de versiune, `knowledgeC.db` poate conține mai puțin decât raportul Timp de utilizare sau unele fluxuri pot fi goale.
- **Nedocumentată și schimbătoare.** Apple poate schimba numele tabelelor și fluxurilor la orice actualizare. O interogare care merge azi poate să nu returneze nimic după o actualizare.
- **Totalurile nu coincid întotdeauna.** Timp de utilizare aplică propriile reguli pentru sesiunile suprapuse și cele foarte scurte, deci sumele tale pot diferi de raportul Apple.
- **Datele iPhone-ului.** Utilizarea iPhone-ului ajunge pe Mac doar când Partajare între dispozitive este activată, iar locul unde este stocată depinde de versiunea macOS.

## Întrebări frecvente

### Pot deschide knowledgeC.db fără Acces complet la disc?

Nu. macOS protejează dosarul Knowledge, așa că Terminal sau orice altă aplicație primește „Operation not permitted” până când are Acces complet la disc. Doar așa permite macOS citirea datelor Timp de utilizare.

### knowledgeC.db conține date mai vechi decât Configurări sistem?

În practică, nu. Este curățată aproximativ în același ritm, deci vei vedea de obicei câteva săptămâni, nu luni.

### Există knowledgeC.db și pe iPhone?

iOS are baze de date similare, dar nu sunt accesibile pe un iPhone obișnuit. Aplicațiile și utilizatorii nu le pot deschide, deci Mac-ul este locul practic pentru a citi aceste date.

### Pot să o șterg sau să o modific?

Nu face asta. Modificarea bazelor de date ale sistemului poate strica Timp de utilizare sau alte funcții și nu aduce niciun beneficiu. Lucrează doar pe copii.

## Cum te ajută Screen Time History

[Screen Time History](/) este o aplicație pentru Mac care citește datele Timp de utilizare cu Acces complet la disc. Nu mai trebuie să scrii interogări sau să urmărești singur schimbările de format. Păstrează fiecare zi de la instalare, inclusiv iPhone-ul când Partajare între dispozitive este activată, și nu poate readuce zilele eliminate deja de sistem.
