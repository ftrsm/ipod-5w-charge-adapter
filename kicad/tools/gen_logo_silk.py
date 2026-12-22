"""Buat poligon sablon logo vampir + motto untuk PCB SMD.

Jalankan dengan Python bawaan KiCad (butuh PIL). Hasil: logo_silk.json (satuan mm, titik (0,0) = tengah atas
gambar, x ke kanan dan y ke bawah seperti dilihat dari sisi yang disablon). Dipakai oleh gen_kicad_smd.py.
"""
import json
import math
import os

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "logo", "vampire_original.png")     # gambar asli 1024 x 1024, hitam putih
OUT = os.path.join(HERE, "logo_silk.json")
PREVIEW = os.path.join(HERE, "..", "..", "logo", "logo_silkscreen.png")
FONT = "C:/Windows/Fonts/comicbd.ttf"
MOTTO = "In nocte veritas"
LOGO_W = 12.2          # lebar logo, mm
CAP = 0.95             # tinggi huruf besar motto, mm
GAP = 0.35             # jarak motto ke garis dagu, mm
OUT_PPM = 50.0         # resolusi sebelum dijadikan poligon (piksel per mm)


def logo_art():
    """Versi sederhana dari gambar asli. Putih = tinta sablon."""
    a = Image.open(SRC).convert("L").point(lambda v: 255 if v > 128 else 0)
    b = a.filter(ImageFilter.MinFilter(3))
    d = ImageDraw.Draw(b)
    for cx, cy in ((530, 517), (660, 516)):                        # kilau mata
        d.ellipse((cx - 12, cy - 15, cx + 12, cy + 15), fill=255)
    d.line([(492, 372), (520, 406)], fill=0, width=16)              # alis
    d.line([(670, 368), (651, 408)], fill=0, width=16)
    # mulut digambar ulang: bibir dalam dibuang, taring dibesarkan
    d.polygon([(496, 602), (525, 622), (560, 633), (600, 637), (645, 631), (685, 615), (724, 584), (715, 626),
               (702, 668), (676, 704), (642, 724), (600, 732), (562, 724), (534, 696), (517, 650)], fill=0)
    d.polygon([(544, 630), (598, 639), (566, 701)], fill=255)
    d.polygon([(640, 636), (694, 614), (668, 690)], fill=255)
    d.ellipse((520, 756, 558, 790), fill=0)                         # tetes darah
    d.polygon([(523, 770), (552, 737), (557, 770)], fill=0)
    # garis tepi luar supaya bentuk rambut terlihat di papan gelap
    ink = b.copy()
    ImageDraw.floodfill(ink, (1, 1), 128)
    sil = ink.point(lambda v: 0 if v == 128 else 255)
    ring = ImageChops.subtract(sil.filter(ImageFilter.MaxFilter(35)), sil.filter(ImageFilter.MaxFilter(3)))
    silk = ImageChops.lighter(ImageChops.multiply(b, sil), ring).crop((38, 115, 1045, 845))
    ppm = 975 / 12.0
    silk = silk.filter(ImageFilter.GaussianBlur(0.06 * ppm)).point(lambda v: 255 if v > 128 else 0)
    return silk.crop(silk.getbbox())


def solve(m, v):
    n = len(v)
    m = [m[i] + [v[i]] for i in range(n)]
    for i in range(n):
        for k in range(i + 1, n):
            f = m[k][i] / m[i][i]
            m[k] = [a - f * c for a, c in zip(m[k], m[i])]
    r = [0.0] * n
    for i in range(n - 1, -1, -1):
        r[i] = (m[i][n] - sum(m[i][j] * r[j] for j in range(i + 1, n))) / m[i][i]
    return r


def add_motto(logo):
    """Motto melengkung mengikuti garis dagu (parabola yang dicocokkan ke tepi bawah logo)."""
    lw, lh = logo.size
    ppm = lw / LOGO_W
    px = logo.load()
    pts = []
    for x in range(int(lw * 0.27), int(lw * 0.76), 3):
        ys = next((y for y in range(lh - 1, lh // 2, -1) if px[x, y] > 128), None)
        if ys is not None:
            pts.append(((x - lw / 2) / lw, ys))
    c0, c1, c2 = solve([[sum(u ** (i + j) for u, _ in pts) for j in range(3)] for i in range(3)],
                       [sum(y * u ** i for u, y in pts) for i in range(3)])

    def chin(x):
        u = (x - lw / 2) / lw
        return c0 + c1 * u + c2 * u * u

    def slope(x):
        return (c1 + 2 * c2 * (x - lw / 2) / lw) / lw

    probe = ImageFont.truetype(FONT, 200).getbbox("I")
    size = int(200 * CAP * ppm / (probe[3] - probe[1]))
    font = ImageFont.truetype(FONT, size)
    off = GAP * ppm - font.getbbox("I", anchor="ls")[1] * 1.08
    base = []
    for i in range(int(-lw * 0.1), int(lw * 1.1)):
        m = slope(i)
        n = math.hypot(1, m)
        base.append((i - off * m / n, chin(i) + off / n, math.atan(m)))
    s = [0.0]
    for a, b in zip(base, base[1:]):
        s.append(s[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    mid = min(range(len(base)), key=lambda i: abs(base[i][0] - lw / 2))
    adv = [font.getlength(ch) + 0.10 * ppm for ch in MOTTO]
    pos = s[mid] - sum(adv) / 2
    pad = int(3 * ppm)
    can = Image.new("L", (lw + 2 * pad, lh + 2 * pad), 0)
    can.paste(logo, (pad, pad))
    for ch, a in zip(MOTTO, adv):
        i = min(range(len(s)), key=lambda k: abs(s[k] - (pos + a / 2)))
        pos += a
        bx, by, th = base[i]
        box = size * 3
        g = Image.new("L", (box, box), 0)
        ImageDraw.Draw(g).text((box // 2, box // 2), ch, font=font, fill=255, anchor="ms")
        g = g.rotate(-math.degrees(th), center=(box // 2, box // 2), resample=Image.BICUBIC)
        can.paste(255, (int(bx) + pad - box // 2, int(by) + pad - box // 2), g)
    # potong simetris terhadap tengah logo, tepi atas = tepi atas tinta
    x0, y0, x1, y1 = can.getbbox()
    cx = pad + lw / 2
    half = int(math.ceil(max(cx - x0, x1 - cx)))
    can = can.crop((int(cx) - half, y0, int(cx) + half, y1))
    can = can.filter(ImageFilter.GaussianBlur(0.045 * ppm)).point(lambda v: 255 if v > 128 else 0)
    return can, ppm


def contours(img):
    """Marching squares pada ambang 128. Hasil: daftar poligon tertutup (koordinat piksel)."""
    w, h = img.width + 2, img.height + 2
    big = Image.new("L", (w, h), 0)
    big.paste(img, (1, 1))
    p = big.load()
    nxt = {}

    def cross(a, b):
        va, vb = p[a] - 127.5, p[b] - 127.5
        t = va / (va - vb)
        return (a[0] + t * (b[0] - a[0]) - 1, a[1] + t * (b[1] - a[1]) - 1)

    for y in range(h - 1):
        for x in range(w - 1):
            c = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
            inside = [p[q] > 127.5 for q in c]
            if all(inside) or not any(inside):
                continue
            enter, leave = [], []
            for i in range(4):
                a, b = i, (i + 1) % 4
                if inside[a] != inside[b]:
                    key = tuple(sorted((c[a], c[b])))
                    (leave if inside[a] else enter).append((i, key))
            for i, key in leave:                           # pasangkan dengan sisi masuk berikutnya
                j = min(enter, key=lambda e: (e[0] - i) % 4)
                nxt[key] = j[1]
    loops = []
    while nxt:
        start, cur = next(iter(nxt.items()))
        keys = [start]
        del nxt[start]
        while cur != start:
            keys.append(cur)
            cur = nxt.pop(cur)
        loops.append([cross(*k) for k in keys])
    return loops


def simplify(pts, eps):
    def dp(seq):
        if len(seq) < 3:
            return seq
        (ax, ay), (bx, by) = seq[0], seq[-1]
        n = math.hypot(bx - ax, by - ay) or 1e-9
        d = [abs((bx - ax) * (ay - y) - (ax - x) * (by - ay)) / n for x, y in seq[1:-1]]
        i = max(range(len(d)), key=d.__getitem__)
        if d[i] <= eps:
            return [seq[0], seq[-1]]
        return dp(seq[:i + 2])[:-1] + dp(seq[i + 1:])

    far = max(range(len(pts)), key=lambda i: math.dist(pts[i], pts[0]))
    return dp(pts[:far + 1])[:-1] + dp(pts[far:] + pts[:1])[:-1]


def area(poly):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))) / 2


def contains(poly, pt):
    x, y = pt
    c = False
    for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
        if (ay > y) != (by > y) and x < ax + (y - ay) / (by - ay) * (bx - ax):
            c = not c
    return c


def main():
    art, ppm = add_motto(logo_art())
    w_mm, h_mm = art.width / ppm, art.height / ppm
    small = art.resize((round(w_mm * OUT_PPM), round(h_mm * OUT_PPM)), Image.LANCZOS)
    polys = [simplify(c, 0.5) for c in contours(small) if len(c) > 5]
    polys = sorted((q for q in polys if len(q) >= 3 and area(q) > 4), key=area, reverse=True)
    out = []
    for i, q in enumerate(polys):
        depth = sum(contains(r, q[0]) for r in polys[:i])
        out.append({"hole": depth % 2 == 1,
                    "pts": [[round((x + 0.5 - small.width / 2) / OUT_PPM, 4), round((y + 0.5) / OUT_PPM, 4)]
                            for x, y in q]})
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"width": round(w_mm, 3), "height": round(h_mm, 3), "polygons": out}, f, separators=(",", ":"))
    art.save(PREVIEW)
    print(f"{len(out)} poligon, {sum(len(o['pts']) for o in out)} titik, {w_mm:.2f} x {h_mm:.2f} mm")


if __name__ == "__main__":
    main()
