# Entwicklung

## Ordner

| Pfad | Inhalt |
| --- | --- |
| `apps/desktop-inserts/Inserts` | das Add-in, wie es in Fusion kopiert wird |
| `apps/desktop-inserts/tests/test_inserts.py` | Offline-Test |
| `tools/inserts/` | Test-Weiterleitung und Symbol-Skript |
| `docs/inserts/` | diese Dokumentation |

## Offline-Test

```powershell
python tools/inserts/test_inserts.py
```

Er führt die Vorlagenprüfung aus (Manifest, Import, fünf Sprachdateien, Symbole) und prüft dann die Tabellen, die Vorlagendatei
und die Regeln für die Punktauswahl.

## Symbol

```powershell
python tools/inserts/make_icon.py
```

## Tabelle ändern

`RUTHEX` oder `JLC3DP` in `inserts_data.py` bearbeiten, den Quellenkommentar über der Tabelle aktuell halten und den Test ausführen.
Keinen Wert eintragen, den der Hersteller nicht veröffentlicht.
