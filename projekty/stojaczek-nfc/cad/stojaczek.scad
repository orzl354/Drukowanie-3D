// Stojaczek na ladę z NFC i kodem QR. Wymiary w mm.
// Tabliczka: druk płasko, napisami do góry; relief (napisy + QR) to osobna bryła w drugim kolorze.
// Podpórka: jeden kolor, druk BOKIEM (profil na stole), bez podpór.
// Uruchamiaj przez generuj.py - on liczy kod QR i rozmiary napisów.

czesc = "zestaw";          // tabliczka | relief | podporka | zestaw

// --- treść (podaje generuj.py) ---
nazwa = "TWÓJ SALON";
naglowek = "Zostaw nam opinię";
linia1 = "Przyłóż telefon";
linia2 = "lub zeskanuj kod";
roz_naglowek = 5; roz_linie = 4; roz_nazwa = 4.4;   // rozmiary liter
qr = [[1,0,1],[0,1,0],[1,0,1]];                      // 1 = ciemny moduł
czcionka = "Liberation Sans:style=Bold";

// --- tabliczka ---
tab_szer = 75;  tab_wys = 113;  tab_gr = 2.4;  tab_r = 6;
relief   = 0.6;            // 3 warstwy drugiego koloru
qr_maks  = 54;             // największy bok samego kodu
qr_y     = 65;            // środek kodu od dołu tabliczki (tu też jest naklejka NFC)
y_naglowek = 102;  y_linia1 = 26;  y_linia2 = 19.5;  y_nazwa = 9.5;   // linie bazowe napisów
nfc_d    = 26;  nfc_gl = 0.6;   // gniazdo z tyłu na naklejkę NFC Ø25

// --- podpórka: wstęga o stałej grubości ---
kat      = 45;             // pochylenie tabliczki od poziomu
wst      = 2.0;            // grubość wstęgi
pod_szer = 50;             // szerokość podpórki
luz      = 0.4;            // luz na grubość tabliczki
warga    = 6;              // ile przedni zaczep zachodzi na tabliczkę
oparcie  = 78;             // długość oparcia pod tabliczką
stopa_y  = 90;             // tylna krawędź podstawy

$fn = 64;
n_mod = len(qr);
mod   = min(2.0, qr_maks / n_mod);   // bok modułu
qr_bok = mod * n_mod;

assert(mod >= 1.2, "moduł QR poniżej 1,2 mm - za długi link, telefon może nie odczytać");
assert((tab_szer - qr_bok)/2 >= 4*mod, "za mały jasny margines wokół kodu (min. 4 moduły)");
assert(y_naglowek - 1.5 - (qr_y + qr_bok/2) >= 4*mod - 1.2 && qr_y - qr_bok/2 - (y_linia1 + 5.5) >= 4*mod - 1.2, "napisy za blisko kodu");
assert(tab_gr - nfc_gl >= 1.4, "za cienko nad naklejką NFC");

module tabliczka() difference() {
    linear_extrude(tab_gr) offset(tab_r) offset(-tab_r) square([tab_szer, tab_wys]);
    translate([tab_szer/2, qr_y, -1]) cylinder(d = nfc_d, h = nfc_gl + 1);
}

module napis(t, y, r) translate([tab_szer/2, y]) text(t, size = r, font = czcionka, halign = "center", valign = "baseline");

module relief() translate([0, 0, tab_gr]) linear_extrude(relief) {
    napis(naglowek, y_naglowek, roz_naglowek);
    napis(linia1, y_linia1, roz_linie);
    napis(linia2, y_linia2, roz_linie);
    napis(nazwa, y_nazwa, roz_nazwa);
    // +0,03 mm: moduły stykające się rogiem łączą się, siatka zostaje szczelna
    translate([(tab_szer - qr_bok)/2, qr_y - qr_bok/2]) offset(delta = 0.03)
        for (w = [0:n_mod-1]) for (k = [0:n_mod-1]) if (qr[w][k] == 1)
            translate([k*mod, (n_mod-1-w)*mod]) square(mod);
}

// punkty osi wstęgi [y, z]; u = wzdłuż tabliczki, n = w stronę widza
u = [cos(kat), sin(kat)];  n = [-sin(kat), cos(kat)];
p1 = [9, 7];                                    // róg pod dolną krawędzią tabliczki
p0a = p1 + n*(tab_gr + luz + wst);
p0  = p0a + u*warga;
p2 = p1 + u*oparcie;
p3 = [stopa_y - wst/2, wst/2];
p4 = [wst, wst/2];

module odcinek(a, b) hull() { translate(a) circle(d = wst); translate(b) circle(d = wst); }
module profil() {
    odcinek(p0, p0a); odcinek(p0a, p1); odcinek(p1, p2); odcinek(p2, p3); odcinek(p3, p4); odcinek(p4, p1);
}
module podporka() linear_extrude(pod_szer) profil();

module ustaw_tabliczke() {
    // tabliczka stoi dolną krawędzią na zaczepie, tyłem leży na oparciu
    d = p1 + u*(wst/2) + n*(wst/2);
    translate([-tab_szer/2, d[0], d[1]]) rotate([kat, 0, 0]) children();
}

if (czesc == "tabliczka") tabliczka();
else if (czesc == "relief") relief();
else if (czesc == "podporka") podporka();
else {
    color("#2b2b2b") translate([-pod_szer/2, 0, 0]) rotate([90, 0, 90]) podporka();
    ustaw_tabliczke() { color("#f2f2f2") tabliczka(); }
    ustaw_tabliczke() { color("#1c1c1c") relief(); }
}
