# DECXIN-3478V1 mechanical and interface reference

| Directory | Contents |
| --- | --- |
| [kicad/](kicad/) | Project, schematic, board and local libraries |
| [freecad/](freecad/) | Mechanical parts, assembly documents and PCB refresh macro |
| [step/](step/) | Board, parts and complete camera exports |
| [step/components/](step/components/) | Sensor and FPC models used by KiCad |

Keep these directories together when moving the project.

Use these models to plan an enclosure or place the assembled camera on a
carrier. The geometry is an unofficial reconstruction. **Measure the actual
module before machining or fabricating a board.** The internal schematic,
component values, production land patterns and routing are unknown.

## Sources and exports

The [complete STEP](step/DECXIN-3478V1_assembly.step) is self-contained.
To edit the [FreeCAD assembly](freecad/DECXIN-3478V1_assembly.FCStd), keep
the four FCStd files together in [freecad/](freecad/). Its five top-level
objects are the imported PCB, the holder, the lens and two fasteners.

| Source | Contents | Exchange file |
| --- | --- | --- |
| [KiCad PCB](kicad/DECXIN-3478V1.kicad_pcb) | Board, pads, mounting holes, sensor, J1 and rear electronics | [pcb.step](step/pcb.step) |
| [M12 holder](freecad/M12_holder.FCStd) | Flange, sensor recess, mounting ears and barrel seat | [M12_holder.step](step/M12_holder.step) |
| [200° lens](freecad/Fisheye_200deg.FCStd) | Revolved barrel and retainer, glass and aperture | [Fisheye_200deg.step](step/Fisheye_200deg.step) |
| [Fastener](freecad/Holder_screw.FCStd) | One screw and washer, linked twice | [Holder_screw.step](step/Holder_screw.step) |

The assembly uses relative FreeCAD links for the mechanical parts. Their
individual STEP files are exports for other tools. The PCB is a single
imported snapshot. Make placement changes in KiCad.

The [front](../docs/vendor/module-front.png) and
[back](../docs/vendor/module-back.png) photos show a near-black solder mask
and white silkscreen. KiCad approximates the mask with `#19272E`. The seller
gives no colour code. Openings in the mask expose the pads and holes.

The KiCad reconstruction includes `DECXIN-3478V1` on the front and component
outlines, pin markers and the `STRB`, `TRG` and `GND` labels on the back.
The board and assembly STEP files store both the mask and the silkscreen
as open surfaces. Enable surface import and face colours to see them.

### Refresh after a PCB change

1. Save the PCB. From this `cad/` directory, run the following command
   with KiCad 10 and its stock 3D libraries installed.

   ```sh
   kicad-cli pcb export step --grid-origin --include-pads \
     --include-soldermask --include-silkscreen --force \
     -o step/pcb.step kicad/DECXIN-3478V1.kicad_pcb
   ```

2. Open the assembly in FreeCAD and make its document active. Run
   [RefreshPCB.FCMacro](freecad/RefreshPCB.FCMacro) via **Macro → Macros**.
   It reads `step/pcb.step`, replaces the PCB shape and colours in
   one undoable operation, preserves placement and records the file SHA-256
   on `PCB.SourceSHA256`. Run it after every export, even if the geometry
   did not change. KiCad can reorder STEP colour records and change the
   timestamp. The macro requires a flat mask and silkscreen above it on
   each side. It checks that the board and component shells are closed.
3. Check the markings, exposed pads, mounting holes, connector, stack
   height and clearances. Save the assembly. Select all five top-level
   objects and export them together to `step/DECXIN-3478V1_assembly.step`.
   Reopen the STEP and check the pad openings and white markings on both sides.

For mechanical changes, edit the linked FCStd document and export its
top-level part to the matching STEP file. Recompute the assembly and repeat
step 3. The carrier footprint uses the complete assembly STEP.

### Datums and limits

All dimensions are in millimetres. The lens faces +Z and the ribbon exits
towards −Y. The KiCad grid origin is the optical centre at (150, 100).
The exported holder pads span Z = −0.04 to +1.55. The assembly shifts the
PCB by +0.04 in Z so the washers seat at Z = 0 and the holder and lens
origins sit at Z = 1.59. Both screw axes are at X = ±10, Y = 0.
Recheck these placements if the stackup or export settings change.

| Feature | Basis and limits |
| --- | --- |
| PCB | The [seller drawing](../docs/vendor/dimensions-and-pinout.png) shows a 32 × 32 board, four Ø2 corner holes on 28 × 28 centres and 20 between holder screws. The model uses a 1.6 board thickness. |
| Optics | The drawing illustrates a 123° lens. The [selected 200° variant](../docs/vendor/ordered-200-degree-lens.png) has a different profile. The model assumes a nominal M12 mount, Ø14 front ring and 14 projection above the PCB. Threads and optical performance are outside the model. |
| Rear | The [rear photograph](../docs/vendor/module-back.png) guides component placement. The closed FPC socket projects an estimated 2 below the board. Allow extra room for latch movement, ribbon insertion and cable bend. |
| Overall | The assembly STEP measures 32 × 32.1 × 17.635 including the closed latch. The seller's nominal 22 height has not been verified for the selected lens. |

## KiCad

Open [DECXIN-3478V1.kicad_pro](kicad/DECXIN-3478V1.kicad_pro) in KiCad 10 with
the default global footprint libraries and the standard 3D models installed.
Keep this directory intact. In the [PCB Editor](kicad/DECXIN-3478V1.kicad_pcb),
inspect F.Fab and B.Fab for placement or press **Alt+3** for the 3D view.
The lens faces F.Cu. If standard models are missing, check that
`KICAD10_3DMODEL_DIR` points to the directory containing the `.3dshapes` folders.

### Footprint selection

The board uses seven stock footprints for 55 rear components. The choices
below approximate the package outlines in the [rear photograph](../docs/vendor/module-back.png).
The reference designators, package functions and pin 1 markings on these
parts are modelling assumptions. They are excluded from the schematic, BOM
and placement files. Their pads have no assigned nets.

| Board references | KiCad library | Package used for layout |
| --- | --- | --- |
| MP1–MP7, MP8–MP36 | `Capacitor_SMD` | 0603 (1608 metric), 0402 (1005 metric) respectively |
| MP37 | `Inductor_SMD` | 1206 (3216 metric) for the large dark package |
| MP38–MP51 | `Resistor_SMD` | 0402 (1005 metric) |
| U2, U3, U4 | `Package_TO_SOT_SMD` | SOT-23-5 for U2 and U3, SOT-23-6 for U4 |
| Y1 | `Crystal` | 3225 four-pad outline for the part marked 24.000. Its circuit is unknown. |

The [local library](kicad/DECXIN.pretty/) retains the sensor envelope, the two
mounting hole patterns, J1, J2 and the separate carrier footprint. H5 and H6
provide plated holes for the holder. Only the FreeCAD assembly adds screws,
the holder and lens. The stock Ø2 hole lacks the modelled annulus and the
22-contact FPC candidates have different anchor locations.
The two-layer stackup and 0.20 copper-to-edge constraint are modelling choices.

### External contacts

The [interface schematic](kicad/DECXIN-3478V1.kicad_sch) maps the logical camera
symbol A1 to the [external contacts](../docs/reference/pinout.md). Only J1
and J2 transfer from the schematic to the PCB. Ground labels identify
individual contacts without assuming measured continuity.

- **J1** has 22 contacts at 0.50 pitch. Seen from the rear with the slot
  at the bottom, pin 22 is on the left and pin 1 on the right. The drawing
  labels pin 1 as 3.3 V, pin 22 as GND and pins 5 and 6 as NC. Check ribbon
  orientation and continuity on the actual hardware before applying power.
- **J2** has three unpopulated positions at 1.25 pitch. T, M and B identify
  the top STRB, middle TRG and bottom GND pads in that rear view. The seller
  does not number them. Signal levels, direction and timing are unverified.

### Place the complete camera on a carrier

1. Copy `kicad/DECXIN.pretty/` into the carrier project. Place
   `step/DECXIN-3478V1_assembly.step` in a `step/` directory alongside
   the project directory. The footprint resolves `${KIPRJMOD}/../step/`.
2. Register `DECXIN.pretty` as a project footprint library. Place
   [DECXIN-3478V1_Mount_4mm](kicad/DECXIN.pretty/DECXIN-3478V1_Mount_4mm.kicad_mod)
   on the front side. This mechanical footprint adds four non-plated Ø2
   holes and the complete STEP assembly. It has no electrical pads.
3. Replace the example 4 mm model Z offset with the actual spacer height.
   Check fasteners, rear clearance and cable access. To reuse A1 separately,
   add [DECXIN.kicad_sym](kicad/DECXIN.kicad_sym) as a project symbol library.

## Offline checks

KiCad 10.0.9 passed ERC, DRC and schematic parity checks. The netlist matches
the 22 J1 contacts and three J2 positions. FreeCAD 26.3 imported all 279 PCB
solids. The complete STEP matched the 289 solids in the linked assembly.
The five assembly members had no volumetric clashes. A separate carrier
fixture exported with the complete camera. Physical fit and electrical
qualification remain open.

From the repository root, `python3 -m unittest discover -s tests -p test_cad.py`
checks the PCB snapshot digest, relative links and separation of the board
and mechanical models without CAD software. It compares the mask openings
and silkscreen face counts on each side across both STEP exports.

[Reference scope and acceptance](https://github.com/pOmelchenko/camera_ar0234/issues/7)
