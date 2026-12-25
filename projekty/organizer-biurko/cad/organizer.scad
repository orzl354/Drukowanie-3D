// Płaski organizer na biurko: iPhone 17, 2x AirPods Pro, zegarek. Wymiary w mm.
// Styl jak podkładka pod szklankę: 2,4 mm wysokości, dno 1,0 mm, niskie obramówki.
// Dzielony na dwie połówki (zegarek 260 mm > stół A1 256 mm). Cięcie idzie przez środek
// gniazda telefonu i zegarka, więc złącze leży POD nimi.
// Druk: spodem na stole, bez podpór.

czesc = "calosc";   // calosc | gora | dol | probka

// --- przedmioty [szerokość, wysokość] - podane przez Tomka ---
iphone   = [80, 160];
airpods  = [70, 60];
zegarek  = [55, 260];
luz      = 0.5;             // luz na stronę

// --- tacka ---
dno = 1.0;  wysokosc = 2.4;
rant = 2.0;                 // obramówka zewnętrzna
przegroda = 3.0;            // między gniazdami
faza = 0.4;                 // łagodne krawędzie u góry, „stopa słonia” na dole
r_zew = 10;  r_tel = 8;  r_air = 12;  r_zeg = 10;

// --- złącze: trapezowe języki o grubości dna ---
jez_szyjka = 14;  jez_glowa = 20;  jez_dl = 9;
luz_zl = 0.15;              // luz na stronę w złączu (DO TESTU na próbce)

$fn = 96;
function g(p) = [p[0] + 2*luz, p[1] + 2*luz];
gt = g(iphone);  ga = g(airpods);  gz = g(zegarek);
kol = max(gt[0], ga[0]);                                   // lewa kolumna
wys_kol = gt[1] + 2*przegroda + 2*ga[1];                   // telefon + 2x AirPods
S = rant + kol + przegroda + gz[0] + rant;                 // szerokość całości
W = 2*rant + max(wys_kol, gz[1]);                          // długość całości
// lewe dolne rogi gniazd
xa = rant + (kol - ga[0])/2;
poz_a2 = [xa, rant];
poz_a1 = [xa, rant + ga[1] + przegroda];
poz_t  = [rant + (kol - gt[0])/2, rant + 2*(ga[1] + przegroda)];
poz_z  = [S - rant - gz[0], (W - gz[1])/2];
ciecie = W/2;
jezyki = [poz_t[0] + gt[0]*0.27, poz_t[0] + gt[0]*0.73, poz_z[0] + gz[0]/2];   // środki języków w X

assert(max(S, ciecie + jez_dl) <= 246, "połówka nie mieści się na stole A1");
assert(ciecie - poz_t[1] >= r_tel + 2 && poz_t[1] + gt[1] - ciecie >= jez_dl + r_tel, "cięcie za blisko końca gniazda telefonu");
assert(ciecie - poz_z[1] >= r_zeg + 2, "cięcie za blisko końca gniazda zegarka");
assert(rant - 2*faza >= 0.8, "obramówka po fazach za cienka");

module pr(w, r) { translate([r, r]) offset(r) square([w[0] - 2*r, w[1] - 2*r]); }
module plaster(z, w, r, o) translate([0, 0, z]) linear_extrude(0.001) offset(delta = o) pr(w, r);

module plyta() hull() {
    plaster(0, [S, W], r_zew, -faza);  plaster(faza, [S, W], r_zew, 0);
    plaster(wysokosc - faza, [S, W], r_zew, 0);  plaster(wysokosc - 0.001, [S, W], r_zew, -faza);
}
module gniazdo(p, w, r) translate([p[0], p[1], 0]) {
    translate([0, 0, dno]) linear_extrude(wysokosc) pr(w, r);
    hull() { plaster(wysokosc - faza, w, r, 0); plaster(wysokosc + 0.01, w, r, faza); }
}
module calosc() difference() {
    plyta();
    gniazdo(poz_t, gt, r_tel);  gniazdo(poz_a1, ga, r_air);  gniazdo(poz_a2, ga, r_air);  gniazdo(poz_z, gz, r_zeg);
}

module jezyk(o) offset(o) offset(0.8) offset(-0.8)
    polygon([[-jez_szyjka/2, -2], [-jez_szyjka/2, 0], [-jez_glowa/2, jez_dl], [jez_glowa/2, jez_dl], [jez_szyjka/2, 0], [jez_szyjka/2, -2]]);
module dolna_strefa(o) {      // obszar dolnej połówki w rzucie (o = powiększenie języków)
    translate([-1, -1]) square([S + 2, ciecie + 1]);
    for (x = jezyki) translate([x, ciecie]) jezyk(o);
}
module dol()  intersection() { calosc(); translate([0, 0, -1]) linear_extrude(10) dolna_strefa(0); }
module gora() difference()   { calosc(); translate([0, 0, -1]) linear_extrude(10) dolna_strefa(luz_zl); }
module okno() translate([jezyki[0] - 17, ciecie - 14, -1]) cube([34, 32, 10]);

if (czesc == "calosc") calosc();
else if (czesc == "dol") dol();
else if (czesc == "gora") gora();
else if (czesc == "probka") {   // oba kawałki złącza obok siebie
    intersection() { dol(); okno(); }
    translate([40, 0, 0]) intersection() { gora(); okno(); }
}
echo(str("ORGANIZER ", S, " x ", W, " x ", wysokosc, ", cięcie y=", ciecie, ", gniazda tel ", gt, " air ", ga, " zeg ", gz));
