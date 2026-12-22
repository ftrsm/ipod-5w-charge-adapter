# QC record cards (English), 6 per A4. Usage: python buat_kartu_qc.py out.html  (then print to PDF with Edge)
import sys
def sec(t): return f'<tr class="s"><td colspan="4">{t}</td></tr>'
def row(n, item, spec, meas=False):
    m = '<span class="m">V</span>' if meas else ''
    return f'<tr><td class="n">{n:02d}</td><td>{item}<em>{spec}</em></td><td class="v">{m}</td><td class="k"><i></i></td></tr>'
rows = (sec('Assembly')
 + row(1,'Solder joints','no bridges or cold joints') + row(2,'Components','values and LED polarity')
 + row(3,'USB connectors','aligned and firm')
 + sec('Electrical, before device connection')
 + row(4,'VBUS to GND','no short') + row(5,'Supply voltage','4.75 &ndash; 5.25 V',True)
 + row(6,'D+ voltage','1.90 &ndash; 2.10 V',True) + row(7,'D&minus; voltage','2.60 &ndash; 2.90 V',True) + row(8,'Power LED','lit')
 + sec('Final')
 + row(9,'Enclosure','closed, screws tight') + row(10,'Charging test','iPod Classic charges'))
card = ('<div class="c">'
 '<header><div><b>iPod 5W Charge Adapter</b><small>USB-A &middot; Hardware rev 13</small></div><div class="t">QUALITY<br>CONTROL</div></header>'
 '<div class="id"><label>Serial No.<u></u></label><label>Date<u></u></label></div>'
 '<table><tr class="h"><th>#</th><th>Inspection item</th><th>Measured</th><th>OK</th></tr>' + rows + '</table>'
 '<footer><div class="res"><span><i></i>PASS</span><span><i></i>FAIL</span></div><label>Inspected by<u></u></label></footer>'
 '<div class="web">ftrsm.github.io</div></div>')
html = f'''<!DOCTYPE html><meta charset="utf-8"><style>
@page{{size:A4;margin:0}}*{{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{width:210mm;height:296mm;font:7.8pt/1.15 "Segoe UI",Arial,sans-serif;color:#141414;padding:8mm 7mm}}
.g{{display:grid;grid-template-columns:98mm 98mm;grid-auto-rows:93mm}}
.c{{border:.6px dashed #aaa;padding:3.5mm 4.5mm 2mm;display:flex;flex-direction:column}}
header{{display:flex;justify-content:space-between;align-items:center;border-bottom:1.8px solid #111;padding-bottom:1.3mm}}
header b{{display:block;font-size:11pt;letter-spacing:.1px}}header small{{display:block;color:#666;font-size:7pt}}
.t{{font-size:7pt;font-weight:700;letter-spacing:1.6px;text-align:right;line-height:1.25}}
.id{{display:flex;gap:4mm;margin:1.8mm 0 1.4mm}}label{{flex:1;display:flex;align-items:flex-end;gap:1.5mm;font-size:7pt;color:#555;text-transform:uppercase;letter-spacing:.5px}}
u{{flex:1;height:3.2mm;border-bottom:.7px solid #444;text-decoration:none}}
table{{width:100%;border-collapse:collapse}}
th{{font-size:6.3pt;text-transform:uppercase;letter-spacing:.6px;text-align:left;color:#666;border-bottom:.7px solid #111;padding:0 1mm .5mm}}
th:nth-child(3),th:nth-child(4){{text-align:center}}
td{{height:4.55mm;border-bottom:.5px solid #ddd;padding:0 1mm;vertical-align:middle}}
.n{{width:6mm;color:#888;font-size:6.8pt}}.v{{width:17mm;border-left:.5px solid #ddd;text-align:right}}.k{{width:8mm;border-left:.5px solid #ddd;text-align:center}}
em{{font-style:normal;color:#777;font-size:6.8pt;margin-left:1.5mm}}
tr.s td{{height:4mm;font-size:6.3pt;font-weight:700;text-transform:uppercase;letter-spacing:.8px;background:#f0f0f0;border-bottom:0}}
.m{{color:#999;font-size:6.8pt}}
i{{display:inline-block;width:3mm;height:3mm;border:.8px solid #111;vertical-align:-.5mm}}
footer{{margin-top:auto;display:flex;align-items:flex-end;gap:5mm}}
.res{{display:flex;gap:3.5mm;font-weight:700;font-size:8.5pt;letter-spacing:.8px}}.res i{{margin-right:1.2mm;width:3.6mm;height:3.6mm}}
.web{{text-align:right;color:#888;font-size:6.5pt;margin-top:1mm}}
</style><div class="g">{card*6}</div>'''
open(sys.argv[1], 'w', encoding='utf-8').write(html)
