---
title: knowledgeC.db e Tempo di utilizzo sul Mac: come funziona
description: knowledgeC.db è un database SQLite di macOS con dati usati da Tempo di utilizzo. Ecco dove si trova, come leggerlo e perché conserva solo poche settimane.
question: Cos’è knowledgeC.db e come leggo i dati di Tempo di utilizzo al suo interno?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db è un database SQLite in cui macOS registra attività come l’app in uso e i relativi orari.** La copia del singolo utente si trova in `~/Library/Application Support/Knowledge/knowledgeC.db` ed è una delle fonti di Tempo di utilizzo. Puoi leggerla con lo strumento integrato `sqlite3` dopo aver concesso a Terminale l’accesso completo al disco, preferibilmente lavorando su una copia. Il formato non è documentato, copre all’incirca le stesse quattro settimane del resoconto e nelle versioni recenti di macOS molti dati sono stati spostati in un archivio più nuovo chiamato Biome.

## Dove si trova e cosa contiene

Il file è nella Libreria del tuo utente, accanto a file con suffissi `-wal` e `-shm` che contengono le scritture recenti. La tabella principale è `ZOBJECT`. Ogni riga è un evento con un orario di inizio e fine e il nome di uno «stream» che ne indica il tipo. Quelli rilevanti per Tempo di utilizzo sono:

- `/app/usage`: l’app in primo piano, con l’identificatore bundle in `ZVALUESTRING` (per esempio `com.apple.Safari`).
- `/app/webUsage`: il tempo sui siti web registrato per i browser.

`ZSTARTDATE` e `ZENDDATE` usano il tempo assoluto del Mac: secondi dal 1° gennaio 2001. Aggiungi 978307200 per ottenere il tempo Unix. La colonna `ZSOURCE` rimanda alla tabella `ZSOURCE`, che include un identificatore del dispositivo e permette di distinguere le righe sincronizzate da altri dispositivi.

Esiste anche una copia a livello di sistema in `/private/var/db/CoreDuet/Knowledge/`, protetta in modo più restrittivo. Per il tuo utilizzo personale, consulta quella nella tua Libreria.

## Come leggerlo in sicurezza

1. Apri **menu Apple > Impostazioni di Sistema > Privacy e Sicurezza > Accesso completo al disco** e attivalo per **Terminale**. Chiudi e riapri Terminale.
2. Copia il database e i file associati in una tua cartella: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Apri la copia: `sqlite3 ~/kc/knowledgeC.db`
4. Elenca gli stream registrati dal Mac: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Controlla l’intervallo di date: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Quando hai finito, digita `.quit` e disattiva l’accesso completo al disco per Terminale se non ti serve più.

Perché copiare prima il file? Quello originale è in uso dal sistema. Leggere una copia non interferisce con esso ed evita modifiche accidentali. Copia anche il file `-wal`, altrimenti potrebbero mancare i record più recenti.

Per una query pronta che esporta in un file per fogli di calcolo i dati per app e per giorno, vedi [esportare Tempo di utilizzo in CSV](/screen-time-csv-export/).

## Limiti da tenere presenti

- **Lo stesso breve intervallo.** I record vengono eliminati all’incirca con gli stessi tempi di Tempo di utilizzo, circa quattro settimane. Il database non è un archivio nascosto a lungo termine e non permette di recuperare i giorni eliminati.
- **Biome.** Da macOS 13 e iOS 16 Apple registra molti dati in Biome, sotto `~/Library/Biome`, in un formato non documentato. A seconda della versione, `knowledgeC.db` potrebbe contenere meno dati del resoconto o alcuni stream potrebbero essere vuoti.
- **Formato non documentato e variabile.** Apple può cambiare i nomi di tabelle e stream con qualsiasi aggiornamento. Una query che funziona oggi potrebbe non restituire nulla dopo un aggiornamento.
- **I totali non sempre coincidono.** Tempo di utilizzo applica proprie regole alle sessioni sovrapposte o molto brevi: le tue somme possono quindi differire dal resoconto Apple.
- **Dati dell’iPhone.** Arrivano al Mac solo con Condividi sui dispositivi attivo; la posizione in cui vengono salvati dipende dalla versione di macOS.

## Domande frequenti

### Posso aprire knowledgeC.db senza accesso completo al disco?

No. macOS protegge la cartella Knowledge: Terminale, o qualsiasi app, riceve l’errore «Operation not permitted» finché non ha l’accesso completo al disco. È l’unico modo in cui macOS consente di leggere i dati di Tempo di utilizzo.

### knowledgeC.db contiene dati più vecchi di quelli in Impostazioni di Sistema?

In pratica no. Viene ripulito all’incirca con gli stessi tempi, quindi di solito trovi poche settimane, non mesi.

### Esiste un knowledgeC.db su iPhone?

iOS ha database simili, ma non sono accessibili su un normale iPhone. Né le app né gli utenti possono aprirli: il Mac è quindi il posto pratico per leggere questi dati.

### Posso eliminarlo o modificarlo?

Non farlo. Modificare i database di sistema può compromettere Tempo di utilizzo o altre funzioni e non offre vantaggi. Lavora solo su copie.

## Quando è utile Screen Time History

[Screen Time History](/) è un’app per Mac che legge i dati di Tempo di utilizzo con accesso completo al disco: non devi scrivere query né seguire i cambiamenti di formato. Conserva ogni giorno dall’installazione in poi, compreso l’iPhone con Condividi sui dispositivi attivo, e non può recuperare i giorni già rimossi dal sistema.
