---
title: Come vedere la cronologia di Tempo di utilizzo sul Mac
description: Sul Mac trovi la cronologia in Impostazioni di Sistema > Tempo di utilizzo > Attività app e siti web. Con il menu Data risali a circa quattro settimane.
question: Come vedo la cronologia di Tempo di utilizzo sul Mac?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Apri Impostazioni di Sistema > Tempo di utilizzo > Attività app e siti web, poi torna indietro con le frecce o il menu a comparsa Data.** Puoi vedere singoli giorni o settimane intere, solo per il Mac o per tutti i tuoi dispositivi. La cronologia arriva indietro solo di circa quattro settimane: macOS elimina i giorni più vecchi e non c’è un’impostazione, un’esportazione o una copia iCloud che li conservi più a lungo.

## Vedere giorni e settimane precedenti sul Mac

1. Scegli **menu Apple** > **Impostazioni di Sistema** e fai clic su **Tempo di utilizzo** nella barra laterale.
2. Fai clic su **Attività app e siti web**.
3. Usa il menu a comparsa **Dispositivi** per scegliere questo Mac, l’iPhone o **Tutti i dispositivi**.
4. Usa le **frecce sinistra e destra** per spostarti di un giorno alla volta oppure apri il **menu a comparsa Data** e scegli una settimana, per esempio **Settimana scorsa**.
5. Sotto il grafico, usa il menu a comparsa **Mostra** per passare dalle app alle categorie e fai clic su un’app per vederne il tempo nel periodo selezionato.
6. Fai clic su **Oggi** per tornare al giorno corrente.

Per la cronologia di attivazioni e notifiche, torna al pannello di Tempo di utilizzo e apri **Attivazioni schermo** o **Notifiche**: i controlli della data sono simili.

Se l’iPhone non compare nel menu a comparsa **Dispositivi**, attiva **Condividi sui dispositivi** sia sull’iPhone sia sul Mac. Per la configurazione, vedi [Tempo di utilizzo sul Mac](/screen-time-on-mac/).

## Quanto indietro arriva, e perché

Apple non pubblica un numero, ma il resoconto del Mac conserva all’incirca le stesse quattro settimane dell’iPhone. Quando un giorno diventa troppo vecchio, scompare sia da Impostazioni di Sistema sia dal database sottostante. Non esiste una vista mensile o annuale, quindi il solo resoconto di Apple non può rispondere a domande come «quanto ho usato il Mac a marzo?». Per approfondire, vedi [quanto indietro arriva Tempo di utilizzo](/see-screen-time-from-months-ago/).

## Dove si trova la cronologia sul disco

Sul Mac i dati di Tempo di utilizzo sono in database di sistema, non in un file che puoi aprire normalmente. Storicamente il principale è `knowledgeC.db` in `~/Library/Application Support/Knowledge/`, con i dati delle app nella tabella `ZOBJECT` sotto stream come `/app/usage`. Da macOS 13 Apple registra molti dati anche in Biome (`~/Library/Biome`), i cui formati non sono documentati e cambiano tra le versioni.

Per leggere questi file devi concedere l’accesso completo al disco a Terminale o a un altro strumento. Se vuoi provare, copia prima il file e interroga la copia. I record coprono lo stesso breve periodo, quindi non troverai una cronologia più vecchia. Vedi [knowledgeC.db e Tempo di utilizzo](/knowledgec-db-screen-time/).

## Domande frequenti

### Posso esportare la cronologia di Tempo di utilizzo dal Mac?

Non da Impostazioni di Sistema: non c’è un pulsante di esportazione. Le opzioni sono schermate, trascrizione manuale dei numeri, query al database o un’app che lo legge. Vedi [esportare i dati di Tempo di utilizzo su Mac](/export-screen-time-data-mac/).

### Perché il Mac mostra meno giorni dell’iPhone?

Ogni dispositivo conserva il proprio intervallo a partire dall’attivazione di Tempo di utilizzo. Se sul Mac Tempo di utilizzo o Condividi sui dispositivi è stato attivato da poco, oppure il Mac è stato inizializzato o collegato a un altro Apple Account, avrà meno dati da mostrare.

### Un backup di Time Machine conserva il vecchio tempo di utilizzo?

Un backup di Time Machine potrebbe includere copie di questi database, ma Apple non offre alcun modo per ripristinare da lì la cronologia di Tempo di utilizzo. Sostituire manualmente i database di sistema può creare problemi. Non considerarlo un archivio della cronologia.

## Quando è utile Screen Time History

[Screen Time History](/) è un’app per Mac che legge gli stessi dati con la tua autorizzazione, tramite accesso completo al disco, e conserva ogni giorno dall’installazione in poi. Offre viste mensili e annuali, medie giornaliere, tempo per app ed esportazione dell’intera cronologia. Con Condividi sui dispositivi attivo include anche l’iPhone. Non può ripristinare i giorni che macOS aveva eliminato prima dell’installazione.
