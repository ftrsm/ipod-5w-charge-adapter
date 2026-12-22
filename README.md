![iPod 5W Charge Adapter](images/banner.png)

# iPod 5W Charge Adapter

**English** · [Bahasa Indonesia](README.id.md)

A tiny inline adapter, USB-A male → USB-A female, that lets an **iPod Classic** charge from any 5 V USB charger. It presents the Apple 5 W charger signature on the data lines. Charge only, no data.

## How it works

![Circuit diagram](images/schematic.png)

| Line | Voltage | Divider from 5 V |
| --- | --- | --- |
| D+ | 2.0 V | 15k / 10k |
| D− | 2.75 V | 8k2 / 10k |

5 V and GND pass through a 1 A PTC fuse. The charger's D+/D− are not connected.

## Test status (honest)

| Part | Status |
| --- | --- |
| Perfboard build (no LED) | **Proven to charge** a 4th and a 6th generation iPod |
| SMD PCB rev 13 | Passes ERC/DRC. **Not yet assembled or tested** |
| SMD case v15 | Male opening test piece fits. **The full v15 case has not been printed** |

Not for the 3rd generation iPod (it charges over FireWire). **Measure D+ and D− before** you plug in an iPod. Use at your own risk.

## Contents

| Folder | Contents |
| --- | --- |
| `fabrication/` | Fabrication: rev 13 Gerbers, BOM, placement file, PCB order sheet |
| `kicad/` | KiCad 10 project and the scripts that generate it |
| `case/` | Case: STL, OpenSCAD source, [3D viewer](case/live_3d.html) (download, then open in a browser) |
| `docs/` | Assembly guide, shopping list, component placement sheet (Indonesian); QC card (English) |
| `perfboard/` | Layout of the proven perfboard version |
| `logo/` | Silkscreen logo |

PCB: 32.5 × 18 mm, 2 layers, FR4 1.6 mm, 1206 SMD parts.

![PCB top and bottom](images/pcb.png)

### Case

![Case exploding and reassembling](images/case.gif)

### Perfboard prototype

![Perfboard](images/perfboard_top.jpg)

## Regenerating the files

```
"C:\Program Files\KiCad\10.0\bin\python.exe" kicad\tools\gen_kicad_smd.py
openscad -D "part=\"top\"" -o case_top.stl case\ipod_adapter_case_smd.scad
```

## Contributors

- [ftrsm](https://ftrsm.github.io)
- Claude (AI, Anthropic): schematic, PCB, case and documentation

## License

[MIT](LICENSE). The vampire logo and motto are the project owner's own work and are not covered by this license.

*Apple and iPod are trademarks of Apple Inc. This project is not affiliated with Apple.*
