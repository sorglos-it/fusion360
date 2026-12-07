# Installation

## Requirements

Autodesk Fusion 360 on Windows or macOS. Nothing else.

## Copy the add-in

Copy the folder `apps/desktop-inserts/Inserts` into Fusion's add-in folder:

| OS | Path |
| --- | --- |
| Windows | `%APPDATA%\Autodesk\Autodesk Fusion 360\API\AddIns\` |
| macOS | `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/AddIns/` |

## First start

1. In Fusion: **Utilities → ADD-INS → Add-Ins**.
2. Select *Inserts*, tick *Run on Startup*, press **Run**.
3. The button sits on the **SOLID** tab under *Create*. Its name shows the version, e.g. *Inserts (1.0.0.1)*.

## Removal

Stop the add-in in the same dialog and delete the folder. Your templates stay in the data folder described in
[settings.md](settings.md); delete it too if you want them gone.
