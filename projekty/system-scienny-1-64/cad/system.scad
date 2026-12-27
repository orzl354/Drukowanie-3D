// ============================================================================
//  MODULOWY SYSTEM SCIENNY NA AUTA 1:64  -  w2: SZYNA
//  Pozioma szyna na scianie + zawieszane na niej polki, przesuwane w bok.
//
//  Material: PLA / PLA Matte     Jednostki: mm     Bez podpor, kazda czesc 1 kolor
//  Uklad: x wzdluz sciany, y od sciany do widza (sciana = 0), z w gore
//
//  Eksport:
//    openscad -D 'czesc="polka"' --export-format binstl -o ../stl/polka.stl system.scad
//    openscad -D 'czesc="szyna"' -D szyna_dl=176 ... -o ../stl/szyna_176.stl system.scad
// ============================================================================

// "zlozenie" | "montaz" | "przekroj" | "probka" | "kolizje"
// "szyna" | "lacznik" | "polka" | "polka_przod" | "tabliczka"
czesc = "zlozenie";

szyna_dl = 176;         // dlugosc odcinka: 88 albo 176 (wielokrotnosc 44)
napis    = "MY GARAGE"; // tabliczka

$fa = 4;  $fs = 0.4;

// ---------------------------------------------------------------------------
//  STANDARD ZLACZA v2  -  po pierwszej sprzedazy TEGO NIE ZMIENIAMY
// ---------------------------------------------------------------------------
sz_h  = 14;     // wysokosc szyny
sz_gr = 5;      // ile szyna odstaje od sciany
hak   = 4;      // skos 45 st. za gorna krawedzia szyny, za niego lapie polka
skok  = 4.5;    // o ile trzeba uniesc polke, zeby ja zdjac

luz_wsuw = 0.20;   // NA STRONE, do ustalenia probka
luz_lacz = 0.12;

// ---------------------------------------------------------------------------
//  AUTO (zmierz swoje najwieksze)
// ---------------------------------------------------------------------------
auto_dl = 80;  auto_szer = 35;  auto_wys = 28;

// ---------------------------------------------------------------------------
//  RESZTA WYMIAROW
// ---------------------------------------------------------------------------
otwor_co = 44;                    // rozstaw otworow w szynie
wkret_d  = 4.4;  wkret_l = 8.6;   // wkret 4 mm z lbem stozkowym
lacz_dl  = 14;  lacz_szer = 7;  lacz_talia = 3.5;  lacz_gr = 2.4;

pol_gr  = 2.4;    // dno i plecy
stopka  = 4;      // dolna listwa oparta o sciane
daszek  = 3.6;    // material nad szyna
rant_gr = 1.6;  rant_h = 2.6;

// ---------------------------------------------------------------------------
//  WYNIKOWE + PILNOWANIE ZALOZEN
// ---------------------------------------------------------------------------
z_szyny = stopka + skok + 0.7;                 // spod szyny wzgledem spodu polki
pol_h   = z_szyny + sz_h + luz_wsuw + daszek;  // wysokosc plecow
y_kan   = sz_gr + luz_wsuw;                    // glebokosc kanalu
y_dno   = y_kan + pol_gr;                      // lico plecow od strony auta
pol_w   = 87;  pol_d   = y_dno + auto_szer + 2 + rant_gr;
przod_w = 43;  przod_d = y_dno + auto_dl + 2 + rant_gr;
odstep_min = ceil(pol_gr + auto_wys + skok + 1);   // min. odstep szyn w pionie

assert(pol_w - 2*rant_gr >= auto_dl + 1, "auto za dlugie na polke");
assert(przod_w - 2*rant_gr >= auto_szer + 1, "auto za szerokie na polke przodem");
assert(skok >= hak + 0.3, "hak nie minie krawedzi szyny");
assert(sz_h - hak >= wkret_l, "leb wkreta wychodzi na skos szyny");
assert(sz_gr - lacz_gr >= 1.6, "za cienko pod lacznikiem");
assert(sz_gr - hak >= 0.8, "za ostra gorna krawedz szyny");

// ===========================================================================
//  ZLACZE
// ===========================================================================
// przekroj szyny (y, z): przod wyzszy niz tyl, wiec za krawedzia jest miejsce na hak
module szyna2d() polygon([[0, 0], [sz_gr - 0.6, 0], [sz_gr, 0.6], [sz_gr, sz_h], [hak, sz_h], [0, sz_h - hak]]);

// kanal w plecach polki: szyna z luzem + miejsce pod nia na uniesienie
module kanal2d() {
    translate([0, z_szyny]) offset(delta = luz_wsuw) szyna2d();
    translate([-1, stopka]) square([1 + y_kan, z_szyny - stopka + sz_h - hak]);
}

// przekroj (y, z) wyciagniety w x, wysrodkowany
module wzdluz(w) rotate([90, 0, 90]) translate([0, 0, -w/2]) linear_extrude(w) children();

module plecy(w, gr) wzdluz(w) difference() {
    square([y_kan + gr, pol_h]);
    kanal2d();
    translate([y_kan + gr, pol_h]) rotate(45) square(1.6, center = true);  // faza gornej krawedzi
}

// ===========================================================================
//  CZESCI
// ===========================================================================
module motylek2d() polygon([[-lacz_dl/2, -lacz_szer/2], [0, -lacz_talia/2], [lacz_dl/2, -lacz_szer/2],
                            [lacz_dl/2, lacz_szer/2], [0, lacz_talia/2], [-lacz_dl/2, lacz_szer/2]]);
module lacznik() linear_extrude(lacz_gr - 0.2) motylek2d();     // 0.2 plycej niz gniazdo

module szyna(L = szyna_dl) difference() {
    translate([L/2, 0, 0]) wzdluz(L) szyna2d();
    for (x = [otwor_co/2 : otwor_co : L]) translate([x, 0, (sz_h - hak)/2 + 1]) rotate([-90, 0, 0]) {
        translate([0, 0, -1]) cylinder(d = wkret_d, h = sz_gr + 2);
        translate([0, 0, sz_gr - 0.4 - (wkret_l - wkret_d)/2])
            cylinder(d1 = wkret_d, d2 = wkret_l, h = (wkret_l - wkret_d)/2);
        translate([0, 0, sz_gr - 0.41]) cylinder(d = wkret_l, h = 1);
    }
    for (x = [0, L]) translate([x, sz_gr - lacz_gr, sz_h/2]) rotate([-90, 0, 0])
        linear_extrude(lacz_gr + 1) offset(delta = luz_lacz) motylek2d();
}

// obrys dna; przednie rogi sciete pod 45 st., zeby drukowaly sie bez podpor
module obrys(w, d) polygon([[-w/2, y_kan], [w/2, y_kan], [w/2, d - 5], [w/2 - 5, d], [-w/2 + 5, d], [-w/2, d - 5]]);

module polka_ogolna(w, d) {
    plecy(w, pol_gr);
    linear_extrude(pol_gr) obrys(w, d);
    intersection() {
        linear_extrude(pol_gr + rant_h) obrys(w, d);
        union() {
            linear_extrude(pol_gr + rant_h) difference() {      // rant dookola
                obrys(w, d);
                offset(delta = -rant_gr) union() { obrys(w, d); translate([-w/2, 0]) square([w, d/2]); }
            }
            // skos za przednim rantem: przy druku na plecach rant bylby zwisem
            wzdluz(w) polygon([[d - 0.1, pol_gr - 0.1], [d - 0.1, pol_gr + rant_h], [d - rant_gr, pol_gr + rant_h],
                               [d - rant_gr - rant_h, pol_gr], [d - rant_gr - rant_h, pol_gr - 0.1]]);
        }
    }
}
module polka()       polka_ogolna(pol_w, pol_d);       // auto bokiem
module polka_przod() polka_ogolna(przod_w, przod_d);   // auto przodem do widza

module tabliczka() {
    plecy(pol_w, 2);
    translate([0, y_kan + 1.99, pol_h/2]) rotate([90, 0, 180]) linear_extrude(0.81)
        text(napis, size = 9, font = "Liberation Sans:style=Bold", halign = "center", valign = "center");
}

// ===========================================================================
//  ORIENTACJA DRUKU: wszystko plecami (strona od sciany) do stolu
// ===========================================================================
module na_plecy() rotate([90, 0, 0]) children();

module probka() {
    na_plecy() intersection() { szyna(88); cube([44, 20, 20]); }
    translate([66, 0, 0]) na_plecy() intersection() {
        polka_przod();
        translate([-15, 0, 0]) cube([30, 20, 50]);
    }
}

// ===========================================================================
//  WIDOKI
// ===========================================================================
module na_szynie(x, z, dz = 0, dy = 0) translate([x, dy, z - z_szyny + dz]) children();

module auto(c) {
    color(c) { translate([-36, -14, 3]) cube([72, 28, 9]);
               hull() { translate([-22, -12, 11]) cube([40, 24, 1]); translate([-14, -10, 20]) cube([24, 20, 1]); } }
    color("#1a1a1a") for (x = [-22, 22], y = [-14, 14]) translate([x, y, 5.5]) rotate([90, 0, 0]) cylinder(d = 11, h = 4, center = true);
}
module bokiem(c)   { color(POL) polka();       translate([0, y_dno + 18, pol_gr]) auto(c); }
module przodem(c)  { color(POL) polka_przod(); translate([0, y_dno + 41, pol_gr]) rotate(90) auto(c); }

CZARNY = "#2b2d31"; POL = "#e9e7e1"; AKC = "#e8590c";
module zlozenie() {
    for (z = [0, 50, 100], x = [0, 176]) color(CZARNY) translate([x, 0, z]) szyna(176);
    na_szynie(300, 100) color(AKC) tabliczka();
    na_szynie(200, 100) bokiem("#2457b3");   na_szynie(60, 100) bokiem("#f0b400");
    na_szynie(306, 50) bokiem("#c4142b");    na_szynie(214, 50) bokiem("#8d9198");
    na_szynie(120, 50) bokiem("#1f7a74");
    na_szynie(290, 0) przodem("#f0b400");    na_szynie(240, 0) przodem("#c4142b");
    na_szynie(190, 0) przodem("#2457b3");    na_szynie(80, 0) bokiem("#c4142b");
}
module montaz() {
    color(CZARNY) szyna(176);
    na_szynie(128, 0) color(POL) polka();
    na_szynie(38, 0, skok + 6, 14) color(AKC) polka_przod();
}
module przekroj() {      // jak hak siedzi za szyna
    module plaster() intersection() { children(); translate([20, -1, -50]) cube([4, 100, 100]); }
    color(CZARNY) plaster() szyna(88);
    color(AKC) plaster() na_szynie(30, 0) polka();
}

tryb = "polka";  tryb_dz = 0;  tryb_dy = 0;
module kolizje() intersection() {
    szyna(176);
    na_szynie(88, 0, tryb_dz, tryb_dy)
        if (tryb == "polka") polka(); else if (tryb == "polka_przod") polka_przod(); else tabliczka();
}

if (czesc == "zlozenie")    zlozenie();
if (czesc == "montaz")      montaz();
if (czesc == "przekroj")    przekroj();
if (czesc == "probka")      probka();
if (czesc == "kolizje")     kolizje();
if (czesc == "szyna")       na_plecy() szyna();
if (czesc == "lacznik")     lacznik();
if (czesc == "polka")       na_plecy() polka();
if (czesc == "polka_przod") na_plecy() polka_przod();
if (czesc == "tabliczka")   na_plecy() tabliczka();
if (czesc == "wymiary")     echo(pol_h = pol_h, pol_d = pol_d, przod_d = przod_d, odstep_min = odstep_min);
