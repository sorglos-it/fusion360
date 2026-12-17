# Changelog

## 1.2.0.0 – 2026-12-17

- New: lock nut DIN 985 (nylon ring), M3 to M8, hex pocket as deep as the whole nut.
- Fix: a nut pocket at a sketch point on a body face failed ("referencePlane is a BRepFace"). The pocket is now
  drawn into the point's own sketch, and every profile inside the polygon is cut, also when a circle splits it.
- Fix: the through hole of a nut failed ("logicalSelection") because the pocket had removed its start face. The
  hole is now made first, the pocket after it.
- New: plain clearance holes M2 to M12 (ISO 273 medium) and #2 to 1/2" (normal fit), through all or to a depth.
  *Play* defaults to 0 there and to 0.2 mm for the other kinds; it resets when the kind changes.
- Ruthex holes get a print tolerance: *Play* (default 0.2 mm) is added once to the hole diameter.
- The preview is gone: it did not follow a change of type and is not needed.
- A hole that points into the air ("no target body") is turned round automatically; a nut pocket follows it.
- Fix: holes could come out threaded (Fusion reused the last hole type); every hole is now a plain hole.
- Fix: through holes are a plain hole deeper than the whole model instead of "through all", which left a skin
  or a core in countersunk holes and failed with "logicalSelection".

## 1.1.0.0 – 2026-12-07

- New choices: hex nut ISO 4032, square nut DIN 562, countersunk screw ISO 10642, socket head screw ISO 4762 and
  button head screw ISO 7380. Each spot gets the pocket or countersink and a clearance hole (ISO 273 medium).
- New fields *Play* (default 0.2 mm) and *Rotation* for nut pockets. Nut pockets are a sketch and a cut extrusion.
- Ruthex inch (UNC) inserts #2-56 to 3/8"-16 from the same size table. JLC3DP offers no inch inserts.
- The *Face* field is gone, and with it construction points and body corners as targets: sketch points, circles
  and clicks on a planar face cover the need.
- Tested in Fusion.

## 1.0.0.1 – 2026-12-07

- Holes have a flat bottom (tip angle 180°) instead of a drill tip; the insert gets the full depth.

## 1.0.0.0 – 2026-12-07

- First version. One button on the SOLID tab places receiving holes for heat-set threaded inserts at every clicked
  sketch point, circle centre, construction point, corner or spot on a planar face.
- Hole tables from the makers: Ruthex (size table on the product pages, metric rows) and JLC3DP (threaded insert
  service, all eight types). Custom sizes can be saved as templates.
- The last choice is kept in a file and survives a restart of Fusion.
- Tested in Fusion: the holes are created.
