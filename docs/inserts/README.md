# Inserts

[![Fusion 360](https://img.shields.io/badge/Autodesk-Fusion%20360-F60?logo=autodesk&logoColor=white)](#start-in-3-steps)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS-0078D6?logo=windows&logoColor=white)](#start-in-3-steps)
[![Languages](https://img.shields.io/badge/UI-DE%20%7C%20EN%20%7C%20ES%20%7C%20FR%20%7C%20IT-4c1.svg)](#languages)
[![Dependencies](https://img.shields.io/badge/dependencies-none-4c1.svg)](#start-in-3-steps)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Donate](https://img.shields.io/badge/Donate-PayPal-00457C.svg?logo=paypal)](https://www.paypal.com/donate/?hosted_button_id=6CDEVZGJWTNQQ)

Receiving holes for **heat-set threaded inserts** in Fusion 360, one click per hole. Choose Ruthex, JLC3DP or your
own size – or a hex nut, square nut, countersunk, socket head or button head screw – click sketch points, circles or spots on a planar face – each gets the hole the maker asks for. Part of
the [fusion360](../../README.md) repository.

**Full documentation** in English, Deutsch, Italiano, Español and Français: [index.md](index.md).

| Folder | Purpose | Language | Start | Build |
|---|---|---|---|---|
| `apps/desktop-inserts/Inserts` | the add-in | Python 3 (the one inside Fusion) | copy into Fusion's add-in folder, then *Run* | – |

## Start in 3 steps

1. Copy `apps/desktop-inserts/Inserts` to `%APPDATA%\Autodesk\Autodesk Fusion 360\API\AddIns`
   (macOS: `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/AddIns`).
2. In Fusion: **Utilities → ADD-INS → Add-Ins**, select *Inserts*, press **Run**.
3. **SOLID → Create → Inserts**: pick maker and size, click the spots, OK.

## Dialog

| Field | Meaning |
|---|---|
| Maker / standard | Ruthex, JLC3DP, Custom, or a nut or screw standard |
| Play, Rotation | nuts and screws only: clearance per side, turn of the nut pocket |
| Size | from the maker's table; for Custom: *(new)* or one of your templates |
| Hole diameter, depth, counterbore | Custom only; counterbore diameter 0 = none |
| Template name, Save as template | Custom only; stores the values in `templates.json` |
| Hole | read-only: the values that will be used |
| Points | sketch points, circles (centre), spots on a planar face |
| Flip direction | turns the holes round |

The last choice is remembered, also across restarts.

## Hole tables

From the makers, with the source in the code above each table – see [settings](en/settings.md):

- **Ruthex**: size table on the product pages, hole Ø d3, depth L + 1 mm. M2 to M10, short and Voron variants.
- **JLC3DP**: threaded insert service, all eight types (M3, M4, M5), two with a counterbore.

Neither maker recommends a chamfer, so the add-in makes none.

## Languages

German, English, Spanish, French and Italian, following Fusion's language setting.

## Notes & caveats

- Tested offline only. The hole creation in Fusion has not been run yet.
- Holes go into the active component.

## Development

```powershell
python tools/inserts/test_inserts.py
```

## License

MIT – see [LICENSE](LICENSE).

## Donate via PayPal

If this project helps you: [Donate via PayPal](https://www.paypal.com/donate/?hosted_button_id=6CDEVZGJWTNQQ)
