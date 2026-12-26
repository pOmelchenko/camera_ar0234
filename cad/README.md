# DECXIN-3478V1 mechanical and interface reference

Use these models to plan an enclosure or place the assembled camera on a
carrier. The geometry is an unofficial reconstruction. **Measure the actual
module before machining or fabricating a board.** The internal schematic,
component values, production land patterns and routing are unknown.

## Mechanical assembly

Import the [STEP assembly](models/DECXIN-3478V1_assembly.step) or open the
[FreeCAD document](models/DECXIN-3478V1_assembly.FCStd). FreeCAD groups the
static solids by function so you can hide the optics, connector or fasteners.
The origin is the centre of the rear PCB face. The lens faces +Z and the
ribbon exits towards −Y. All dimensions below are in millimetres.

| Feature | Basis and limits |
| --- | --- |
| PCB | The [seller drawing](../docs/vendor/dimensions-and-pinout.png) shows a 32 × 32 board, four Ø2 corner holes on 28 × 28 centres and 20 between holder screws. The model uses a 1.6 board thickness. |
| Optics | The drawing illustrates a 123° lens. The [selected 200° variant](../docs/vendor/ordered-200-degree-lens.png) has a different profile. The model assumes a nominal M12 mount, Ø14 front ring and 14 projection above the PCB. Threads and optical performance are outside the model. |
| Rear | The [rear photograph](../docs/vendor/module-back.png) guides component placement. The closed FPC socket projects an estimated 2 below the board. Allow extra room for latch movement, ribbon insertion and cable bend. |
| Overall | The STEP bounds are 32 × 32.1 × 17.6 including the closed latch. These are model dimensions. The seller's nominal 22 height has not been verified for the selected lens. |

## KiCad

Open [DECXIN-3478V1.kicad_pro](DECXIN-3478V1.kicad_pro) with this directory
intact. The [PCB](DECXIN-3478V1.kicad_pcb) uses local [footprints](DECXIN.pretty/)
and [3D models](models/). In the PCB Editor, inspect F.Fab and B.Fab for
placement or press **Alt+3** for the 3D view. The lens faces F.Cu. Parts
marked MP represent unidentified packages. The two-layer stackup and
0.20 copper-to-edge constraint are modelling choices.

The [interface schematic](DECXIN-3478V1.kicad_sch) maps the logical camera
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

1. Copy `DECXIN.pretty/` and `models/` into the carrier project directory.
   The footprints resolve models relative to `${KIPRJMOD}`.
2. Register `DECXIN.pretty` as a project footprint library. Place
   [DECXIN-3478V1_Mount_4mm](DECXIN.pretty/DECXIN-3478V1_Mount_4mm.kicad_mod)
   on the front side. This mechanical footprint adds four non-plated Ø2
   holes and the complete STEP assembly. It has no electrical pads.
3. Replace the example 4 mm model Z offset with the actual spacer height.
   Check fasteners, rear clearance and cable access. To reuse A1 separately,
   add [DECXIN.kicad_sym](DECXIN.kicad_sym) as a project symbol library.

## Offline checks

The FreeCAD and STEP assemblies each contain 292 closed solids with matching
bounds and volume. KiCad 10.0.9 passed ERC, DRC and schematic parity checks.
The exported netlist matches the 22 J1 contacts and three J2 positions.
The PCB and a separate carrier fixture both exported with the local models.
These checks cover file integrity and placement. Physical fit and electrical
qualification remain open.

[Reference scope and acceptance](https://github.com/pOmelchenko/camera_ar0234/issues/7)
