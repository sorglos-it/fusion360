# Development

## Folders

| Path | Content |
| --- | --- |
| `apps/desktop-inserts/Inserts` | the add-in as copied into Fusion |
| `apps/desktop-inserts/tests/test_inserts.py` | offline test |
| `tools/inserts/` | test forwarder and icon script |
| `docs/inserts/` | this documentation |

## Offline test

```powershell
python tools/inserts/test_inserts.py
```

It runs the template check (manifest, import, five language files, icons), then checks the tables, the template
file and the point selection rules.

## Icon

```powershell
python tools/inserts/make_icon.py
```

## Changing a table

Edit `RUTHEX` or `JLC3DP` in `inserts_data.py`, keep the source comment above the table current and run the test.
Do not enter a value the maker does not publish.
