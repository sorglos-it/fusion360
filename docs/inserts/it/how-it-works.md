# Come funziona

## File

| File | Compito |
| --- | --- |
| `Inserts.py` | finestra, anteprima, creazione dei fori |
| `inserts_data.py` | tabelle dei fori, modelli, ultima scelta – senza import di Fusion, testabile offline |
| `inserts_core.py` | meccanismo comune del modello di base: lingue, gestori, pulsante nella barra |

## Dal clic al foro

1. Ogni elemento selezionato viene letto insieme al punto in cui è stato cliccato.
2. I punti di schizzo e i centri dei cerchi posizionano il foro con `setPositionBySketchPoint`. Una faccia usa il punto cliccato,
   i punti di costruzione e gli spigoli usano la faccia scelta, entrambi con `setPositionByPoint`.
3. Con la svasatura il foro è un foro svasato, altrimenti un foro semplice; la profondità è un'estensione a distanza.
4. Ogni punto diventa una funzione di foro a sé nel componente attivo.

## Controlli

Il pulsante OK resta grigio finché il foro è impossibile (diametro o profondità 0, svasatura più stretta del foro o
più profonda), non è selezionato alcun punto, oppure un punto di costruzione o uno spigolo non ha una faccia.
