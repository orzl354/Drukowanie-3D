// =====================================================================
// Podest pod jeden samochodzik 1:64 (Hot Wheels, Mini GT, Matchbox, Tomica)
// - stoi na biurku/półce albo wisi na ścianie jako mini-półka (dziurka na wkręt z tyłu),
// - podesty łączą się w rząd kluczykiem „motylkiem” wsuwanym od spodu (niewidoczny),
// - płytkie zagłębienie na górze trzyma auto, żeby nie zjechało (ważne na ścianie).
// Druk: podest stoi normalnie (spód na stole), kluczyki płasko. Bez podpór. Jeden kolor.
// Układ: X = szerokość (wzdłuż auta), Y = głębokość (0 = przód), Z = wysokość. mm.
// =====================================================================

czesc = "podest";  // podest | kluczyk | paczka6 (6 podestów + 12 kluczyków) | test | rzad (podgląd)

// --- miejsce na auto (największe 1:64 mają ok. 80 x 35 mm) ---
gn_dl   = 84;     // długość zagłębienia
gn_szer = 38;     // szerokość zagłębienia
gn_gl   = 1.2;    // głębokość zagłębienia: tyle wystarczy, żeby auto nie odjechało
gn_r    = 4;      // promień narożników zagłębienia
rant    = 3;      // rant wokół zagłębienia

// --- bryła ---
H         = 18;   // wysokość całkowita (dziurka na wkręt potrzebuje miejsca w pionie)
stopka_h  = 4;    // dolny stopień (szerszy, jak cokół w muzeum)
stopka_w  = 2;    // o ile stopień wystaje z przodu i z boków (z tyłu równo, żeby przylegał do ściany)
r_naroz   = 3;    // zaokrąglenie pionowych narożników
faza_gora = 1.0;  // faza górnej krawędzi

// --- napis na przodzie (wklęsły, w tym samym kolorze; "" = bez napisu) ---
napis     = "";
napis_lit = 5;
napis_gl  = 0.6;
napis_font = "Liberation Sans:style=Bold";

// --- kluczyk-motylek pod spodem (łączenie w rząd) ---
kl_dl     = 16;   // długość całego kluczyka (po 8 mm w każdy podest)
kl_szyjka = 6;    // szerokość w środku
kl_koniec = 10;   // szerokość na końcach
kl_gr     = 3.0;  // grubość
kl_luz    = 0.15; // luz na stronę w gnieździe (wcisk, DO TESTU)
kl_y      = [14, 34]; // gdzie (w Y) są kluczyki: dwa, żeby rząd się nie skręcał

// --- dziurka na wkręt (ściana) ---
dz_glowka = 7.5;  // otwór na łeb wkrętu/gwoździa (łeb do ok. 7 mm)
dz_trzpien = 4.0; // szczelina na trzpień (do ok. 3,8 mm)
dz_skok   = 6;    // o ile podest zjeżdża w dół po zawieszeniu
dz_dol    = 2;    // pełny materiał pod dziurką
dz_gl     = 7;    // głębokość dziurki od tyłu
dz_warga  = 2.0;  // grubość „wargi”, która trzyma łeb

// --- wyliczone ---
SZ_G = gn_dl + 2*rant;      // górna część: szerokość
GL_G = gn_szer + 2*rant;    // górna część: głębokość
SZ   = SZ_G + 2*stopka_w;   // stopka: szerokość
GL   = GL_G + stopka_w;     // stopka: głębokość (wystaje tylko z przodu)
$fn = 48;

module zaokr(x, y, r) { offset(r) offset(-r) square([x, y]); }

module bryla() {
    // stopka (wystaje z przodu i z boków)
    linear_extrude(stopka_h) zaokr(SZ, GL, r_naroz);
    // górna część: cofnięta o stopka_w z przodu i z boków, tył równo ze stopką
    translate([stopka_w, stopka_w, 0]) hull() {
        linear_extrude(H - faza_gora) zaokr(SZ_G, GL_G, r_naroz);
        linear_extrude(H) translate([faza_gora, faza_gora]) zaokr(SZ_G - 2*faza_gora, GL_G - 2*faza_gora, r_naroz - faza_gora);
    }
}

module zaglebienie() {
    translate([(SZ - gn_dl)/2, stopka_w + rant, H - gn_gl]) linear_extrude(gn_gl + 1) zaokr(gn_dl, gn_szer, gn_r);
}

// kształt motylka w rzucie z góry (środek w 0,0; oś długa wzdłuż X)
module motylek_2d(luz = 0) {
    offset(delta = luz) polygon([
        [-kl_dl/2, -kl_koniec/2], [0, -kl_szyjka/2], [kl_dl/2, -kl_koniec/2],
        [ kl_dl/2,  kl_koniec/2], [0,  kl_szyjka/2], [-kl_dl/2,  kl_koniec/2]]);
}

module gniazda_kluczy() {
    for (sx = [0, SZ]) for (y = kl_y)
        translate([sx, y, -1]) linear_extrude(kl_gr + kl_luz + 1) motylek_2d(kl_luz);
}

// dziurka na wkręt (jak w ramce na zdjęcie): wkładasz łeb w duży otwór, podest zjeżdża w dół,
// łeb chowa się za „wargą”. Sufity otworów są płaskie: to krótkie mostki (do 7,5 mm), drukują się bez podpór.
module dziurka() {
    zg = dz_dol;
    x0 = SZ/2;
    module daszek(w, h) { translate([-w/2, 0]) square([w, h]); }
    // otwór na łeb: przez całą głębokość
    translate([x0, GL + 1, zg]) rotate([90, 0, 0]) linear_extrude(dz_gl + 1) daszek(dz_glowka, dz_glowka);
    // szczelina na trzpień (przez wargę), od łba w górę
    translate([x0, GL + 1, zg + dz_glowka/2]) rotate([90, 0, 0]) linear_extrude(dz_warga + 1.01) daszek(dz_trzpien, dz_skok);
    // kanał za wargą, w którym jedzie łeb
    translate([x0, GL - dz_warga, zg]) rotate([90, 0, 0]) linear_extrude(dz_gl - dz_warga) daszek(dz_glowka, dz_glowka + dz_skok);
}
dz_gora = dz_dol + dz_glowka + dz_skok;   // najwyższy punkt kanału

module napis_przod() {
    if (napis != "")
        translate([SZ/2, stopka_w + napis_gl - 0.01, stopka_h + (H - stopka_h)/2]) rotate([90, 0, 0])
            linear_extrude(napis_gl + 1) text(napis, size=napis_lit, font=napis_font, halign="center", valign="center");
}

module podest() {
    difference() {
        bryla();
        zaglebienie();
        gniazda_kluczy();
        dziurka();
        napis_przod();
    }
}

module kluczyk() { linear_extrude(kl_gr) motylek_2d(0); }

// --- kontrole ---
assert(dz_gora <= H - gn_gl - 1.2, "kanał dziurki wchodzi pod samo zagłębienie (za cienko) - obniż dz_skok albo podnieś H");
assert(kl_y[0] - kl_koniec/2 - kl_luz >= r_naroz + 1 && kl_y[1] + kl_koniec/2 + kl_luz <= GL - r_naroz - 1,
       "gniazdo kluczyka wchodzi w zaokrąglony narożnik podestu");
assert(SZ/2 - dz_glowka/2 > kl_dl/2 + 3, "dziurka na wkręt koliduje z gniazdami kluczyków");
echo(str("PODEST: ", SZ, " x ", GL, " x ", H, " mm, nad dziurką zostaje ", H - gn_gl - dz_gora, " mm"));

if (czesc == "podest") podest();
else if (czesc == "kluczyk") kluczyk();
else if (czesc == "test") { podest(); translate([SZ + 10, 0, 0]) for (i = [0:1]) translate([0, i*15, 0]) kluczyk(); }
else if (czesc == "paczka6") {
    for (i = [0:1]) for (j = [0:2]) translate([i*(SZ + 8), j*(GL + 8), 0]) podest();
    for (k = [0:11]) translate([2*(SZ + 8) + 4 + (k % 2)*(kl_dl + 4), 4 + floor(k/2)*(kl_koniec + 4), 0]) kluczyk();
}
else if (czesc == "rzad") {
    for (i = [0:2]) translate([i*SZ, 0, 0]) color(["#c0392b", "#2b2b2b", "#d4a017"][i]) podest();
    for (i = [1:2]) for (y = kl_y) translate([i*SZ, y, 0]) color("white") kluczyk();
}
