# Gambar layout PCB bolong (grid 2.54mm), tampak atas dan tampak bawah (sisi solder).
# Rev 3: tambah LED indikator D1 (hijau 3 mm) + R5 2k2 dari 5V setelah F1 ke GND.
import sys
from collections import defaultdict

OUT = sys.argv[1]
COLS, ROWS = 11, 6   # muat di potongan 1/4 papan 5x7cm (12 x 9 lubang)
S = 34                      # px per lubang
LET = "ABCDEFGHIJK"
COL = {"GND": "#333333", "D+": "#1a8f3c", "D-": "#1f5fbf", "5V": "#d02a2a", "VIN": "#e07b00", "LED": "#8e44ad"}

# Komponen (kolom 0-10 = A-K, baris 0-5 = 1-6), dilihat dari atas.
J1 = [(0, 1, "GND"), (0, 2, "D+"), (0, 3, "D-"), (0, 4, "VBUS")]
J2 = [(10, 1, "GND"), (10, 2, "D+"), (10, 3, "D-"), (10, 4, "VBUS")]
RES = [  # nama, nilai, kaki badan, kaki lain
    ("R1", "15k", (3, 4), (3, 2)),
    ("R2", "10k", (4, 1), (4, 2)),
    ("R3", "8k2", (6, 4), (6, 3)),
    ("R4", "10k", (7, 1), (7, 3)),
    ("R5", "2k2", (5, 4), (5, 0)),   # rev 3: LED, badan F5 (5V), kaki ke F1
]
# rev 3: LED 3 mm, kaki panjang (anoda) di G1, kaki pendek (katoda, sisi rata) di G2 (GND)
LED = ((6, 0), (6, 1))
F1 = ((1, 4), (2, 4))
TRAILS = [  # net, baris, kolom awal, kolom akhir (jalur timah di sisi bawah)
    ("GND", 1, 0, 10), ("D+", 2, 3, 10), ("D-", 3, 6, 10), ("VIN", 4, 0, 1), ("5V", 4, 2, 10),
    ("LED", 0, 5, 6),
]
# Cara menyambung tiap jalur di sisi solder: kawat / kaki komponen ditekuk / jembatan timah.
METHOD = {
    ("GND", 1): ("kawat", "kawat A2–K2"),
    ("D+", 2): ("kawat", "kawat D3–K3"),
    ("D-", 3): ("kaki", "kaki R3 (G4) ditekuk ke K4"),
    ("VIN", 4): ("timah", "jembatan timah A5–B5"),
    ("5V", 4): ("kawat", "kawat C5–K5", 8.5),
    ("LED", 0): ("timah", "jembatan timah F1–G1"),
}

# ---- cek netlist dari gambar
net_of = {}
for net, r, c0, c1 in TRAILS:
    for c in range(c0, c1 + 1):
        assert (c, r) not in net_of, ("dua jalur di satu lubang", c, r)
        net_of[(c, r)] = net
legs = {}
for name, val, a, b in RES:
    legs[name] = (net_of.get(a), net_of.get(b))
expect = {"R1": {"5V", "D+"}, "R2": {"GND", "D+"}, "R3": {"5V", "D-"}, "R4": {"GND", "D-"}, "R5": {"5V", "LED"}}
assert net_of[LED[0]] == "LED" and net_of[LED[1]] == "GND"
for k, v in legs.items():
    assert set(v) == expect[k], (k, v)
for c, r, lab in J2:
    assert net_of[(c, r)] == {"VBUS": "5V"}.get(lab, lab), (c, r, lab)
assert net_of[(0, 1)] == "GND" and net_of[(0, 4)] == "VIN"
assert (0, 2) not in net_of and (0, 3) not in net_of
assert net_of[F1[0]] == "VIN" and net_of[F1[1]] == "5V"
# tidak ada kaki komponen lain di lubang yang dilewati jalur net lain
used = defaultdict(list)
for name, val, a, b in RES:
    used[a].append(name); used[b].append(name)
used[LED[0]].append("D1"); used[LED[1]].append("D1")
for k, v in used.items():
    assert len(v) == 1, ("dua kaki di satu lubang", k, v)
print("netlist OK")

# ---- gambar
W_PANEL = COLS * S + 140
H_PANEL = ROWS * S + 60
GAP = 70
W = W_PANEL * 2 + GAP + 40
H = H_PANEL + 350
o = []
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         'font-family="Segoe UI, Arial, sans-serif">')
o.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')


def panel(ox, oy, mirror, title):
    def xy(c, r):
        cc = (COLS - 1 - c) if mirror else c
        return ox + 70 + cc * S, oy + 40 + r * S
    o.append(f'<text x="{ox + 53}" y="{oy - 14}" font-size="17" font-weight="600" fill="#111">{title}</text>')
    o.append(f'<rect x="{ox + 53}" y="{oy + 23}" width="{COLS * S}" height="{ROWS * S}" rx="6" '
             'fill="#f3e3b5" stroke="#b89a4a"/>')
    # label kolom dan baris
    for c in range(COLS):
        x, y = xy(c, 0)
        o.append(f'<text x="{x}" y="{oy + 12}" font-size="12" fill="#666" text-anchor="middle">{LET[c]}</text>')
    for r in range(ROWS):
        x, y = xy(0 if not mirror else 0, r)
        lx = ox + (W_PANEL - 6 if mirror else 6)
        o.append(f'<text x="{lx}" y="{y + 4}" font-size="12" fill="#666" text-anchor="middle">{r + 1}</text>')
    # jalur timah (hanya tampak bawah; tampak atas digambar tipis putus-putus)
    for net, r, c0, c1 in TRAILS:
        (x0, y0), (x1, y1) = xy(c0, r), xy(c1, r)
        if mirror:
            o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{COL[net]}" stroke-width="12" '
                     'stroke-linecap="round" opacity="0.85"/>')
        else:
            o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{COL[net]}" stroke-width="3" '
                     'stroke-dasharray="5 4" opacity="0.55"/>')
    # lubang
    for c in range(COLS):
        for r in range(ROWS):
            x, y = xy(c, r)
            o.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#c98b2c" stroke="#8a5c14" stroke-width="1"/>')
            o.append(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#ffffff"/>')
    # cara sambung (hanya tampak bawah)
    if mirror:
        for net, r, c0, c1 in TRAILS:
            kind, lab, *lc = METHOD[(net, r)]
            (x0, y0), (x1, y1) = xy(c0, r), xy(c1, r)
            if kind == "kawat":
                o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="#e9e9e9" stroke-width="3" '
                         'stroke-linecap="round"/>')
                o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="#8c8c8c" stroke-width="1" '
                         'stroke-linecap="round"/>')
            elif kind == "kaki":
                o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="#e9e9e9" stroke-width="3" '
                         'stroke-dasharray="7 4" stroke-linecap="round"/>')
            else:
                o.append(f'<ellipse cx="{(x0 + x1) / 2}" cy="{y0}" rx="{abs(x1 - x0) / 2 + 5}" ry="8" '
                         'fill="#d9d9d9" stroke="#8c8c8c" stroke-width="1.2"/>')
            if kind != "timah":
                mx = xy(lc[0], r)[0] if lc else (x0 + x1) / 2
                o.append(f'<rect x="{mx - 4.3 * len(lab) / 1.7}" y="{y0 - 25}" width="{8.6 * len(lab) / 1.7}" '
                         'height="13" rx="3" fill="#ffffff" opacity="0.9"/>')
                o.append(f'<text x="{mx}" y="{y0 - 15}" font-size="10" fill="#111" text-anchor="middle">{lab}</text>')
    # F1
    (fx0, fy), (fx1, _) = xy(*F1[0]), xy(*F1[1])
    lo, hi = min(fx0, fx1), max(fx0, fx1)
    if mirror:
        o.append(f'<rect x="{lo - 4}" y="{fy - 9}" width="{hi - lo + 8}" height="18" rx="2" fill="#222" '
                 'stroke="#000"/>')
        o.append(f'<rect x="{lo - 4}" y="{fy - 9}" width="8" height="18" fill="#bbb"/>')
        o.append(f'<rect x="{hi - 4}" y="{fy - 9}" width="8" height="18" fill="#bbb"/>')
        o.append(f'<text x="{(lo + hi) / 2}" y="{fy + 26}" font-size="12" font-weight="600" fill="#111" '
                 'text-anchor="middle">F1</text>')
    else:
        o.append(f'<rect x="{lo - 4}" y="{fy - 9}" width="{hi - lo + 8}" height="18" rx="2" fill="none" '
                 'stroke="#555" stroke-dasharray="3 3"/>')
        o.append(f'<text x="{(lo + hi) / 2}" y="{fy + 26}" font-size="11" fill="#555" '
                 'text-anchor="middle">F1 (bawah)</text>')
    # header modul
    for j, pins, name in ((J1, J1, "J1"), (J2, J2, "J2")):
        xs = [xy(c, r)[0] for c, r, _ in pins]
        ys = [xy(c, r)[1] for c, r, _ in pins]
        x, y0, y1 = xs[0], min(ys), max(ys)
        if not mirror:
            o.append(f'<rect x="{x - 11}" y="{y0 - 13}" width="22" height="{y1 - y0 + 26}" rx="3" fill="#222" '
                     'opacity="0.85"/>')
        for c, r, lab in pins:
            px, py = xy(c, r)
            sq = lab == "GND"
            if not mirror:
                if sq:
                    o.append(f'<rect x="{px - 5}" y="{py - 5}" width="10" height="10" fill="#e8c34a"/>')
                else:
                    o.append(f'<circle cx="{px}" cy="{py}" r="5" fill="#e8c34a"/>')
            left = (c == 0) != mirror  # pin di sisi kiri gambar -> label ke kiri (keluar papan)
            tx = px - 20 if left else px + 20
            anchor = "end" if left else "start"
            if True:
                o.append(f'<text x="{tx}" y="{py + 4}" font-size="10.5" fill="#111" text-anchor="{anchor}">'
                         f'{lab}</text>')
        cap = "J1 male (IN, ke charger)" if name == "J1" else "J2 female (OUT, ke iPod)"
        o.append(f'<text x="{x}" y="{oy + 40 + ROWS * S + 12}" font-size="12" font-weight="600" fill="#111" '
                 f'text-anchor="middle">{cap}</text>')
    # resistor
    for name, val, a, b in RES:
        (ax, ay), (bx, by) = xy(*a), xy(*b)
        if not mirror:
            o.append(f'<path d="M{ax} {ay} Q{ax + 16} {(ay + by) / 2} {bx} {by}" fill="none" stroke="#777" '
                     'stroke-width="2"/>')
            o.append(f'<circle cx="{ax}" cy="{ay}" r="11" fill="#c9b48a" stroke="#6b5a35" stroke-width="1.5"/>')
            o.append(f'<circle cx="{bx}" cy="{by}" r="3.5" fill="#777"/>')
            o.append(f'<text x="{ax}" y="{ay + 4}" font-size="9.5" font-weight="700" fill="#111" '
                     f'text-anchor="middle">{name}</text>')
            vy = ay - 15 if a[1] < b[1] else ay + 25
            o.append(f'<text x="{ax}" y="{vy}" font-size="10.5" font-weight="600" fill="#5a3d00" '
                     f'text-anchor="middle">{val}</text>')
        else:
            for px, py in ((ax, ay), (bx, by)):
                o.append(f'<circle cx="{px}" cy="{py}" r="4" fill="#9a9a9a" stroke="#555"/>')
            o.append(f'<text x="{ax + 9}" y="{ay - 9}" font-size="10" fill="#111">{name}</text>')
    # LED D1
    (lx, la), (_, lk) = xy(*LED[0]), xy(*LED[1])
    if not mirror:
        cy = (la + lk) / 2
        o.append(f'<circle cx="{lx}" cy="{cy}" r="13" fill="#7fd67f" stroke="#2c7a2c" stroke-width="1.5" opacity="0.9"/>')
        o.append(f'<line x1="{lx - 10}" y1="{lk - 4}" x2="{lx + 10}" y2="{lk - 4}" stroke="#2c7a2c" stroke-width="2.5"/>')
        o.append(f'<circle cx="{lx}" cy="{la}" r="3.5" fill="#777"/><circle cx="{lx}" cy="{lk}" r="3.5" fill="#777"/>')
        o.append(f'<rect x="{lx + 1.45 * S}" y="{la - 8}" width="44" height="15" rx="3" fill="#ffffff" opacity="0.92"/>')
        o.append(f'<text x="{lx + 1.55 * S}" y="{la + 4}" font-size="10.5" font-weight="700" fill="#111">D1 LED</text>')
        o.append(f'<text x="{lx - 17}" y="{la - 4}" font-size="9" fill="#111" text-anchor="end">+</text>')
    else:
        for py in (la, lk):
            o.append(f'<circle cx="{lx}" cy="{py}" r="4" fill="#9a9a9a" stroke="#555"/>')
        o.append(f'<text x="{lx + 9}" y="{la - 7}" font-size="10" fill="#111">D1</text>')
    # tanda arah colokan
    if not mirror:
        x, y = xy(0, 2.5)
        o.append(f'<text x="{ox + 53}" y="{oy + 40 + ROWS * S + 30}" font-size="11" fill="#555">'
                 '← colokan male keluar ke kiri</text>')
        o.append(f'<text x="{ox + 53 + COLS * S}" y="{oy + 40 + ROWS * S + 30}" font-size="11" fill="#555" '
                 'text-anchor="end">soket female keluar ke kanan →</text>')


panel(20, 50, False, "Tampak atas (sisi komponen)")
panel(20 + W_PANEL + GAP, 50, True, "Tampak bawah (sisi solder, dicerminkan)")

# legenda dan catatan
ly = H_PANEL + 120
items = [("GND", "GND"), ("D+", "D+ (2.0V)"), ("D-", "D− (2.75V)"), ("5V", "5V setelah F1"), ("VIN", "VBUS dari charger"),
         ("LED", "ke LED")]
x = 40
for net, lab in items:
    o.append(f'<line x1="{x}" y1="{ly}" x2="{x + 30}" y2="{ly}" stroke="{COL[net]}" stroke-width="10" '
             'stroke-linecap="round"/>')
    o.append(f'<text x="{x + 40}" y="{ly + 5}" font-size="13" fill="#111">{lab}</text>')
    x += 40 + 8 * len(lab) + 30
ly2 = ly + 30
mx = 40
for kind, lab in (("kawat", "kawat tembaga / kaki bekas"), ("kaki", "kaki komponen ditekuk"),
                  ("timah", "jembatan timah")):
    if kind == "kawat":
        o.append(f'<line x1="{mx}" y1="{ly2}" x2="{mx + 30}" y2="{ly2}" stroke="#888" stroke-width="10" stroke-linecap="round"/>')
        o.append(f'<line x1="{mx}" y1="{ly2}" x2="{mx + 30}" y2="{ly2}" stroke="#e9e9e9" stroke-width="3"/>')
    elif kind == "kaki":
        o.append(f'<line x1="{mx}" y1="{ly2}" x2="{mx + 30}" y2="{ly2}" stroke="#888" stroke-width="10" stroke-linecap="round"/>')
        o.append(f'<line x1="{mx}" y1="{ly2}" x2="{mx + 30}" y2="{ly2}" stroke="#e9e9e9" stroke-width="3" stroke-dasharray="7 4"/>')
    else:
        o.append(f'<ellipse cx="{mx + 15}" cy="{ly2}" rx="18" ry="8" fill="#d9d9d9" stroke="#8c8c8c"/>')
    o.append(f'<text x="{mx + 42}" y="{ly2 + 5}" font-size="13" fill="#111">{lab}</text>')
    mx += 42 + 7.5 * len(lab) + 40
ly += 30
notes = [
    "Solder komponen dulu, baru buat jalur di sisi bawah. Kawat diletakkan di atas deretan pad dan disolder di setiap pad.",
    "Pakai timah secukupnya: celah antar-pad kurang dari 1mm. Cek dengan multimeter bahwa baris bersebelahan tidak tersambung.",
    "J1 lubang A3 (D+) dan A4 (D−) hanya disolder untuk mengunci header, jangan disambung ke jalur mana pun.",
    "B5 dan C5 tidak boleh tersambung timah: F1 (SMD 1206) disolder melintang di atas kedua pad itu.",
    "Jalur D+ di baris 3 lewat lubang H3 yang kosong, di antara kedua kaki R4 (H2 dan H4). Tanpa jumper.",
    "Lingkaran besar = badan resistor (berdiri), titik kecil = kaki yang dibengkokkan ke atas.",
    "LED D1 (hijau 3 mm): kaki panjang (+) di G1, kaki pendek/sisi rata (−) di G2. R5 2k2 berdiri di F5, kakinya ke F1.",
    "F1 dan G1 disambung jembatan timah (jalur ungu). LED menyala hijau kalau charger hidup dan F1 tidak putus.",
]
for i, n in enumerate(notes):
    o.append(f'<text x="40" y="{ly + 36 + i * 20}" font-size="13" fill="#222">• {n}</text>')
o.append("</svg>")
open(OUT, "w", encoding="utf-8").write("\n".join(o))
print("written", OUT, W, H)
