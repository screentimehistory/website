---
title: Come esportare i dati di Tempo di utilizzo dall’iPhone
description: iPhone non esporta Tempo di utilizzo. Puoi salvare schermate, annotare i dati o sincronizzarli con un Mac tramite Condividi sui dispositivi ed esportarli lì.
question: Come esporto i dati di Tempo di utilizzo dal mio iPhone?
updated: 2026-12-01
related: 
faq: true
---
**Su iPhone non c’è un’opzione di esportazione.** Tempo di utilizzo di Apple su iOS non ha pulsanti per esportare, condividere o scaricare i dati, e le app non possono leggere i dati grezzi sul telefono. Hai due strade pratiche: copiare il resoconto a mano, con schermate o un registro, oppure attivare **Condividi sui dispositivi** per sincronizzare l’utilizzo dell’iPhone con un Mac ed estrarre i dati da lì. In entrambi i casi ottieni solo le ultime quattro settimane circa, perché è tutto ciò che Apple conserva.

## Metodo 1: copiare il resoconto a mano

1. Apri **Impostazioni > Tempo di utilizzo** e tocca **Media giornaliera** (su iOS 26 e precedenti: **Visualizza attività su app e siti web**).
2. Tocca **Settimana** (oppure **Giorno** per i singoli giorni).
3. Fai una schermata del grafico con il totale e la media giornaliera.
4. Scorri e salva anche le sezioni delle **app più usate**, delle **Attivazioni schermo**, della **prima app usata dopo l’attivazione** e delle **Notifiche**, secondo necessità. Espandi prima l’elenco delle app più usate per visualizzarlo per intero.
5. Scorri indietro alle settimane precedenti e ripeti per tutte quelle che ti interessano.
6. Se ti servono i numeri in un foglio di calcolo, trascrivili dalle schermate. Testo attivo permette di selezionare e copiare il testo di una schermata, velocizzando il lavoro.

Funziona su qualsiasi iPhone, non richiede un computer e puoi condividere le schermate direttamente da Foto. Diventa lento se vuoi il dettaglio per app su molti giorni.

## Metodo 2: sincronizzare con un Mac ed esportare da lì

Se hai un Mac con lo stesso Apple Account, il tempo di utilizzo dell’iPhone può comparire anche lì:

1. Su iPhone apri **Impostazioni > Tempo di utilizzo > Gestisci il tempo di utilizzo** e attiva **Condividi sui dispositivi** (su iOS 26 e precedenti si trova direttamente in **Impostazioni > Tempo di utilizzo**).
2. Sul Mac apri **menu Apple > Impostazioni di Sistema > Tempo di utilizzo** e attiva **Condividi sui dispositivi** nella parte inferiore del pannello.
3. Attendi la sincronizzazione, poi sul Mac apri **Attività app e siti web** e scegli l’iPhone dal menu a comparsa **Dispositivi**.

Quando i dati dell’iPhone sono sul Mac hai più opzioni: leggerli dal database di sistema con `sqlite3` oppure usare un’app per Mac che legge i dati di Tempo di utilizzo. Vedi [esportare i dati di Tempo di utilizzo su Mac](/export-screen-time-data-mac/) e la guida passo passo per [esportare Tempo di utilizzo in CSV](/screen-time-csv-export/).

Se l’iPhone non compare mai nel menu Dispositivi, vedi Condividi sui dispositivi non funziona.

## Cosa non funziona

- **Backup dell’iPhone.** Un backup del Finder o di iCloud non è un’esportazione leggibile di Tempo di utilizzo; ripristinarlo non riporta i vecchi resoconti.
- **App dell’App Store.** Le API di Tempo di utilizzo di Apple permettono alle app di impostare limiti e mostrare alcuni dati nelle proprie schermate, ma non forniscono la cronologia grezza da esportare.

## Domande frequenti

### Posso esportare Tempo di utilizzo in un file CSV dall’iPhone?

No. Tempo di utilizzo su iOS non esporta in CSV né in altri formati. Sul telefono, la soluzione più vicina è trascrivere in un foglio di calcolo i numeri delle schermate.

### Quanto indietro posso arrivare con l’esportazione?

Solo fino ai dati ancora visibili in Tempo di utilizzo, cioè circa quattro settimane. I giorni precedenti vengono eliminati e nessun metodo può esportarli.

### Serve un Mac?

Solo per il secondo metodo. Le schermate e un registro manuale si possono fare con il solo iPhone.

### I dati dell’iPhone di mio figlio si sincronizzano con il mio Mac?

Non in modo affidabile. Condividi sui dispositivi sincronizza i dispositivi con lo stesso Apple Account, mentre tuo figlio usa il proprio. In famiglia permette di vedere il suo resoconto, ma per conservarne i numeri il metodo affidabile è salvare schermate di quel resoconto.

## Quando è utile Screen Time History

[Screen Time History](/) è un’app per Mac, quindi segue il secondo metodo: con Condividi sui dispositivi attivo legge i dati dell’iPhone sincronizzati con il Mac, conserva ogni giorno dall’installazione in poi ed esporta il tempo giornaliero per app di tutta la cronologia. Un’app per iPhone arriverà presto sull’App Store. Non può esportare i giorni che Apple aveva eliminato prima dell’installazione.
