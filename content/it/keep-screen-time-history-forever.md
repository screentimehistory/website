---
title: Come conservare per sempre la cronologia di Tempo di utilizzo
description: Tempo di utilizzo elimina i giorni dopo circa quattro settimane. Per conservarli, salva ogni settimana con schermate, un registro o un’app automatica.
question: Come conservo per sempre la cronologia di Tempo di utilizzo?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Salvala prima che Apple la elimini.** Tempo di utilizzo di Apple conserva solo circa quattro settimane e non c’è un’impostazione per aumentarle. «Per sempre» significa quindi copiare i dati altrove almeno ogni poche settimane: con schermate, annotazioni o un’app che li archivia automaticamente. Non si possono salvare i giorni già scomparsi: prima inizi, più lunga sarà la tua cronologia.

## Una routine settimanale che non richiede app

1. Scegli un giorno fisso, per esempio ogni lunedì, e imposta un promemoria ricorrente.
2. Su iPhone apri **Impostazioni > Tempo di utilizzo > Media giornaliera** (su iOS 26 e precedenti: **Visualizza attività su app e siti web**).
3. Tocca **Settimana** e torna alla settimana appena conclusa.
4. Fai una schermata del grafico con il totale e la media giornaliera.
5. Scorri in basso e salva schermate delle **app più usate** e, se ti interessano, di **Attivazioni schermo** e **Notifiche**.
6. Copia il totale e la media giornaliera della settimana in un foglio di calcolo o in una nota: una riga per settimana.
7. Raccogli le schermate in un album di Foto chiamato «Tempo di utilizzo», per non perderle.

Sul Mac trovi lo stesso resoconto in **menu Apple > Impostazioni di Sistema > Tempo di utilizzo > Attività app e siti web**. Scegli il dispositivo dal menu a comparsa **Dispositivi**, così il registro resta coerente.

Dato che Apple conserva circa quattro settimane, saltare un lunedì non è un problema. Saltare un mese intero lascia un vuoto permanente.

## Le opzioni a confronto

### Schermate

Sono veloci e complete per ciò che appare sullo schermo, ma in seguito è difficile cercare o sommare i dati. Vanno bene come copia di riserva del registro.

### Un registro manuale

Un foglio di calcolo con data, totale settimanale, media giornaliera e le tre app principali. È facile sommare i dati per mese e anno e creare grafici. Contiene però solo ciò che scrivi, quindi il dettaglio per app è solitamente limitato.

### Leggere il database a mano (Mac, per utenti esperti)

Sul Mac i dati di Tempo di utilizzo si trovano in database di sistema come [knowledgeC.db](/knowledgec-db-screen-time/). Con l’accesso completo al disco per Terminale puoi copiarlo, interrogarlo con `sqlite3` e salvare i risultati. Contiene solo le stesse poche settimane: devi quindi ripetere l’operazione regolarmente. Inoltre Apple cambia il sistema di archiviazione tra le versioni di macOS senza preavviso. La guida [esportare Tempo di utilizzo in CSV](/screen-time-csv-export/) spiega i passaggi.

### Un’app che salva ogni giorno

Un’app per Mac con accesso completo al disco può leggere gli stessi dati di Tempo di utilizzo e conservare ogni giornata man mano. Non devi più ricordartene ogni lunedì e mantieni il dettaglio per app.

## Cosa può interrompere la cronologia

- **Disattivare Tempo di utilizzo.** **Disattiva “Attività app e siti web”** cancella la cronologia del dispositivo. Prima salva ciò che ti serve.
- **Un nuovo dispositivo.** Un nuovo iPhone o Mac di solito fa ripartire Tempo di utilizzo da zero, anche dopo un ripristino.
- **Cambiare Apple Account.** Uscire dall’account o usare Tempo di utilizzo con un account diverso può azzerare il resoconto.
- **Condividi sui dispositivi disattivato.** Senza questa opzione il Mac non vede l’utilizzo dell’iPhone, quindi qualsiasi salvataggio dal Mac copre solo il Mac.

La sincronizzazione di Tempo di utilizzo su iCloud non è un backup. Condivide lo stesso intervallo recente tra i dispositivi ed elimina i giorni vecchi con gli stessi tempi.

## Cosa non può includere «per sempre»

Non puoi aggiungere i giorni precedenti all’inizio del salvataggio. Se ti servono numeri più vecchi, cerca vecchie schermate in Foto e Messaggi. Per capire cosa si può recuperare e cosa no, vedi [tempo di utilizzo di mesi fa](/see-screen-time-from-months-ago/).

## Quando è utile Screen Time History

[Screen Time History](/) è un’app per Mac, con macOS 14 o successivo, che legge gli stessi dati di Tempo di utilizzo e conserva ogni giorno a partire dall’installazione, compreso l’iPhone quando Condividi sui dispositivi è attivo. La cronologia viene salvata anche nel tuo iCloud e puoi esportare il tempo giornaliero per app dell’intero periodo. Richiede l’accesso completo al disco e non può recuperare i giorni eliminati prima dell’installazione.
