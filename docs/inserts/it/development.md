# Sviluppo

## Cartelle

| Percorso | Contenuto |
| --- | --- |
| `apps/desktop-inserts/Inserts` | il componente aggiuntivo così come viene copiato in Fusion |
| `apps/desktop-inserts/tests/test_inserts.py` | test offline |
| `tools/inserts/` | inoltro dei test e script dell'icona |
| `docs/inserts/` | questa documentazione |

## Test offline

```powershell
python tools/inserts/test_inserts.py
```

Esegue il controllo del modello di base (manifest, import, cinque file di lingua, icone), poi controlla le tabelle, il file dei modelli
e le regole di selezione dei punti.

## Icona

```powershell
python tools/inserts/make_icon.py
```

## Modificare una tabella

Modificare `RUTHEX` o `JLC3DP` in `inserts_data.py`, tenere aggiornato il commento con la fonte sopra la tabella ed eseguire il test.
Non inserire un valore che il produttore non pubblica.
