# How it works

## Files

| File | Job |
| --- | --- |
| `Inserts.py` | dialog, preview, hole creation |
| `inserts_data.py` | hole tables, templates, last choice – no Fusion import, testable offline |
| `inserts_core.py` | shared machinery from the template: languages, handlers, toolbar button |

## From click to hole

1. Every selected entity is read with the spot where it was clicked.
2. Sketch points and circle centres place the hole with `setPositionBySketchPoint`. A face uses the clicked spot,
   construction points and corners use the chosen face, both with `setPositionByPoint`.
3. With a counterbore the hole is a counterbore hole, otherwise a simple hole; the depth is a distance extent.
4. Every spot becomes its own hole feature in the active component.

## Checks

The OK button stays grey while the hole is impossible (diameter or depth 0, counterbore narrower than the hole or
deeper than it), no point is selected, or a construction point or corner has no face.
