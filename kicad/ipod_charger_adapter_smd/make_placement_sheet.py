import sys
K=7.6  # skala peta: mm kertas per mm papan = K/1.6 kira-kira
# (no, ref, nilai, kode, x, y, w, h, catatan)
P=[(1,'D1','LED hijau','',9.2,7.95,4.4,1.75,'Ada arah. Katoda (−) ke pad kanan.'),
(2,'R5','2k2','2201 / 222',9.2,10.3,4.4,1.75,'Bebas arah'),
(3,'F1','PTC 1A','sekring reset',9.65,12.65,4.4,1.75,'Bebas arah'),
(4,'R4','10k','1002 / 103',14.85,6.55,1.75,4.4,'Bebas arah'),
(5,'R2','10k','1002 / 103',17.25,6.55,1.75,4.4,'Bebas arah'),
(6,'R3','8k2','8201 / 822',14.85,11.55,1.75,4.4,'Bebas arah'),
(7,'R1','15k','1502 / 153',17.25,11.55,1.75,4.4,'Bebas arah')]
C=['#e8f7e8','#fdf1d6','#fde3e3','#e3eefd','#e3eefd','#f0e6fb','#ffe9f3']
S=3.0  # mm kertas per mm papan
def m():
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{32.6*S}mm" height="{18.1*S}mm" viewBox="0 0 32.6 18.1">',
       '<rect x=".05" y=".05" width="32.5" height="18" rx="1" fill="#fff" stroke="#000" stroke-width=".18"/>']
    for x,y,d in [(12.55,1.85,2.2),(12.55,16.25,2.2)]:
        o.append(f'<circle cx="{x}" cy="{y}" r="{d/2}" fill="#ddd" stroke="#000" stroke-width=".1"/>')
    for y in (5.55,8.05,10.05,12.55):
        for x in (4.9,20.05): o.append(f'<circle cx="{x}" cy="{y}" r=".75" fill="#bbb" stroke="#000" stroke-width=".08"/>')
    for x,y in [(2.8,3.35),(2.8,14.75)]: o.append(f'<rect x="{x-1.55}" y="{y-.8}" width="3.1" height="1.6" rx=".8" fill="#bbb"/>')
    for x,y in [(22.76,15.62),(22.76,2.48)]: o.append(f'<circle cx="{x}" cy="{y}" r="1.75" fill="#bbb"/>')
    o.append('<text x="3.2" y="1.9" font-size="1.5" text-anchor="middle">J1 male</text><text x="27" y="9.6" font-size="1.7" text-anchor="middle">J2 female</text><text x="27" y="11.6" font-size="1.2" text-anchor="middle">(dipasang terakhir)</text>')
    for (n,ref,v,k,x,y,w,h,c),col in zip(P,C):
        o.append(f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" fill="{col}" stroke="#000" stroke-width=".12"/>')
        lb=f"{n} · {({1:'LED',3:'PTC'}).get(n,v)}"
        if w>h: o.append(f'<text x="{x}" y="{y+.45}" font-size="1.2" text-anchor="middle" font-weight="bold">{lb}</text>')
        else: o.append(f'<text transform="translate({x+.45} {y}) rotate(-90)" font-size="1.2" text-anchor="middle" font-weight="bold">{lb}</text>')
    o.append('<rect x="11.05" y="7.1" width=".35" height="1.7" fill="#000"/><text x="11.9" y="8.45" font-size="1.4" font-weight="bold">−</text></svg>')
    return ''.join(o)
def kot(n,ref,v,k,c,col):
    return f'<div class="k" style="background:{col}"><div class="h"><span class="no">{n}</span><b>{ref}</b><span class="v">{v}</span></div><div class="t">taruh di sini</div><div class="f">{'' if n==1 else 'kode: '+k+'<br>'}{c} <span class="cb">☐ terpasang</span></div></div>'
boxes=''.join(kot(n,r,v,k,c,col) for (n,r,v,k,x,y,w,h,c),col in zip(P,C))
boxes+=('<div class="k w"><div class="h"><span class="no">8</span><b>J1</b><span class="v">USB-A male</span></div><div class="t big">taruh di sini</div><div class="f">solder 4 kaki + 2 angkur <span class="cb">☐ terpasang</span></div></div>'
        '<div class="k w"><div class="h"><span class="no">9</span><b>J2</b><span class="v">USB-A female</span></div><div class="t big">taruh di sini</div><div class="f">solder 4 kaki + 2 angkur <span class="cb">☐ terpasang</span></div></div>')
html=f'''<!DOCTYPE html><meta charset="utf-8"><style>
@page{{size:A4;margin:10mm}}*{{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{margin:0;width:190mm;font:10pt/1.3 "Segoe UI",Arial,sans-serif;color:#111}}
h1{{font-size:15pt;margin:0}}.s{{color:#555;font-size:9pt;margin-bottom:3mm}}
.map{{text-align:center;margin-bottom:4mm}}
.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}}
.k{{border:1.6px solid #222;border-radius:3mm;padding:2mm;height:42mm;display:flex;flex-direction:column}}
.w{{grid-column:span 2;height:44mm;background:#f2f2f2}}
.h{{display:flex;gap:2mm;align-items:center;font-size:11pt}}.v{{margin-left:auto;font-weight:700;font-size:13pt}}
.no{{background:#111;color:#fff;border-radius:50%;width:6mm;height:6mm;display:inline-flex;align-items:center;justify-content:center;font-size:10pt}}
.t{{flex:1;margin:1.5mm 4mm;border:1.2px dashed #777;border-radius:2mm;background:#fff;display:flex;align-items:center;justify-content:center;color:#bbb;font-size:8pt}}
.big{{margin:1.5mm 8mm}}.f{{font-size:8pt;line-height:1.35}}.cb{{display:block;font-weight:700;font-size:9pt}}
.n{{margin-top:3mm;border:1.5px solid #b00;background:#fff6f6;border-radius:2mm;padding:2mm 3mm;font-size:9.5pt}}
</style>
<h1>Lembar taruh komponen · iPod 5W Charge Adapter</h1>
<div class="s">PCB SMD rev 13 · tampak atas, peta diperbesar ±3× · solder urut nomor 1 → 9 · ftrsm.github.io</div>
<div class="map">{m()}</div>
<div class="g">{boxes}</div>
<div class="n"><b>Sebelum colok iPod:</b> colok adaptor ke charger 5 V, ukur <b>D+ ≈ 2.0 V</b> dan <b>D− ≈ 2.75 V</b> terhadap GND.</div>'''
open(sys.argv[1],'w',encoding='utf-8').write(html)
