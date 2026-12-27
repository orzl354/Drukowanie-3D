// ============================================================================
//  MODULOWY SYSTEM SCIENNY NA AUTA 1:64  -  w1 (testowa)
//  Baza przykrecana do sciany + nasuwane na nia polki. Wszystko na siatce 44 mm.
//
//  Material: PLA / PLA Matte     Jednostki: mm     Bez podpor, kazda czesc 1 kolor
//
//  Eksport:
//    openscad -D 'czesc="polka"' --export-format binstl -o ../stl/polka.stl system.scad
//    openscad -D 'czesc="baza"' -D kolumny=2 -D rzedy=4 ... -o ../stl/baza_2x4.stl system.scad
// ============================================================================

// "zlozenie" | "montaz" | "probka" | "kolizje"
// "baza" | "lacznik" | "polka" | "polka_przod" | "tabliczka"
czesc = "zlozenie";

kolumny = 2;            // baza: ile gniazd w poziomie (polka zajmuje 2)
rzedy   = 4;            // baza: ile polek w pionie
napis   = "MY GARAGE";  // tabliczka

$fa = 4;  $fs = 0.4;

// ---------------------------------------------------------------------------
//  STANDARD ZLACZA v1  -  po pierwszej sprzedazy TEGO NIE ZMIENIAMY,
//  inaczej nowe polki nie wejda na bazy, ktore ludzie maja juz na scianie
// ---------------------------------------------------------------------------
M        = 44;    // siatka w obu osiach
zl_szyja = 10;    // szerokosc klina przy polce
zl_d     = 3.8;   // glebokosc klina
zl_kat   = 35;    // skos od pionu (zwis w bazie, drukuje sie bez podpor)
zl_h     = 12;    // na jakiej wysokosci klin siedzi w prowadnicy
zl_y0    = 9;     // dno prowadnicy nad dolna krawedzia modulu

// Luz NA STRONE. Do ustalenia probka, zmieniac tylko w bazie (patrz README)
luz_wsuw  = 0.20;
luz_lacz  = 0.12;

// ---------------------------------------------------------------------------
//  AUTO (Hot Wheels: wiekszosc miesci sie w tych wymiarach - zmierz swoje)
// ---------------------------------------------------------------------------
auto_dl = 80;  auto_szer = 35;  auto_wys = 28;

// ---------------------------------------------------------------------------
//  BAZA
// ---------------------------------------------------------------------------
baza_gr  = 6.4;   // grubosc szyn
szyna    = 24;    // szerokosc szyny
belka_h  = 12;    // poprzeczka laczaca szyny
belka_gr = 4;
wkret_d  = 4.4;   // wkret 4 mm z lbem stozkowym
wkret_l  = 8.6;
lacz_dl  = 10;  lacz_szer = 6;  lacz_talia = 3;  lacz_gr = 2.6;
lacz_dno = 1.2;   // ile bazy zostaje pod lacznikiem

// ---------------------------------------------------------------------------
//  POLKI
// ---------------------------------------------------------------------------
szpara   = 1;     // przerwa miedzy sasiednimi polkami
pol_gr   = 2.4;   // dno i plecy
pol_ple  = 16;    // wysokosc plecow
rant_gr  = 1.6;
rant_h   = 2.6;   // rant, zeby auto nie zjechalo

// ---------------------------------------------------------------------------
//  WYNIKOWE + PILNOWANIE ZALOZEN
// ---------------------------------------------------------------------------
zl_dol   = zl_szyja + 2*zl_d*tan(zl_kat);      // najszersze miejsce klina
kiesz_w  = zl_dol + 1.2;                       // okno, przez ktore klin wchodzi
kiesz_y1 = zl_y0 + 2*zl_h + 1.5;               // gora okna
skok     = zl_h + 0.8;                         // o ile polka opada przy nasuwaniu
pol_w    = 2*M - szpara;
pol_d    = auto_szer + 2 + pol_gr + rant_gr;
przod_w  = M - szpara;
przod_d  = auto_dl + 2 + pol_gr + rant_gr;

assert(pol_w - 2*rant_gr >= auto_dl + 1, "auto za dlugie na polke");
assert(przod_w - 2*rant_gr >= auto_szer + 1, "auto za szerokie na polke przodem");
assert(pol_gr + auto_wys + skok < M, "nie zdejmiesz polki z autem bez ruszania tej wyzej");
assert(kiesz_y1 + 2 < M - lacz_dl/2, "okno wchodzi w gniazdo lacznika");
assert(zl_y0 - lacz_dl/2 >= 2, "prowadnica wchodzi w gniazdo lacznika");
assert(baza_gr - zl_d - luz_wsuw >= 1.6, "za cienkie dno prowadnicy");
assert((szyna - kiesz_w)/2 >= 2.4, "za cienkie boki szyny");
assert(lacz_dno + lacz_gr <= belka_gr, "lacznik wystaje z poprzeczki");

// ===========================================================================
//  ZLACZE
// ===========================================================================
// Przekroj klina: y=0 lico bazy, +y w glab sciany
module klin2d() polygon([[-zl_szyja/2, 0], [zl_szyja/2, 0], [zl_dol/2, zl_d], [-zl_dol/2, zl_d]]);

// Klin polki: stoi na stole razem z polka, wiec wychodzi dokladnie i bez podpor
module klin() {
    hull() {        // faza na dole: naprowadza i chowa "slonia stope"
        linear_extrude(0.01) offset(delta = -0.6) klin2d();
        translate([0, 0, 0.6]) linear_extrude(zl_h - 0.6) klin2d();
    }
    translate([-zl_szyja/2 + 0.6, -1, 0]) cube([zl_szyja - 1.2, 2, zl_h]);
}

// Wybranie w bazie: na dole prowadnica, nad nia okno do wlozenia klina
module gniazdo() {
    translate([0, zl_y0, baza_gr]) rotate([-90, 0, 0]) linear_extrude(zl_h + 1) {
        offset(delta = luz_wsuw) klin2d();
        translate([-zl_szyja/2 - luz_wsuw, -1]) square([zl_szyja + 2*luz_wsuw, 1.5]);
    }
    translate([-kiesz_w/2, zl_y0 + zl_h, baza_gr - zl_d - luz_wsuw])
        cube([kiesz_w, kiesz_y1 - zl_y0 - zl_h, zl_d + 1]);
}

module motylek2d() polygon([[-lacz_dl/2, -lacz_szer/2], [0, -lacz_talia/2], [lacz_dl/2, -lacz_szer/2],
                            [lacz_dl/2, lacz_szer/2], [0, lacz_talia/2], [-lacz_dl/2, lacz_szer/2]]);
module gniazdo_lacznika(kat) translate([0, 0, lacz_dno]) rotate(kat)
    linear_extrude(baza_gr) offset(delta = luz_lacz) motylek2d();

// ===========================================================================
//  CZESCI  (baza: XY = sciana, Z = od sciany; polki: Z w gore, przod w -Y)
// ===========================================================================
module baza(kol = kolumny, rz = rzedy) {
    difference() {
        union() {
            for (k = [0 : kol-1]) translate([M*k + M/2 - szyna/2, 0, 0]) cube([szyna, M*rz, baza_gr]);
            for (r = [0 : rz-1]) translate([0, M*r, 0]) cube([M*kol, belka_h, belka_gr]);
        }
        for (k = [0 : kol-1], r = [0 : rz-1]) translate([M*k + M/2, M*r, 0]) gniazdo();
        // laczniki miedzy bazami
        for (k = [0 : kol-1], y = [0, M*rz]) translate([M*k + M/2, y, 0]) gniazdo_lacznika(90);
        for (r = [0 : rz-1], x = [0, M*kol]) translate([x, M*r + belka_h/2, 0]) gniazdo_lacznika(0);
        // wkrety: pod poziomem polek, wiec da sie je dokrecic z zalozonymi polkami
        if (kol > 1) for (k = [1 : kol-1], r = (rz > 1 ? [0, rz-1] : [0]))
            translate([M*k, M*r + belka_h/2, 0]) {
                translate([0, 0, -1]) cylinder(d = wkret_d, h = 10);
                translate([0, 0, belka_gr - (wkret_l - wkret_d)/2])
                    cylinder(d1 = wkret_d, d2 = wkret_l + 2, h = (wkret_l + 2 - wkret_d)/2);
            }
    }
}

module lacznik() linear_extrude(lacz_gr) motylek2d();

// dno z zaokraglonym przodem
module obrys(w, d, r) hull() {
    translate([-w/2, -r]) square([w, r]);
    for (s = [-1, 1]) translate([s*(w/2 - r), -d + r]) circle(r);
}

module polka_ogolna(w, d, kliny) {
    linear_extrude(pol_gr) obrys(w, d, 5);
    linear_extrude(pol_gr + rant_h) difference() {
        obrys(w, d, 5);
        offset(delta = -rant_gr) obrys(w, d, 5);
    }
    // plecy z zaokraglonymi gornymi rogami
    rotate([90, 0, 0]) linear_extrude(pol_gr) hull() {
        translate([-w/2, 0]) square([w, 4]);
        for (s = [-1, 1]) translate([s*(w/2 - 5), pol_ple - 5]) circle(5);
    }
    for (x = kliny) translate([x, 0, 0]) klin();
}

module polka()       polka_ogolna(pol_w, pol_d, [-M/2, M/2]);   // auto bokiem
module polka_przod() polka_ogolna(przod_w, przod_d, [0]);       // auto przodem do widza

module tabliczka() {
    difference() {
        rotate([90, 0, 0]) linear_extrude(3) hull() {
            translate([-pol_w/2, 0]) square([pol_w, 4]);
            for (s = [-1, 1]) translate([s*(pol_w/2 - 4), 20 - 4]) circle(4);
        }
        translate([0, -2.2, 10]) rotate([90, 0, 0]) linear_extrude(2)
            text(napis, size = 9, font = "Liberation Sans:style=Bold", halign = "center", valign = "center");
    }
    for (x = [-M/2, M/2]) translate([x, 0, 0]) klin();
}

// ===========================================================================
//  PROBKA PASOWAN - drukuj NAJPIERW
// ===========================================================================
module probka() {
    intersection() {                         // jeden modul bazy, przyciety do szyny
        baza(1, 1);
        translate([M/2 - szyna/2, 0, 0]) cube([szyna, M, 20]);
    }
    translate([60, 0, 0]) intersection() {   // plecy z jednym klinem
        polka_przod();
        translate([-15, -14, 0]) cube([30, 30, 30]);
    }
}

// ===========================================================================
//  WIDOKI
// ===========================================================================
// czesc nasuwana -> pozycja na bazie; dy = uniesiona, dz = odsunieta od sciany
module na_bazie(kol, rz, dy = 0, dz = 0)
    translate([M*kol, M*rz + zl_y0 + dy, baza_gr + dz]) rotate([-90, 0, 0]) children();

module auto(c) {     // pogladowe, nie do druku
    color(c) { translate([-36, -14, 3]) cube([72, 28, 9]);
               hull() { translate([-22, -12, 11]) cube([40, 24, 1]); translate([-14, -10, 20]) cube([24, 20, 1]); } }
    color("#1a1a1a") for (x = [-22, 22], y = [-14, 14]) translate([x, y, 5.5]) rotate([90, 0, 0]) cylinder(d = 11, h = 4, center = true);
}
module z_autem(c) { children(); translate([0, -pol_d/2 - 0.4, pol_gr]) auto(c); }
module z_autem_przod(c) { children(); translate([0, -przod_d/2 - 0.4, pol_gr]) rotate(-90) auto(c); }

BAZ = "#2b2d31"; POL = "#e9e7e1"; AKC = "#e8590c";
module zlozenie() rotate([90, 0, 0]) {
    for (x = [0, 2*M]) translate([x, 0, 0]) color(BAZ) baza(2, 4);
    kol = ["#c4142b", "#2457b3", "#f0b400", "#1f7a74", "#8d9198"];
    for (r = [0 : 2]) na_bazie(1, r) z_autem(kol[r]) color(POL) polka();
    na_bazie(3, 0) z_autem(kol[3]) color(POL) polka();
    na_bazie(2.5, 1) z_autem_przod(kol[4]) color(POL) polka_przod();
    na_bazie(3.5, 1) z_autem_przod(kol[0]) color(POL) polka_przod();
    na_bazie(3, 2) z_autem(kol[1]) color(POL) polka();
    na_bazie(1, 3) color(AKC) tabliczka();
}
module montaz() rotate([90, 0, 0]) {
    color(BAZ) baza(2, 2);
    na_bazie(1, 0) color(POL) polka();
    na_bazie(1, 1, skok, 22) color(AKC) polka();
}

// Przeciecie bazy z polka. tryb_dy / tryb_dz przesuwaja polke wzgledem pozycji koncowej
tryb_dy = 0;  tryb_dz = 0;  tryb = "polka";
module kolizje() intersection() {
    baza(2, 2);
    na_bazie(tryb == "polka_przod" ? 0.5 : 1, 0, tryb_dy, tryb_dz)
        if (tryb == "polka") polka(); else if (tryb == "polka_przod") polka_przod(); else tabliczka();
}

if (czesc == "zlozenie")    zlozenie();
if (czesc == "montaz")      montaz();
if (czesc == "probka")      probka();
if (czesc == "kolizje")     kolizje();
if (czesc == "baza")        baza();
if (czesc == "lacznik")     lacznik();
if (czesc == "polka")       polka();
if (czesc == "polka_przod") polka_przod();
if (czesc == "tabliczka")   tabliczka();
