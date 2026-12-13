# Aiuto-Vista CYD enclosure (draft v0.1)

Parametric enclosure for the Cheap Yellow Display (ESP32-2432S028, 2.8″) with two
BNC sockets, a slide switch, a pen holder and room for either an 18650 cell
in a holder or a 803040 LiPo. The model is written in OpenSCAD
([`aiuto-vista-cyd.scad`](aiuto-vista-cyd.scad)); the source is the editable
form required by the [license](../../LICENSE.md). STL files are generated from it.

```bash
openscad -D 'part="body"' -D 'battery="18650"' -o body-18650.stl aiuto-vista-cyd.scad
openscad -D 'part="body"' -D 'battery="lipo"'   -o body-lipo.stl   aiuto-vista-cyd.scad
openscad -D 'part="lid"'                        -o lid.stl         aiuto-vista-cyd.scad
```

## Key dimensions

| | |
|---|---|
| Outer size (incl. pen holder) | about 124 × 80 × 60 mm (W × D × H) |
| Display tilt | 30° from vertical (`a`) |
| Window | 64 × 46 mm, glass pressed against the inside of a 2.4 mm front plate |
| PCB mounting | 4 posts, hole centres 78.5 × 42 mm, pilot hole 2.5 mm |
| BNC | Ø 10.0 mm hole, 24 mm spacing, left wall |
| Slide switch | right wall, lever points out, two heat-stake pins (Ø 1.9 mm) hold it |
| Lid | 4 self-tapping screws into posts, flush inside the rear opening |

## Printing

- Print the body **front face down** (display side on the bed): no supports, the
  largest overhang is 30° from vertical. The lid prints flat.
- PLA or PETG, 0.4 mm nozzle, 0.28 mm layers, 2 walls, 12 % gyroid.
- Fuzzy skin works on the outer walls; the glass surface stays smooth because
  it is the first layer.
- Four 10 mm silicone feet (adhesive) go into the recesses in the floor. They are
  needed: with smooth PLA the unit slides away from a 3 N finger press.

## Status

Draft for review. Still open: positions of the CYD connectors (USB, P1, CN1),
the charge socket opening (placeholder on the right wall), and the window
offset relative to the PCB centre. See the interactive preview in the session
that produced this draft.
