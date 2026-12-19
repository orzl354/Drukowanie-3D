"""
Wspólne narzędzia do rysunków technicznych stojaka (arkusz A3, rzutowanie europejskie).
Używa go rysunek_18szt.py (kolejne arkusze mogą korzystać z tych samych narzędzi).

Parametry są czytane ze stojak.scad, więc rysunki zawsze zgadzają się z modelem.
Na arkuszu 1 jednostka = 1 mm papieru. Przy skali innej niż 1:1 ustaw SKALA
(ustaw_skale), a wymiary same przeliczą się na rzeczywiste.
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

# Pochylone gniazdo (jak w stojak.scad): kąt, warga, położenie dna względem schodka
KAT = math.radians(par("kat_pochylenia"))
EMB_X = max(GN_X, par("emblemat_szer") + par("luz_emblemat"))
EMB_Y = max(GN_Y, par("emblemat_grub") + par("luz_emblemat"))
EMB_Z = par("emblemat_od_dolu")
GN_MAX_Y = max(GN_Y, EMB_Y)
GN_Y0 = par("scianka_przod") + GN_MAX_Y / 2 * math.cos(KAT)      # środek dna od przodu schodka
GN_Z0 = -(GN_GL + GN_Y / 2 * math.sin(KAT))                       # środek dna pod górą płyty
GN_GL_MAX = GN_GL + GN_Y * math.sin(KAT)                          # najgłębszy punkt kieszeni
OP_H, OP_SZ, OP_GR = par("oparcie_h"), par("oparcie_szer"), par("oparcie_gr")   # oparcie nad płytą


def sciana_y(yp, z):
    """y ściany kieszeni (y' = yp w układzie zapalniczki) na wysokości z (względem góry płyty)."""
    zp = (z - GN_Z0 + yp * math.sin(KAT)) / math.cos(KAT)
    return GN_Y0 + yp * math.cos(KAT) + zp * math.sin(KAT)


def pkt_gniazda(yp, zp):
    """Punkt w układzie zapalniczki (y' w poprzek, z' wzdłuż osi, od środka dna) -> (y, z) schodka."""
    return (GN_Y0 + yp * math.cos(KAT) + zp * math.sin(KAT), GN_Z0 - yp * math.sin(KAT) + zp * math.cos(KAT))


def kieszen_yz_E(faza=None, oparcie=True):
    """Gniazdo schodkowe E w przekroju: dolne EMB_Z mm o zwykłej szerokości, wyżej szersze."""
    f = FG if faza is None else faza
    ge, gn = EMB_Y, GN_Y
    if oparcie:
        tyl = [(sciana_y(ge / 2 + OP_GR, 0), 0), (sciana_y(ge / 2 + OP_GR, OP_H), OP_H), (sciana_y(ge / 2, OP_H), OP_H)]
    else:
        tyl = [(sciana_y(ge / 2, 0) + f, 0), (sciana_y(ge / 2, -f), -f)]
    return tyl + [pkt_gniazda(ge / 2, EMB_Z), pkt_gniazda(gn / 2, EMB_Z), pkt_gniazda(gn / 2, 0),
                  pkt_gniazda(-gn / 2, 0), pkt_gniazda(-gn / 2, EMB_Z), pkt_gniazda(-ge / 2, EMB_Z),
                  (sciana_y(-ge / 2, -f), -f), (sciana_y(-ge / 2, 0) - f, 0)]


def kieszen_yz(gw=None, faza=None, oparcie=False):
    """Obrys kieszeni w przekroju (y od przodu schodka, z od góry płyty, w dół ujemne),
    punkty w kolejności MALEJĄCEGO y: tył -> dno -> przód (z fazą).
    oparcie=True: tył bez fazy, ściana przechodzi w oparcie wystające OP_H ponad płytę."""
    gw = GN_Y if gw is None else gw
    f = FG if faza is None else faza
    s_, c_ = math.sin(KAT), math.cos(KAT)
    tyl_dol = (GN_Y0 + gw / 2 * c_, GN_Z0 - gw / 2 * s_)
    prz_dol = (GN_Y0 - gw / 2 * c_, GN_Z0 + gw / 2 * s_)
    if oparcie:
        tyl = [(sciana_y(gw / 2 + OP_GR, 0), 0), (sciana_y(gw / 2 + OP_GR, OP_H), OP_H),
               (sciana_y(gw / 2, OP_H), OP_H)]
    else:
        tyl = [(sciana_y(gw / 2, 0) + f, 0), (sciana_y(gw / 2, -f), -f)]
    return tyl + [tyl_dol, prz_dol, (sciana_y(-gw / 2, -f), -f), (sciana_y(-gw / 2, 0) - f, 0)]


SZER = KOL * POD
# piramida: płyty zwężają się ku górze (szerokość zależy od liczby gniazd w rzędzie)
PIRAMIDA = "piramida      = true" in scad
BOK_PIR = par("bok_piramidy")


def szer_plyty(n):
    return min(SZER, (n - 1) * POD + max(GN_X, EMB_X) + 2 * BOK_PIR) if PIRAMIDA else SZER


def x0_plyty(n):
    return (SZER - szer_plyty(n)) / 2


PELNA_SREDNIA = "pelna_srednia = true" in scad


def szer_mod(u, s):
    """Jak w SCAD: dwa najniższe piętra pełnej szerokości (pelna_srednia), wyżej płyta
    nie węższa od tych, które na niej leżą."""
    if PELNA_SREDNIA and s <= 1:
        return SZER
    return max(szer_plyty(u[k]) for k in range(s, 3))


def x0_mod(u, s):
    return (SZER - szer_mod(u, s)) / 2


# kształt płyty średniej (ścięte rogi, zaokrąglone) - jak ksztalt_sredniej() w SCAD
SC_BOK, SC_MARG, SC_PX, SC_PY, SC_R = (par("sc_bok_przod"), par("sc_margines"), par("sc_przod_x"),
                                       par("sc_przod_y"), par("sc_r"))
_m = re.search(r"kolki_ps_pir = \[\[(\d+), glebokosc \+ (\d+)\]", scad)
KOLKI_PS_PIR = [(float(_m.group(1)), GL + float(_m.group(2))), (SZER - float(_m.group(1)), GL + float(_m.group(2)))]


def kps(u):
    return KOLKI_PS_PIR if u[2] < u[1] else KOLKI_PS


def ksztalt_sredniej(u):
    """Obrys płyty średniej (shapely Polygon) we współrzędnych płyty: x 0..SZER, y 0..2*GL."""
    from shapely.geometry import Polygon as SPoly
    L, W = 2 * GL, SZER
    if u[2] < u[1]:
        xa = x0_mod(u, 2) - SC_MARG
        xb = W - xa
        pts = [(0, 0), (W, 0), (W, SC_BOK), (xb, GL), (xb, L), (xa, L), (xa, GL), (0, SC_BOK)]
    elif u[0] < u[1]:
        pts = [(SC_PX, 0), (W - SC_PX, 0), (W, SC_PY), (W, L), (0, L), (0, SC_PY)]
    else:
        pts = [(0, 0), (W, 0), (W, L), (0, L)]
    p = SPoly(pts).buffer(SC_R, join_style=1).buffer(-2 * SC_R, join_style=1).buffer(SC_R, join_style=1)
    if u[0] < u[1] and u[2] >= u[1]:     # tylna połowa pod szeroką płytą górną: rogi R2
        tyl = SPoly([(R_PL, GL + R_PL), (W - R_PL, GL + R_PL), (W - R_PL, L - R_PL), (R_PL, L - R_PL)]).buffer(R_PL, join_style=1)
        p = p.union(tyl)
    return p
Y_TYL = 2.5 * GL
KOLKI_PS = [((i + 0.5) * POD, Y_TYL) for i in (0, KOL - 1)]        # podstawa-środek
KOLKI_SG = [(i * POD, Y_TYL) for i in range(1, KOL)]                # środek-góra
KOLKI_BOK = [1.5 * GL, 2.5 * GL]                                     # moduł-moduł


def uklad(nazwa):
    """Lista liczby gniazd [przód, środek, tył] ze stojak.scad, np. uklad_A = [3, 2, 1];"""
    m = re.search(rf"^{nazwa}\s*=\s*\[([0-9,\s]+)\]\s*;", scad, re.M)
    if not m:
        raise SystemExit(f"Nie znalazłem {nazwa} w stojak.scad")
    return [int(v) for v in m.group(1).split(",")]


def gniazdo_x(i, n):
    """Jak w SCAD: rząd n gniazd wycentrowany na module, rozstaw = podziałka."""
    return SZER / 2 + (i - (n - 1) / 2) * POD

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

SKALA = 1.0          # papier / rzeczywistość (0.5 = 1:2)
fig = ax = None


def nowy_arkusz():
    """Pusty arkusz A3 poziomo; zwraca (fig, ax)."""
    global fig, ax
    fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 420)
    ax.set_ylim(0, 297)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def ustaw_skale(s):
    global SKALA
    SKALA = s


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
    s = s if s is not None else fmt(abs(x2 - x1) / SKALA)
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
    s = s if s is not None else fmt(abs(y2 - y1) / SKALA)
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



def ramka_i_tabliczka(podtytul, skala, nr, data, wiersze):
    """Ramka, tabliczka rysunkowa i lista części (wiersze od góry tabeli: najwyższy numer pierwszy)."""
    linia([(20, 10), (410, 10), (410, 287), (20, 287), (20, 10)], 0.7 * MM)
    TB_X0, TB_Y1 = 230, 52
    linia([(TB_X0, 10), (TB_X0, TB_Y1), (410, TB_Y1)], GRUBA)
    for y in (24, 38):
        linia([(TB_X0, y), (410, y)], CIENKA)
    for x in (290, 340, 375):
        linia([(x, 10), (x, 38)], CIENKA)

    def pole(x, y, etykieta, wartosc, fs=FS):
        tekst(x + 1.5, y + 11, etykieta, fs=FS_MALE * 0.9, ha="left", va="top", color="0.35")
        tekst(x + 1.5, y + 4.5, wartosc, fs=fs, ha="left", va="center")

    tekst((TB_X0 + 410) / 2, 45.5, "STOJAK NA ZAPALNICZKI ZIPPO", fs=FS * 1.45, weight="bold")
    tekst((TB_X0 + 410) / 2, 40.5, podtytul, fs=FS * 1.0)
    pole(230, 24, "Rysował", "Tomek")
    pole(290, 24, "Data", data)
    pole(340, 24, "Skala", skala)
    pole(375, 24, "Arkusz", "A3")
    pole(230, 10, "Materiał", "PLA / PLA Matte")
    pole(290, 10, "Nr rysunku", nr, fs=FS * 0.95)
    pole(340, 10, "Rzutowanie", "")
    pole(375, 10, "Tol. ogólne", "±0,2")
    # symbol rzutowania europejskiego (metoda E): stożek, a widok z lewej po jego prawej
    sx, sy = 347, 12.0
    linia([(sx, sy + 1.2), (sx + 8, sy), (sx + 8, sy + 6), (sx, sy + 4.8), (sx, sy + 1.2)], CIENKA * 1.4)
    ax.add_patch(Circle((sx + 17, sy + 3), 3.0, fill=False, lw=CIENKA * 1.4, zorder=5))
    ax.add_patch(Circle((sx + 17, sy + 3), 1.7, fill=False, lw=CIENKA * 1.4, zorder=5))

    # lista części, nagłówek na górze tabeli
    wiersze = list(reversed(wiersze)) + [("Poz.", "Nazwa", "Ilość", "Materiał", "Uwagi")]
    LC_Y0, wys = 52, 6
    kol_x = [230, 242, 289, 305, 328, 410]
    for i, w in enumerate(wiersze):
        y = LC_Y0 + i * wys
        naglowek = i == len(wiersze) - 1
        linia([(230, y + wys), (410, y + wys)], GRUBA if naglowek else CIENKA)
        for j, s in enumerate(w):
            tekst((kol_x[j] + kol_x[j + 1]) / 2 if j in (0, 2) else kol_x[j] + 1.5, y + wys / 2, s,
                  fs=FS_MALE * 1.05, ha="center" if j in (0, 2) else "left",
                  weight="bold" if naglowek else "normal")
    for x in kol_x:
        linia([(x, LC_Y0), (x, LC_Y0 + wys * len(wiersze))], GRUBA if x in (230, 410) else CIENKA)
    return LC_Y0 + wys * len(wiersze)      # górna krawędź tabeli


def wstaw_render(czesc, kamera, x1, y0, w_max, h_max, podpis="widok izometryczny (bez skali)"):
    """Render z OpenSCAD wklejony w prostokąt o prawym dolnym rogu (x1, y0)."""
    png = WYJ / f"_iso_{czesc}.png"
    subprocess.run(["xvfb-run", "-a", "openscad", "-D", f'czesc="{czesc}"', "--imgsize=2600,1800",
                    "--colorscheme=Tomorrow", f"--camera={kamera}", "--viewall", "--autocenter",
                    "-o", str(png), str(TU / "stojak.scad")], check=True, capture_output=True)
    a = np.asarray(Image.open(png).convert("RGB")).astype(int)
    png.unlink()
    tlo = a[0, 0]
    ys_, xs_ = np.where(np.abs(a - tlo).sum(axis=2) > 12)
    a = a[ys_.min():ys_.max() + 1, xs_.min():xs_.max() + 1]
    a[np.abs(a - tlo).sum(axis=2) <= 12] = 255
    h_px, w_px = a.shape[:2]
    iw, ih = w_max, w_max * h_px / w_px
    if ih > h_max:
        ih, iw = h_max, h_max * w_px / h_px
    ax.imshow(a.astype(np.uint8), extent=(x1 - iw, x1, y0, y0 + ih), zorder=2, interpolation="lanczos")
    tekst(x1 - iw / 2, y0 + ih + 3, podpis, fs=FS_MALE * 0.95, color="0.35")


def zapisz(nazwa):
    fig.savefig(WYJ / f"{nazwa}.pdf")
    fig.savefig(WYJ / f"{nazwa}.png", dpi=200)
    print("Zapisano:", WYJ / f"{nazwa}.pdf")
