# Aiuto-Vista CYD enclosure (draft v0.7)

Parametric enclosure for the Cheap Yellow Display (ESP32-2432S028, 2.8″) with two
BNC sockets, a slide switch, two clips on top for the stylus and a printed
3×AA cell box (PLA, glued onto the floor, snap-in battery door). The model is written in OpenSCAD
([`aiuto-vista-cyd.scad`](aiuto-vista-cyd.scad)); the source is the editable
form required by the [license](../../LICENSE.md). STL files are generated from it.

```bash
openscad -D 'part="body"'  -o body.stl  aiuto-vista-cyd.scad
openscad -D 'part="door"'  -o door.stl  aiuto-vista-cyd.scad   # battery door, outer face down
openscad -D 'part="cells"' -o cells.stl aiuto-vista-cyd.scad   # 3xAA cell box, printed roof down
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
| Outer size | about 109 × 100 × 60 mm (W × D × H), 67 mm with the pen clips |
| Display tilt | 30° from vertical (`a`) |
| Window | 64 × 46 mm in a separate 2.4 mm front plate |
| PCB mounting | 4 posts, hole centres 78.5 × 42 mm, pilot hole 2.5 mm |
| BNC | Ø 10.0 mm hole with two flats 9.0 mm apart (top and bottom, `bnc_flat`), 24 mm spacing, left wall |
| Slide switch | right wall, lever points out, two heat-stake pins (Ø 1.9 mm) hold it |
| Openings | left: 2 BNC; right: CYD USB-C + switch; floor: battery door (no screws); no charge socket |
| Battery | 3×AA cell box 62 × 49 mm outside (inner 56 × 46.3), cells lie along x. Per channel one contact slot (8.4 × 1.0 mm) at each end and a wire hole; you supply spring + plate contacts and series-wire them. The depth `D` = 100 is set by this box |
| Door | two hook tongues on the left, snap latch on the right (release with a fingernail in the notch). Printed outer face down, the 26 mm latch beam flexes in the layer plane (about 16 MPa, fine for PLA) |
| Stylus | snaps into two C-clips on top |
| Lid | 4 self-tapping screws into posts, flush inside the rear opening |

## Printing

- Print the body **floor down** (the 26 mm roof is a bridge, the slopes are 30° and 18° from vertical, no supports). The cell box prints **roof down** (no supports), the lid and the plate flat.
- PLA or PETG, 0.4 mm nozzle, 0.28 mm layers, 2 walls, 12 % gyroid.
- Fuzzy skin works on the outer walls; the glass surface stays smooth because
  it is the first layer.
- Four 10 mm silicone feet (adhesive) go into the recesses in the floor. They are
  needed: with smooth PLA the unit slides away from a 3 N finger press.

## Status

Draft for review. The cell box is glued into the ridge on the floor (CA or
hot glue). Check the contact slots against your spring/plate contacts, and set
the MT3608 to exactly 5.0 V before connecting it to the CYD. The latch and
hook clearances (0.2 mm) are untested.

## Dateien für den Druck (Bambu Lab H2S)

- `stl/` – 6 STL-Dateien in Druckausrichtung
- `step/` – dieselben Teile als STEP (Volumenkörper, aus den STL erzeugt)
- `print/h2s/` – fertig geslicte `.gcode.3mf` (Korpus 2 h 02 min, Teile 1 h 26 min, Stift 22 min; 0,4 mm, PLA, Textured PEI, keine Stützen; Korpus mit Fuzzy Skin) sowie die verwendeten Prozessprofile
- Schaltpläne und Verdrahtung: `../../docs/schematics/`

Ungeprüft: Das Slicing wurde nicht am Drucker getestet; BNC-Flächen (9,0 mm) und Kontaktschlitze des Zellfachs bitte am Bauteil nachmessen.

## Änderungen v0.7

- **Batterieklappe:** Der Schnapper hatte keinen wirksamen Rastpunkt (der Fingerausschnitt lag genau unter dem Haken). Jetzt: Haken sitzt über einer 0,8 mm Haut, Ausschnitt zum Lösen liegt daneben, Federarm 1,8 mm breit mit 1,8 mm Schlitz. Einsetzen: Zungen links einhängen, rechts andrücken; Lösen: Federarm im Ausschnitt nach innen drücken und Klappe anheben. Die Kinematik (Kippen um die Zungen) ist per Kollisionsprüfung im CAD abgesichert, aber nicht gedruckt getestet.
- **Kontaktschlitze:** 10 mm breit, 1,8 mm tief und nach außen offen durchgeführt: Kontakte werden von außen durch die Bodenöffnung in die Schlitze geschoben, die Klappe deckt sie ab.
- **Frontplatte:** Die Schraubfüße werden entlang der Plattennormalen bis in die Platte verlängert (keine Lücke mehr).
- **Deckel-Schraublöcher:** Die Kernlöcher der Domen waren falsch herum (innen blind, zum Deckel hin zu). Jetzt offen zum Deckel, blind nach innen.
- **Frontplatte:** Die Schraubfüße werden auf die Hülle des Gehäuses (Boden und Oberseite) begrenzt und ragen nicht mehr nach außen.
