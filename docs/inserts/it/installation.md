# Installazione

## Requisiti

Autodesk Fusion 360 su Windows o macOS. Nient'altro.

## Copiare il componente aggiuntivo

Copiare la cartella `apps/desktop-inserts/Inserts` nella cartella dei componenti aggiuntivi di Fusion:

| Sistema | Percorso |
| --- | --- |
| Windows | `%APPDATA%\Autodesk\Autodesk Fusion 360\API\AddIns\` |
| macOS | `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/AddIns/` |

## Primo avvio

1. In Fusion: **Utilità → ADD-INS → Add-Ins**.
2. Selezionare *Inserts*, spuntare *Esegui all'avvio*, premere **Esegui**.
3. Il pulsante si trova nella scheda **SOLID** sotto *Crea*. Il suo nome mostra la versione, ad esempio *Inserti filettati (1.1.0.0)*.

## Rimozione

Fermare il componente aggiuntivo nella stessa finestra ed eliminare la cartella. I modelli restano nella cartella dei dati descritta in [settings.md](settings.md); eliminare anche quella se non servono più.
