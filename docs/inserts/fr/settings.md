# Réglages et tableaux

Toutes les valeurs sont en mm. La *Profondeur* est la profondeur totale du trou ; le fond est plat.

## Ruthex

Source : tableau des tailles (image "GRÖSSE") sur chaque page produit des inserts Ruthex, par exemple
<https://www.ruthex.de/products/ruthex-gewindeeinsatz-m3-100-stuck-rx-m3x5-7-messing-gewindebuchsen>, consulté le
2026-12-07. Trou = Ø d3, profondeur = "L + 1 mm min", paroi = "min. w". Les lignes en pouces sont omises.

| Taille | Trou Ø | Profondeur | Paroi min. |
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

Source : tableau "Insert Hole Requirements" du service d'inserts filetés,
<https://jlc3dp.com/help/article/threaded-insert-service>, consulté le 2026-12-07. JLC3DP ne propose que ces huit types.
La page demande en outre au moins 3 mm de paroi, une zone plane de 14 × 14 mm et un dessin 2D qui repère chaque insert.

| Type | Trou Ø | Profondeur | Lamage Ø × profondeur |
| --- | --- | --- | --- |
| M3 TTH-M3*6.25-HD4.7 | 4.0 | 7.0 | 4.7 × 1.0 |
| M3 DPLK-M3 | 3.9 | 7.0 | – |
| M3 ELH1-M3*5.8*0.56-HD5.56 | 3.8 | 7.0 | 5.6 × 0.8 |
| M3 M3*4*3 | 3.6 | 5.0 | – |
| M3 M3*4*5 | 3.6 | 7.0 | – |
| M4 M4*5*4 | 4.6 | 6.0 | – |
| M4 M4*5*8 | 4.6 | 10.0 | – |
| M5 M5*6*5 | 5.9 | 7.0 | – |

## Fichiers écrits par le module

| Fichier | Contenu |
| --- | --- |
| `templates.json` | vos modèles personnalisés : nom → diamètre, profondeur, lamage |
| `last.json` | le dernier choix |

Ils se trouvent dans `%APPDATA%\Sorglos\Inserts\` (Windows) ou `~/Library/Application Support/Sorglos/Inserts/` (macOS),
en dehors du dossier du module, afin qu'une mise à jour ne les efface pas.
