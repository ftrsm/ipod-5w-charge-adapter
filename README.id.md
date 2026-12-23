![iPod 5W Charge Adapter](images/banner_id.png)

# iPod 5W Charge Adapter

[English](README.md) · **Bahasa Indonesia**

Adaptor kecil dengan USB-A male dan USB-A female agar **iPod Classic** dapat diisi dayanya dengan charger USB 5 V biasa. Adaptor ini meniru sinyal charger Apple 5 W dan hanya untuk mengisi daya, bukan untuk transfer data.

## Cara kerja

![Skema rangkaian](images/schematic_id.png)

| Jalur | Tegangan | Pembagi dari 5 V |
| --- | --- | --- |
| D+ | 2.0 V | 15k / 10k |
| D− | 2.75 V | 8k2 / 10k |

Jalur 5 V dilindungi fuse PTC 1 A, sedangkan GND diteruskan langsung. Jalur D+ dan D− dari charger tidak disambungkan.

## Hasil rakitan

![PCB dirakit dan casing cetak](images/assembled.jpg)

Adaptor ini sudah dirakit dan terbukti dapat mengisi daya. Casingnya dicetak dengan PETG translucent dan dikencangkan dengan baut M2.

Adaptor ini tidak untuk iPod generasi ke-3, karena model tersebut mengisi daya lewat FireWire. Jika merakit sendiri, ukur tegangan D+ dan D− sebelum menyambungkan iPod.

## Isi

| Folder | Isi |
| --- | --- |
| `fabrication/` | File Gerber rev 13, BOM, posisi komponen, dan lembar pesanan PCB |
| `kicad/` | Proyek KiCad 10 beserta skrip pembuatnya |
| `case/` | File STL, sumber OpenSCAD, dan [penampil 3D](case/live_3d.html) (unduh, lalu buka di browser) |
| `docs/` | Panduan perakitan, daftar belanja, lembar penempatan komponen, dan kartu QC |
| `perfboard/` | Tata letak versi perf board |
| `logo/` | Logo untuk sablon PCB |

Spesifikasi PCB: ukuran 32,5 × 18 mm, 2 lapis, bahan FR4 1,6 mm, komponen SMD 1206.

![PCB atas dan bawah](images/pcb_id.png)

### Casing

![Animasi casing dibuka dan dirakit](images/case_clear.gif)

### Prototipe perf board

![Perf board](images/perfboard_top.jpg)

## Lisensi

[MIT](LICENSE).

*Apple dan iPod adalah merek dagang Apple Inc. Proyek ini tidak berafiliasi dengan Apple.*
