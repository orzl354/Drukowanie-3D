// =====================================================================
// Podstawka pod model 1:64 Kaido House (Mini GT) – wersja 2
// Pudełko wsuwa się od przodu (okładką do widza), samochodzik stoi na górze
// na pochylonej płycie. Z przodu płyty jest listwa-ogranicznik ze szczeliną
// na wymienną tabliczkę z nazwą auta (osobna część, osobny kolor = 0 zmian koloru).
//
// Układ współrzędnych (w użyciu): X = szerokość, Y = głębokość (0 = przód),
// Z = wysokość. Wszystko w mm.
// Druk: części=“podstawka” leży TYŁEM na stole (otwór do pchania na dole),
//       “tabliczka” leży płasko napisem do góry. Bez podpór.
// =====================================================================

czesc = "podstawka";   // podstawka | tabliczka | zestaw (podgląd) | przekroj

// --- wnętrze: przepisane 1:1 z v1, która pasuje na pudełko ---
wn_szer = 111.5;   // szerokość komory na pudełko (zmierzona w v1)
wn_wys  = 52.5;    // wysokość wlotu (zmierzona w v1)
wn_gl   = 53.0;    // głębokość komory od wlotu do tylnej ścianki (zmierzona w v1)

// --- ścianki (v1 miała 2,2–6,5 mm, praktycznie lite) ---
sc_bok   = 1.6;    // boki: 4 obrysy przy dyszy 0.4
sc_dno   = 1.6;
sc_tyl   = 2.0;    // tył leży na stole, 10 warstw
sc_plyta = 1.6;    // pochylona płyta pod auto (grubość prostopadła)

kat     = 10;      // pochylenie płyty pod auto (v1 i v2.1 miały 15°, za stromo)
r_kraw  = 2.0;     // zaokrąglenie krawędzi zewnętrznych
faza_wl = 0.8;     // faza wlotu na pudełko
faza_stol = 0.5;   // faza krawędzi przy stole (chowa „stopę słonia” z pierwszych warstw)
faza_dol  = 0.4;   // mikrofaza dolnych krawędzi (ostre w wyglądzie; na lewej bocznej chowamy szew)

otwor_d = 20;      // otwór z tyłu do wypychania pudełka (jak w v1)

// --- rowki na szew: w pliku projektu Bambu malujemy szew TYLKO w nich, więc chowa się w rowku ---
rowek_g      = 0.6;   // głębokość rowka V (szerokość = 2x głębokość, kąt 90°)
rowek_spod   = false; // rowek na spodzie (v2.3); od v2.4 szew siedzi w ostrej dolnej krawędzi
rowek_x_spod = 25;    // pozycja rowka na spodzie, gdy rowek_spod = true
rowek_dno    = false; // v2.5: bez rowka, szew ścianek komory chowa się w ostrym wewnętrznym narożniku
rowek_x_dno  = -25;   // rowek w dnie komory (szew ścian komory), przesunięty, żeby dno nie zrobiło się cienkie

// --- listwa z przodu płyty: ogranicznik auta + szczelina na tabliczkę ---
z_listwa    = false; // v2.5: bez listwy i tabliczki (gładka płyta jak w v1)
listwa_y0   = 0.5;   // początek listwy od przedniej krawędzi
listwa_gora = 5.5;   // głębokość płaskiego wierzchu listwy
listwa_h    = 4.0;   // wysokość wierzchu listwy nad przednią krawędzią płyty
listwa_pelna = true; // listwa na całą szerokość, równo z bokami (koniec listwy robił wklęsły róg = szew + guz)
listwa_dl   = 104;   // długość listwy, gdy listwa_pelna = false
szczel_gr   = 2.2;   // szerokość szczeliny (tabliczka 2.0 + 0.2 luzu, DO TESTU)
szczel_y    = 2.0;   // przednia ściana szczeliny od przodu
szczel_dl   = 101;   // długość szczeliny (tabliczka 100 + 1 luzu)
szczel_gl   = 2.8;   // głębokość szczeliny w dół od wierzchu listwy

// --- tabliczka ---
tab_dl    = 100;
tab_gr    = 2.0;
tab_widac = 6.5;     // ile wystaje ponad listwę
tab_tekst = "SKYLINE GT-R R34";
tab_font  = "Liberation Sans:style=Bold";
tab_lit   = 4.4;     // wysokość liter
tab_wypuk = 0.6;     // wypukłość napisu (ten sam kolor – czyta się przez cień)
tab_ramka = false;   // ramka wokół napisu (przy 6,5 mm widocznej wysokości nachodzi na litery)

// --- wyliczone ---
tg  = tan(kat);
t_v = sc_plyta / cos(kat);                 // grubość płyty mierzona pionowo
SZ  = wn_szer + 2*sc_bok;                  // szerokość zewnętrzna
GL  = wn_gl + sc_tyl;                      // głębokość zewnętrzna
HP  = sc_dno + wn_wys + t_v;               // wysokość z przodu (pod listwą)
HT  = HP + GL*tg;                          // wysokość z tyłu
function gora_z(y) = HP + y*tg;            // wierzch płyty w miejscu y
tab_h = szczel_gl + tab_widac;             // wysokość całej tabliczki

$fn = 48;

// ---------------- bryła zewnętrzna: kadłub z kul (przód) i walców (tył) ----------------
// Z przodu kule R2 -> zaokrąglone krawędzie. Tył leży na stole, więc tam płaskie walce:
// tylna ściana jest płaska, a jej obwód nie ma zaokrąglenia, które by wisiało nad stołem.
// obrys spodu w rzucie z góry: zaokrąglone pionowe narożniki z przodu, z tyłu równo (faza przy stole)
module obrys_spodu(i) {
    r = r_kraw;
    hull() {
        for (sx = [-1, 1]) translate([sx*(SZ/2 - r), r]) circle(r - i);
        translate([-(SZ/2 - i), GL - faza_stol + faza_dol - i - 0.01]) square([SZ - 2*i, 0.01]);
    }
}

module bryla() {
    r = r_kraw;
    hull() {
        // ostre dolne krawędzie (z mikrofazą faza_dol): dwa cienkie plastry spodu
        linear_extrude(0.01) obrys_spodu(faza_dol);
        translate([0, 0, faza_dol]) linear_extrude(0.01) obrys_spodu(0);
        for (sx = [-1, 1]) {
            x = sx*(SZ/2 - r);
            translate([x, r, HP - r])      sphere(r);
            for (z = [HT - r]) translate([x, GL - r, z]) rotate([-90,0,0]) {
                cylinder(r=r, h=r - faza_stol);
                translate([0, 0, r - faza_stol - 0.001]) cylinder(r1=r, r2=r - faza_stol, h=faza_stol + 0.001);
            }
        }
    }
}

// wnętrze: komora na pudełko + pusty klin pod pochyloną płytą (bez sufitu = mniej plastiku)
module wnetrze() {
    x = wn_szer/2;
    y1 = wn_gl;
    zg0 = gora_z(-1) - t_v;
    zg1 = gora_z(y1) - t_v;
    polyhedron(
        points = [[-x,-1,sc_dno],[x,-1,sc_dno],[x,y1,sc_dno],[-x,y1,sc_dno],
                  [-x,-1,zg0],  [x,-1,zg0],  [x,y1,zg1],  [-x,y1,zg1]],
        faces = [[0,1,2,3],[4,7,6,5],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]]);
    // faza wlotu (boki i dół; od góry wlot trzyma listwa)
    hull() {
        translate([-x - faza_wl, -1, sc_dno - faza_wl]) cube([wn_szer + 2*faza_wl, 1, wn_wys + faza_wl]);
        translate([-x, -1, sc_dno]) cube([wn_szer, 1 + faza_wl, wn_wys]);
    }
}

// listwa: płaski wierzch, tylna ściana pod 45° (druk bez podpór, auto opiera się kołami)
module listwa(dl = listwa_dl) {
    zt = HP + listwa_h;
    yk = (zt + listwa_gora - HP) / (1 + tg);   // gdzie skos 45° spotyka płytę
    rotate([90,0,90]) linear_extrude(dl, center=true)
        // spód idzie po spodzie płyty, więc listwa nie wchodzi w komorę na pudełko
        polygon([[listwa_y0, gora_z(listwa_y0) - t_v], [listwa_y0, zt], [listwa_gora, zt],
                 [yk + 0.3, gora_z(yk + 0.3) - 0.3], [yk + 0.3, gora_z(yk + 0.3) - t_v]]);
}

module szczelina() {
    zt = HP + listwa_h;
    translate([-szczel_dl/2, szczel_y, zt - szczel_gl]) cube([szczel_dl, szczel_gr, szczel_gl + 1]);
}

// listwa przycięta do bocznych ścian bryły (te same zaokrąglone pionowe krawędzie z przodu)
module listwa_pelna() {
    intersection() {
        listwa(SZ + 10);
        hull() { bryla(); translate([0, 0, listwa_h + 5]) bryla(); }
    }
}

// rowki V wzdłuż głębokości: na spodzie (od zewnątrz) i w dnie komory (od środka)
module rowki() {
    g = rowek_g;
    if (rowek_spod) translate([rowek_x_spod, GL + 1, 0]) rotate([90, 0, 0]) linear_extrude(GL + 2)
        polygon([[-g - 1, -1], [g + 1, -1], [g, 0], [0, g], [-g, 0]]);
    if (rowek_dno) translate([rowek_x_dno, wn_gl, 0]) rotate([90, 0, 0]) linear_extrude(wn_gl + 1)
        polygon([[-g, sc_dno + 1], [-g, sc_dno], [0, sc_dno - g], [g, sc_dno], [g, sc_dno + 1]]);
}

module otwor_tyl() {
    translate([0, wn_gl - 1, sc_dno + wn_wys/2]) rotate([-90,0,0]) cylinder(d=otwor_d, h=sc_tyl + 2);
}

module podstawka() {
    difference() {
        union() {
            difference() { bryla(); wnetrze(); }
            if (z_listwa) { if (listwa_pelna) listwa_pelna(); else listwa(); }
        }
        if (z_listwa) szczelina();
        otwor_tyl();
        rowki();
    }
}

// ---------------- tabliczka (druk płasko, napis do góry) ----------------
module tabliczka() {
    r = 1.0;
    linear_extrude(tab_gr)
        offset(r) offset(-r) square([tab_dl, tab_h]);
    // napis w części widocznej (nad szczeliną)
    yc = szczel_gl + tab_widac/2;
    translate([tab_dl/2, yc, tab_gr - 0.01]) linear_extrude(tab_wypuk)
        text(tab_tekst, size=tab_lit, font=tab_font, halign="center", valign="center");
    if (tab_ramka)
        translate([0, 0, tab_gr - 0.01]) linear_extrude(tab_wypuk) difference() {
            translate([1.2, szczel_gl + 0.6]) square([tab_dl - 2.4, tab_widac - 1.8]);
            translate([2.0, szczel_gl + 1.4]) square([tab_dl - 4.0, tab_widac - 3.4]);
        }
}

// tabliczka włożona w szczelinę (do podglądu)
module tabliczka_w_miejscu() {
    zt = HP + listwa_h;
    translate([-tab_dl/2, szczel_y + (szczel_gr - tab_gr)/2 + tab_gr, zt - szczel_gl])
        rotate([90,0,0]) tabliczka();
}

// tył na stole, spód podstawki skierowany do TYŁU stołu: w slicerze szew „Z tyłu” ląduje wtedy na spodzie
if (czesc == "podstawka") rotate([0,0,180]) rotate([-90,0,0]) translate([0, -GL, 0]) podstawka();
else if (czesc == "podstawka_uzycie") podstawka();
else if (czesc == "tabliczka") tabliczka();
else if (czesc == "zestaw") { color("#2b2b2b") podstawka(); color("#d9a400") tabliczka_w_miejscu(); }
else if (czesc == "przekroj") difference() { podstawka(); translate([0,-50,-1]) cube([100,200,200]); }

echo(str("WYMIARY: ", SZ, " x ", GL, " x ", HT, " (przód ", HP, ")"));

// kontrola: pod szczeliną musi zostać min. 1 mm płyty (inaczej szczelina przebija płytę na wylot)
pod_szczel = (HP + listwa_h - szczel_gl) - (gora_z(szczel_y + szczel_gr) - t_v);
echo(str("POD SZCZELINA: ", pod_szczel, " mm"));
assert(!z_listwa || pod_szczel >= 1.0, "szczelina przebija pochyloną płytę - zmniejsz szczel_gl albo podnieś listwę");
// kontrola: rowki nie mogą za bardzo osłabić dna ani na siebie trafić
assert(sc_dno - rowek_g >= 0.8, "rowek na szew za głęboki - dno zostaje cieńsze niż 0,8 mm");
assert(!rowek_spod || !rowek_dno || abs(rowek_x_spod - rowek_x_dno) >= 4*rowek_g + 2, "rowki na spodzie i w dnie są nad sobą - rozsuń je");
assert(faza_dol < sc_dno && faza_dol < sc_bok, "mikrofaza dolnych krawędzi większa niż ścianka");
assert(abs(rowek_x_spod) < wn_szer/2 - 3 && abs(rowek_x_dno) < wn_szer/2 - 3, "rowek za blisko boku");
