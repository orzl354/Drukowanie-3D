// ============================================================================
//  STOJAK NA ZAPALNICZKI ZIPPO - schodkowy, modulowy
//  Wersja glowna (szkic Tomka 2026-12-18): 3 moduly obok siebie, 18 zapalniczek
//    modul lewy   : schodki 3-2-1 (przod-srodek-tyl)
//    modul srodek : schodki 1-2-3
//    modul prawy  : schodki 3-2-1
//  Gniazda w rzedach 1 i 2 wypadaja miedzy gniazdami rzedu 3 ("na mijanke"),
//  wiec tylne zapalniczki nie chowaja sie za przednimi.
//  Wersja 9 szt. (3-3-3, jeden modul) zostaje jako "modul9".
//
//  Kazdy modul = 3 plyty drukowane osobno i zlozone na kolki:
//    podstawa (najglebsza)  ->  srodek  ->  gora (najplytsza)
//  Moduly lacza sie bokiem przez kolki w podstawach.
//
//  Material: PLA / PLA Matte (ewentualnie PLA Wood)       Jednostki: mm
//
//  Eksport pojedynczej czesci:
//    openscad -D 'czesc="podstawa_lewa"' -o ../stl/podstawa_lewa.stl stojak.scad
// ============================================================================

// PODGLADY 18 szt.:  "stojak18" (z atrapami) | "pusty18" | "rozstrzel18" | "gora18" (widok z gory)
// KONCOWE 18 szt.:   "modul_lewy" | "modul_srodkowy" | "modul_prawy" (kazdy jednym wydrukiem) + "kolek" (x4)
// PLYTY 18 szt.:     "podstawa_lewa" | "podstawa_srodkowa" | "podstawa_prawa"
//                    "srodek_2" (x3) | "gora_1_emblemat" (x2) | "gora_3" (x1) | "kolek" (x16)
// WERSJA 9 szt.:     "modul9" | "modul" | "rozstrzel" | "podstawa" | "srodek" | "gora"
// TESTY:             "test" | "test_gniazdo" | "test_gniazdo_emblemat"
czesc = "stojak18";

$fa = 2;
$fs = 0.4;

// ---------------------------------------------------------------------------
//  ZAPALNICZKA - pomiar Tomka (2026-12-15), dokladnosc ~1 mm
//  (nominalnie Zippo classic: 38.1 x 12.7 x 57.2)
// ---------------------------------------------------------------------------
zippo_szer = 39.0;   // szerokosc (front)
zippo_grub = 13.0;   // grubosc razem z zawiasem
zippo_wys  = 57.0;   // wysokosc zamknietej
zippo_r    = 3.0;    // promien zaokraglenia naroznikow obudowy (widok z gory)

// ---------------------------------------------------------------------------
//  TOLERANCJE  (wartosci startowe - DO WERYFIKACJI czescia "test")
// ---------------------------------------------------------------------------
// Stojak jest na prezent i nie znam wszystkich zapalniczek z kolekcji (emblematy,
// Armor, wypukle grawery), wiec luz jest wiekszy niz przy "pasowaniu luznym".
// Wiekszy w Y, bo emblemat na froncie pogrubia zapalniczke, a nie poszerza.
// Koszt: zapalniczka moze sie odrobine pochylic (1.4 mm na 18 mm glebokosci ~ 4 st.).
luz_x = 1.0;         // laczny luz szerokosci gniazda (0.5 na strone)
luz_y = 1.4;         // laczny luz grubosci gniazda (0.7 na strone)
luz_kolka   = 0.2;   // otwor na kolek = kolek_d + luz_kolka (ciasno, ewentualnie klej)

// ---------------------------------------------------------------------------
//  GNIAZDA NA ZAPALNICZKI Z WYPUKLYM WZOREM (2 szt. w kolekcji)
//  Wzor zaczyna sie 2 mm nad spodem zapalniczki. Gniazdo jest schodkowe:
//   - dolne 2 mm: zwykly wymiar gniazda -> trzyma spod zapalniczki w miejscu,
//   - wyzej: poszerzone na wzor -> zapalniczka wchodzi na pelna glebokosc.
//  Dzieki temu stoi tak samo stabilnie jak w zwyklym gniezdzie.
//  Takie gniazda sa na najwyzszych schodkach modulow lewego i prawego (gora_1, 2 szt.).
// ---------------------------------------------------------------------------
emblemat_grub    = 16.0;  // !! DO ZMIERZENIA: grubosc zapalniczki RAZEM ze wzorem (przod + tyl)
emblemat_szer    = 39.0;  // !! DO ZMIERZENIA: szerokosc w miejscu wzoru (jesli wzor nie wychodzi na boki = zippo_szer)
emblemat_od_dolu = 2.0;   // od tej wysokosci (od spodu zapalniczki) zaczyna sie wzor
luz_emblemat     = 0.6;   // laczny luz na wzor; mniejszy niz luz_y, bo spod trzyma dolny stopien

// ---------------------------------------------------------------------------
//  UKLAD STOJAKA
// ---------------------------------------------------------------------------
kolumny    = 3;      // gniazd w rzedzie jednego modulu
podzialka  = 52;     // rozstaw gniazd w osi X -> szerokosc modulu = kolumny*podzialka
glebokosc  = 32;     // glebokosc jednego schodka (os Y)
plyta_h    = 15;     // grubosc plyty = wysokosc schodka (2026-12-19: 25 -> 15, ok. 30% mniej filamentu;
                     // dzieki gniazdom na mijanke tylne rzedy dalej widac)
// Gniazda POCHYLONE do tylu (szkic Tomka 2026-12-18): zapalniczka stoi na dnie
// prostopadlym do swojej osi i opiera sie plecami o tylna scianke, a z przodu trzyma
// ja niska warga. Widac prawie cala zapalniczke.
// 2026-12-19, po probce 15 st.: "trzyma, ale latwo mogla by wypasc" -> mniejszy kat
// i wyzsze oparcie. Przy 10 st. srodek ciezkosci jest 4.9 mm za srodkiem spodu (przy 15 st.
// bylo 7.2, czyli za tylna krawedzia spodu). Zapalniczka dalej zsuwa sie po pochylym dnie
// do oparcia, ale dociska slabiej - dlatego oparcie wystaje ponad plyte.
kat_pochylenia = 10;  // [st.] pochylenie zapalniczki do tylu; 0 = gniazda pionowe
gniazdo_gl = 6;      // wysokosc przedniej wargi = ile zapalniczki chowa sie z przodu
scianka_przod = 4;   // minimalna scianka przed gniazdem (od przedniej krawedzi schodka)
// OPARCIE: przedluzenie tylnej scianki gniazda ponad gorna powierzchnie plyty.
// Wezsze od zapalniczki (39 mm), wiec z przodu chowa sie za nia.
oparcie_h    = 12;   // ile oparcie wystaje ponad plyte (mierzone pionowo)
oparcie_szer = 30;   // szerokosc oparcia
oparcie_gr   = 4;    // grubosc oparcia (prostopadle do jego powierzchni) - ok. 10 perymetrow
faza_gniazda = 1.0;  // rozszerzenie wejscia gniazda - latwiej wlozyc, ladniej wyglada
lejek_cofniecie = 0.05;  // techniczne: odsuniecie dolu lejka fazy od scian kieszeni (szczelna siatka STL)

promien    = 2.0;    // zaokraglenie pionowych krawedzi plyt
faza       = 0.8;    // faza gornej i dolnej krawedzi plyt (dolna = kompensacja "stopy sloniowej")

// ---------------------------------------------------------------------------
//  KOLKI  (standardowy kolek meblowy 6x30 albo drukowany)
// ---------------------------------------------------------------------------
kolek_d   = 6;
kolek_l   = 20;   // przy plytach 15 mm (otwor 11 mm z kazdej strony); meblowy 6x30 trzeba przyciac
otwor_gl  = kolek_l / 2 + 1;   // +1 mm zapasu, zeby kolek nie oparl sie o dno

// ---------------------------------------------------------------------------
//  WARTOSCI WYLICZANE - nie ruszaj
// ---------------------------------------------------------------------------
szer       = kolumny * podzialka;
gn_x       = zippo_szer + luz_x;   // wymiar gniazda X
gn_y       = zippo_grub + luz_y;   // wymiar gniazda Y
otw_d      = kolek_d + luz_kolka;
gn_emb_x   = max(gn_x, emblemat_szer + luz_emblemat);   // gniazdo na wzor, nigdy wezsze niz zwykle
gn_emb_y   = max(gn_y, emblemat_grub + luz_emblemat);

// Geometria pochylonego gniazda (wspolrzedne wzgledem przodu i gory schodka)
gn_max_y   = max(gn_y, gn_emb_y);                    // najszersze gniazdo - wedlug niego ustawienie
gn_y0      = scianka_przod + gn_max_y / 2 * cos(kat_pochylenia);   // srodek dna od przodu schodka
gn_z0      = -(gniazdo_gl + gn_y / 2 * sin(kat_pochylenia));       // srodek dna ponizej gory plyty
gn_gl_max  = gniazdo_gl + gn_y * sin(kat_pochylenia);  // najglebszy punkt (tylny dolny rog)
// tylna krawedz otworu na gornej powierzchni (wzgledem przodu schodka)
function tyl_otworu(gw) = gn_y0 + gw / 2 * cos(kat_pochylenia)
    + tan(kat_pochylenia) * (gniazdo_gl + (gn_y + gw) / 2 * sin(kat_pochylenia));
// Plecy zapalniczki (dosunietej do oparcia) na wysokosci gornej krawedzi NASTEPNEGO schodka:
// tam ewentualnie dotknelaby jego przedniej sciany
function plecy_y(zp) = gn_y0 + gn_y / 2 * cos(kat_pochylenia) + zp * sin(kat_pochylenia);
// y sciany kieszeni (y' = yp w ukladzie zapalniczki) na wysokosci z (wzgledem gory plyty)
function sciana_y(yp, z) = gn_y0 + yp * cos(kat_pochylenia)
    + (z - gn_z0 + yp * sin(kat_pochylenia)) / cos(kat_pochylenia) * sin(kat_pochylenia);
// tylna sciana oparcia u gory (najdalej do tylu)
function oparcie_tyl(gw) = sciana_y(gw / 2 + oparcie_gr, oparcie_h);
zp_kolizji = min(zippo_wys, (plyta_h - gn_z0 + gn_y / 2 * sin(kat_pochylenia)) / cos(kat_pochylenia));
eps        = 0.01;

// Pozycje kolkow (wspolrzedne Y liczone od przodu calego modulu)
y_tyl      = 2.5 * glebokosc;            // srodek najwyzszego schodka
// podstawa <-> srodek: pod srodkami skrajnych kolumn, w strefie bez gniazd
kolki_ps   = [for (i = [0, kolumny - 1]) [(i + 0.5) * podzialka, y_tyl]];
// w modulach 3-2-1 tylne rogi plyty sredniej sa sciete, wiec kolki podstawa-srodek ida do przodu
kolki_ps_pir = [[20, glebokosc + 10], [szer - 20, glebokosc + 10]];
function kps(u) = is_undef(u) ? kolki_ps : (u[2] < u[1] ? kolki_ps_pir : kolki_ps);
// srodek <-> gora: miedzy kolumnami, w osi gniazd gornego schodka
kolki_sg   = [for (i = [1 : kolumny - 1]) [i * podzialka, y_tyl]];
// modul <-> modul: poziomo w boku podstawy, za gniazdami pierwszego schodka
kolki_bok  = [1.5 * glebokosc, 2.5 * glebokosc];

// Liczba gniazd na schodkach [przod, srodek, tyl]
uklad_A = [3, 2, 1];    // modul lewy i prawy
uklad_B = [1, 2, 3];    // modul srodkowy: ODWROCONA piramida 1-2-3 (2026-12-19, prosba Tomka)
// do 2026-12-19 modul srodkowy byl odwrocony: [1, 2, 3]

// PIRAMIDA (szkic Tomka 2026-12-19): plyty zwezaja sie ku gorze - kazda tylko tak szeroka,
// jak trzeba pod jej rzad gniazd + boki na kolki. Mniej filamentu, z przodu wyglada jak trojkat.
piramida      = true;
bok_piramidy  = 16;     // ile plyty zostaje z boku skrajnego gniazda (zmiesci kolek obok gniazda)
function szer_plyty(n) = piramida ? min(szer, (n - 1) * podzialka + max(gn_x, gn_emb_x) + 2 * bok_piramidy) : szer;
function x0_plyty(n)   = (szer - szer_plyty(n)) / 2;
// Szerokosc plyty s w module o ukladzie u: plyta nigdy nie jest wezsza od tej, ktora na niej lezy.
// Piramida 3-2-1 -> 156 / 124 / 72; odwrocona 1-2-3 -> 156 / 156 / 156 (gorna z 3 gniazdami ma pelna
// szerokosc, wiec srednia pod nia tez, inaczej gorna wisialaby w powietrzu).
// 2026-12-19: dwa najnizsze pietra zawsze pelnej szerokosci (srednia plyta "ladnie zakrywa" podstawe),
// zweza sie tylko najwyzsza plyta.
pelna_srednia = true;

// KSZTALT PLYTY SREDNIEJ (szkic Tomka 2026-12-19): sciete rogi, plynnie zaokraglone.
//  - modul 3-2-1: sciete TYLNE rogi, od przedniego boku plyty do przedniego rogu plyty gornej
//    (z gory wyglada jak schodek piramidy),
//  - modul 1-2-3: sciete PRZEDNIE rogi (plyta gorna jest szeroka i potrzebuje podparcia z tylu).
sc_bok_przod = 8;     // 3-2-1: ile bocznej krawedzi zostaje z przodu, zanim zaczyna sie skos
sc_margines  = 10;    // 3-2-1: o ile plyta srednia wystaje z boku poza plyte gorna
sc_przod_x   = 28;    // 1-2-3: sciecie przedniego rogu - szerokosc
sc_przod_y   = 28;    // 1-2-3: sciecie przedniego rogu - glebokosc (<= glebokosc: gorna plyta podparta)
sc_r         = 8;     // promien zaokraglenia rogow (wypuklych i wkleslych)
// obrys plyty sredniej (2D, wspolrzedne plyty: x 0..szer, y 0..2*glebokosc)
function ksztalt_sredniej_pkt(u) =
    let(L = 2 * glebokosc, W = szer)
    (u[2] < u[1]) ?
        let(xa = x0_mod(u, 2) - sc_margines, xb = W - xa)
        [[0, 0], [W, 0], [W, sc_bok_przod], [xb, glebokosc], [xb, L], [xa, L], [xa, glebokosc], [0, sc_bok_przod]]
    : (u[0] < u[1]) ?
        [[sc_przod_x, 0], [W - sc_przod_x, 0], [W, sc_przod_y], [W, L], [0, L], [0, sc_przod_y]]
    : [[0, 0], [W, 0], [W, L], [0, L]];
function szer_mod(u, s) = (pelna_srednia && s <= 1) ? szer : max([for (k = [s : 2]) szer_plyty(u[k])]);
function x0_mod(u, s)   = (szer - szer_mod(u, s)) / 2;
uklad_9 = [3, 3, 3];    // dawna wersja na 9 szt.

// Srodek gniazda nr i w rzedzie o n gniazdach: rzad zawsze wycentrowany na module.
// n=3 -> 26/78/130, n=2 -> 52/104 (dokladnie miedzy gniazdami rzedu 3), n=1 -> 78
function gniazdo_x(i, n) = szer / 2 + (i - (n - 1) / 2) * podzialka;

// Kolek srodek-gora siedzi w osi gniazd gornego schodka, wiec nie moze trafic w gniazdo
function kolizja_sg(n) = max([for (k = kolki_sg, i = [0 : n - 1])
    abs(k[0] - gniazdo_x(i, n)) < gn_x / 2 + faza_gniazda + otw_d / 2 + 1 ? 1 : 0]) == 1;
for (u = [uklad_A, uklad_B, uklad_9])
    assert(!kolizja_sg(u[2]), str("Kolek srodek-gora trafia w gniazdo gornego schodka: ", u));
// piramida: kolki (z zapasem na scianke 2 mm) musza byc w obrysie wezszej plyty, na ktorej siedza
function w_plycie(x, u, s) = x - otw_d / 2 - 2 >= x0_mod(u, s) && x + otw_d / 2 + 2 <= x0_mod(u, s) + szer_mod(u, s);
for (u = [uklad_A, uklad_B, uklad_9]) {
    for (k = kps(u)) assert(w_plycie(k[0], u, 1), str("Kolek podstawa-srodek wychodzi poza plyte srodkowa: ", u));
    for (k = kolki_sg) assert(w_plycie(k[0], u, 2), str("Kolek srodek-gora wychodzi poza plyte gorna: ", u));
}

assert(gn_x + 2 * 1.2 <= podzialka, "Za mala podzialka - scianka miedzy gniazdami < 1.2 mm");
assert(gn_gl_max + 1.2 * 3 <= plyta_h, "Za glebokie gniazdo - za cienkie dno plyty");
assert(tyl_otworu(gn_max_y) + faza_gniazda + 2 <= glebokosc, "Gniazdo nie miesci sie w glebokosci schodka");
assert(oparcie_tyl(gn_max_y) + 1 <= glebokosc,
       str("Oparcie nie miesci sie na schodku: tyl na y=", oparcie_tyl(gn_max_y)));
assert(plecy_y(zp_kolizji) + 1 <= glebokosc,
       str("Pochylona zapalniczka uderza w nastepny schodek: plecy na y=", plecy_y(zp_kolizji)));
assert(szer <= 250 && 3 * glebokosc <= 250, "Plyta nie miesci sie na stole A1");

// ===========================================================================
//  ELEMENTY POMOCNICZE
// ===========================================================================

// prostokat z zaokraglonymi naroznikami, lewy przedni rog w (0,0)
module zaokr_prost(x, y, r) {
    translate([r, r]) offset(r = r) square([x - 2 * r, y - 2 * r]);
}

// plyta: zaokraglone pionowe krawedzie + faza gora i dol
module plyta(x, y, h) {
    hull() {
        translate([faza, faza, 0])
            linear_extrude(eps) zaokr_prost(x - 2 * faza, y - 2 * faza, max(promien - faza, 0.1));
        translate([0, 0, faza])
            linear_extrude(h - 2 * faza) zaokr_prost(x, y, promien);
        translate([faza, faza, h - eps])
            linear_extrude(eps) zaokr_prost(x - 2 * faza, y - 2 * faza, max(promien - faza, 0.1));
    }
}

// Kieszen w ukladzie zapalniczki: os Z wzdluz zapalniczki, poczatek w srodku spodu.
// emb = true -> schodkowa: dolne emblemat_od_dolu mm zwykly wymiar, wyzej szerzej na wzor.
module kieszen(emb = false) {
    L = 3 * plyta_h;    // wystarczajaco dlugo, zeby wyjsc ponad plyte
    translate([-gn_x / 2, -gn_y / 2, 0])
        linear_extrude(emb ? emblemat_od_dolu + eps : L) zaokr_prost(gn_x, gn_y, zippo_r);
    if (emb)
        translate([-gn_emb_x / 2, -gn_emb_y / 2, emblemat_od_dolu])
            linear_extrude(L) zaokr_prost(gn_emb_x, gn_emb_y, zippo_r);
}

// Kieszen ustawiona w plycie: (cx, cy) = srodek dna w rzucie, h = gora plyty
module kieszen_w_plycie(cx, cy, h, emb = false) {
    translate([cx, cy, h + gn_z0]) rotate([-kat_pochylenia, 0, 0]) kieszen(emb);
}

// Gniazdo = pochylona kieszen + faza na wejsciu (lejek: obrys otworu poszerzony o faze)
module gniazdo(cx, cy, h, emb = false) {
    kieszen_w_plycie(cx, cy, h, emb);
    // faza na wejsciu, ale nie w miejscu oparcia (tam sciana przechodzi gladko w oparcie)
    difference() {
    hull() {
        // dol lejka: przekroj kieszeni na glebokosci fazy, cofniety o 0.02 mm do srodka,
        // zeby sciany lejka nie pokrywaly sie ze scianami kieszeni (szczelna siatka)
        translate([0, 0, h - faza_gniazda]) linear_extrude(eps)
            offset(delta = -lejek_cofniecie) projection(cut = true)
                translate([0, 0, -(h - faza_gniazda)]) kieszen_w_plycie(cx, cy, h, emb);
        // gora lejka: obrys otworu poszerzony o faze, wyciagniety 1 mm PONAD blat - zeby lejek
        // nie mial sciany w plaszczyznie blatu (wspolna plaszczyzna = zdublowane sciany w STL)
        translate([0, 0, h]) linear_extrude(1)
            offset(r = faza_gniazda) projection(cut = true)
                translate([0, 0, -h]) kieszen_w_plycie(cx, cy, h, emb);
    }
    oparcie(cx, cy, h, emb, zapas = 0.01);
    }
}

// Oparcie za gniazdem: plyta w ukladzie zapalniczki tuz za tylna sciana kieszeni,
// przycieta poziomo na wysokosci oparcia. Dokleja sie je do plyty PRZED wycieciem gniazda,
// z zakladem 0.3 mm w strone kieszeni - kieszen sama je przycina, wiec sciana gniazda
// i oparcie tworza jedna plaszczyzne, a siatka jest szczelna (bez stykajacych sie scian).
module oparcie(cx, cy, h, emb = false, zapas = 0) {
    gw = emb ? gn_emb_y : gn_y;
    intersection() {
        translate([cx, cy, h + gn_z0]) rotate([-kat_pochylenia, 0, 0])
            translate([-oparcie_szer / 2 - zapas, gw / 2 - 0.3, 0])
                cube([oparcie_szer + 2 * zapas, oparcie_gr + 0.3 + zapas, 3 * plyta_h]);
        translate([cx - 100, cy - 100, h - faza_gniazda - eps]) cube([200, 200, oparcie_h + faza_gniazda + eps]);
    }
}

module rzad_oparc(s, y0, h, n = kolumny, emb = false) {
    for (i = [0 : n - 1])
        oparcie(gniazdo_x(i, n), s * glebokosc + gn_y0 - y0, h, emb);
}

// rzad gniazd na schodku o numerze s (0 = przod), plyta zaczyna sie na y0
module rzad_gniazd(s, y0, h, n = kolumny, emb = false) {
    for (i = [0 : n - 1])
        gniazdo(gniazdo_x(i, n), s * glebokosc + gn_y0 - y0, h, emb);
}

// pionowy otwor na kolek; od_gory = true -> wierci sie od gornej powierzchni
module otwor_pion(p, y0, h, od_gory) {
    translate([p[0], p[1] - y0, od_gory ? h - otwor_gl : -eps])
        cylinder(d = otw_d, h = otwor_gl + eps);
    // mala faza na wejsciu otworu - kolek latwiej trafia, brzeg sie nie wywija
    translate([p[0], p[1] - y0, od_gory ? h - 0.6 : -eps])
        cylinder(d1 = od_gory ? otw_d : otw_d + 1.2, d2 = od_gory ? otw_d + 1.2 : otw_d, h = 0.6 + eps);
}

// poziomy otwor w ksztalcie lzy (teardrop): os wzdluz X, czubek do gory.
// Okragly poziomy otwor ma u gory zwis ~90 st. i drukuje sie poszarpany;
// czubek 45 st. drukuje sie bez podpor.
module otwor_lza(d, l) {
    // rotate([90,0,90]): os X szkicu -> Y, os Y szkicu -> Z (gora), wyciagniecie -> X
    rotate([90, 0, 90]) linear_extrude(l)
        hull() {
            circle(d = d);
            translate([0, d / 2 * sqrt(2)]) square(0.01, center = true);  // czubek lzy
        }
}

// ===========================================================================
//  CZESCI
// ===========================================================================

// PODSTAWA: 3 schodki glebokosci, gniazda tylko na pierwszym (n sztuk).
// otw_l / otw_p - poziome otwory na kolki laczace z modulem po lewej / prawej
module podstawa(n = 3, otw_l = false, otw_p = false, kolki = true, u = undef) {
    y0 = 0;
    difference() {
        union() { plyta(szer, 3 * glebokosc, plyta_h); rzad_oparc(0, y0, plyta_h, n); }
        rzad_gniazd(0, y0, plyta_h, n);
        if (kolki) for (p = kps(u)) otwor_pion(p, y0, plyta_h, true);
        for (y = kolki_bok) {
            if (otw_p) translate([szer - otwor_gl, y, plyta_h / 2]) otwor_lza(otw_d, otwor_gl + eps);
            if (otw_l) translate([-eps, y, plyta_h / 2]) otwor_lza(otw_d, otwor_gl + eps);
        }
    }
}

// SRODEK: 2 schodki glebokosci, lezy na tylnej czesci podstawy
// plyta o dowolnym obrysie 2D (dzieci), z fazami gora/dol jak plyta().
// Faza jest schodkowa, z plasterkow o wysokosci warstwy (0.2 mm) - drukarka i tak drukuje
// faze jako takie schodki. (Wersja z minkowski() dawala zdegenerowane trojkaty w STL.)
faza_krok = 0.2;
module plyta_ksztalt(h) {
    n = round(faza / faza_krok);
    union() {
        translate([0, 0, faza]) linear_extrude(h - 2 * faza) children();
        for (k = [0 : n - 1]) {
            d = faza - k * faza_krok;                 // ile cofnac obrys na tej wysokosci
            translate([0, 0, k * faza_krok]) linear_extrude(faza_krok + eps) offset(delta = -d) children();
            translate([0, 0, h - (k + 1) * faza_krok - eps]) linear_extrude(faza_krok + eps) offset(delta = -d) children();
        }
    }
}

module ksztalt_sredniej(u) {
    offset(r = sc_r) offset(r = -2 * sc_r) offset(r = sc_r) polygon(ksztalt_sredniej_pkt(u));
    // 1-2-3: tylna polowa pod szeroka plyta gorna ma zwykle rogi R2 jak plyta gorna,
    // inaczej zaokraglenie R8 zostawiloby rogi plyty gornej bez podparcia
    if (u[0] < u[1] && u[2] >= u[1])
        translate([0, glebokosc]) zaokr_prost(szer, glebokosc, promien);
}

module srodek(n = 3, kolki = true, w = undef, u = undef) {
    w_ = is_undef(w) ? szer_plyty(n) : w;    // szerokosc plyty (domyslnie wg liczby gniazd)
    y0 = glebokosc;
    difference() {
        union() {
            if (!is_undef(u) && pelna_srednia) plyta_ksztalt(plyta_h) ksztalt_sredniej(u);
            else translate([(szer - w_) / 2, 0, 0]) plyta(w_, 2 * glebokosc, plyta_h);
            rzad_oparc(1, y0, plyta_h, n);
        }
        rzad_gniazd(1, y0, plyta_h, n);
        if (kolki) for (p = kps(u)) otwor_pion(p, y0, plyta_h, false);
        if (kolki) for (p = kolki_sg) otwor_pion(p, y0, plyta_h, true);
    }
}

// GORA: 1 schodek, lezy na tylnej czesci srodka
module gora(n = 3, emb = false, kolki = true, w = undef) {
    w_ = is_undef(w) ? szer_plyty(n) : w;
    y0 = 2 * glebokosc;
    difference() {
        union() { translate([(szer - w_) / 2, 0, 0]) plyta(w_, glebokosc, plyta_h); rzad_oparc(2, y0, plyta_h, n, emb); }
        rzad_gniazd(2, y0, plyta_h, n, emb);
        if (kolki) for (p = kolki_sg) otwor_pion(p, y0, plyta_h, false);
    }
}

// MODUL LITY: caly modul jako JEDEN wydruk (wersja koncowa, 2026-12-19).
// To te same trzy plyty, zlaczone bez kolkow pionowych. Fazy na stykach plyt zostaja
// i robia rowki "jak warstwy deski". Kolor schodka zmienia sie przez zmiane filamentu
// na wysokosci 25 i 50 mm - tylko 2 zmiany na caly modul, a nie na kazdej warstwie.
module modul_lity(uklad, otw_l = false, otw_p = false, emb_gora = false) {
    union() {
        podstawa(uklad[0], otw_l, otw_p, kolki = false, u = uklad);
        translate([0, glebokosc, plyta_h]) srodek(uklad[1], kolki = false, w = szer_mod(uklad, 1), u = uklad);
        translate([0, 2 * glebokosc, 2 * plyta_h]) gora(uklad[2], emb_gora, kolki = false, w = szer_mod(uklad, 2));
    }
}

// KOLEK drukowany (alternatywa dla drewnianego 6x30). Drukowac pionowo.
// Fazy na koncach: latwiej wchodzi, a pierwsza warstwa nie robi "stopy".
module kolek() {
    f = 0.6;
    cylinder(d1 = kolek_d - 2 * f, d2 = kolek_d, h = f);
    translate([0, 0, f]) cylinder(d = kolek_d, h = kolek_l - 2 * f);
    translate([0, 0, kolek_l - f]) cylinder(d1 = kolek_d, d2 = kolek_d - 2 * f, h = f);
}

// TEST: maly wydruk do sprawdzenia luzu gniazda i kolka zanim pojda setki gramow.
// Jedno gniazdo, jeden otwor pionowy, jeden poziomy (lza).
module test() {
    h = max(gn_gl_max + 4, otwor_gl + 4);
    x = gn_x + 2 * 8 + 14;
    y = max(tyl_otworu(gn_max_y) + faza_gniazda, oparcie_tyl(gn_max_y)) + 4;
    difference() {
        union() { plyta(x, y, h); oparcie(8 + gn_x / 2, gn_y0, h); }
        gniazdo(8 + gn_x / 2, gn_y0, h);
        translate([x - 7, y / 2, h - otwor_gl]) cylinder(d = otw_d, h = otwor_gl + 1);
        translate([x - otwor_gl, y / 2, h / 2 - 3]) otwor_lza(otw_d, otwor_gl + 1);
    }
}

// TEST GNIAZDA: samo gniazdo w cienkich sciankach, najszybszy sposob, zeby sprawdzic
// pasowanie zapalniczki. Glebokosc taka jak w stojaku, wiec widac tez, jak bardzo sie pochyla.
// Na przedniej sciance wytloczony wymiar gniazda, zeby po kilku probach nie pomylic wydrukow.
test_scianka = 3.0;     // 3 mm = ok. 7 perymetrow przy dyszy 0.4, sztywne i bez wypelnienia
test_dno     = 2.0;
module test_gniazdo(emb = false) {
    x = (emb ? gn_emb_x : gn_x) + 2 * test_scianka;
    y = max(tyl_otworu(gn_max_y) + faza_gniazda, oparcie_tyl(gn_max_y)) + test_scianka;
    h = gn_gl_max + test_dno + 1;
    napis = emb ? str("E", gn_emb_y, " ", kat_pochylenia, "st") : str(gn_x, "x", gn_y, " ", kat_pochylenia, "st");
    difference() {
        union() { plyta(x, y, h); oparcie(x / 2, gn_y0, h, emb); }
        gniazdo(x / 2, gn_y0, h, emb);
        // napis wglebiony 0.6 mm w przednia scianke (pionowa sciana drukuje tekst czysto)
        translate([x / 2, 0.6, h / 2]) rotate([90, 0, 0])
            linear_extrude(1) text(napis, size = 3.2, halign = "center", valign = "center",
                                   font = "Liberation Sans:style=Bold");
    }
}

// ATRAPA zapalniczki do podgladu
module atrapa() {
    color("silver")
        translate([-zippo_szer / 2, -zippo_grub / 2, 0])
            linear_extrude(zippo_wys) zaokr_prost(zippo_szer, zippo_grub, zippo_r);
}

// Jeden modul. kolory = [podstawa, srodek, gora]
module modul(uklad = uklad_9, otw_l = false, otw_p = false, rozsun = 0, z_atrapami = true,
             kolory = ["BurlyWood", "Peru", "Sienna"], emb_gora = false) {
    color(kolory[0]) podstawa(uklad[0], otw_l, otw_p, u = uklad);
    color(kolory[1]) translate([0, glebokosc, plyta_h + rozsun]) srodek(uklad[1], w = szer_mod(uklad, 1), u = uklad);
    color(kolory[2]) translate([0, 2 * glebokosc, 2 * (plyta_h + rozsun)]) gora(uklad[2], emb_gora, w = szer_mod(uklad, 2));
    if (z_atrapami)
        for (s = [0 : 2], i = [0 : uklad[s] - 1])
            // zapalniczka dosunieta plecami do oparcia (luz zostaje z przodu)
            translate([gniazdo_x(i, uklad[s]), s * glebokosc + gn_y0,
                       (s + 1) * plyta_h + s * rozsun + gn_z0])
                rotate([-kat_pochylenia, 0, 0]) translate([0, (gn_y - zippo_grub) / 2, 0])
                    atrapa();
    if (rozsun > 0) {
        color("Ivory") for (p = kps(uklad))
            translate([p[0], p[1], plyta_h + rozsun / 2 - kolek_l / 2]) kolek();
        color("Ivory") for (p = kolki_sg)
            translate([p[0], p[1], 2 * plyta_h + 1.5 * rozsun - kolek_l / 2]) kolek();
    }
}

// Caly stojak na 18 szt.: lewy (A) + srodkowy (B) + prawy (A)
module stojak18(odstep = 0, rozsun = 0, z_atrapami = true) {
    modul(uklad_A, false, true, rozsun, z_atrapami, emb_gora = true);
    translate([szer + odstep, 0, 0]) modul(uklad_B, true, true, rozsun, z_atrapami);
    translate([2 * (szer + odstep), 0, 0]) modul(uklad_A, true, false, rozsun, z_atrapami, emb_gora = true);
    if (odstep > 0)     // kolki boczne miedzy podstawami
        color("Ivory") for (j = [1, 2], y = kolki_bok)
            translate([j * (szer + odstep) - odstep / 2 - kolek_l / 2, y, plyta_h / 2])
                rotate([0, 90, 0]) kolek();
}

// ===========================================================================
//  WYBOR CZESCI
// ===========================================================================
if (czesc == "stojak18")             stojak18();
else if (czesc == "pusty18")         stojak18(z_atrapami = false);
else if (czesc == "rozstrzel18")     stojak18(odstep = 45, rozsun = 45, z_atrapami = false);
else if (czesc == "gora18")          stojak18();
else if (czesc == "podstawa_lewa")     podstawa(uklad_A[0], otw_l = false, otw_p = true, u = uklad_A);
else if (czesc == "podstawa_srodkowa") podstawa(uklad_B[0], otw_l = true,  otw_p = true, u = uklad_B);
else if (czesc == "podstawa_prawa")    podstawa(uklad_A[0], otw_l = true,  otw_p = false, u = uklad_A);
else if (czesc == "srodek_2")          srodek(2, w = szer_mod(uklad_A, 1), u = uklad_A);   // moduly lewy i prawy (tylne rogi sciete)
else if (czesc == "srodek_2_srodkowy") srodek(2, w = szer_mod(uklad_B, 1), u = uklad_B);   // modul srodkowy (przednie rogi sciete)
// wersja koncowa: 3 moduly, kazdy jednym wydrukiem
else if (czesc == "modul_lewy")      modul_lity(uklad_A, false, true, emb_gora = true);
else if (czesc == "modul_srodkowy")  modul_lity(uklad_B, true, true);
else if (czesc == "modul_prawy")     modul_lity(uklad_A, true, false, emb_gora = true);
else if (czesc == "gora_1")          gora(1);
else if (czesc == "gora_1_emblemat") gora(1, emb = true);   // 2 szt.: moduly lewy i prawy
else if (czesc == "gora_3")          gora(3);
// wersja 9 szt.
else if (czesc == "modul9")          modul(uklad_9);
else if (czesc == "modul")           modul(uklad_9, z_atrapami = false);   // widok izometryczny na rysunku
else if (czesc == "rozstrzel")       modul(uklad_9, rozsun = 45, z_atrapami = false);
else if (czesc == "podstawa")        podstawa(3);
else if (czesc == "srodek")          srodek(3);
else if (czesc == "gora")            gora(3);
// wspolne
else if (czesc == "kolek")           kolek();
else if (czesc == "test")            test();
else if (czesc == "test_gniazdo")    test_gniazdo();
else if (czesc == "test_gniazdo_emblemat") test_gniazdo(emb = true);
