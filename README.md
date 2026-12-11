# fusion360

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Donate](https://img.shields.io/badge/Donate-PayPal-blue)](https://www.paypal.com/donate/?hosted_button_id=6CDEVZGJWTNQQ)

All Fusion 360 add-ins by Sorglos in one repository. Each add-in is a folder you copy into Fusion's add-in directory;
none of them needs anything installed besides Fusion 360.

| Folder | Purpose | Language | Start | Build | Details | Full documentation |
| --- | --- | --- | --- | --- | --- | --- |
| `apps/desktop-dovetail` | Sketch lines become dovetail, triangle or box joints | Python | copy `Dovetail` into the add-in folder | – | [Dovetail](docs/dovetail/README.md) | [5 languages](docs/dovetail/index.md) |
| `apps/desktop-inserts` | Holes for threaded inserts (Ruthex, JLC3DP, custom), nut pockets and screw heads at clicked points | Python | copy `Inserts` into the add-in folder | – | [Inserts](docs/inserts/README.md) | [5 languages](docs/inserts/index.md) |
| `apps/desktop-sketch-grid` | Grid of shapes around a sketch point | Python | copy `SketchGrid` into the add-in folder | – | [SketchGrid](docs/sketch-grid/README.md) | [5 languages](docs/sketch-grid/index.md) |
| `apps/desktop-system3e` | Places SYSTEM 3E wall elements (74 types) on a clicked point | Python | copy `System3E` into the add-in folder | – | [System3E](docs/system3e/README.md) | [5 languages](docs/system3e/index.md) |
| `apps/desktop-template` | Starting point for a new add-in | Python | `python tools/template/new_addin.py MyAddIn` | – | [AddInTemplate](docs/template/README.md) | [5 languages](docs/template/index.md) |

**Everything about one add-in – what it does, its dialog, its limits – is in its own README, linked under
*Details*.** This page only lists them. Every add-in keeps its own version in `apps/desktop-<name>/VERSION` and its
change list in `docs/<name>/CHANGELOG.md`. Helper scripts live in `tools/<name>/`. Finished ZIP files are under
[Releases](https://github.com/sorglos-it/fusion360/releases).

## Start in 3 steps

1. Copy the add-in folder, for example `apps/desktop-dovetail/Dovetail`, to
   `%APPDATA%\Autodesk\Autodesk Fusion 360\API\AddIns`.
2. In Fusion: Utilities → ADD-INS → Add-Ins.
3. Select the add-in and press Run.

## Tests

The tests run without Fusion, one file per add-in:

```powershell
python apps/desktop-dovetail/tests/test_geometry.py
```

The documentation has its own check – all five languages complete, every link valid:

```powershell
python tools/check_docs.py
```

## Known limits

- `tools/system3e/mesh_to_solid.py` expects the SYSTEM 3E model files under `assets/system3e/`; they are not part
  of the repository.

## License

MIT – Copyright (c) 2026 Sorglos Thomas Weirich

## Donate via PayPal

If this project helps you: [Donate via PayPal](https://www.paypal.com/donate/?hosted_button_id=6CDEVZGJWTNQQ)
