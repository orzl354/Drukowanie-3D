// ============================================================================
//  STOJAK NA ZAPALNICZKI ZIPPO - schodkowy, modulowy
//  Wersja glowna: 1 modul = 3 schodki x 3 gniazda = 9 zapalniczek
//  (opcjonalnie 2 moduly obok siebie = 18 szt., podstawy L + P)
//
//  Kazdy modul = 3 plyty drukowane osobno i zlozone na kolki:
//    podstawa (najglebsza)  ->  srodek  ->  gora (najplytsza)
//  Moduly lacza sie bokiem przez kolki w podstawach (lewa + prawa).
//
//  Material: PLA / PLA Matte (ewentualnie PLA Wood)       Jednostki: mm
//
//  Eksport pojedynczej czesci:
//    openscad -D 'czesc="podstawa_L"' -o ../stl/podstawa_L.stl stojak.scad
// ============================================================================

// "zlozenie"   - podglad calosci z atrapami zapalniczek
// "rozstrzel"  - jeden modul rozsuniety w pionie (widac kolki i otwory)
// "rozstrzel_calosc" - oba moduly rozsuniete, z kolkami bocznymi
// "pusty"      - zlozony stojak bez zapalniczek
// "modul9"     - stojak na 9 szt. z atrapami
// "podstawa" (9 szt.) | "podstawa_L" | "podstawa_P" | "srodek" | "gora" | "kolek" | "test" | "test_gniazdo"
czesc = "zlozenie";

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
//  UKLAD STOJAKA
// ---------------------------------------------------------------------------
kolumny    = 3;      // gniazd w rzedzie jednego modulu
podzialka  = 52;     // rozstaw gniazd w osi X -> szerokosc modulu = kolumny*podzialka
glebokosc  = 32;     // glebokosc jednego schodka (os Y)
plyta_h    = 25;     // grubosc plyty = wysokosc schodka
gniazdo_gl = 18;     // jak gleboko zapalniczka siedzi w gniezdzie
faza_gniazda = 1.0;  // rozszerzenie wejscia gniazda - latwiej wlozyc, ladniej wyglada

promien    = 2.0;    // zaokraglenie pionowych krawedzi plyt
faza       = 0.8;    // faza gornej i dolnej krawedzi plyt (dolna = kompensacja "stopy sloniowej")

// ---------------------------------------------------------------------------
//  KOLKI  (standardowy kolek meblowy 6x30 albo drukowany)
// ---------------------------------------------------------------------------
kolek_d   = 6;
kolek_l   = 30;
otwor_gl  = kolek_l / 2 + 1;   // +1 mm zapasu, zeby kolek nie oparl sie o dno

// ---------------------------------------------------------------------------
//  WARTOSCI WYLICZANE - nie ruszaj
// ---------------------------------------------------------------------------
szer       = kolumny * podzialka;
gn_x       = zippo_szer + luz_x;   // wymiar gniazda X
gn_y       = zippo_grub + luz_y;   // wymiar gniazda Y
otw_d      = kolek_d + luz_kolka;
eps        = 0.01;

// Pozycje kolkow (wspolrzedne Y liczone od przodu calego modulu)
y_tyl      = 2.5 * glebokosc;            // srodek najwyzszego schodka
// podstawa <-> srodek: pod srodkami skrajnych kolumn, w strefie bez gniazd
kolki_ps   = [for (i = [0, kolumny - 1]) [(i + 0.5) * podzialka, y_tyl]];
// srodek <-> gora: miedzy kolumnami, w osi gniazd gornego schodka
kolki_sg   = [for (i = [1 : kolumny - 1]) [i * podzialka, y_tyl]];
// modul <-> modul: poziomo w boku podstawy, za gniazdami pierwszego schodka
kolki_bok  = [1.5 * glebokosc, 2.5 * glebokosc];

assert(gn_x + 2 * 1.2 <= podzialka, "Za mala podzialka - scianka miedzy gniazdami < 1.2 mm");
assert(gniazdo_gl + 1.2 * 3 <= plyta_h, "Za glebokie gniazdo - za cienkie dno plyty");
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

// gniazdo na zapalniczke; srodek w (cx, cy), gora na wysokosci h
module gniazdo(cx, cy, h) {
    translate([cx - gn_x / 2, cy - gn_y / 2, h - gniazdo_gl])
        linear_extrude(gniazdo_gl + eps) zaokr_prost(gn_x, gn_y, zippo_r);
    // faza na wejsciu
    translate([cx, cy, h - faza_gniazda])
        hull() {
            translate([-gn_x / 2, -gn_y / 2, 0])
                linear_extrude(eps) zaokr_prost(gn_x, gn_y, zippo_r);
            translate([-gn_x / 2 - faza_gniazda, -gn_y / 2 - faza_gniazda, faza_gniazda])
                linear_extrude(eps) zaokr_prost(gn_x + 2 * faza_gniazda, gn_y + 2 * faza_gniazda, zippo_r + faza_gniazda);
        }
}

// rzad gniazd na schodku o numerze s (0 = przod), plyta zaczyna sie na y0
module rzad_gniazd(s, y0, h) {
    for (i = [0 : kolumny - 1])
        gniazdo((i + 0.5) * podzialka, (s + 0.5) * glebokosc - y0, h);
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

// PODSTAWA: 3 schodki glebokosci, gniazda tylko na pierwszym.
// strona = "solo" - samodzielny stojak na 9 szt., bez bocznych otworow (wersja glowna)
//          "L" / "P" - dwa moduly obok siebie (18 szt.), otwory boczne od srodka
module podstawa(strona = "solo") {
    y0 = 0;
    difference() {
        plyta(szer, 3 * glebokosc, plyta_h);
        rzad_gniazd(0, y0, plyta_h);
        for (p = kolki_ps) otwor_pion(p, y0, plyta_h, true);
        for (y = kolki_bok)
            if (strona == "L")
                translate([szer - otwor_gl, y, plyta_h / 2]) otwor_lza(otw_d, otwor_gl + eps);
            else if (strona == "P")
                translate([-eps, y, plyta_h / 2]) otwor_lza(otw_d, otwor_gl + eps);
    }
}

// SRODEK: 2 schodki glebokosci, lezy na tylnej czesci podstawy
module srodek() {
    y0 = glebokosc;
    difference() {
        plyta(szer, 2 * glebokosc, plyta_h);
        rzad_gniazd(1, y0, plyta_h);
        for (p = kolki_ps) otwor_pion(p, y0, plyta_h, false);
        for (p = kolki_sg) otwor_pion(p, y0, plyta_h, true);
    }
}

// GORA: 1 schodek, lezy na tylnej czesci srodka
module gora() {
    y0 = 2 * glebokosc;
    difference() {
        plyta(szer, glebokosc, plyta_h);
        rzad_gniazd(2, y0, plyta_h);
        for (p = kolki_sg) otwor_pion(p, y0, plyta_h, false);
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
    h = gniazdo_gl + 4;
    x = gn_x + 2 * 8 + 14;
    y = gn_y + 2 * 6;
    difference() {
        plyta(x, y, h);
        gniazdo(8 + gn_x / 2, y / 2, h);
        translate([x - 7, y / 2, h - otwor_gl]) cylinder(d = otw_d, h = otwor_gl + 1);
        translate([x - otwor_gl, y / 2, h / 2 - 3]) otwor_lza(otw_d, otwor_gl + 1);
    }
}

// TEST GNIAZDA: samo gniazdo w cienkich sciankach, najszybszy sposob, zeby sprawdzic
// pasowanie zapalniczki. Glebokosc taka jak w stojaku, wiec widac tez, jak bardzo sie pochyla.
// Na przedniej sciance wytloczony wymiar gniazda, zeby po kilku probach nie pomylic wydrukow.
test_scianka = 3.0;     // 3 mm = ok. 7 perymetrow przy dyszy 0.4, sztywne i bez wypelnienia
test_dno     = 2.0;
module test_gniazdo() {
    x = gn_x + 2 * test_scianka;
    y = gn_y + 2 * test_scianka;
    h = gniazdo_gl + test_dno;
    napis = str(gn_x, "x", gn_y);
    difference() {
        plyta(x, y, h);
        gniazdo(x / 2, y / 2, h);
        // napis wglebiony 0.6 mm w przednia scianke (pionowa sciana drukuje tekst czysto)
        translate([x / 2, 0.6, h / 2]) rotate([90, 0, 0])
            linear_extrude(1) text(napis, size = 4.5, halign = "center", valign = "center",
                                   font = "Liberation Sans:style=Bold");
    }
}

// ATRAPA zapalniczki do podgladu
module atrapa() {
    color("silver")
        translate([-zippo_szer / 2, -zippo_grub / 2, 0])
            linear_extrude(zippo_wys) zaokr_prost(zippo_szer, zippo_grub, zippo_r);
}

module modul(strona, rozsun = 0, z_atrapami = true) {
    color("BurlyWood") podstawa(strona);
    color("Peru") translate([0, glebokosc, plyta_h + rozsun]) srodek();
    color("Sienna") translate([0, 2 * glebokosc, 2 * (plyta_h + rozsun)]) gora();
    if (z_atrapami)
        for (s = [0 : 2], i = [0 : kolumny - 1])
            translate([(i + 0.5) * podzialka, (s + 0.5) * glebokosc,
                       (s + 1) * plyta_h + s * rozsun - gniazdo_gl])
                atrapa();
    if (rozsun > 0) {
        color("Ivory") for (p = kolki_ps)
            translate([p[0], p[1], plyta_h + rozsun / 2 - kolek_l / 2]) kolek();
        color("Ivory") for (p = kolki_sg)
            translate([p[0], p[1], 2 * plyta_h + 1.5 * rozsun - kolek_l / 2]) kolek();
    }
}

// ===========================================================================
//  WYBOR CZESCI
// ===========================================================================
if (czesc == "modul9")         modul("solo");
else if (czesc == "zlozenie") {
    modul("L");
    translate([szer, 0, 0]) modul("P");
}
else if (czesc == "rozstrzel")  modul("L", rozsun = 45, z_atrapami = false);
else if (czesc == "rozstrzel_calosc") {
    odstep = 50;
    modul("L", rozsun = 45, z_atrapami = false);
    translate([szer + odstep, 0, 0]) modul("P", rozsun = 45, z_atrapami = false);
    // kolki boczne miedzy podstawami
    color("Ivory") for (y = kolki_bok)
        translate([szer + odstep / 2 - kolek_l / 2, y, plyta_h / 2]) rotate([0, 90, 0]) kolek();
}
else if (czesc == "modul")      modul("solo", z_atrapami = false);   // do widoku izometrycznego na rysunku
else if (czesc == "pusty") {
    modul("L", z_atrapami = false);
    translate([szer, 0, 0]) modul("P", z_atrapami = false);
}
else if (czesc == "podstawa")   podstawa("solo");
else if (czesc == "podstawa_L") podstawa("L");
else if (czesc == "podstawa_P") podstawa("P");
else if (czesc == "srodek")     srodek();
else if (czesc == "gora")       gora();
else if (czesc == "kolek")      kolek();
else if (czesc == "test")       test();
else if (czesc == "test_gniazdo") test_gniazdo();
