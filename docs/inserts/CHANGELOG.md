# Changelog

## 1.1.0.0 – 2026-12-07

- New choices: hex nut ISO 4032, square nut DIN 562, countersunk screw ISO 10642, socket head screw ISO 4762 and
  button head screw ISO 7380. Each spot gets the pocket or countersink and a clearance hole (ISO 273 medium).
- New fields *Play* (default 0.2 mm) and *Rotation* for nut pockets. Nut pockets are a sketch and a cut extrusion.
- Ruthex inch (UNC) inserts #2-56 to 3/8"-16 from the same size table. JLC3DP offers no inch inserts.
- The *Face* field is gone, and with it construction points and body corners as targets: sketch points, circles
  and clicks on a planar face cover the need.
- Not yet tested in Fusion.

## 1.0.0.1 – 2026-12-07

- Holes have a flat bottom (tip angle 180°) instead of a drill tip; the insert gets the full depth.

## 1.0.0.0 – 2026-12-07

- First version. One button on the SOLID tab places receiving holes for heat-set threaded inserts at every clicked
  sketch point, circle centre, construction point, corner or spot on a planar face.
- Hole tables from the makers: Ruthex (size table on the product pages, metric rows) and JLC3DP (threaded insert
  service, all eight types). Custom sizes can be saved as templates.
- The last choice is kept in a file and survives a restart of Fusion.
- Tested in Fusion: the holes are created.
