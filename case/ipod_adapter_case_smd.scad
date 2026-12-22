// Casing cetak 3D adaptor charge iPod Classic, VERSI SMD - casing v15 (lubang male 12.2 x 3.8), untuk PCB SMD rev 9
// v10: 6 rusuk jepit kecil di kantong PCB (3 per sisi panjang, dua dekat soket female): PCB tidak goyang walau kantong longgar.
// v9: bidang belah diberi bibir pengunci (setengah tebal dinding): atas dan bawah tidak bisa meluncur atau berputar seperti Oreo.
// (PCB 32.5 x 18 mm, kicad/ipod_charger_adapter_smd). Konektor: USB-A male THT tidur (J1) dan USB-A
// female 90 derajat (J2) dari toko "Socket USB type-A PCB Hole Connector".
//
// Sumbu: X = panjang (colokan male di kiri, soket female di kanan), 0 = tepi kiri PCB.
//        Y = lebar, 0 = garis tengah PCB. Z = tinggi, 0 = permukaan bawah PCB.
// Dua bagian dibelah di permukaan atas PCB, dikunci 2 baut M2 + mur yang lewat lubang
// PCB (H1, H2), jadi PCB terkunci ke casing ke segala arah.
// Tepi kiri dan kanan PCB rata dengan muka luar casing.
//
// Render:  openscad -D 'part="bottom"' -o case_smd_bottom.stl ipod_adapter_case_smd.scad
//          part = "assembly" | "exploded" | "joint" | "bottom" | "top" (top sudah dibalik untuk dicetak)

part = "assembly";

/* ---------------- PCB (pasti, dari KiCad) ---------------- */
pcb_l = 32.5;
pcb_w = 18.0;
pcb_t = 1.6;
hole_x = 12.5; hole_y = 7.2;       // lubang baut M2 di PCB rev 3 (H1, H2)
// rev 9: LED D1 1206 di KiCad (9.15, -1.1). Y KiCad mengarah ke bawah, jadi di sini y = +1.1.
led_x = 9.15; led_y = 1.1;
led_hole_d = 2.0;                  // lubang cahaya tembus tutup
led_pipe_d = 3.6;                  // diameter luar pipa cahaya
led_root_d = 6.0; led_root_h = 2.5;  // v7: perkuatan kerucut di pangkal pipa (diameter di atap tutup, tinggi)
led_gap = 1.5;                     // jarak ujung pipa ke permukaan PCB (LED 1206 tinggi 1.1)

/* ---------------- konektor (dari gambar toko dan footprint) ---------------- */
// J1 male: badan di atas PCB dari x = 0 sampai m_back, colokan keluar ke kiri.
plug_w   = 12.0;  plug_h = 4.5;    // colokan USB-A standar
m_body_w = 12.8;                   // badan di bagian belakang (angkur 12.70)
m_back   = 6.4;                    // ujung belakang badan male (perkiraan)
plug_out = 12.5;                   // colokan menonjol dari tepi PCB (perkiraan)
// J2 female: badan dari f_back sampai muka, flens di muka.
f_back  = 18.94;
f_w     = 13.0;  f_h = 6.4;        // badan soket (gambar toko 13.1 x 7.0, footprint 13.4)
roof_body = 7.0;                   // v13: tinggi atap tetap dihitung dari 7.0 (gambar toko), supaya casing tetap 14.6 mm dan baut M2 x 12 pas
fl_x0   = 32.41; fl_x1 = 33.04;    // flens muka soket
fl_w    = 14.6;
// bawah PCB: ujung kaki THT + timah
bottom_clear = 2.5;
male_cut = 0.8;        // v12: lubang male diturunkan 0.8 mm (hasil cetak v8: tinggi lubang 5.4 dari dasar colokan, colokan 4.4)

/* ---------------- casing ---------------- */
wall = 1.6;
clr  = 0.3;            // kelonggaran tiap sisi
screw_d = 2.4;         // lubang baut M2
head_d = 4.0; head_h = 2.3;   // v6: ceruk kepala baut lebih dalam, supaya M2 x 12 masuk penuh ke mur
screw_l = 12;          // panjang baut yang dipakai (diukur dari bawah kepala)
nut_af = 4.05; nut_h = 1.8;   // v11: 4.2 -> 4.05 (mur M2 kunci 4.0), kantong mur pas sesak
boss_r = 2.8;         // tiang di sekitar lubang, menjepit PCB dari atas dan bawah
rim = 0.9;             // dudukan PCB di tepi panjang
lap_h  = 2.0;          // v9: tinggi bibir pengunci di bidang belah
lap_in = 0.75;         // v9: tebal bibir bawah (sisi dalam dinding); bibir tutup di sisi luar
lap_g  = 0.15;         // v9: celah bibir, per sisi
rib_p  = 0.4;          // v10: rusuk jepit menonjol dari dinding kantong (kantong longgar clr = 0.3, jadi menekan 0.1 per sisi)
rib_l  = 3.0;          // v10: panjang rusuk
rib_x  = [4, 21, 28];  // v10: posisi rusuk; dua dekat soket female
male_w = 12.2; male_h = 3.8; uji_n = 1;  // v15: lubang colokan male (potongan uji nomor 1 dipilih pengguna); uji_n = titik penanda potongan uji
$fn = 48;

/* ---------------- turunan ---------------- */
z_pcb_top = pcb_t;
in_top = z_pcb_top + max(plug_h, roof_body) + clr;
in_bot = -bottom_clear;
z_bot  = in_bot - wall;
z_top  = in_top + wall;
z_split = z_pcb_top;
mw = male_w;
mh = male_h;

in_w  = pcb_w + 2 * clr;
out_w = in_w + 2 * wall;
x0 = 0;                // muka kiri casing = tepi PCB
x1 = pcb_l;            // muka kanan casing = tepi PCB (flens soket menempel di luar)
screw_x = hole_x;
screw_y = hole_y;
y_s = in_w / 2 + lap_in;   // v9: batas bibir bawah (dalam) dan bibir tutup (luar)

echo(str("Ukuran casing: ", x1 - x0, " x ", out_w, " x ", z_top - z_bot, " mm"));
echo(str("Colokan male menonjol ", plug_out, " mm dari casing (perkiraan)"));
echo(str("Baut M2 x ", screw_l, ": ujung baut ", z_top - head_h - screw_l - z_bot, " mm di dalam muka bawah casing"));
echo(str("Ulir yang masuk mur: ", (z_bot + nut_h) - (z_top - head_h - screw_l), " mm (tebal mur 1.6)"));

/* ---------------- bentuk dasar ---------------- */
module rbox(xa, xb, w, za, zb, r = 1.0) {
    translate([xa, -w / 2, za])
        hull() for (dx = [r, xb - xa - r], dy = [r, w - r])
            translate([dx, dy, 0]) cylinder(r = r, h = zb - za);
}

module shell_solid() {
    rbox(x0, x1, out_w, z_bot, z_top);
}

module cavity() {
    // ruang di atas PCB (dinding ujung kiri dan kanan tetap ada)
    translate([x0 + wall, -in_w / 2, z_split - 0.01]) cube([x1 - x0 - 2 * wall, in_w, in_top - z_split]);
    // kantong PCB (sepanjang casing, tepi PCB rata dengan muka luar)
    translate([x0 - 1, -in_w / 2, 0]) cube([x1 - x0 + 2, in_w, pcb_t + 0.01]);
    // ruang di bawah PCB, sisakan rim di tepi panjang dan dinding ujung
    translate([x0 + wall, -in_w / 2 + rim, in_bot]) cube([x1 - x0 - 2 * wall, in_w - 2 * rim, -in_bot + 0.01]);
    // lubang colokan male di dinding kiri
    translate([x0 - 1, -mw / 2, z_split - 0.01]) cube([wall + 2, mw, mh]);
    // lubang soket female di dinding kanan + ceruk flens
    translate([x1 - wall - 1, -(f_w / 2 + clr), z_split - 0.01]) cube([wall + 2, f_w + 2 * clr, f_h + clr]);
    translate([fl_x0 - clr, -(fl_w / 2 + clr), z_split - 0.01]) cube([5, fl_w + 2 * clr, f_h + 2 * clr]);
    // lubang baut, kepala baut, dan mur dipotong di case_full()
}

module inner_supports() {
    // tiang baut: bawah menyangga PCB, atas menekan PCB
    for (s = [-1, 1]) translate([screw_x, s * screw_y, 0]) {
        // tiang bawah menekan 0.05 ke PCB, tiang atas mulai 0.02 di atas bidang belah
        // (menghindari bidang berimpit yang membuat STL rusak)
        translate([0, 0, in_bot - 0.5]) cylinder(r = boss_r, h = -in_bot + 0.5 + 0.05);
        translate([0, 0, pcb_t + 0.02]) cylinder(r = boss_r - 0.2, h = in_top - pcb_t + 0.5);
        // v8: kerucut perkuatan di pangkal tiang atas, bentuknya sama dengan di pipa LED
        translate([0, 0, in_top - led_root_h])
            cylinder(r1 = boss_r - 0.2, r2 = boss_r - 0.2 + (led_root_d - led_pipe_d) / 2 * (led_root_h + 0.5) / led_root_h,
                     h = led_root_h + 0.5);
    }
    // v5: pipa cahaya dari tutup turun ke atas LED, supaya cahaya tidak menyebar ke dalam casing
    translate([led_x, led_y, pcb_t + led_gap]) cylinder(d = led_pipe_d, h = in_top - pcb_t - led_gap + 0.5);
    // v7: kerucut perkuatan, diteruskan 0.5 ke dalam atap supaya tidak ada bidang berimpit
    translate([led_x, led_y, in_top - led_root_h])
        cylinder(d1 = led_pipe_d, d2 = led_root_d + (led_root_d - led_pipe_d) * 0.5 / led_root_h, h = led_root_h + 0.5);
    // v10: rusuk jepit di kantong PCB, ujung atas diruncingkan supaya PCB mudah masuk
    for (s = [-1, 1], x = rib_x)
        hull() {
            translate([x - rib_l / 2, s > 0 ? in_w / 2 - rib_p : -in_w / 2 - 0.01, 0]) cube([rib_l, rib_p + 0.01, 0.9]);
            translate([x - rib_l / 2, s > 0 ? in_w / 2 - 0.1 : -in_w / 2 - 0.01, 0]) cube([rib_l, 0.11, pcb_t - 0.03]);
        }
    // penekan dari tutup ke atas badan male (menahan gaya colok)
    translate([wall, -m_body_w / 2, z_pcb_top + plug_h + 0.2])
        cube([m_back - wall, m_body_w, in_top - (z_pcb_top + plug_h + 0.2)]);
}

module case_full() {
    difference() {
        shell_solid();
        // ruang dalam dikurangi tiang dan penekan (tanpa union, supaya STL bersih)
        difference() { cavity(); inner_supports(); }
        for (s = [-1, 1]) translate([screw_x, s * screw_y, 0]) {
            translate([0, 0, z_bot - 1]) cylinder(d = screw_d, h = 50);
            translate([0, 0, z_top - head_h]) cylinder(d = head_d, h = head_h + 1);
            translate([0, 0, z_bot - 1]) rotate(30) cylinder(d = nut_af / cos(30), h = nut_h + 1, $fn = 6);
        }
        // v5: lubang cahaya LED tembus tutup
        translate([led_x, led_y, pcb_t + led_gap - 1]) cylinder(d = led_hole_d, h = 50);
    }
}

// v9: bibir pengunci. Dinding samping dibagi dua: setengah dalam naik dari bagian bawah ke dalam takik tutup,
// setengah luar turun dari tutup menutupi bagian bawah. Ujung bibir bawah berhenti di dinding ujung tutup (menahan geser X).
module boss_cyls(r) { for (s = [-1, 1]) translate([screw_x, s * screw_y, z_split - 1]) cylinder(r = r, h = lap_h + 3); }

module rise_box() {      // bibir dalam milik bagian bawah
    difference() {
        for (s = [-1, 1])
            translate([x0 + wall + lap_g, s > 0 ? in_w / 2 : -y_s, z_split - 0.01])
                cube([x1 - x0 - 2 * wall - 2 * lap_g, lap_in, lap_h + 0.01]);
        boss_cyls(boss_r - 0.2 + lap_g);
    }
}

module notch_box() {     // takik di tutup untuk bibir bawah
    difference() {
        for (s = [-1, 1])
            translate([x0 + wall, s > 0 ? in_w / 2 - 0.01 : -(y_s + lap_g), z_split - 0.01])
                cube([x1 - x0 - 2 * wall, lap_in + lap_g + 0.01, lap_h + lap_g + 0.01]);
        boss_cyls(boss_r - 0.2);
    }
}

module drop_box() {      // bibir luar milik tutup
    for (s = [-1, 1])
        translate([x0 - 1, s > 0 ? y_s + lap_g : -(out_w / 2 + 1), z_split - lap_h])
            cube([x1 - x0 + 2, out_w / 2 + 1 - (y_s + lap_g), lap_h + 0.01]);
}

module cut_box() {       // bagian bawah dipotong di sisi luar, tempat bibir tutup
    for (s = [-1, 1])
        translate([x0 - 1, s > 0 ? y_s : -(out_w / 2 + 1), z_split - lap_h - lap_g])
            cube([x1 - x0 + 2, out_w / 2 + 1 - y_s, lap_h + lap_g + 0.01]);
}

module half(lower) {
    if (lower) {
        difference() {
            intersection() { case_full(); translate([-50, -50, z_bot - 1]) cube([150, 100, z_split - z_bot + 1]); }
            cut_box();
        }
        intersection() { case_full(); rise_box(); }
    } else {
        difference() {
            intersection() { case_full(); translate([-50, -50, z_split]) cube([150, 100, z_top - z_split + 1]); }
            notch_box();
        }
        intersection() { case_full(); drop_box(); }
    }
}

/* ---------------- isi (hanya untuk pratinjau) ---------------- */
module contents() {
    color("#1f5c3a") translate([0, -pcb_w / 2, 0]) cube([pcb_l, pcb_w, pcb_t]);
    // lubang baut PCB
    color("#111") for (s = [-1, 1]) translate([hole_x, s * hole_y, -0.1]) cylinder(d = 2.2, h = pcb_t + 0.2);
    // komponen SMD
    // (y dibalik dari KiCad: y di sini = -y KiCad)
    color("#222") for (p = [[9.6, -3.6, 3.2, 1.6], [14.8, 2.5, 1.6, 3.2], [14.8, -2.5, 1.6, 3.2],
                            [17.2, 2.5, 1.6, 3.2], [17.2, -2.5, 1.6, 3.2], [9.15, -1.25, 3.2, 1.6]])
        translate([p[0] - p[2] / 2, p[1] - p[3] / 2, pcb_t]) cube([p[2], p[3], 0.6]);
    color("#5be35b") translate([led_x - 1.6, led_y - 0.8, pcb_t]) cube([3.2, 1.6, 1.1]);
    // male
    color("#bfc5cc") {
        translate([-plug_out, -plug_w / 2, z_pcb_top]) cube([plug_out + 0.05, plug_w, plug_h]);
        translate([0, -m_body_w / 2, z_pcb_top]) cube([m_back, m_body_w, plug_h]);
    }
    // female
    color("#bfc5cc") difference() {
        union() {
            translate([f_back, -f_w / 2, z_pcb_top]) cube([fl_x0 - f_back, f_w, f_h]);
            translate([fl_x0, -fl_w / 2, z_pcb_top]) cube([fl_x1 - fl_x0, fl_w, f_h]);
        }
        translate([fl_x1 - 10, -6, z_pcb_top + 1]) cube([11, 12, 5]);
    }
}

if (part == "joint") {   // potongan melintang di bibir pengunci (X = 24, jauh dari tiang baut), dilihat dari ujung
    color("#4a6fa5") intersection() { half(true); translate([24, -50, -50]) cube([1, 100, 100]); }
    color("#e0a030") intersection() { half(false); translate([24, -50, -50]) cube([1, 100, 100]); }
}
else if (part == "clash_halves") intersection() { half(true); half(false); }
else if (part == "clash_bottom") intersection() { half(true); contents(); }
else if (part == "clash_top") intersection() { half(false); contents(); }
else if (part == "bottom") half(true);
else if (part == "top_view") half(false);
else if (part == "uji_male") translate([0, 0, z_top]) rotate([180, 0, 0]) difference() {   // ujung male tutup saja, untuk uji pas
    intersection() { half(false); translate([-1, -50, -10]) cube([5, 100, 40]); }
    for (i = [0 : uji_n - 1]) translate([2, (i - (uji_n - 1) / 2) * 2.5, z_top - 0.6]) cylinder(d = 1.4, h = 2);
}
else if (part == "top") translate([0, 0, z_top]) rotate([180, 0, 0]) half(false);
else if (part == "exploded") {
    color("#4a6fa5") half(true);
    contents();
    translate([0, 0, 12]) color("#4a6fa5", 0.85) half(false);
}
else {
    color("#4a6fa5") half(true);
    contents();
    color("#4a6fa5", 0.35) half(false);
}
