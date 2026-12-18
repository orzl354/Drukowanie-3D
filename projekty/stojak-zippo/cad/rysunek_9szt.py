"""
Rysunek techniczny A3 stojaka na 9 zapalniczek (jeden moduł 3-3-3), skala 1:1.

    python3 cad/rysunek_9szt.py

Wynik: rysunek/stojak-9szt-A3.pdf i .png
"""
import rysunek_wspolne as W
from rysunek_wspolne import *

fig, ax = W.nowy_arkusz()
ramka_i_tabliczka("NA 9 SZT. — ZŁOŻENIE", "1:1", "D3D-SZ-01 R1", "2026-12-17", [
    ("1", "Podstawa", "1", "PLA", "podstawa.stl"),
    ("2", "Płyta środkowa", "1", "PLA", "srodek.stl"),
    ("3", "Płyta górna", "1", "PLA", "gora.stl"),
    ("4", "Kołek Ø6×30", "4", "PLA / buk", "kolek.stl / meblowy"),
])

# ---------------------------------------------------------------------------
#  UKŁAD ARKUSZA (metoda E): widok z przodu u góry, widok z góry pod nim,
#  przekrój A-A (patrzymy od lewej) na prawo od widoku z przodu.
# ---------------------------------------------------------------------------
FX, FY = 42, 172        # widok z przodu: punkt x=0, z=0 modułu
TX, TY = FX, 44         # widok z góry:   punkt x=0, y=0 (przód modułu na dole)
SX, SY = 268, FY        # przekrój A-A:   punkt y=tył, z=0

# ---------------------------------------------------------------------------
#  WIDOK Z PRZODU  (patrzymy w stronę +Y)
# ---------------------------------------------------------------------------
for s in range(3):      # trzy płyty, z przodu każda widoczna na całej szerokości
    linia([(FX, FY + s * H), (FX + SZER, FY + s * H), (FX + SZER, FY + (s + 1) * H),
           (FX, FY + (s + 1) * H), (FX, FY + s * H)])
    gora_z = FY + (s + 1) * H
    for i in range(KOL):
        cx = FX + (i + 0.5) * POD
        x1, x2 = cx - GN_X / 2, cx + GN_X / 2
        linia([(x1, gora_z), (x1, gora_z - GN_GL), (x2, gora_z - GN_GL), (x2, gora_z)], CIENKA * 1.2, KRESKA)
        os_pionowa(cx, gora_z - GN_GL - 2, gora_z + 3)

x_srodki = [FX + (i + 0.5) * POD for i in range(KOL)]
wym_poz(FX, FX + SZER, FY + 3 * H, FY + 3 * H + 17)
wym_poz(x_srodki[0], x_srodki[1], FY + 3 * H + 3, FY + 3 * H + 9)
wym_pion(FY, FY + 3 * H, FX, FX - 17)
for s in range(3):
    wym_pion(FY + s * H, FY + (s + 1) * H, FX, FX - 8)
# głębokość gniazda - wyjątkowo na krawędziach niewidocznych, żeby nie robić kolejnego przekroju
wym_pion(FY + 3 * H - GN_GL, FY + 3 * H, x_srodki[2] + GN_X / 2, FX + SZER + 9)
tekst(FX + SZER / 2, FY + 3 * H + 27, "WIDOK Z PRZODU", fs=FS * 1.1, weight="bold")

# ---------------------------------------------------------------------------
#  WIDOK Z GÓRY  (pod widokiem z przodu, przód modułu na dole)
# ---------------------------------------------------------------------------
linia(zaokr_prost(TX, TY, SZER, 3 * GL, R_PL))
for s in (1, 2):        # krawędzie schodków
    linia([(TX, TY + s * GL), (TX + SZER, TY + s * GL)])
for s in range(3):
    cy = TY + (s + 0.5) * GL
    for i in range(KOL):
        cx = TX + (i + 0.5) * POD
        linia(zaokr_prost(cx - GN_X / 2, cy - GN_Y / 2, GN_X, GN_Y, GN_R))
        linia(zaokr_prost(cx - GN_X / 2 - FG, cy - GN_Y / 2 - FG, GN_X + 2 * FG, GN_Y + 2 * FG, GN_R + FG),
              CIENKA * 1.6)
        os_pozioma(cx - GN_X / 2 - 3, cx + GN_X / 2 + 3, cy)
        os_pionowa(cx, cy - GN_Y / 2 - 3, cy + GN_Y / 2 + 3)

# otwory na kołki - pod płytami, więc linią kreskową
for (x, y) in KOLKI_PS + KOLKI_SG:
    ax.add_patch(Circle((TX + x, TY + y), OTW_D / 2, fill=False, lw=CIENKA * 1.2, ls=KRESKA, zorder=4))
# boczne otwory łączące moduły (podstawa L, prawy bok)
for y in []:   # wersja 9 szt. nie ma otworów bocznych
    x1 = TX + SZER - OTW_GL
    linia([(TX + SZER, TY + y - OTW_D / 2), (x1, TY + y - OTW_D / 2), (x1, TY + y + OTW_D / 2),
           (TX + SZER, TY + y + OTW_D / 2)], CIENKA * 1.2, KRESKA)
    os_pozioma(x1 - 3, TX + SZER + 3, TY + y)

# ślad płaszczyzny przekroju A-A: przez środek lewej kolumny, patrzymy w stronę +X
ax_x = TX + 0.5 * POD
linia([(ax_x, TY - 5), (ax_x, TY + 3 * GL + 5)], CIENKA, OSIOWA)
for ye, zn in ((TY - 5, 1), (TY + 3 * GL + 5, -1)):
    linia([(ax_x, ye), (ax_x, ye + zn * 5)], GRUBA * 1.4)
    linia([(ax_x, ye), (ax_x + 7, ye)], CIENKA)
    grot(ax_x + 7, ye, (1, 0))
    tekst(ax_x + 9.5, ye, "A", fs=FS * 1.3, ha="left", weight="bold")

# wymiary: głębokość modułu i schodków (lewa strona)
wym_pion(TY, TY + 3 * GL, TX, TX - 17)
for s in range(3):
    wym_pion(TY + s * GL, TY + (s + 1) * GL, TX, TX - 8)
# gniazdo (prawy dolny róg)
cx, cy = TX + 2.5 * POD, TY + 0.5 * GL
wym_poz(cx - GN_X / 2, cx + GN_X / 2, cy - GN_Y / 2, TY - 9)
wym_pion(cy - GN_Y / 2, cy + GN_Y / 2, cx + GN_X / 2, TX + SZER + 9)
wym_pion(TY, cy, TX + SZER, TX + SZER + 20)
# Położenia w Y kołków i bocznych otworów nie są wymiarowane osobno: leżą w osiach
# gniazd (łańcuch 32 + 16), co mówi uwaga 2 - mniej wymiarów, mniej szans na sprzeczność.
# kołki: położenie w X, wymiary od lewej krawędzi (między widokiem z góry a widokiem z przodu)
xs = sorted({x for x, _ in KOLKI_PS + KOLKI_SG})
for k, x in enumerate(xs):
    wym_poz(TX, TX + x, TY + 3 * GL, TY + 3 * GL + 5.5 + 5.5 * k, y_obj2=TY + Y_TYL + OTW_D / 2)

# opisy na półkach - w pasach między rzędami gniazd, żeby nic nie nachodziło
pas01 = TY + GL - 6.5          # pas między 1. a 2. rzędem gniazd
pas12 = TY + 2 * GL - 6.5      # pas między 2. a 3. rzędem

def opis(xg, yg, x_polki, y_polki, s, w_prawo=True):
    """Linia odniesienia zakończona grotem w (xg, yg) + półka z tekstem."""
    dl = len(s) * 1.95 + 2
    linia([(xg, yg), (x_polki, y_polki)], CIENKA)
    grot(xg, yg, (xg - x_polki, yg - y_polki))
    x2 = x_polki + dl if w_prawo else x_polki - dl
    linia([(x_polki, y_polki), (x2, y_polki)], CIENKA)
    tekst(min(x_polki, x2) + 1, y_polki + 0.7, s, ha="left", va="bottom")

r45 = GN_R * (1 - math.cos(math.radians(45)))
opis(TX + 0.5 * POD + GN_X / 2 - r45, TY + 0.5 * GL + GN_Y / 2 - r45, TX + 0.5 * POD + GN_X / 2 + 6, pas01,
     f"9× R{fmt(GN_R)}, faza {fmt(FG)}×45°")
if False:      # otwory boczne tylko w wersji 18 szt.
    opis(TX + SZER - 8, TY + KOLKI_BOK[0] - OTW_D / 2, TX + SZER - 12, pas01,
         f"2× Ø{fmt(OTW_D)} gł. {fmt(OTW_GL)} (bok)", w_prawo=False)
xk = KOLKI_SG[0][0]
d45 = OTW_D / 2 * math.cos(math.radians(45))
opis(TX + xk + d45, TY + Y_TYL - d45, TX + xk + 6, pas12, f"4× Ø{fmt(OTW_D)} gł. {fmt(OTW_GL)}")
tekst(TX + SZER / 2, TY - 19, "WIDOK Z GÓRY", fs=FS * 1.1, weight="bold")

# ---------------------------------------------------------------------------
#  PRZEKRÓJ A-A  (płaszczyzna x = środek lewej kolumny, patrzymy w stronę +X,
#  więc przód modułu jest po PRAWEJ)
# ---------------------------------------------------------------------------
def P(y, z):
    return (SX + (3 * GL - y), SY + z)


def wyciecie_gora(yc, w, z_gora, gl, faza=0.0):
    """Wcięcie od góry (gniazdo / otwór); punkty idą w stronę malejącego y (na arkuszu w prawo)."""
    return [P(yc + w / 2 + faza, z_gora), P(yc + w / 2, z_gora - faza), P(yc + w / 2, z_gora - gl),
            P(yc - w / 2, z_gora - gl), P(yc - w / 2, z_gora - faza), P(yc - w / 2 - faza, z_gora)]


gy = [(s + 0.5) * GL for s in range(3)]   # środki gniazd w Y
yk = KOLKI_PS[0][1]                        # kołek podstawa-środek leży w płaszczyźnie przekroju

# poz. 1 - podstawa (y 0..3GL, z 0..H): od góry otwór na kołek i gniazdo 1. rzędu
podstawa = [P(3 * GL, 0), P(3 * GL, H)]
podstawa += wyciecie_gora(yk, OTW_D, H, OTW_GL)
podstawa += wyciecie_gora(gy[0], GN_Y, H, GN_GL, FG)
podstawa += [P(0, H), P(0, 0)]

# poz. 2 - środek (y GL..3GL, z H..2H): od góry gniazdo, od dołu otwór na kołek
srodek = [P(3 * GL, H), P(3 * GL, 2 * H)]
srodek += wyciecie_gora(gy[1], GN_Y, 2 * H, GN_GL, FG)
srodek += [P(GL, 2 * H), P(GL, H)]
srodek += [P(yk - OTW_D / 2, H), P(yk - OTW_D / 2, H + OTW_GL), P(yk + OTW_D / 2, H + OTW_GL), P(yk + OTW_D / 2, H)]

# poz. 3 - góra (y 2GL..3GL, z 2H..3H)
gora = [P(3 * GL, 2 * H), P(3 * GL, 3 * H)]
gora += wyciecie_gora(gy[2], GN_Y, 3 * H, GN_GL, FG)
gora += [P(2 * GL, 3 * H), P(2 * GL, 2 * H)]

# sąsiednie części kreskuje się w przeciwnych kierunkach albo z innym odstępem
for poly, kat, odst in ((podstawa, 45, 3.0), (srodek, -45, 3.0), (gora, 45, 1.8)):
    kreskuj(poly, kat, odst)
    linia(poly + [poly[0]])

# poz. 4 - kołek: części pełnych typu kołek/wałek w przekroju podłużnym się NIE kreskuje
kz0 = H - KL / 2
kol = [P(yk + KD / 2, kz0), P(yk + KD / 2, kz0 + KL), P(yk - KD / 2, kz0 + KL), P(yk - KD / 2, kz0)]
ax.add_patch(Polygon(kol, closed=True, facecolor="white", edgecolor="k", lw=GRUBA, zorder=4))
os_pionowa(P(yk, 0)[0], SY + kz0 - 3, SY + kz0 + KL + 3)
for s in range(3):
    os_pionowa(P(gy[s], 0)[0], SY + (s + 1) * H - GN_GL - 3, SY + (s + 1) * H + 4)

# wymiary przekroju (wysokości i gniazda są już w widoku z przodu)
wym_poz(P(3 * GL, 0)[0], P(0, 0)[0], SY, SY - 12)

# numery pozycji
xb = P(0, 0)[0] + 16
pozycja(xb, SY + 12, 1, P(GL * 0.25, 0)[0], SY + 12)
pozycja(xb, SY + H + 15, 2, P(GL * 1.15, 0)[0], SY + H + 15)
pozycja(xb, SY + 2 * H + 15, 3, P(GL * 2.12, 0)[0], SY + 2 * H + 12)
pozycja(SX - 18, SY + 2 * H + 10, 4, P(yk, 0)[0], SY + H + 9)

tekst(SX + 1.5 * GL, SY + 3 * H + 12, "PRZEKRÓJ A-A", fs=FS * 1.1, weight="bold")

# ---------------------------------------------------------------------------
#  UWAGI
# ---------------------------------------------------------------------------
uwagi = [
    "UWAGI:",
    f"1. Niewymiarowane fazy krawędzi płyt {fmt(F_PL)}×45°,",
    f"    pionowe krawędzie płyt R{fmt(R_PL)}.",
    f"2. Gniazdo {fmt(GN_X)}×{fmt(GN_Y)} = Zippo {fmt(par('zippo_szer'))}×{fmt(par('zippo_grub'))}"
    f" + luz {fmt(par('luz_x'))} / {fmt(par('luz_y'))}.",
    "3. Kołki leżą w osiach gniazd.",
    "4. Gniazdo sprawdzone wydrukiem test_gniazdo (2026-12-17).",
    "5. Druk bez podpór, płyty spodem do stołu.",
    "6. Wersja 18 szt. (3 moduły): rysunek D3D-SZ-02.",
]
for i, s in enumerate(uwagi):
    tekst(240, 132 - i * 5.0, s, fs=FS_MALE * 1.05, ha="left", weight="bold" if i == 0 else "normal")


wstaw_render("modul", "0,0,0,55,0,330,500", 406, 88, 70, 52)
zapisz("stojak-9szt-A3")
