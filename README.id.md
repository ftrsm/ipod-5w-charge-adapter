![iPod 5W Charge Adapter](images/banner_id.png)

# iPod 5W Charge Adapter

[English](README.md) · **Bahasa Indonesia**

Adaptor kecil USB-A male → USB-A female supaya **iPod Classic** mau mengisi daya dari charger USB 5 V biasa.

## Cara kerja

![Skema rangkaian](images/schematic_id.png)

| Jalur | Tegangan | Pembagi dari 5 V |
| --- | --- | --- |
| D+ | 2.0 V | 15k / 10k |
| D− | 2.75 V | 8k2 / 10k |

5 V dan GND diteruskan lewat fuse PTC 1 A. D+/D− dari charger tidak disambung.

## Status pengujian (jujur)

| Bagian | Status |
| --- | --- |
| Rakitan perf board (tanpa LED) | **Terbukti mengisi daya** di iPod gen 4 dan gen 6 |
| PCB SMD rev 13 | Lolos ERC/DRC. **Belum dirakit dan diuji** |
| Casing SMD v15 | Potongan uji lubang male pas. **Casing penuh v15 belum dicetak** |

Tidak untuk iPod 3rd gen (mengisi daya lewat FireWire). Sebelum menyambungkan iPod, **ukur dulu D+ dan D−**. Risiko pemakaian ditanggung sendiri.

## Isi

| Folder | Isi |
| --- | --- |
| `fabrication/` | Gerber rev 13, BOM, posisi komponen, lembar order PCB |
| `kicad/` | Proyek KiCad 10 dan skrip pembuatnya |
| `case/` | STL, sumber OpenSCAD, [viewer 3D](case/live_3d.html) (unduh lalu buka di browser) |
| `docs/` | Panduan perakitan, daftar belanja, lembar taruh komponen, kartu QC |
| `perfboard/` | Layout versi perf board yang sudah terbukti |
| `logo/` | Logo untuk sablon |

PCB: 32.5 × 18 mm, 2 layer, FR4 1.6 mm. Komponen SMD 1206.

![PCB atas dan bawah](images/pcb_id.png)

### Casing

![Casing dibongkar dan dirakit](images/case.gif)

### Prototipe perf board

![Perf board](images/perfboard_top.jpg)

## Membuat ulang file

```
"C:\Program Files\KiCad\10.0\bin\python.exe" kicad\tools\gen_kicad_smd.py
openscad -D "part=\"top\"" -o case_top.stl case\ipod_adapter_case_smd.scad
```

## Kontributor

- [ftrsm](https://ftrsm.github.io)
- Claude (AI, Anthropic): skema, PCB, casing, dan dokumentasi

## Lisensi

[MIT](LICENSE). Logo vampir dan motto adalah karya pemilik proyek dan tidak termasuk lisensi ini.

*Apple dan iPod adalah merek dagang Apple Inc. Proyek ini tidak berafiliasi dengan Apple.*
