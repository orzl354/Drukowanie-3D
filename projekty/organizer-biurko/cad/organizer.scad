// Płaski organizer na biurko: zegarek, 2 telefony, 2x AirPods Pro. Wymiary w mm.
// Jeden kawałek 223 x 255 x 2,4 mm (stół A1: 256 x 256). Druk: spodem na stole, bez podpór, BEZ brimu.
// Układ ze zdjęcia Tomka: zegarek po lewej na całej długości, telefony pionowo na dole, AirPodsy nad nimi.

czesc = "druk";             // druk (obrócony, długi bok wzdłuż X) | uzycie | telefony (tacka tylko na 2 telefony)

// --- gniazda [szerokość, wysokość]: wymiary od Tomka, zaokrąglone w górę, więc bez dodatkowego luzu ---
telefon = [80, 160];
airpods = [70, 60];
zegarek_szer = 55;          // długość gniazda zegarka wynika z długości tacki

// --- tacka ---
dlugosc = 255;
scianka = 2.0;              // wszystkie ścianki: obramówka i przegrody
dno = 1.0;  wysokosc = 2.4;
faza = 0.4;                 // łagodne krawędzie u góry, „stopa słonia” na dole
r_zew = 10;  r_tel = 8;  r_air = 12;  r_zeg = 8;

$fn = 96;
S = 4*scianka + zegarek_szer + 2*telefon[0];       // szerokość: 223
gz = [zegarek_szer, dlugosc - 2*scianka];
x_tel = [2*scianka + zegarek_szer, 3*scianka + zegarek_szer + telefon[0]];
y_gora = 2*scianka + telefon[1];                   // początek strefy AirPodsów
h_gora = dlugosc - scianka - y_gora;               // jej wysokość
gniazda = [                                        // [pozycja, wymiar, promień]
    [[scianka, scianka], gz, r_zeg],
    for (x = x_tel) [[x, scianka], telefon, r_tel],
    for (x = x_tel) [[x + (telefon[0] - airpods[0])/2, y_gora + (h_gora - airpods[1])/2], airpods, r_air]
];

assert(dlugosc <= 255 && S <= 245, "tacka nie mieści się na stole A1");
assert(h_gora >= airpods[1], "AirPodsy nie mieszczą się nad telefonami");
assert(scianka - 2*faza >= 0.8, "ścianka po fazach za cienka");

module pr(w, r) translate([r, r]) offset(r) square([w[0] - 2*r, w[1] - 2*r]);
module plaster(z, w, r, o) translate([0, 0, z]) linear_extrude(0.001) offset(delta = o) pr(w, r);
module plyta(w) hull() {
    plaster(0, w, r_zew, -faza);  plaster(faza, w, r_zew, 0);
    plaster(wysokosc - faza, w, r_zew, 0);  plaster(wysokosc - 0.001, w, r_zew, -faza);
}
module gniazdo(p, w, r) translate([p[0], p[1], 0]) {
    translate([0, 0, dno]) linear_extrude(wysokosc) pr(w, r);
    hull() { plaster(wysokosc - faza, w, r, 0); plaster(wysokosc + 0.01, w, r, faza); }
}
module tacka(w, lista) difference() { plyta(w); for (g = lista) gniazdo(g[0], g[1], g[2]); }
module organizer() tacka([S, dlugosc], gniazda);
// sam wycinek z telefonami: te same gniazda, ścianki 2 mm dookoła
module telefony() tacka([3*scianka + 2*telefon[0], 2*scianka + telefon[1]],
    [for (i = [0, 1]) [[scianka + i*(telefon[0] + scianka), scianka], telefon, r_tel]]);

if (czesc == "druk") rotate(-90) organizer();
else if (czesc == "uzycie") organizer();
else if (czesc == "telefony") telefony();
echo(str("ORGANIZER ", S, " x ", dlugosc, " x ", wysokosc, ", gniazdo zegarka ", gz, ", strefa AirPods ", h_gora));
