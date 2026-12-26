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

Open [DECXIN-3478V1.kicad_pro](DECXIN-3478V1.kicad_pro) in KiCad 10 with
the default global footprint libraries and the standard 3D models installed.
Keep this directory intact. In the [PCB Editor](DECXIN-3478V1.kicad_pcb),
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

The [local library](DECXIN.pretty/) retains the sensor envelope, lens, holder,
fasteners, plated mounting holes, J1, J2 and the complete carrier footprint.
The stock Ø2 hole lacks the modelled annulus. The 22-contact FPC candidates
have different anchor locations. Local [models](models/) resolve through
`${KIPRJMOD}`.

The KiCad layout moves some rear parts by up to 0.27 mm from the photo-based
FreeCAD and STEP assemblies to accommodate stock pads and courtyards. The
mounting pattern, optics and connector positions match those assemblies.
The two-layer stackup and 0.20 copper-to-edge constraint are modelling choices.

### External contacts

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
The PCB exported to STEP with stock and local models. A separate carrier
fixture exported with the complete camera assembly.
These checks cover file integrity and placement. Physical fit and electrical
qualification remain open.

[Reference scope and acceptance](https://github.com/pOmelchenko/camera_ar0234/issues/7)
