// ============================================================================
//  GARAZ 1:64 Z PODNOSNIKIEM  -  wersja testowa w1
//  Diorama pod auta 1:64 (Mini GT / Kaido House / Hot Wheels itp.)
//
//  Zalozenie: KAZDA CZESC W JEDNYM KOLORZE, laczenie bez kleju i bez srub:
//    - sciany   -> wsuwane w podloge na pol-jaskolczy ogon
//    - reszta   -> czopy wciskane w gniazda w podlodze
//    - wozki    -> wsuwane w rowki slupkow, zatrzask na koncu widelek
//
//  Material: PLA / PLA Matte        Jednostki: mm
//
//  Eksport pojedynczej czesci (od razu w orientacji druku):
//    openscad -D 'czesc="podloga"' --export-format binstl -o ../stl/podloga.stl garaz.scad
// ============================================================================

// "zlozenie" | "rozstrzelone" | "plyta" | "probka" | "kolizje"
// "podloga" | "sciana_tyl" | "sciana_bok" | "podnosnik" | "wozek"
// "szafka" | "opony" | "szyld"
czesc = "zlozenie";

pozycja    = 2;      // na ktorym stopniu stoja wozki w podgladzie (0 = najnizej)
pokaz_auto = true;   // auto w podgladzie zlozenia (nie jest czescia do druku)

$fa = 4;
$fs = 0.3;

// ---------------------------------------------------------------------------
//  AUTO - zmierz swoj model suwmiarka, to od niego zalezy podnosnik
// ---------------------------------------------------------------------------
auto_dl     = 72;    // dlugosc
auto_szer   = 30;    // szerokosc z kolami
auto_wys    = 21;    // wysokosc
rozstaw_osi = 41;    // odleglosc miedzy osiami kol
kolo_d      = 11.5;  // srednica kola z opona
przeswit    = 2;     // od stolu do spodu podwozia

// ---------------------------------------------------------------------------
//  TOLERANCJE - luz NA STRONE. Wartosci startowe, DO WERYFIKACJI PROBKA
//  (czesc="probka": 3 male elementy, kilkanascie minut druku)
// ---------------------------------------------------------------------------
luz_wsuw  = 0.20;    // jaskolczy ogon scian, wozek w rowkach slupka
luz_wcisk = 0.10;    // czopy w gniazdach podlogi, szyld na wypustach

// ---------------------------------------------------------------------------
//  PODLOGA I SCIANY
// ---------------------------------------------------------------------------
W        = 150;      // szerokosc podlogi (X)
D        = 112;      // glebokosc podlogi (Y), y=0 to otwarty przod
T        = 5;        // grubosc podlogi
rant     = 2.4;      // ile podlogi zostaje za sciana (trzyma rowek)
sc_gr    = 4;        // grubosc sciany
sc_wys   = 76;       // wysokosc sciany nad podloga
sc_r     = 8;        // zaokraglenie wolnego gornego naroznika sciany
naroznik = 1.5;      // jak gleboko sciana tylna wchodzi w rowek sciany bocznej

// pol-jaskolczy ogon: tyl pionowy (lezy na stole przy druku), skos od srodka
jo_szyjka = 2.6;     // szerokosc piora przy scianie
jo_d      = 2.6;     // glebokosc piora w podlodze
jo_kat    = 30;      // skos od pionu; 30 st. = zwis, ktory drukuje sie bez podpor
jo_faza   = 0.5;     // sciecie ostrej krawedzi piora

fuga_szer  = 0.6;    // fugi miedzy plytkami (0 = gladka podloga)
fuga_gl    = 0.4;
plytka     = 15;

// ---------------------------------------------------------------------------
//  PODNOSNIK  (brama: 2 slupki + belka, drukowana na plasko jako jedna czesc)
// ---------------------------------------------------------------------------
pod_x     = 58;      // srodek podnosnika
pod_y     = 50;
swiatlo   = 40;      // przeswit miedzy slupkami
kol       = 9;       // przekroj slupka (kwadrat)
kol_wys   = 68;      // wysokosc calej bramy
belka_h   = 6;
stopa_x   = 14;      // stopa slupka: szersza w X, opiera sie o podloge
stopa_h   = 2;
czop_d    = T - 0.4; // czop nie wystaje spod podlogi
czop_faza = 0.6;

rowek_gl  = 2;       // glebokosc rowkow w slupku (po obu stronach)
poz_z0    = 5;       // dol najnizszego rowka nad podloga
poz_skok  = 9;       // odstep miedzy stopniami
poz_n     = 4;       // liczba stopni

// ---------------------------------------------------------------------------
//  WOZEK Z RAMIONAMI  (plaska plytka, 2 szt.)
// ---------------------------------------------------------------------------
woz_gr    = 2.4;     // grubosc plytki = 12 warstw po 0.2
widelka   = 2.2;     // szerokosc widelki obejmujacej slupek
mostek    = 3;       // lacznik widelek od strony auta
zatrzask  = 0.45;    // wysokosc garbu na koncu widelki (0 = bez zatrzasku)
lapa_d    = 6;       // podkladka pod prog auta
lapa_wsun = 4;       // ile srodek lapy wchodzi pod auto
lapa_h    = 0.8;     // lapa wystaje nad plytke
ramie_szer = 3.5;

// ---------------------------------------------------------------------------
//  SZAFKA, OPONY, SZYLD
// ---------------------------------------------------------------------------
sz_w = 30;  sz_d = 13;  sz_h = 34;
sz_x = W - 12 - sz_w;           // lewy przedni rog szafki
sz_luz_sciana = 0.3;            // szczelina miedzy szafka a sciana
sz_czop = [6, 3];               // przekroj czopa szafki
sz_czop_rozstaw = 18;
szuflady = 5;

op_r = 5.25;  op_h = 4.2;  op_n = 4;  op_faza = 1;
op_czop_d = 4;
op_x = sz_x - op_r - 5;           // miedzy podnosnikiem a szafka, widoczne z przodu
op_y = D - rant - sc_gr - op_r - 1.5;

szyld_tekst = "GARAGE";
szyld_w = 48;  szyld_h = 11;  szyld_gr = 2.4;
szyld_x = sz_x + sz_w/2;        // srodek szyldu, nad szafka
szyld_z = 58;
wypust = [6, 3, 1.3];           // wypust na scianie: szer., wys., wysuniecie
wypust_rozstaw = 28;

// ---------------------------------------------------------------------------
//  WIELKOSCI WYNIKOWE - nie zmieniaj
// ---------------------------------------------------------------------------
rdzen   = kol - 2*rowek_gl;                 // co zostaje ze slupka w rowkach
rowek_h = woz_gr + 2*luz_wsuw;
kol_cx  = swiatlo/2 + kol/2;                // srodek slupka wzgledem srodka podnosnika
sc_y    = D - rant;                         // zewn. lico sciany tylnej
sc_x    = rant;                             // zewn. lico sciany bocznej
jo_wys  = (jo_d - jo_faza) * tan(jo_kat);   // o ile pioro rozszerza sie w dol
lapa_x  = kol/2 + (swiatlo - auto_szer)/2 + lapa_wsun;
lapa_y  = rozstaw_osi/2 - kolo_d/2 - lapa_d/2 - 1.5;   // lapa miedzy kolami
function poz_z(i) = poz_z0 + i*poz_skok;

// pilnowanie zalozen: lepiej blad przy kompilacji niz zmarnowany wydruk
assert(sc_gr >= jo_szyjka + luz_wsuw + 0.8, "sciana za cienka, zeby przykryc rowek");
assert(jo_szyjka + jo_wys <= sc_gr + 0.01, "pioro wyzsze niz sciana - nie polozy sie plasko");
assert(T - jo_d - luz_wsuw >= 1.6, "za malo podlogi pod rowkiem");
assert(swiatlo - (stopa_x - kol) >= auto_szer + 2, "auto nie wjedzie miedzy stopy slupkow");
assert(poz_z(poz_n-1) + rowek_h + lapa_h + auto_wys - przeswit < kol_wys - belka_h,
       "na najwyzszym stopniu dach auta uderzy w belke");
assert(poz_z0 > stopa_h, "najnizszy rowek wchodzi w stope");
assert(lapa_y > widelka, "za krotki rozstaw osi - lapy nie mieszcza sie miedzy kolami");
assert(kol_wys < sc_wys, "podnosnik wyzszy niz sciany");

// ===========================================================================
//  PROFILE 2D
// ===========================================================================

// Pioro pol-jaskolczego ogona. u = od zewn. lica sciany do srodka, v = w gore.
// Czesc v > 0 to zaklad wchodzacy w korpus sciany (bryly musza sie przenikac).
module profil_piora() {
    polygon([
        [0, 1], [jo_szyjka, 1], [jo_szyjka, 0],
        [jo_szyjka + jo_wys, -(jo_d - jo_faza)],
        [jo_szyjka + jo_wys, -jo_d],
        [jo_faza, -jo_d], [0, -jo_d + jo_faza]
    ]);
}

// Rowek = pioro powiekszone o luz ze wszystkich stron
module profil_rowka() { offset(delta = luz_wsuw) profil_piora(); }

// Prostokat L x H z jednym zaokraglonym gornym rogiem (prawym albo lewym)
module plyta2d(L, H, R, lewy = false) {
    hull() {
        square([L, H - R]);
        translate([lewy ? R : 0, 0]) square([L - R, H]);
        translate([lewy ? R : L - R, H - R]) circle(R);
    }
}

module prostokat_r(w, d, r) {
    translate([r, r]) offset(r) square([w - 2*r, d - 2*r]);
}

// ===========================================================================
//  CZESCI - wszystkie w ukladzie zlozenia (wierzch podlogi = z 0)
// ===========================================================================

module podloga() {
    difference() {
        // plyta z faza od spodu: kompensuje "slonia stope" pierwszej warstwy
        hull() {
            translate([0, 0, -T + 0.4]) linear_extrude(T - 0.4) prostokat_r(W, D, 2);
            translate([0, 0, -T]) linear_extrude(0.4) offset(delta = -0.4) prostokat_r(W, D, 2);
        }
        // rowek sciany tylnej: otwarty z prawej, tamtedy wsuwa sie sciane
        translate([sc_x, sc_y, 0]) rotate([90, 0, 90])
            linear_extrude(W) mirror([1, 0]) profil_rowka();
        // rowek sciany bocznej: otwarty z przodu, z tylu konczy sie na rancie
        translate([sc_x, sc_y + luz_wsuw, 0]) rotate([90, 0, 0])
            linear_extrude(D) profil_rowka();
        // gniazda slupkow podnosnika (przelotowe: czop da sie wypchnac od spodu)
        for (s = [-1, 1]) translate([pod_x + s*kol_cx, pod_y, 0])
            gniazdo([kol, kol]);
        // gniazda szafki
        for (s = [-1, 1])
            translate([sz_x + sz_w/2 + s*sz_czop_rozstaw/2, szafka_y() + sz_d - sz_czop[1]/2, 0])
                gniazdo(sz_czop);
        // gniazdo stosu opon
        translate([op_x, op_y, -T - 1]) cylinder(d = op_czop_d + 2*luz_wcisk, h = T + 2);
        fugi();
    }
}

module gniazdo(wym) {
    translate([0, 0, -T/2])
        cube([wym[0] + 2*luz_wcisk, wym[1] + 2*luz_wcisk, T + 2], center = true);
}

// siatka plytek liczona od scian, zeby przy scianach wypadaly cale plytki
module fugi() {
    if (fuga_szer > 0) {
        x0 = sc_x + sc_gr;  y1 = sc_y - sc_gr;
        for (x = [x0 + plytka : plytka : W - 3])
            translate([x - fuga_szer/2, -1, -fuga_gl]) cube([fuga_szer, y1 + 1, fuga_gl + 1]);
        for (y = [y1 - plytka : -plytka : 3])
            translate([x0, y - fuga_szer/2, -fuga_gl]) cube([W, fuga_szer, fuga_gl + 1]);
    }
}

function szafka_y() = sc_y - sc_gr - sz_luz_sciana - sz_d;   // przod szafki

module sciana_tyl() {
    x0 = sc_x + sc_gr - naroznik;      // lewy koniec wchodzi w rowek sciany bocznej
    // korpus
    translate([x0, sc_y, 0]) rotate([90, 0, 0])
        linear_extrude(sc_gr) plyta2d(W - x0, sc_wys, sc_r);
    // pioro: zaczyna sie za sciana boczna, zeby nie wejsc w jej pioro
    xp = sc_x + sc_gr + 0.5;
    translate([xp, sc_y, 0]) rotate([90, 0, 90])
        linear_extrude(W - xp) mirror([1, 0]) profil_piora();
    // wypusty pod szyld
    for (s = [-1, 1])
        translate([szyld_x + s*wypust_rozstaw/2, sc_y - sc_gr - wypust[2]/2 + 0.5, szyld_z])
            cube([wypust[0], wypust[2] + 1, wypust[1]], center = true);
}

module sciana_bok() {
    difference() {
        union() {
            translate([sc_x, 0, 0]) rotate([90, 0, 90])
                linear_extrude(sc_gr) plyta2d(D, sc_wys, sc_r, lewy = true);
            translate([sc_x, sc_y, 0]) rotate([90, 0, 0])
                linear_extrude(sc_y) profil_piora();
        }
        // pionowy rowek na koniec sciany tylnej: usztywnia naroznik i trzyma kat prosty
        translate([sc_x + sc_gr - naroznik - luz_wsuw, sc_y - sc_gr - luz_wsuw, 0])
            cube([naroznik + luz_wsuw + 1, sc_gr + 2*luz_wsuw, sc_wys + 1]);
    }
}

module podnosnik() {
    pol = swiatlo/2 + kol;      // polowa szerokosci bramy
    R = 2.5;
    translate([pod_x, pod_y, 0]) difference() {
        intersection() {
            // widok z przodu (X-Z) wyciagniety na grubosc slupka
            rotate([90, 0, 0]) translate([0, 0, -kol/2]) linear_extrude(kol) {
                for (s = [-1, 1]) {
                    translate([s*kol_cx - kol/2, 0]) square([kol, kol_wys - R]);
                    translate([s*kol_cx - stopa_x/2, 0]) square([stopa_x, stopa_h]);
                    // czop z faza na koncu - latwiej trafic w gniazdo
                    translate([s*kol_cx, 0]) polygon([
                        [-kol/2, 0.5], [kol/2, 0.5], [kol/2, -czop_d + czop_faza],
                        [kol/2 - czop_faza, -czop_d], [-kol/2 + czop_faza, -czop_d],
                        [-kol/2, -czop_d + czop_faza]]);
                    // zastrzal w narozu: usztywnia brame, drukuje sie w plaszczyznie warstwy
                    translate([s*swiatlo/2, kol_wys - belka_h])
                        polygon([[s*0.5, 0.5], [-s*6, 0.5], [s*0.5, -6]]);
                }
                hull() {
                    for (s = [-1, 1]) translate([s*(pol - R), kol_wys - R]) circle(R);
                    translate([-pol, kol_wys - belka_h]) square([2*pol, belka_h - R]);
                }
            }
            // widok z boku (Y-Z): tylko po to, zeby sfazowac koniec czopa takze w Y
            // (profil celowo szerszy od slupka - sciany pokrywajace sie co do setnej
            //  daja artefakty w podgladzie; tnie tylko skos przy koncu czopa)
            rotate([90, 0, 90]) translate([0, 0, -pol - 10]) linear_extrude(2*pol + 20) polygon([
                [-kol/2 - 1, kol_wys + 1], [kol/2 + 1, kol_wys + 1],
                [kol/2 + 1, -czop_d + czop_faza + 1],
                [kol/2 - czop_faza, -czop_d], [-kol/2 + czop_faza, -czop_d],
                [-kol/2 - 1, -czop_d + czop_faza + 1]]);
        }
        // rowki na wozki: po obu stronach kazdego slupka, na kazdym stopniu
        for (s = [-1, 1], i = [0 : poz_n - 1], b = [-1, 1])
            translate([s*kol_cx, b*(kol/2 - rowek_gl/2 + 0.5), poz_z(i) + rowek_h/2])
                cube([kol + 2, rowek_gl + 1, rowek_h], center = true);
    }
}

// Wozek w ukladzie wlasnym: os slupka w (0,0), +X w strone auta, spod plytki z = 0
module wozek() {
    hs = rdzen/2 + luz_wsuw;        // polowa szczeliny miedzy widelkami
    xm = kol/2 + luz_wsuw;          // wewnetrzna krawedz mostka
    rb = 0.8;                       // promien garbu zatrzasku
    yb = hs + rb - zatrzask;
    // garb siada tuz ZA slupkiem: 0.15 luzu, zeby zatrzask nie byl stale naprezony
    dxb = sqrt(rb*rb - pow(yb - rdzen/2, 2)) + 0.15;
    xb = -kol/2 - dxb;
    xt = (zatrzask > 0) ? xb - rb - 0.2 : -kol/2;   // koniec widelek
    linear_extrude(woz_gr) {
        for (s = [-1, 1]) {
            translate([xt, s > 0 ? hs : -hs - widelka]) square([xm + mostek - xt, widelka]);
            if (zatrzask > 0) translate([xb, s*yb]) circle(rb);
            hull() {
                translate([xm + mostek/2, s*(hs + widelka/2)]) circle(d = ramie_szer);
                translate([lapa_x, s*lapa_y]) circle(d = lapa_d);
            }
        }
        translate([xm, -(hs + widelka)]) square([mostek, 2*(hs + widelka)]);
    }
    // lapy: auto opiera sie tylko na nich, nie na calej plytce
    for (s = [-1, 1]) translate([lapa_x, s*lapa_y, woz_gr - 0.01])
        cylinder(d = lapa_d - 1, h = lapa_h + 0.01);
}

// wozek na slupku: strona -1 = lewy, +1 = prawy (ta sama czesc obrocona o 180)
module wozek_na_slupku(strona, i) {
    translate([pod_x + strona*kol_cx, pod_y, poz_z(i) + luz_wsuw])
        rotate([0, 0, strona > 0 ? 180 : 0]) wozek();
}

// Szafka w ukladzie wlasnym: lewy przedni dolny rog w (0,0,0), front w strone -Y
module szafka() {
    sz_wys_sz = (sz_h - 2 - 3) / szuflady;      // wysokosc jednej szuflady
    difference() {
        union() {
            cube([sz_w, sz_d, sz_h - 2]);
            translate([-0.8, -0.8, sz_h - 2.01]) cube([sz_w + 1.6, sz_d + 0.8, 2.01]);   // blat
            for (s = [-1, 1])     // czopy rowno z plecami: przy druku leza na stole
                translate([sz_w/2 + s*sz_czop_rozstaw/2 - sz_czop[0]/2, sz_d - sz_czop[1], -czop_d])
                    cube([sz_czop[0], sz_czop[1], czop_d + 1]);
        }
        for (i = [1 : szuflady - 1])            // szczeliny miedzy szufladami
            translate([1.2, -1, 3 + i*sz_wys_sz - 0.3]) cube([sz_w - 2.4, 1.6, 0.6]);
    }
    for (i = [0 : szuflady - 1])                // uchwyty
        translate([sz_w/2 - 6, -0.8, 3 + (i + 0.5)*sz_wys_sz - 0.5]) cube([12, 0.81, 1]);
}

// Stos opon w ukladzie wlasnym: os w (0,0), spod z = 0, czop w dol
module opony() {
    difference() {
        rotate_extrude() for (i = [0 : op_n - 1]) translate([0, i*op_h]) polygon([
            [0, 0], [op_r - op_faza, 0], [op_r, op_faza], [op_r, op_h - op_faza],
            [op_r - op_faza, op_h], [0, op_h]]);
        // wglebienie felgi na widocznym wierzchu (przy druku to spod, lezy na stole)
        translate([0, 0, op_n*op_h - 0.8]) cylinder(r = op_r - op_faza - 1, h = 1);
    }
    translate([0, 0, -czop_d]) cylinder(d1 = op_czop_d - 2*czop_faza, d2 = op_czop_d, h = czop_faza);
    translate([0, 0, -czop_d + czop_faza]) cylinder(d = op_czop_d, h = czop_d - czop_faza + 0.5);
}

// Szyld w orientacji druku: plecy na stole, napis do gory
module szyld() {
    difference() {
        translate([-szyld_w/2, -szyld_h/2, 0]) linear_extrude(szyld_gr) prostokat_r(szyld_w, szyld_h, 1.5);
        for (s = [-1, 1]) translate([s*wypust_rozstaw/2, 0, (wypust[2] + 0.2)/2 - 0.01])
            cube([wypust[0] + 2*luz_wcisk, wypust[1] + 2*luz_wcisk, wypust[2] + 0.2], center = true);
    }
    translate([0, 0, szyld_gr - 0.01]) linear_extrude(0.81) {
        text(szyld_tekst, size = 5.6, font = "Liberation Sans:style=Bold",
             halign = "center", valign = "center");
        difference() {      // ramka
            translate([-szyld_w/2, -szyld_h/2]) prostokat_r(szyld_w, szyld_h, 1.5);
            translate([-szyld_w/2, -szyld_h/2]) offset(delta = -0.9) prostokat_r(szyld_w, szyld_h, 1.5);
        }
    }
}

module szyld_na_scianie() {
    translate([szyld_x, sc_y - sc_gr, szyld_z]) rotate([90, 0, 0]) szyld();
}

// Auto pogladowe - tylko do podgladu skali, NIE jest czescia do druku
module auto() {
    color("crimson") {
        translate([-auto_szer/2, -auto_dl/2, przeswit]) cube([auto_szer, auto_dl, 8]);
        translate([-auto_szer/2 + 2, -auto_dl/2 + 16, przeswit + 7.9])
            cube([auto_szer - 4, 36, auto_wys - przeswit - 7.9]);
    }
    color("#222") for (sx = [-1, 1], sy = [-1, 1])
        translate([sx*(auto_szer/2 - 2.5), sy*rozstaw_osi/2, kolo_d/2])
            rotate([0, 90, 0]) cylinder(d = kolo_d, h = 5.2, center = true);
}

// ===========================================================================
//  ORIENTACJA DRUKU - kazda czesc lezy na stole (min Z = 0), bez podpor
// ===========================================================================
module druk_podloga()    { translate([0, 0, T]) podloga(); }
// sciany: zewnetrznym licem do stolu -> pioro lezy na stole, skos piora
// patrzy w gore, wiec nigdzie nie ma zwisu
module druk_sciana_tyl() { translate([0, 0, sc_y]) rotate([-90, 0, 0]) sciana_tyl(); }
module druk_sciana_bok() { translate([0, 0, -sc_x]) rotate([0, -90, 0]) sciana_bok(); }
// brama na plasko: warstwy biegna WZDLUZ slupkow, wiec slupek nie peknie na rowku
module druk_podnosnik()  { translate([0, 0, kol/2]) rotate([90, 0, 0]) translate([-pod_x, -pod_y, 0]) podnosnik(); }
module druk_wozek()      { wozek(); }
module druk_szafka()     { translate([0, 0, sz_d]) rotate([-90, 0, 0]) szafka(); }
module druk_opony()      { translate([0, 0, op_n*op_h]) rotate([180, 0, 0]) opony(); }
module druk_szyld()      { szyld(); }

// ===========================================================================
//  PROBKA PASOWAN - wydrukuj NAJPIERW. Sprawdza wszystkie 3 rodzaje polaczen.
// ===========================================================================
module probka() {
    // 1. kawalek podlogi: rowek jaskolczy + gniazdo slupka + gniazdo opon
    translate([0, 0, T]) difference() {
        translate([0, 0, -T]) linear_extrude(T) prostokat_r(38, 26, 2);
        translate([-1, 26 - rant, 0]) rotate([90, 0, 90]) linear_extrude(40) mirror([1, 0]) profil_rowka();
        translate([11, 10, 0]) gniazdo([kol, kol]);
        translate([28, 10, -T - 1]) cylinder(d = op_czop_d + 2*luz_wcisk, h = T + 2);
    }
    // 2. kawalek sciany z piorem (lezy jak prawdziwa sciana)
    translate([0, -17, 0]) rotate([-90, 0, 0]) {
        translate([0, 0, 0]) rotate([90, 0, 0]) linear_extrude(sc_gr) square([30, 12]);
        rotate([90, 0, 90]) linear_extrude(30) mirror([1, 0]) profil_piora();
    }
    // 3. kawalek slupka: czop + stopa + jeden rowek pod wozek (lezy jak brama)
    translate([52, 20, kol/2]) rotate([90, 0, 0]) intersection() {
        translate([-pod_x - kol_cx, -pod_y, 0]) podnosnik();
        translate([-stopa_x/2 - 1, -kol, -T]) cube([stopa_x + 2, 2*kol, T + poz_z0 + rowek_h + 5]);
    }
    // wozek do probki drukujesz normalnie: czesc="wozek"
}

// ===========================================================================
//  WIDOKI
// ===========================================================================
module zlozenie(e = 0) {     // e = 0 zlozone, e = 1 rozstrzelone wzdluz kierunkow montazu
    color("#8d9198") podloga();
    color("#e9e7e1") translate([0, -70*e, 0]) sciana_bok();
    color("#e9e7e1") translate([90*e, 0, 0]) sciana_tyl();
    color("#2457b3") translate([0, 0, 45*e]) podnosnik();
    color("#2b2d31") for (s = [-1, 1]) translate([-s*4*e, -40*e, 45*e]) wozek_na_slupku(s, pozycja);
    color("#c4142b") translate([sz_x, szafka_y(), 30*e]) szafka();
    color("#1b1b1b") translate([op_x, op_y, 30*e]) opony();
    color("#2b2d31") translate([90*e, -22*e, 0]) szyld_na_scianie();
    if (pokaz_auto && e == 0)
        translate([pod_x, pod_y, poz_z(pozycja) + luz_wsuw + woz_gr + lapa_h - przeswit]) auto();
}

module plyta() {             // wszystkie czesci w orientacji druku, pogrupowane kolorami
    color("#8d9198") druk_podloga();
    color("#e9e7e1") translate([0, D + 8 + jo_d, 0]) druk_sciana_tyl();
    color("#e9e7e1") translate([-8, 0, 0]) druk_sciana_bok();
    color("#2457b3") translate([W + 8 + kol_cx + stopa_x/2, czop_d + 2, 0]) druk_podnosnik();
    color("#2b2d31") for (k = [0, 1]) translate([W + 20, 92 + k*32, 0]) druk_wozek();
    color("#c4142b") translate([W + 50, 80, 0]) druk_szafka();
    color("#1b1b1b") translate([W + 58, 128, 0]) druk_opony();
    color("#2b2d31") translate([W + 40, 150, 0]) druk_szyld();
}

// Test przenikania: kazda czesc przecieta z suma pozostalych. Pusty wynik = brak kolizji.
module kolizje() {
    for (i = [0 : 8]) intersection() {
        element(i);
        union() for (j = [0 : 8]) if (j != i) element(j);
    }
}
module element(i) {
    if (i == 0) podloga();
    if (i == 1) sciana_tyl();
    if (i == 2) sciana_bok();
    if (i == 3) podnosnik();
    if (i == 4) wozek_na_slupku(-1, pozycja);
    if (i == 5) wozek_na_slupku(1, pozycja);
    if (i == 6) translate([sz_x, szafka_y(), 0]) szafka();
    if (i == 7) translate([op_x, op_y, 0]) opony();
    if (i == 8) szyld_na_scianie();
}

if (czesc == "zlozenie")     zlozenie(0);
if (czesc == "rozstrzelone") zlozenie(1);
if (czesc == "plyta")        plyta();
if (czesc == "probka")       probka();
if (czesc == "kolizje")      kolizje();
if (czesc == "podloga")      druk_podloga();
if (czesc == "sciana_tyl")   druk_sciana_tyl();
if (czesc == "sciana_bok")   druk_sciana_bok();
if (czesc == "podnosnik")    druk_podnosnik();
if (czesc == "wozek")        druk_wozek();
if (czesc == "szafka")       druk_szafka();
if (czesc == "opony")        druk_opony();
if (czesc == "szyld")        druk_szyld();
