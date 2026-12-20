// Widoki do instrukcji skladania (renderuje cad/instrukcja.py)
include <stojak.scad>
widok = "zestaw";

module etykieta(t, x, y) {
    color("black") translate([x, y, 0]) linear_extrude(0.6) text(t, size = 9, halign = "center", valign = "center",
        font = "Liberation Sans:style=Bold");
}

// wszystkie czesci zestawu rozlozone na stole, z oznaczeniami
module zestaw() {
    dx = 185;
    nazwy = ["L", "S", "P"];
    y2 = 3 * glebokosc + 40;          // rzad plyt srednich
    y3 = y2 + 2 * glebokosc + 40;     // rzad plyt gornych
    for (m = [0 : 2]) {
        u  = m == 1 ? uklad_B : uklad_A;
        ol = m > 0;            // otwory boczne z lewej
        op = m < 2;            // z prawej
        ox = m * dx;
        color("BurlyWood") translate([ox, 0, 0]) podstawa(u[0], ol, op, u = u);
        color("Peru") translate([ox, y2, 0]) srodek(u[1], w = szer_mod(u, 1), u = u);
        color("Sienna") translate([ox, y3, 0]) gora(u[2], m != 1, w = szer_mod(u, 2));
        etykieta(str(nazwy[m], "1"), ox + szer / 2, -16);
        etykieta(str(nazwy[m], "2"), ox + szer / 2, y2 - 16);
        etykieta(str(nazwy[m], "3"), ox + szer / 2, y3 - 16);
    }
    // kolki
    for (i = [0 : 15]) color("Ivory") translate([20 + i * 22, -55, 0]) kolek();
    etykieta("16 x kołek", 20 + 16 * 22 + 50, -55);
}

if (widok == "zestaw") zestaw();
else if (widok == "srodkowy") modul(uklad_B, true, true, rozsun = 30, z_atrapami = false);
else if (widok == "lewy") modul(uklad_A, false, true, rozsun = 30, z_atrapami = false, emb_gora = true);
else if (widok == "laczenie") stojak18(odstep = 45, z_atrapami = false);
else if (widok == "gotowy") stojak18();
else if (widok == "zapalniczka") difference() {
    modul(uklad_A, false, true, emb_gora = true);
    translate([gniazdo_x(0, 3) - 200, -10, -10]) cube([200, 200, 200]);   // przekroj w osi lewego gniazda
}
