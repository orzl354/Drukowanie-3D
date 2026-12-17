"""
Rysunek techniczny A3 jednego modułu stojaka (9 zapalniczek).

Wymiary są czytane ze stojak.scad, więc po zmianie parametrów wystarczy
uruchomić skrypt ponownie:

    python3 cad/rysunek.py

Wynik: rysunek/stojak-modul-A3.pdf i .png
Rzutowanie europejskie (metoda E, PN-EN ISO 5456-2), skala 1:1 na A3.
"""
import math
import re
import subprocess
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Polygon, Circle
from PIL import Image
import numpy as np

TU = Path(__file__).resolve().parent
PROJ = TU.parent
WYJ = PROJ / "rysunek"
WYJ.mkdir(exist_ok=True)

# ---------------------------------------------------------------------------
#  Parametry z pliku SCAD
# ---------------------------------------------------------------------------
scad = (TU / "stojak.scad").read_text()


def par(nazwa):
    m = re.search(rf"^{nazwa}\s*=\s*([0-9.]+)\s*;", scad, re.M)
    if not m:
        raise SystemExit(f"Nie znalazłem parametru {nazwa} w stojak.scad")
    return float(m.group(1))


KOL = int(par("kolumny"))
POD = par("podzialka")
GL = par("glebokosc")
H = par("plyta_h")
GN_GL = par("gniazdo_gl")
FG = par("faza_gniazda")
GN_X = par("zippo_szer") + par("luz_x")
GN_Y = par("zippo_grub") + par("luz_y")
GN_R = par("zippo_r")
KD = par("kolek_d")
KL = par("kolek_l")
OTW_D = KD + par("luz_kolka")
OTW_GL = KL / 2 + 1
R_PL = par("promien")
F_PL = par("faza")

SZER = KOL * POD
Y_TYL = 2.5 * GL
KOLKI_PS = [((i + 0.5) * POD, Y_TYL) for i in (0, KOL - 1)]        # podstawa-środek
KOLKI_SG = [(i * POD, Y_TYL) for i in range(1, KOL)]                # środek-góra
KOLKI_BOK = [1.5 * GL, 2.5 * GL]                                     # moduł-moduł
BOCZNE = False   # True = rysunek podstawy L (wersja 18 szt.), False = samodzielny stojak na 9 szt.

# ---------------------------------------------------------------------------
#  Arkusz: 1 jednostka = 1 mm na papierze
# ---------------------------------------------------------------------------
plt.rcParams["lines.scale_dashes"] = False
plt.rcParams["font.family"] = "DejaVu Sans"
MM = 72 / 25.4                       # punkty na mm
GRUBA = 0.5 * MM                     # linia ciągła gruba (kontury)
CIENKA = 0.25 * MM                   # wymiarowa, kreskowanie, osie
KRESKA = (0, (3 * MM, 1.2 * MM))     # linia kreskowa (niewidoczne krawędzie)
OSIOWA = (0, (12 * MM, 1.5 * MM, 1 * MM, 1.5 * MM))
FS = 3.5 * MM * 0.95                 # wysokość pisma 3.5 mm
FS_MALE = 2.5 * MM

fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 420)
ax.set_ylim(0, 297)
ax.set_aspect("equal")
ax.axis("off")


def linia(pts, lw=GRUBA, ls="-", kolor="k", z=3):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=kolor, lw=lw, ls=ls, solid_capstyle="butt",
            dash_capstyle="butt", zorder=z)


def tekst(x, y, s, fs=FS, ha="center", va="center", rot=0, **kw):
    ax.text(x, y, s, fontsize=fs, ha=ha, va=va, rotation=rot, zorder=6, **kw)


def zaokr_prost(x0, y0, w, h, r, n=8):
    """Punkty prostokąta z zaokrąglonymi narożnikami (x0,y0 = lewy dolny róg)."""
    pts = []
    for cx, cy, a0 in [(x0 + w - r, y0 + r, -90), (x0 + w - r, y0 + h - r, 0),
                       (x0 + r, y0 + h - r, 90), (x0 + r, y0 + r, 180)]:
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    pts.append(pts[0])
    return pts


def os_pozioma(x1, x2, y):
    linia([(x1, y), (x2, y)], CIENKA, OSIOWA)


def os_pionowa(x, y1, y2):
    linia([(x, y1), (x, y2)], CIENKA, OSIOWA)


def grot(x, y, kier):
    """Strzałka wymiarowa: grot w punkcie (x,y), skierowany w kierunku kier (wektor)."""
    dx, dy = kier
    d = math.hypot(dx, dy)
    dx, dy = dx / d, dy / d
    L, W = 3.0, 0.9
    p = [(x, y), (x - L * dx - W * dy, y - L * dy + W * dx), (x - L * dx + W * dy, y - L * dy - W * dx)]
    ax.add_patch(Polygon(p, closed=True, color="k", lw=0, zorder=5))


def wym_poz(x1, x2, y_obj, y_wym, s=None, y_obj2=None, tekst_x=None):
    """Wymiar poziomy. y_obj / y_obj2 - skąd wychodzą linie pomocnicze."""
    y_obj2 = y_obj if y_obj2 is None else y_obj2
    zn = 1 if y_wym > y_obj else -1
    for x, yo in ((x1, y_obj), (x2, y_obj2)):
        linia([(x, yo + zn * 1.0), (x, y_wym + zn * 2.0)], CIENKA)
    s = s if s is not None else fmt(abs(x2 - x1))
    if abs(x2 - x1) >= 10:
        linia([(x1, y_wym), (x2, y_wym)], CIENKA)
        grot(x1, y_wym, (-1, 0)); grot(x2, y_wym, (1, 0))
    else:                                     # za ciasno - groty od zewnątrz
        linia([(x1 - 6, y_wym), (x2 + 6, y_wym)], CIENKA)
        grot(x1, y_wym, (1, 0)); grot(x2, y_wym, (-1, 0))
    tx = (x1 + x2) / 2 if tekst_x is None else tekst_x
    tekst(tx, y_wym + 0.8, s, va="bottom")


def wym_pion(y1, y2, x_obj, x_wym, s=None, x_obj2=None, tekst_y=None):
    """Wymiar pionowy, opis czytany od prawej strony (obrócony o 90°)."""
    x_obj2 = x_obj if x_obj2 is None else x_obj2
    zn = 1 if x_wym > x_obj else -1
    for y, xo in ((y1, x_obj), (y2, x_obj2)):
        linia([(xo + zn * 1.0, y), (x_wym + zn * 2.0, y)], CIENKA)
    s = s if s is not None else fmt(abs(y2 - y1))
    if abs(y2 - y1) >= 10:
        linia([(x_wym, y1), (x_wym, y2)], CIENKA)
        grot(x_wym, y1, (0, -1)); grot(x_wym, y2, (0, 1))
    else:
        linia([(x_wym, y1 - 6), (x_wym, y2 + 6)], CIENKA)
        grot(x_wym, y1, (0, 1)); grot(x_wym, y2, (0, -1))
    ty = (y1 + y2) / 2 if tekst_y is None else tekst_y
    ax.text(x_wym - 0.8, ty, s, fontsize=FS, ha="center", va="bottom", rotation=90, zorder=6)


def odnosnik(x0, y0, x1, y1, s, ha="left", kropka=False):
    """Linia odniesienia z opisem na półce."""
    linia([(x0, y0), (x1, y1)], CIENKA)
    if kropka:
        ax.add_patch(Circle((x0, y0), 0.6, color="k", zorder=5))
    else:
        grot(x0, y0, (x0 - x1, y0 - y1))
    dl = 3.2 * len(s) * 0.55 + 2
    x2 = x1 + dl if ha == "left" else x1 - dl
    linia([(x1, y1), (x2, y1)], CIENKA)
    tekst(min(x1, x2) + 1, y1 + 0.8, s, ha="left", va="bottom")


def fmt(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def kreskuj(poly, kat=45, odstep=2.5, z=1):
    """Kreskowanie przekroju: linie cienkie pod kątem, przycięte do wielokąta."""
    patch = Polygon(poly, closed=True, fill=False, lw=0)
    ax.add_patch(patch)
    xs, ys = zip(*poly)
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    R = math.hypot(max(xs) - min(xs), max(ys) - min(ys))
    a = math.radians(kat)
    d = (math.cos(a), math.sin(a))
    n = (-d[1], d[0])
    seg = []
    k = -R
    while k <= R:
        px, py = cx + n[0] * k, cy + n[1] * k
        seg.append([(px - d[0] * R, py - d[1] * R), (px + d[0] * R, py + d[1] * R)])
        k += odstep
    lc = LineCollection(seg, colors="k", linewidths=CIENKA * 0.8, zorder=z)
    ax.add_collection(lc)
    lc.set_clip_path(patch)


def pozycja(x, y, nr, x0, y0):
    """Numer pozycji w kółku + linia odniesienia zakończona kropką na części."""
    r = 4
    d = math.hypot(x0 - x, y0 - y)
    linia([(x + (x0 - x) * r / d, y + (y0 - y) * r / d), (x0, y0)], CIENKA)
    ax.add_patch(Circle((x0, y0), 0.7, color="k", zorder=5))
    ax.add_patch(Circle((x, y), r, fill=False, lw=CIENKA, zorder=5))
    tekst(x, y, str(nr), fs=FS * 1.15)


# ---------------------------------------------------------------------------
#  Ramka i tabliczka
# ---------------------------------------------------------------------------
linia([(20, 10), (410, 10), (410, 287), (20, 287), (20, 10)], 0.7 * MM)

TB_X0, TB_Y0, TB_X1, TB_Y1 = 230, 10, 410, 52
linia([(TB_X0, TB_Y0), (TB_X0, TB_Y1), (TB_X1, TB_Y1)], GRUBA)
for y in (24, 38):
    linia([(TB_X0, y), (TB_X1, y)], CIENKA)
for x, y0, y1 in ((290, 10, 38), (340, 10, 38), (375, 10, 38)):
    linia([(x, y0), (x, y1)], CIENKA)


def pole(x, y, etykieta, wartosc, fs=FS):
    tekst(x + 1.5, y + 11, etykieta, fs=FS_MALE * 0.9, ha="left", va="top", color="0.35")
    tekst(x + 1.5, y + 4.5, wartosc, fs=fs, ha="left", va="center")


tekst((TB_X0 + TB_X1) / 2, 45.5, "STOJAK NA ZAPALNICZKI ZIPPO", fs=FS * 1.45, weight="bold")
tekst((TB_X0 + TB_X1) / 2, 40.5, "NA 9 SZT. — ZŁOŻENIE", fs=FS * 1.0)
pole(230, 24, "Rysował", "Tomek")
pole(290, 24, "Data", "2026-12-17")
pole(340, 24, "Skala", "1:1")
pole(375, 24, "Arkusz", "A3")
pole(230, 10, "Materiał", "PLA / PLA Matte")
pole(290, 10, "Nr rysunku", "D3D-SZ-01 R1", fs=FS * 0.95)
pole(340, 10, "Rzutowanie", "")
pole(375, 10, "Tol. ogólne", "±0,2")

# symbol rzutowania europejskiego (metoda E): stożek, a widok z lewej po jego prawej
sx, sy = 347, 12.0
linia([(sx, sy + 1.2), (sx + 8, sy), (sx + 8, sy + 6), (sx, sy + 4.8), (sx, sy + 1.2)], CIENKA * 1.4)
ax.add_patch(Circle((sx + 17, sy + 3), 3.0, fill=False, lw=CIENKA * 1.4, zorder=5))
ax.add_patch(Circle((sx + 17, sy + 3), 1.7, fill=False, lw=CIENKA * 1.4, zorder=5))

# lista części
LC_Y0 = 52
wiersze = [
    ("4", "Kołek Ø6×30", "4", "PLA / buk", "kolek.stl lub kołek meblowy"),
    ("3", "Płyta górna", "1", "PLA", "gora.stl"),
    ("2", "Płyta środkowa", "1", "PLA", "srodek.stl"),
    ("1", "Podstawa", "1", "PLA", "podstawa_L.stl" if BOCZNE else "podstawa.stl"),
    ("Poz.", "Nazwa", "Ilość", "Materiał", "Uwagi"),
]
kol_x = [230, 242, 285, 305, 330, 410]
wys = 6
for i, w in enumerate(wiersze):
    y = LC_Y0 + i * wys
    linia([(230, y + wys), (410, y + wys)], GRUBA if i == len(wiersze) - 1 else CIENKA)
    for j, s in enumerate(w):
        tekst((kol_x[j] + kol_x[j + 1]) / 2 if j in (0, 2) else kol_x[j] + 1.5, y + wys / 2, s,
              fs=FS_MALE * 1.1, ha="center" if j in (0, 2) else "left",
              weight="bold" if i == len(wiersze) - 1 else "normal")
for x in kol_x:
    linia([(x, LC_Y0), (x, LC_Y0 + wys * len(wiersze))], CIENKA if x not in (230, 410) else GRUBA)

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
for y in (KOLKI_BOK if BOCZNE else []):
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
if BOCZNE:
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
    "6. Wersja 18 szt.: podstawy L i P z kołkami bocznymi." if not BOCZNE else
    "6. Podstawa P: otwory boczne po lewej stronie.",
]
for i, s in enumerate(uwagi):
    tekst(240, 132 - i * 5.0, s, fs=FS_MALE * 1.05, ha="left", weight="bold" if i == 0 else "normal")

# ---------------------------------------------------------------------------
#  WIDOK IZOMETRYCZNY (render z OpenSCAD, bez skali)
# ---------------------------------------------------------------------------
iso_png = WYJ / "_iso.png"
subprocess.run(["xvfb-run", "-a", "openscad", "-D", 'czesc="modul"', "--imgsize=2400,1800",
                "--colorscheme=Tomorrow", "--camera=0,0,0,55,0,330,500", "--viewall", "--autocenter",
                "-o", str(iso_png), str(TU / "stojak.scad")],
               check=True, capture_output=True)
img = Image.open(iso_png).convert("RGB")
iso_png.unlink()
a = np.asarray(img).astype(int)
tlo = a[0, 0]
maska = np.abs(a - tlo).sum(axis=2) > 12
ys_, xs_ = np.where(maska)
a = a[ys_.min():ys_.max() + 1, xs_.min():xs_.max() + 1]
a[np.abs(a - tlo).sum(axis=2) <= 12] = 255
h_px, w_px = a.shape[:2]
IX1, IY0, IW_MAX, IH_MAX = 406, 88, 70, 52
iw = IW_MAX
ih = iw * h_px / w_px
if ih > IH_MAX:
    ih = IH_MAX
    iw = ih * w_px / h_px
ax.imshow(a.astype(np.uint8), extent=(IX1 - iw, IX1, IY0, IY0 + ih), zorder=2, interpolation="lanczos")
tekst(IX1 - iw / 2, IY0 + ih + 3, "widok izometryczny (bez skali)", fs=FS_MALE * 0.95, color="0.35")

fig.savefig(WYJ / "stojak-modul-A3.pdf")
fig.savefig(WYJ / "stojak-modul-A3.png", dpi=200)
print("Zapisano:", WYJ / "stojak-modul-A3.pdf")
