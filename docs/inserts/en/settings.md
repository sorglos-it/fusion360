# Settings and tables

All values are in mm. *Depth* is the full depth of the hole; the bottom is flat.

## Ruthex

Source: size table (picture "GRÖSSE") on every Ruthex insert product page, for example
<https://www.ruthex.de/products/ruthex-gewindeeinsatz-m3-100-stuck-rx-m3x5-7-messing-gewindebuchsen>, read on
2026-12-07. Hole = Ø d3, depth = "L + 1 mm min", wall = "min. w". The inch rows are left out.

| Size | Hole Ø | Depth | Min. wall |
| --- | --- | --- | --- |
| M2 (RX-M2x4) | 3.2 | 5.0 | 1.3 |
| M2.5 (RX-M2.5x5.7) | 4.0 | 6.7 | 1.6 |
| M3 Short (RX-M3x4.0) | 4.0 | 5.0 | 1.6 |
| M3 (RX-M3x5.7) | 4.0 | 6.7 | 1.6 |
| M3 Voron (RX-M3x5x4) | 4.4 | 5.0 | 1.3 |
| M4 Short (RX-M4Sx4.0) | 5.6 | 5.0 | 2.1 |
| M4 (RX-M4x8.1) | 5.6 | 9.1 | 2.1 |
| M5 Short (RX-M5Sx5.8) | 6.4 | 6.8 | 2.6 |
| M5 (RX-M5x9.5) | 6.4 | 10.5 | 2.6 |
| M6 Short (RX-M6x6.8) | 8.0 | 7.8 | 3.3 |
| M6 (RX-M6x12.7) | 8.0 | 13.7 | 3.3 |
| M8 (RX-M8x12.7) | 9.6 | 13.7 | 4.5 |
| M10 | 12.0 | 13.7 | 6.0 |

## JLC3DP

Source: table "Insert Hole Requirements" of the threaded insert service,
<https://jlc3dp.com/help/article/threaded-insert-service>, read on 2026-12-07. JLC3DP offers only these eight types.
The page also asks for at least 3 mm wall, a flat area of 14 × 14 mm and a 2D drawing marking every insert.

| Type | Hole Ø | Depth | Counterbore Ø × depth |
| --- | --- | --- | --- |
| M3 TTH-M3*6.25-HD4.7 | 4.0 | 7.0 | 4.7 × 1.0 |
| M3 DPLK-M3 | 3.9 | 7.0 | – |
| M3 ELH1-M3*5.8*0.56-HD5.56 | 3.8 | 7.0 | 5.6 × 0.8 |
| M3 M3*4*3 | 3.6 | 5.0 | – |
| M3 M3*4*5 | 3.6 | 7.0 | – |
| M4 M4*5*4 | 4.6 | 6.0 | – |
| M4 M4*5*8 | 4.6 | 10.0 | – |
| M5 M5*6*5 | 5.9 | 7.0 | – |

## Files the add-in writes

| File | Content |
| --- | --- |
| `templates.json` | your custom templates: name → diameter, depth, counterbore |
| `last.json` | the last choice |

They live in `%APPDATA%\Sorglos\Inserts\` (Windows) or `~/Library/Application Support/Sorglos/Inserts/` (macOS),
outside the add-in folder, so an update does not wipe them.
