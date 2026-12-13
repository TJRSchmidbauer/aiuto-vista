# Aiuto-Vista CYD enclosure (draft v0.4)

Parametric enclosure for the Cheap Yellow Display (ESP32-2432S028, 2.8″) with two
BNC sockets, a slide switch, a pen holder and room for either an 18650 cell
in a holder or a 803040 LiPo. The model is written in OpenSCAD
([`aiuto-vista-cyd.scad`](aiuto-vista-cyd.scad)); the source is the editable
form required by the [license](../../LICENSE.md). STL files are generated from it.

```bash
openscad -D 'part="body"'  -o body.stl  aiuto-vista-cyd.scad
openscad -D 'part="door"'  -o door.stl  aiuto-vista-cyd.scad   # battery door, outer face down
openscad -D 'part="plate"' -o plate.stl aiuto-vista-cyd.scad   # front plate, face down
openscad -D 'part="lid"'   -o lid.stl   aiuto-vista-cyd.scad   # rear lid, face down
openscad -D 'part="pen"'   -o pen.stl   aiuto-vista-cyd.scad   # stylus, tip up
```

Parts: **body** (rounded shell), **plate** (front plate with window and the four
PCB posts; screw the CYD to it on the table, all screws straight), **lid**
(carries the MT3608 boost module, 3×AA -> 5 V), **pen** (stylus with a rounded tip and
a groove for the securing band).

## Key dimensions

| | |
|---|---|
| Outer size | about 109 × 98 × 60 mm (W × D × H), 67 mm with the pen clips |
| Display tilt | 30° from vertical (`a`) |
| Window | 64 × 46 mm in a separate 2.4 mm front plate |
| PCB mounting | 4 posts, hole centres 78.5 × 42 mm, pilot hole 2.5 mm |
| BNC | Ø 10.0 mm hole, 24 mm spacing, left wall |
| Slide switch | right wall, lever points out, two heat-stake pins (Ø 1.9 mm) hold it |
| Openings | left: 2 BNC; right: CYD USB-C + switch; floor: battery door (no screws); no charge socket |
| Battery | 3×AA holder 60.5 × 48.5 × 16 mm (`aa_l`, `aa_w`, `aa_h`), open side down. The depth `D` = 98 is set by this holder |
| Door | two hook tongues on the left, snap latch on the right (release with a fingernail in the notch). Printed outer face down, the latch beam flexes in the layer plane |
| Stylus | snaps into two C-clips on top |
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

Draft for review. Check the holder dimensions against the real part and set
the MT3608 to exactly 5.0 V before connecting it to the CYD. The latch and
hook clearances (0.2 mm) are untested; PETG is recommended for the door.
