# Ajustes y tablas

Todos los valores están en mm. La *Profundidad* es la total del agujero; el fondo es plano.

## Ruthex

Fuente: tabla de tamaños (imagen "GRÖSSE") en cada página de producto de los insertos Ruthex, por ejemplo
<https://www.ruthex.de/products/ruthex-gewindeeinsatz-m3-100-stuck-rx-m3x5-7-messing-gewindebuchsen>, leída el
2026-12-07. Agujero = Ø d3, profundidad = "L + 1 mm min", pared = "min. w". Las filas en pulgadas (UNC) están incluidas; JLC3DP no ofrece insertos en pulgadas. El diálogo suma la *Holgura* (por defecto 0.2 mm) una vez al diámetro del agujero como tolerancia de impresión; 0 da el valor de la tabla.

| Tamaño | Agujero Ø | Profundidad | Pared mín. |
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
| #2-56 | 3.2 | 5.0 | 1.3 |
| #4-40 Short | 4.0 | 4.56 | 1.6 |
| #4-40 | 4.0 | 6.7 | 1.6 |
| #6-32 Short | 4.8 | 4.8 | 1.8 |
| #6-32 | 4.8 | 8.1 | 1.8 |
| #8-32 Short | 5.6 | 5.7 | 2.1 |
| #8-32 | 5.6 | 9.1 | 2.1 |
| #10-24 / #10-32 UNF | 6.4 | 10.5 | 2.6 |
| 1/4"-20 Short | 8.0 | 7.4 | 3.3 |
| 1/4"-20 | 8.0 | 13.7 | 3.3 |
| 5/16"-18 | 9.6 | 13.7 | 4.5 |
| 3/8"-16 | 11.9 | 13.7 | 6.0 |

## JLC3DP

Fuente: tabla "Insert Hole Requirements" del servicio de insertos roscados,
<https://jlc3dp.com/help/article/threaded-insert-service>, leída el 2026-12-07. JLC3DP ofrece solo estos ocho tipos.
La página pide además al menos 3 mm de pared, una zona plana de 14 × 14 mm y un plano 2D que marque cada inserto.

| Tipo | Agujero Ø | Profundidad | Avellanado Ø × profundidad |
| --- | --- | --- | --- |
| M3 TTH-M3*6.25-HD4.7 | 4.0 | 7.0 | 4.7 × 1.0 |
| M3 DPLK-M3 | 3.9 | 7.0 | – |
| M3 ELH1-M3*5.8*0.56-HD5.56 | 3.8 | 7.0 | 5.6 × 0.8 |
| M3 M3*4*3 | 3.6 | 5.0 | – |
| M3 M3*4*5 | 3.6 | 7.0 | – |
| M4 M4*5*4 | 4.6 | 6.0 | – |
| M4 M4*5*8 | 4.6 | 10.0 | – |
| M5 M5*6*5 | 5.9 | 7.0 | – |

## Tuercas y tornillos

Medidas nominales máximas; el diálogo suma la holgura. Las fuentes figuran en `inserts_data.py`: la muestra de la
ISO 4032, por lo demás tablas de normas en fasten.it y una tabla de taladros de paso (fuentes secundarias – las normas
son de pago).

| Tamaño | Paso ISO 273 | Tuerca hexagonal s × m | Tuerca autoblocante s × h | Tuerca cuadrada s × m | Cabeza avellanada dk | Cabeza cilíndrica dk × k | Cabeza abombada dk × k |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M2 | 2.4 | 4 × 1.6 | – | 4 × 1.2 | – | 3.8 × 2 | – |
| M2.5 | 2.9 | 5 × 2.0 | – | 5 × 1.6 | – | 4.5 × 2.5 | – |
| M3 | 3.4 | 5.5 × 2.4 | 5.5 × 4 | 5.5 × 1.8 | 6.72 | 5.5 × 3 | 5.7 × 1.65 |
| M4 | 4.5 | 7 × 3.2 | 7 × 5 | 7 × 2.2 | 8.96 | 7 × 4 | 7.6 × 2.2 |
| M5 | 5.5 | 8 × 4.7 | 8 × 5 | 8 × 2.7 | 11.20 | 8.5 × 5 | 9.5 × 2.75 |
| M6 | 6.6 | 10 × 5.2 | 10 × 6 | 10 × 3.2 | 13.44 | 10 × 6 | 10.5 × 3.3 |
| M8 | 9.0 | 13 × 6.8 | 13 × 8 | 13 × 4.0 | 17.92 | 13 × 8 | 14 × 4.4 |

## Agujeros simples

Agujero pasante: métrico ISO 273 medio; pulgadas ajuste normal de la tabla de Albany County Fasteners (fuente secundaria), leído en pulgadas y convertido. Aquí la holgura por defecto es 0.

| Tamaño | Pulgadas | mm |
| --- | --- | --- |
| M2 | – | 2.4 |
| M2.5 | – | 2.9 |
| M3 | – | 3.4 |
| M4 | – | 4.5 |
| M5 | – | 5.5 |
| M6 | – | 6.6 |
| M8 | – | 9.0 |
| M10 | – | 11.0 |
| M12 | – | 13.5 |
| #2 | 0.0960 | 2.44 |
| #4 | 0.1285 | 3.26 |
| #6 | 0.1495 | 3.8 |
| #8 | 0.1800 | 4.57 |
| #10 | 0.2055 | 5.22 |
| 1/4" | 0.2656 | 6.75 |
| 5/16" | 0.3438 | 8.73 |
| 3/8" | 0.4062 | 10.32 |
| 7/16" | 0.4688 | 11.91 |
| 1/2" | 0.5312 | 13.49 |

## Archivos que escribe el complemento

| Archivo | Contenido |
| --- | --- |
| `templates.json` | sus plantillas personalizadas: nombre → diámetro, profundidad, avellanado |
| `last.json` | la última elección |

Están en `%APPDATA%\Sorglos\Inserts\` (Windows) o `~/Library/Application Support/Sorglos/Inserts/` (macOS),
fuera de la carpeta del complemento, para que una actualización no los borre.
