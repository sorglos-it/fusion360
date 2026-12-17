# Utilizzo

## Creare i fori

1. Premere **Inserti filettati** nella scheda SOLID.
2. Scegliere il **Produttore**: Ruthex, JLC3DP o Personalizzato.
3. Scegliere la **Misura**. Il riquadro *Foro* mostra diametro, profondità, svasatura e spessore minimo della parete dalla tabella.
4. Cliccare i punti in **Punti**. Se ne possono scegliere più d'uno. Sono accettati:
   - punti di schizzo e cerchi di schizzo (si usa il centro),
   - un punto su una faccia piana (il foro va esattamente dove si è cliccato).
5. **Inverti direzione** ribalta i fori se escono dal lato sbagliato; non c'è anteprima.
6. Premere **OK**. Ogni punto diventa una funzione di foro a sé nella linea temporale.

I punti selezionati prima di premere il pulsante vengono ripresi.

## Misure personalizzate e modelli

1. Scegliere il produttore **Personalizzato**. Compaiono i campi per diametro, profondità e svasatura.
2. Diametro della svasatura 0 significa nessuna svasatura.
3. Inserire un **Nome del modello** e premere **Salva come modello**. Il modello compare ora sotto *Misura*.
4. Scegliendo un modello si riempiono i campi; per aggiornarlo, modificare i valori e salvare con lo stesso nome.

## Dadi e viti

Sotto *Produttore / norma* ci sono anche cinque parti normalizzate. Ogni punto riceve una tasca e un foro passante
attraverso tutto il pezzo (ISO 273, medio).

| Scelta | Cosa viene tagliato |
| --- | --- |
| Foro passante | foro semplice, diametro = passaggio (ISO 273 medio) + gioco (predefinito 0), passante o fino a una profondità |
| Dado esagonale ISO 4032 | tasca esagonale, profondità = altezza del dado + gioco |
| Dado autobloccante DIN 985 | sede esagonale, profondità = altezza totale con anello in nylon + gioco |
| Dado quadro DIN 562 | tasca quadrata, profondità = altezza del dado + gioco |
| Vite a testa svasata ISO 10642 | svasatura a 90°, diametro = testa + 2 × gioco |
| Vite a testa cilindrica ISO 4762 | lamatura per la testa, testa + gioco |
| Vite a testa bombata ISO 7380 | lamatura per la testa, testa + gioco |

- Con **Passante** disattivato compare il campo *Profondità del foro* per un foro cieco di quella profondità.
- Il **Gioco** (predefinito 0.2 mm) viene aggiunto su ogni lato della tasca, così i pezzi stampati si adattano. Non proviene da una norma.
- La **Rotazione** ruota la tasca del dado; a 0° un lato è lungo l'asse x dello schizzo.

## Cosa viene ricordato

Produttore, misura, i valori personalizzati e *Inverti direzione* dell'ultimo OK vengono conservati, anche dopo il riavvio di Fusion.
