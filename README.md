![iPod 5W Charge Adapter](images/banner.png)

# iPod 5W Charge Adapter

**English** · [Bahasa Indonesia](README.id.md)

A small USB-A male to USB-A female adapter that lets an **iPod Classic** charge from any ordinary 5 V USB charger. It reproduces the Apple 5 W charger signature on the data lines. It is for charging only and does not transfer data.

## How it works

![Circuit diagram](images/schematic.png)

| Line | Voltage | Divider from 5 V |
| --- | --- | --- |
| D+ | 2.0 V | 15k / 10k |
| D− | 2.75 V | 8k2 / 10k |

The 5 V line is protected by a 1 A PTC fuse, and GND passes straight through. The charger's D+ and D− lines are left unconnected.

## Build

![Assembled boards and printed cases](images/assembled.jpg)

The adapter has been assembled and charges successfully. The case is printed in translucent PETG and held together with M2 screws.

It does not work with the 3rd generation iPod, which charges over FireWire. If you build your own, measure the D+ and D− voltages before plugging in an iPod.

## Contents

| Folder | Contents |
| --- | --- |
| `fabrication/` | Rev 13 Gerber files, BOM, placement file and PCB order sheet |
| `kicad/` | KiCad 10 project and the scripts that generate it |
| `case/` | STL files, OpenSCAD source and [3D viewer](case/live_3d.html) (download, then open in a browser) |
| `docs/` | Assembly guide, shopping list, component placement sheet (Indonesian); QC card (English) |
| `perfboard/` | Layout of the perfboard version |
| `logo/` | Logo for the PCB silkscreen |

PCB specifications: 32.5 × 18 mm, 2 layers, 1.6 mm FR4, 1206 SMD components.

![PCB top and bottom](images/pcb.png)

### Case

![Animation of the case opening and closing](images/case_clear.gif)

### Perfboard prototype

![Perfboard](images/perfboard_top.jpg)

## License

[MIT](LICENSE).

*Apple and iPod are trademarks of Apple Inc. This project is not affiliated with Apple.*
