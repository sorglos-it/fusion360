# Usage

## Place holes

1. Press **Inserts** on the SOLID tab.
2. Pick the **Maker**: Ruthex, JLC3DP or Custom.
3. Pick the **Size**. The box *Hole* shows diameter, depth, counterbore and minimum wall from the table.
4. Click the spots in **Points**. Several at once are fine. Accepted are:
   - sketch points and sketch circles (the centre is used),
   - a spot on a planar face (the hole goes exactly where you clicked).
5. **Flip direction** turns the holes round if they come out of the wrong side; there is no preview.
6. Press **OK**. Every spot becomes its own hole feature in the timeline.

Points selected before pressing the button are taken over.

## Custom sizes and templates

1. Pick the maker **Custom**. The fields for diameter, depth and counterbore appear.
2. Counterbore diameter 0 means no counterbore.
3. Enter a **Template name** and press **Save as template**. The template now appears under *Size*.
4. Picking a template fills the fields; change them and save under the same name to update it.

## Nuts and screws

Under *Maker / standard* there are also five standard parts. Each spot gets a pocket and a clearance hole through
the whole part (ISO 273, medium).

| Choice | What is cut |
| --- | --- |
| Clearance hole | plain hole, diameter = clearance (ISO 273 medium) + play (default 0), through all or to a depth |
| Hex nut ISO 4032 | hexagonal pocket, depth = nut height + play |
| Lock nut DIN 985 | hexagonal pocket, depth = total height with nylon ring + play |
| Square nut DIN 562 | square pocket, depth = nut height + play |
| Countersunk screw ISO 10642 | 90° countersink, diameter = head + 2 × play |
| Socket head screw ISO 4762 | counterbore for the head, head + play |
| Button head screw ISO 7380 | counterbore for the head, head + play |

- **Through all** off shows the field *Hole depth* for a blind hole of that depth.
- **Play** (default 0.2 mm) is added to every side of the pocket so printed parts fit. It is not from a standard.
- **Rotation** turns the nut pocket; at 0° one flat lies along the sketch's x axis.

## What is remembered

Maker, size, the custom values and *Flip direction* of the last OK are kept, also after a restart of Fusion.
