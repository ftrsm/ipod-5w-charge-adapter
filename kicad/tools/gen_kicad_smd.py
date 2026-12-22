# Generator proyek KiCad VERSI SMD adaptor charge iPod Classic (profil Apple 5W).
# Konektor USB-A langsung di PCB (male THT sesuai gambar toko, female setara Connfly DS1095),
# resistor dan LED 1206 (rev 8),
# PTC 1206. PCB 2 layer untuk pabrik; semua komponen di sisi atas, bisa disolder tangan
# atau dirakit pabrik. Jalankan dengan Python bawaan KiCad 10:
#   "C:\Program Files\KiCad\10.0\bin\python.exe" kicad\tools\gen_kicad_smd.py
import json
import os
import re
import uuid

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ_DIR = os.path.normpath(os.path.join(HERE, "..", "ipod_charger_adapter_smd"))
NAME = "ipod_charger_adapter_smd"
KISHARE = r"C:\Program Files\KiCad\10.0\share\kicad"
FPSTOCK = os.path.join(KISHARE, "footprints")
SYMSTOCK = os.path.join(KISHARE, "symbols")

MM = pcbnew.FromMM
IO = pcbnew.PCB_IO_KICAD_SEXPR()
OX, OY = 100.0, 100.0  # posisi papan di lembar KiCad
LIBNAME = "iPodAdapterSMD"
LIBDIR = os.path.join(PROJ_DIR, LIBNAME + ".pretty")


def V(x, y):
    return pcbnew.VECTOR2I(MM(OX + x), MM(OY + y))


def uid():
    return str(uuid.uuid4())


# ---------------------------------------------------------------- footprint
# USB-A male THT tidur (gambar toko "Socket USB type-A PCB Hole Connector", varian male):
# 4 kaki lebar 0.60 dengan jarak 2.5 / 2.0 / 2.5 mm (total 7.00), 2 pasak plastik 1.00 mm
# berjarak 4.50, 2 angkur shell di sisi badan (lebar luar 12.70, dalam 11.60 -> tengah
# +-6.075), badan 18.80 x 12.70, colokan 12.00 x 4.50. Rotasi 0: colokan mengarah ke -x.
# Sisi pin 1: tampak bawah gambar toko dilihat dari sisi PCB (pasak dan kaki tergambar
# penuh) dan tampak depan "4 3 2 1" adalah muka colokan (lidah plastik di sisi PCB). Dilihat
# dari atas PCB dengan colokan ke kiri, pin 1 (VBUS) di +y: sama dengan VBUS female.
# Posisi lubang dari "Recommended PCB Layout" toko: kaki Ø0.92; pasak Ø1.10 (+0.15) jarak
# 4.50; slot angkur 1.00 x 2.50 jarak 11.40; pasak dan angkur sebaris (garis A) 2.10 di
# depan baris kaki; tepi PCB 2.75 di depan garis A.
MALE_FP = "USB_A_Male_THT_Horizontal"
MALE_EDGE = -4.85     # tepi PCB (x lokal) = 2.10 + 2.75
MALE_PEG = (-2.10, 2.25)
MALE_ANCHOR = (-2.10, 5.70)   # tengah slot angkur shell (x, +-y)


def write_male_footprint():
    os.makedirs(LIBDIR, exist_ok=True)

    def line(x0, y0, x1, y1, layer, w):
        return ('\t(fp_line (start %.3f %.3f) (end %.3f %.3f) (stroke (width %.2f) (type solid)) '
                '(layer "%s") (uuid "%s"))\n' % (x0, y0, x1, y1, w, layer, uid()))

    def rect(x0, y0, x1, y1, layer, w):
        return ('\t(fp_rect (start %.3f %.3f) (end %.3f %.3f) (stroke (width %.2f) (type solid)) (fill no) '
                '(layer "%s") (uuid "%s"))\n' % (x0, y0, x1, y1, w, layer, uid()))

    def text(kind, val, x, y, layer, hide=False, size=1.0):
        h = " (hide yes)" if hide else ""
        return ('\t(property "%s" "%s" (at %.2f %.2f 0) (layer "%s") (uuid "%s")%s '
                '(effects (font (size %.2f %.2f) (thickness 0.15))))\n'
                % (kind, val, x, y, layer, uid(), h, size, size))

    bx0, bx1, by = -17.3, 1.5, 6.35        # perkiraan badan 18.8 x 12.7, kaki di ujung belakang
    s = ['(footprint "%s"\n\t(version 20240108)\n\t(generator "pcbnew")\n\t(generator_version "10.0")\n'
         '\t(layer "F.Cu")\n' % MALE_FP,
         '\t(descr "USB-A male plug THT horizontal, kaki 0.6 mm jarak 2.5/2.0/2.5, 2 pasak 1.0 mm, 2 angkur shell. '
         'Dari gambar toko (Sunrom). Tepi PCB di x = %.1f")\n' % MALE_EDGE,
         '\t(tags "USB A male plug THT")\n',
         text("Reference", "REF**", 4.5, -7.5, "F.SilkS"),
         text("Value", MALE_FP, -6.5, 0, "F.Fab"),
         text("Datasheet", "", 0, 0, "F.Fab", hide=True),
         text("Description", "", 0, 0, "F.Fab", hide=True),
         '\t(attr through_hole)\n']
    s.append(rect(bx0, -by, bx1, by, "F.Fab", 0.1))
    s.append(rect(bx0, -6.0, MALE_EDGE, 6.0, "F.Fab", 0.1))        # colokan 12.0 lebar
    s.append(rect(bx0 - 0.25, -7.05, bx1 + 0.25, 7.05, "F.CrtYd", 0.05))
    for yy in (-by - 0.11, by + 0.11):
        s.append(line(MALE_ANCHOR[0] + 1.85, yy, bx1 + 0.11, yy, "F.SilkS", 0.12))
    s.append(line(bx1 + 0.11, -by - 0.11, bx1 + 0.11, by + 0.11, "F.SilkS", 0.12))
    s.append(line(MALE_EDGE, -7.5, MALE_EDGE, 7.5, "Dwgs.User", 0.1))
    s.append('\t(fp_text user "tepi PCB" (at %.2f -8.2 0) (layer "Dwgs.User") (uuid "%s") '
             '(effects (font (size 0.6 0.6) (thickness 0.1))))\n' % (MALE_EDGE, uid()))
    for n, y in (("1", 3.5), ("2", 1.0), ("3", -1.0), ("4", -3.5)):
        shape = "rect" if n == "1" else "circle"
        s.append('\t(pad "%s" thru_hole %s (at 0 %.2f) (size 1.5 1.5) (drill 0.92) (layers "*.Cu" "*.Mask") '
                 '(uuid "%s"))\n' % (n, shape, y, uid()))
    for sy in (-1, 1):
        s.append('\t(pad "" np_thru_hole circle (at %.2f %.2f) (size 1.15 1.15) (drill 1.15) '
                 '(layers "*.Cu" "*.Mask") (uuid "%s"))\n' % (MALE_PEG[0], sy * MALE_PEG[1], uid()))
        # angkur shell: slot 1.00 x 2.50 searah colokan, pad 1.6 x 3.1, ke GND
        s.append('\t(pad "SH" thru_hole oval (at %.3f %.3f) (size 3.1 1.6) (drill oval 2.5 1.0) '
                 '(layers "*.Cu" "*.Mask") (uuid "%s"))\n' % (MALE_ANCHOR[0], sy * MALE_ANCHOR[1], uid()))
    s.append(')\n')
    with open(os.path.join(LIBDIR, MALE_FP + ".kicad_mod"), "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(s))


# ------------------------------------------------------------------- netlist
FP_USB_M = (LIBNAME, MALE_FP)
FP_USB_F = ("Connector_USB", "USB_A_Connfly_DS1095")
FP_R = ("Resistor_SMD", "R_1206_3216Metric_Pad1.30x1.75mm_HandSolder")
FP_F = ("Fuse", "Fuse_1206_3216Metric_Pad1.42x1.75mm_HandSolder")
FP_LED = ("LED_SMD", "LED_1206_3216Metric_Pad1.42x1.75mm_HandSolder")

# ref: (value, footprint, {pad: net}, symbol lib id, keterangan BOM)
PARTS = {
    "J1": ("USB-A Male", FP_USB_M, {"1": "VBUS_IN", "4": "GND", "SH": "GND"},
           "Connector:USB_A", "USB-A male THT tidur (gambar toko: kaki 0.6 jarak 7.00/2.00, 2 pasak 1.0, 2 angkur)"),
    "J2": ("USB-A Female", FP_USB_F, {"1": "+5V", "2": "D-", "3": "D+", "4": "GND", "SH": "GND"},
           "Connector:USB_A", "USB-A female 90 derajat THT (13.1x14x7, kaki shell 2.3 jarak 13.2; setara Connfly DS1095)"),
    "F1": ("PTC 1A", FP_F, {"1": "VBUS_IN", "2": "+5V"}, "Device:Polyfuse",
           "PPTC 1206 hold 1A, 6V (mis. JK-nSMD100-6)"),
    "R1": ("15k", FP_R, {"1": "+5V", "2": "D+"}, "Device:R", "1206 1%"),
    "R2": ("10k", FP_R, {"1": "D+", "2": "GND"}, "Device:R", "1206 1%"),
    "R3": ("8k2", FP_R, {"1": "+5V", "2": "D-"}, "Device:R", "1206 1%"),
    "R4": ("10k", FP_R, {"1": "D-", "2": "GND"}, "Device:R", "1206 1%"),
    # rev 7: LED indikator power (hijau, ±1.3 mA) dari +5V setelah F1
    "R5": ("2k2", FP_R, {"1": "LED_A", "2": "+5V"}, "Device:R", "1206 5%"),
    "D1": ("LED hijau", FP_LED, {"1": "GND", "2": "LED_A"}, "Device:LED", "LED 1206 hijau"),
}
NETS = ["VBUS_IN", "+5V", "GND", "D+", "D-", "LED_A"]
NC_NETS = {("J1", "2"): "unconnected-(J1-D--Pad2)", ("J1", "3"): "unconnected-(J1-D+-Pad3)"}
SYM_UUID = {ref: uid() for ref in PARTS}
SCH_UUID = uid()

# ------------------------------------------------------------------- layout
# Koordinat relatif pojok kiri papan, y = 0 garis tengah. Female: VBUS y = +3.5, D- +1.0,
# D+ -1.0, GND -3.5. Male sama (pin 1 VBUS di +3.5), jadi jalur 5V dan GND lurus.
BOARD = (0.0, -9.0, 32.5, 9.0)
XF = 20.0             # baris pin konektor female
X_COL_DM, X_COL_DP = 14.8, 17.2   # rev 8: digeser untuk pad 1206
RY = 2.5                          # jarak tengah resistor pembagi dari garis tengah
X_LED = 9.15
PLACE = {  # ref: (x, y, rotasi)
    "J1": (-MALE_EDGE, 0.0, 0),   # garis tepi PCB pada footprint jatuh di x = 0
    "J2": (XF, 3.5, 90),      # mulut soket menghadap +x
    "F1": (9.6, 3.6, 0),
    "R3": (X_COL_DM, RY, 90), "R4": (X_COL_DM, -RY, 90),
    "R1": (X_COL_DP, RY, 90), "R2": (X_COL_DP, -RY, 90),
    # rev 7: LED di area kosong antara J1 dan R3/R4, di bawah F1
    "R5": (X_LED, 1.25, 0), "D1": (X_LED, -1.1, 180),   # D1 180: anoda (pad 2) di kiri
}
EXPECT = {  # pad: posisi yang diharapkan (cek rotasi)
    ("J1", "1"): (4.85, 3.5), ("J1", "4"): (4.85, -3.5),
    ("J2", "1"): (XF, 3.5), ("J2", "2"): (XF, 1.0), ("J2", "3"): (XF, -1.0), ("J2", "4"): (XF, -3.5),
    ("R3", "1"): (X_COL_DM, RY + 1.55), ("R4", "2"): (X_COL_DM, -RY - 1.55),
    ("R1", "1"): (X_COL_DP, RY + 1.55), ("R2", "2"): (X_COL_DP, -RY - 1.55),
}
W_PWR, W_SIG = 0.8, 0.4
TRACKS = [  # (net, lebar, layer, [titik])
    ("VBUS_IN", W_PWR, "F", [("J1", "1"), ("F1", "1")]),
    ("+5V", W_PWR, "F", [("F1", "2"), (X_COL_DM, 3.5), (X_COL_DP, 3.5), ("J2", "1")]),
    ("+5V", W_SIG, "F", [("R3", "1"), (X_COL_DM, 3.5)]),
    ("+5V", W_SIG, "F", [("R1", "1"), (X_COL_DP, 3.5)]),
    ("GND", W_PWR, "F", [("J1", "4"), (X_COL_DM, -3.5), (X_COL_DP, -3.5), ("J2", "4")]),
    ("GND", W_SIG, "F", [("R4", "2"), (X_COL_DM, -3.5)]),
    ("GND", W_SIG, "F", [("R2", "2"), (X_COL_DP, -3.5)]),
    ("D-", W_SIG, "F", [("R3", "2"), ("R4", "1")]),
    # rev 11: tanpa via. D- lewat atas, di bawah badan R1 (di sela dua padnya)
    ("D-", W_SIG, "F", [("R3", "2"), (15.2, 1.0), (16.0, 2.3), (18.4, 2.3), (19.4, 1.3), ("J2", "2")]),
    ("D+", W_SIG, "F", [("R1", "2"), ("R2", "1")]),
    ("D+", W_SIG, "F", [(X_COL_DP, 0.0), (18.2, 0.0), (19.2, -1.0), ("J2", "3")]),
    # rev 7: LED
    ("+5V", W_SIG, "F", [("R5", "2"), (11.09, 2.25), ("F1", "2")]),
    ("LED_A", W_SIG, "F", [("R5", "1"), ("D1", "2")]),
    ("GND", W_SIG, "F", [("D1", "1"), (X_LED + 1.49, -3.5)]),
]
# Silkscreen bawah (teks dicerminkan supaya terbaca dari bawah): (teks, x, y, ukuran, tebal, sudut)
# rev 10: tulisan "Design by" dan (c) dihapus atas permintaan pengguna
# rev 12 (final): nomor rev dihapus dari sablon, ditambah alamat web
SILK_BOTTOM = [("2026", 25.5, 0.0, 0.9, 0.14, 90), ("iPod 5W", 27.8, 0.0, 1.9, 0.34, 90),
               ("ftrsm.github.io", 30.7, 0.0, 1.0, 0.15, 90)]
# rev 13: nama pin di samping pad USB (input J1 di kiri pad, output J2 di kanan pad), sisi atas dan bawah
PINLBL_X = {"J1": 2.6, "J2": 22.2}
PINLBL = [("5V", 3.5), ("D-", 1.0), ("D+", -1.0), ("GND", -3.5)]
# rev 10: logo vampir + "In nocte veritas" (poligon dari gen_logo_silk.py), di tengah sisi bawah
LOGO_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo_silk.json")
LOGO_X, LOGO_TOP = 12.45, -5.75
CORNER_R = 1.0  # rev 5: sudut papan dibulatkan
# Rev 3: dua lubang baut M2 (NPTH 2.2) untuk casing, di area kosong antara J1 dan J2.
HOLES = {"H1": (12.5, -7.2), "H2": (12.5, 7.2)}
SILK = [  # teks F.SilkS
    ("IN 5V", 3.6, -7.8, 0.8), ("OUT iPod", 28.9, -7.8, 0.8),   # rev 5: label arah
    ("Apple 5W", 17.2, -7.8, 0.8),  # rev 6: huruf min 0.8
    ("D- 2.75V", 7.8, 7.85, 0.9), ("D+ 2.0V", 17.2, 7.85, 0.9),   # rev 10: pindah dari sisi bawah
]


def add_logo(board):
    """Pasang logo di B.SilkS. Koordinat JSON dilihat dari bawah, jadi x dicerminkan."""
    with open(LOGO_JSON, encoding="utf-8") as f:
        data = json.load(f)
    total = pcbnew.SHAPE_POLY_SET()
    for poly in data["polygons"]:       # urut dari yang terluas, jadi tambah dan lubang bergantian dengan benar
        one = pcbnew.SHAPE_POLY_SET()
        one.NewOutline()
        for x, y in poly["pts"]:
            one.Append(MM(OX + LOGO_X - x), MM(OY + LOGO_TOP + y))
        if poly["hole"]:
            total.BooleanSubtract(one)
        else:
            total.BooleanAdd(one)
    total.Fracture()
    for i in range(total.OutlineCount()):
        part = pcbnew.SHAPE_POLY_SET()
        part.AddOutline(total.Outline(i))
        shape = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_POLY)
        shape.SetPolyShape(part)
        shape.SetFilled(True)
        shape.SetWidth(0)
        shape.SetLayer(pcbnew.B_SilkS)
        board.Add(shape)


def build_board():
    board = pcbnew.BOARD()
    board.SetCopperLayerCount(2)
    ds = board.GetDesignSettings()
    ds.m_MinClearance = MM(0.3)  # rev 6: 0.2 -> 0.3 untuk fabrikator lokal
    ds.m_TrackMinWidth = MM(0.2)
    ds.m_CopperEdgeClearance = MM(0.3)

    nets = {}
    for name in NETS:
        ni = pcbnew.NETINFO_ITEM(board, "/" + name)
        board.Add(ni)
        nets[name] = ni
    for key, full in NC_NETS.items():
        ni = pcbnew.NETINFO_ITEM(board, full)
        board.Add(ni)
        nets[key] = ni

    for ref, (value, (lib, fpname), padnets, _, _) in PARTS.items():
        fp = IO.FootprintLoad(LIBDIR if lib == LIBNAME else os.path.join(FPSTOCK, lib + ".pretty"), fpname)
        fp.SetFPID(pcbnew.LIB_ID(lib, fpname))
        fp.SetReference(ref)
        fp.SetValue(value)
        fp.SetPath(pcbnew.KIID_PATH("/" + SYM_UUID[ref]))
        try:
            fp.SetSheetfile(NAME + ".kicad_sch")
            fp.SetSheetname("")
        except AttributeError:
            pass
        x, y, rot = PLACE[ref]
        fp.SetPosition(V(x, y))
        fp.SetOrientationDegrees(rot)
        board.Add(fp)
        for pad in fp.Pads():
            n = padnets.get(pad.GetNumber())
            if n:
                pad.SetNet(nets[n])
            elif (ref, pad.GetNumber()) in NC_NETS:
                pad.SetNet(nets[(ref, pad.GetNumber())])
        fp.Value().SetVisible(False)

    for ref, (hx, hy) in HOLES.items():
        fp = IO.FootprintLoad(os.path.join(FPSTOCK, "MountingHole.pretty"), "MountingHole_2.2mm_M2")
        fp.SetFPID(pcbnew.LIB_ID("MountingHole", "MountingHole_2.2mm_M2"))
        fp.SetReference(ref)
        fp.SetPosition(V(hx, hy))
        fp.SetBoardOnly(True)
        fp.SetExcludedFromBOM(True)
        fp.SetExcludedFromPosFiles(True)
        fp.Reference().SetVisible(False)
        fp.Value().SetVisible(False)
        board.Add(fp)

    def padpos(ref, num):
        p = board.FindFootprintByReference(ref).FindPadByNumber(num)
        return pcbnew.ToMM(p.GetPosition().x) - OX, pcbnew.ToMM(p.GetPosition().y) - OY

    for (ref, num), (ex, ey) in EXPECT.items():
        px, py = padpos(ref, num)
        assert abs(px - ex) < 0.02 and abs(py - ey) < 0.02, (ref, num, px, py, ex, ey)
    # mulut soket female harus menghadap kanan (badan memanjang ke +x)
    bb = board.FindFootprintByReference("J2").GetBoundingBox(False)
    assert pcbnew.ToMM(bb.GetRight()) - OX > XF + 11, "orientasi J2 salah"
    bb = board.FindFootprintByReference("J1").GetBoundingBox(False)
    assert pcbnew.ToMM(bb.GetLeft()) - OX < -10, "orientasi J1 salah"

    def pt(p):
        return padpos(*p) if isinstance(p[0], str) else p

    for net, w, layer, pts in TRACKS:
        pts = [pt(p) for p in pts]
        for a, b in zip(pts, pts[1:]):
            tr = pcbnew.PCB_TRACK(board)
            tr.SetStart(V(*a))
            tr.SetEnd(V(*b))
            tr.SetWidth(MM(w))
            tr.SetLayer(pcbnew.F_Cu if layer == "F" else pcbnew.B_Cu)
            tr.SetNet(nets[net])
            board.Add(tr)

    x0, y0, x1, y1 = BOARD
    rr = CORNER_R

    def edge(shape):
        shape.SetLayer(pcbnew.Edge_Cuts)
        shape.SetWidth(MM(0.1))
        board.Add(shape)
    for a, b in [((x0 + rr, y0), (x1 - rr, y0)), ((x1, y0 + rr), (x1, y1 - rr)),
                 ((x1 - rr, y1), (x0 + rr, y1)), ((x0, y1 - rr), (x0, y0 + rr))]:
        ln = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_SEGMENT)
        ln.SetStart(V(*a))
        ln.SetEnd(V(*b))
        edge(ln)
    k = rr * (1 - 0.5 ** 0.5)
    for (cx, cy), (sx, sy) in [((x0 + rr, y0 + rr), (-1, -1)), ((x1 - rr, y0 + rr), (1, -1)),
                               ((x1 - rr, y1 - rr), (1, 1)), ((x0 + rr, y1 - rr), (-1, 1))]:
        arc = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_ARC)
        arc.SetArcGeometry(V(cx + sx * rr, cy), V(cx + sx * (rr - k), cy + sy * (rr - k)), V(cx, cy + sy * rr))
        edge(arc)

    # GND pour di B.Cu
    zone = pcbnew.ZONE(board)
    zone.SetLayer(pcbnew.B_Cu)
    zone.SetNet(nets["GND"])
    zone.SetLocalClearance(MM(0.3))
    zone.SetMinThickness(MM(0.25))
    ol = zone.Outline()
    ol.NewOutline()
    for x, y in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]:
        ol.Append(MM(OX + x), MM(OY + y))
    board.Add(zone)
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())

    refpos = {"J1": (7.5, -6.0), "J2": (26.0, 0.0), "F1": (8.4, 5.6),   # rev 7: F1 ref ke atas
              "R3": (X_COL_DM, 5.6), "R1": (X_COL_DP, 5.6),
              "R4": (X_COL_DM, -5.6), "R2": (X_COL_DP, -5.6),
              "R5": (12.4, 1.25), "D1": (12.4, -1.1)}
    for ref, (x, y) in refpos.items():
        t = board.FindFootprintByReference(ref).Reference()
        t.SetPosition(V(x, y))
        t.SetTextAngleDegrees(0)
        t.SetTextSize(pcbnew.VECTOR2I(MM(0.8), MM(0.8)))
        t.SetTextThickness(MM(0.12))
    for s, x, y, size in SILK:
        t = pcbnew.PCB_TEXT(board)
        t.SetText(s)
        t.SetPosition(V(x, y))
        t.SetLayer(pcbnew.F_SilkS)
        t.SetTextSize(pcbnew.VECTOR2I(MM(size), MM(size)))
        t.SetTextThickness(MM(0.13))
        board.Add(t)

    for x in PINLBL_X.values():
        for s, y in PINLBL:
            for layer in (pcbnew.F_SilkS, pcbnew.B_SilkS):
                t = pcbnew.PCB_TEXT(board)
                t.SetText(s)
                t.SetPosition(V(x, y))
                t.SetLayer(layer)
                t.SetMirrored(layer == pcbnew.B_SilkS)
                t.SetTextSize(pcbnew.VECTOR2I(MM(0.8), MM(0.8)))
                t.SetTextThickness(MM(0.13))
                board.Add(t)

    add_logo(board)
    for txt, x, y, size, thick, ang in SILK_BOTTOM:
        t = pcbnew.PCB_TEXT(board)
        t.SetText(txt)
        t.SetPosition(V(x, y))
        t.SetLayer(pcbnew.B_SilkS)
        t.SetMirrored(True)
        t.SetTextAngleDegrees(ang)
        t.SetTextSize(pcbnew.VECTOR2I(MM(size), MM(size)))
        t.SetTextThickness(MM(thick))
        board.Add(t)

    tb = board.GetTitleBlock()
    tb.SetTitle("Adaptor charge iPod Classic 6th gen (Apple 5W) - versi SMD")
    tb.SetRevision("13")
    tb.SetDate("2026-12-22")
    tb.SetComment(0, "2 layer, komponen di atas, GND pour di bawah")
    tb.SetComment(1, "Rev 2: konektor sesuai gambar toko (male THT, female setara DS1095)")
    tb.SetComment(2, "Rev 3: 2 lubang baut M2 untuk casing")
    tb.SetComment(3, "Rev 6: via 0.4/0.8, clearance 0.3; rev 7: LED D1 + R5; rev 8: R dan LED 1206; rev 9: via D- digeser; rev 10: logo; rev 11: tanpa via; rev 12: final; rev 13: nama pin, ftrsm.github.io")
    return board


# ---------------------------------------------------------------- schematic
def extract_symbol(libfile, name):
    text = open(libfile, encoding="utf-8").read()
    start = text.index('\n\t(symbol "%s"\n' % name) + 1
    depth, i = 0, start
    while True:
        ch = text[i]
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                break
        elif ch == '"':
            i += 1
            while text[i] != '"':
                i += 2 if text[i] == "\\" else 1
        i += 1
    block = text[start:i + 1]
    assert "(extends" not in block, name
    return block


def pin_ends(block):
    res = {}
    for m in re.finditer(r'\(pin \w+ \w+\s*\(at ([-\d.]+) ([-\d.]+) [-\d.]+\).*?\(number "([\w+-]+)"', block, re.S):
        res[m.group(3)] = (float(m.group(1)), float(m.group(2)))
    return res


def prop(name, value, x, y, hide=False):
    h = "\n\t\t\t\t(hide yes)" if hide else ""
    return ('\t\t(property "%s" "%s"\n\t\t\t(at %.2f %.2f 0)\n\t\t\t(effects\n\t\t\t\t(font\n'
            '\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)%s\n\t\t\t)\n\t\t)\n') % (name, value, x, y, h)


SCH_POS = {"J1": (40.64, 76.2), "F1": (76.2, 60.96), "R1": (114.3, 60.96), "R2": (114.3, 91.44),
           "R3": (139.7, 60.96), "R4": (139.7, 91.44), "J2": (177.8, 76.2),
           "R5": (88.9, 76.2), "D1": (88.9, 99.06)}
FLAGS = [("VBUS_IN", 60.96, 50.8), ("+5V", 96.52, 50.8), ("GND", 60.96, 106.68)]


def symbol_instance(lid, ref, value, footprint, sx, sy, ends, extra_props=(), in_bom=True, on_board=True,
                    uuid_=None):
    s = ['\t(symbol\n\t\t(lib_id "%s")\n\t\t(at %.2f %.2f 0)\n\t\t(unit 1)\n' % (lid, sx, sy),
         '\t\t(exclude_from_sim no)\n\t\t(in_bom %s)\n\t\t(on_board %s)\n\t\t(dnp no)\n'
         % ("yes" if in_bom else "no", "yes" if on_board else "no"),
         '\t\t(uuid "%s")\n' % (uuid_ or uid()),
         prop("Reference", ref, sx + 2.54, sy - 3.81, hide=ref.startswith("#")),
         prop("Value", value, sx + 2.54, sy + 3.81),
         prop("Footprint", footprint, sx, sy, hide=True),
         prop("Datasheet", "", sx, sy, hide=True),
         prop("Description", "", sx, sy, hide=True)]
    for k, v in extra_props:
        s.append(prop(k, v, sx, sy, hide=True))
    for num in sorted(ends):
        s.append('\t\t(pin "%s"\n\t\t\t(uuid "%s")\n\t\t)\n' % (num, uid()))
    s.append('\t\t(instances\n\t\t\t(project "%s"\n\t\t\t\t(path "/%s"\n\t\t\t\t\t(reference "%s")\n'
             '\t\t\t\t\t(unit 1)\n\t\t\t\t)\n\t\t\t)\n\t\t)\n\t)\n' % (NAME, SCH_UUID, ref))
    return "".join(s)


def label(net, x, y, ang):
    just = "right" if ang == 180 else "left"
    return ('\t(label "%s"\n\t\t(at %.2f %.2f %d)\n\t\t(effects\n\t\t\t(font\n\t\t\t\t(size 1.27 1.27)\n'
            '\t\t\t)\n\t\t\t(justify %s bottom)\n\t\t)\n\t\t(uuid "%s")\n\t)\n' % (net, x, y, ang, just, uid()))


def build_schematic():
    libs = {
        "Device:R": extract_symbol(os.path.join(SYMSTOCK, "Device.kicad_sym"), "R"),
        "Device:LED": extract_symbol(os.path.join(SYMSTOCK, "Device.kicad_sym"), "LED"),
        "Device:Polyfuse": extract_symbol(os.path.join(SYMSTOCK, "Device.kicad_sym"), "Polyfuse"),
        "Connector:USB_A": extract_symbol(os.path.join(SYMSTOCK, "Connector.kicad_sym"), "USB_A"),
        "power:PWR_FLAG": extract_symbol(os.path.join(SYMSTOCK, "power.kicad_sym"), "PWR_FLAG"),
    }
    out = ['(kicad_sch\n\t(version 20250610)\n\t(generator "eeschema")\n\t(generator_version "10.0")\n',
           '\t(uuid "%s")\n\t(paper "A4")\n' % SCH_UUID,
           '\t(title_block\n\t\t(title "Adaptor charge iPod Classic 6th gen - versi SMD")\n\t\t(date "2026-12-04")\n'
           '\t\t(rev "12")\n\t\t(comment 1 "Profil Apple 5W: D+ = 2.0V, D- = 2.75V")\n\t)\n',
           '\t(lib_symbols\n']
    for lid, block in libs.items():
        short = lid.split(":")[1]
        b = block.replace('(symbol "%s"' % short, '(symbol "%s"' % lid, 1)
        out.append("\t" + b.replace("\n", "\n\t") + "\n")
    out.append("\t)\n")

    items = []
    for ref, (value, (lib, fpname), padnets, lid, note) in PARTS.items():
        sx, sy = SCH_POS[ref]
        ends = pin_ends(libs[lid])
        out.append(symbol_instance(lid, ref, value, "%s:%s" % (lib, fpname), sx, sy, ends,
                                   uuid_=SYM_UUID[ref]))
        for num, (px, py) in ends.items():
            ax, ay = sx + px, sy - py
            net = padnets.get(num)
            if net:
                items.append(label(net, ax, ay, 180 if px < 0 else 0))
            else:
                items.append('\t(no_connect\n\t\t(at %.2f %.2f)\n\t\t(uuid "%s")\n\t)\n' % (ax, ay, uid()))
    fl_ends = pin_ends(libs["power:PWR_FLAG"])
    for i, (net, x, y) in enumerate(FLAGS, 1):
        out.append(symbol_instance("power:PWR_FLAG", "#FLG0%d" % i, "PWR_FLAG", "", x, y, fl_ends,
                                   in_bom=False, on_board=True))
        (px, py), = fl_ends.values()
        items.append(label(net, x + px, y - py, 0))
    out.extend(items)

    notes = [
        "Versi SMD: konektor USB-A THT langsung di PCB (male dan female sesuai gambar toko).",
        "D+ = 5V x 10k/(15k+10k) = 2.00V ; D- = 5V x 10k/(8k2+10k) = 2.75V",
        "D+/D- dari charger (J1 pin 2,3) tidak disambung. Shield kedua konektor ke GND.",
        "Cek posisi pasak dan pin 1 (VBUS) male pada part asli sebelum pesan PCB.",
        "LED D1 hijau + R5 2k2 dari +5V (setelah F1) ke GND, ±1.3 mA. Menyala = charger hidup dan F1 utuh.",
    ]
    for i, n in enumerate(notes):
        out.append('\t(text "%s"\n\t\t(exclude_from_sim no)\n\t\t(at 40.64 %.2f 0)\n\t\t(effects\n\t\t\t(font\n'
                   '\t\t\t\t(size 1.27 1.27)\n\t\t\t)\n\t\t\t(justify left bottom)\n\t\t)\n\t\t(uuid "%s")\n\t)\n'
                   % (n, 121.92 + i * 3.81, uid()))
    out.append('\t(sheet_instances\n\t\t(path "/"\n\t\t\t(page "1")\n\t\t)\n\t)\n\t(embedded_fonts no)\n)\n')
    with open(os.path.join(PROJ_DIR, NAME + ".kicad_sch"), "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(out))


def write_project():
    pro = {
        "board": {"design_settings": {
            "defaults": {"copper_line_width": 0.2, "copper_text_size_h": 1.0, "copper_text_size_v": 1.0,
                         "copper_text_thickness": 0.15},
            "rules": {"min_clearance": 0.3, "min_track_width": 0.2, "min_copper_edge_clearance": 0.3,
                      "min_through_hole_diameter": 0.3, "min_hole_clearance": 0.25,
                      "min_hole_to_hole": 0.25, "min_via_diameter": 0.5, "min_text_height": 0.8,
                      "min_text_thickness": 0.08},
            "track_widths": [0.0, 0.4, 0.8], "via_dimensions": [{"diameter": 0.8, "drill": 0.4}]}},
        "meta": {"filename": NAME + ".kicad_pro", "version": 3},
        "net_settings": {"classes": [{
            "name": "Default", "clearance": 0.3, "track_width": 0.4, "via_diameter": 0.8, "via_drill": 0.4,
            "microvia_diameter": 0.3, "microvia_drill": 0.1, "diff_pair_width": 0.2, "diff_pair_gap": 0.25,
            "diff_pair_via_gap": 0.25, "wire_width": 6, "bus_width": 12, "line_style": 0,
            "pcb_color": "rgba(0, 0, 0, 0.000)", "schematic_color": "rgba(0, 0, 0, 0.000)",
            "priority": 2147483647}], "meta": {"version": 4}},
        "pcbnew": {"last_paths": {}, "page_layout_descr_file": ""},
        "schematic": {"legacy_lib_dir": "", "legacy_lib_list": []},
        "sheets": [[SCH_UUID, "Root"]],
    }
    with open(os.path.join(PROJ_DIR, NAME + ".kicad_pro"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(pro, f, indent=2)
    with open(os.path.join(PROJ_DIR, "fp-lib-table"), "w", encoding="utf-8", newline="\n") as f:
        f.write('(fp_lib_table\n\t(version 7)\n\t(lib (name "%s")(type "KiCad")(uri "${KIPRJMOD}/%s.pretty")'
                '(options "")(descr "Footprint konektor sesuai gambar toko"))\n)\n' % (LIBNAME, LIBNAME))


def main():
    os.makedirs(PROJ_DIR, exist_ok=True)
    write_male_footprint()
    build_schematic()
    write_project()
    board = build_board()
    pcb_path = os.path.join(PROJ_DIR, NAME + ".kicad_pcb")
    board.SetFileName(pcb_path)
    pcbnew.SaveBoard(pcb_path, board)
    write_project()
    print("OK", PROJ_DIR)


if __name__ == "__main__":
    main()
