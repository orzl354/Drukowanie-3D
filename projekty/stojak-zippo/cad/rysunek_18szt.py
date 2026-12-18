"""
Rysunek techniczny A3 stojaka na 18 zapalniczek: 3 moduły 3-2-1 / 1-2-3 / 3-2-1.
Skala 1:2 (cały stojak ma 468 mm), szczegół gniazda w 1:1.

    python3 cad/rysunek_18szt.py

Wynik: rysunek/stojak-18szt-A3.pdf i .png
"""
import math

import rysunek_wspolne as W
from rysunek_wspolne import *

S = 0.5                       # skala 1:2 - mnożnik model -> papier
W.ustaw_skale(S)

UA, UB = uklad("uklad_A"), uklad("uklad_B")
# gniazdo schodkowe na zapalniczkę z wypukłym wzorem (górny schodek modułów A)
EMB_X = max(GN_X, par("emblemat_szer") + par("luz_emblemat"))
EMB_Y = max(GN_Y, par("emblemat_grub") + par("luz_emblemat"))
EMB_Z = par("emblemat_od_dolu")
MODULY = [  # (układ gniazd [przód, środek, tył], otwór boczny z lewej, z prawej)
    (UA, False, True),
    (UB, True, True),
    (UA, True, False),
]
NM = len(MODULY)
D = 3 * GL                    # głębokość stojaka
WT = NM * SZER                # szerokość całości

fig, ax = W.nowy_arkusz()
ramka_i_tabliczka("NA 18 SZT. (3 MODUŁY) — ZŁOŻENIE", "1:2", "D3D-SZ-02 R1", "2026-12-18", [
    ("1", "Podstawa lewa", "1", "PLA", "podstawa_lewa.stl"),
    ("2", "Podstawa środkowa", "1", "PLA", "podstawa_srodkowa.stl"),
    ("3", "Podstawa prawa", "1", "PLA", "podstawa_prawa.stl"),
    ("4", "Płyta środkowa", "3", "PLA", "srodek_2.stl"),
    ("5", "Płyta górna, 1 gn. E", "2", "PLA", "gora_1_emblemat.stl"),
    ("6", "Płyta górna, 3 gn.", "1", "PLA", "gora_3.stl"),
    ("7", "Kołek Ø6×30", "16", "PLA / buk", "kolek.stl / meblowy"),
])

# ---------------------------------------------------------------------------
#  UKŁAD ARKUSZA (metoda E): widok z przodu u góry, widok z góry pod nim.
#  Przekroje A-A i B-B (opisane, więc mogą leżeć gdziekolwiek) na dole po lewej,
#  szczegół Z, uwagi i widok izometryczny w prawej kolumnie.
# ---------------------------------------------------------------------------
FX, FY = 48, 222              # widok z przodu: punkt x=0, z=0 stojaka
TX, TY = FX, 150              # widok z góry:   punkt x=0, y=0 (przód na dole)
XA = 0.5 * POD                # płaszczyzna A-A: oś lewej kolumny modułu lewego
XB = SZER + POD               # płaszczyzna B-B: moduł środkowy, x = 52 (rząd 2-gniazdowy i kołek)


def fx(x): return FX + x * S
def fz(z): return FY + z * S
def tx(x): return TX + x * S
def ty(y): return TY + y * S


# ---------------------------------------------------------------------------
#  WIDOK Z PRZODU
# ---------------------------------------------------------------------------
for m, (u, _, _) in enumerate(MODULY):
    ox = m * SZER
    for s in range(3):
        linia([(fx(ox), fz(s * H)), (fx(ox + SZER), fz(s * H)), (fx(ox + SZER), fz((s + 1) * H)),
               (fx(ox), fz((s + 1) * H)), (fx(ox), fz(s * H))])
        zt = (s + 1) * H
        for i in range(u[s]):
            cx = ox + gniazdo_x(i, u[s])
            x1, x2 = fx(cx - GN_X / 2), fx(cx + GN_X / 2)
            linia([(x1, fz(zt)), (x1, fz(zt - GN_GL)), (x2, fz(zt - GN_GL)), (x2, fz(zt))], CIENKA * 1.1, KRESKA)
            os_pionowa(fx(cx), fz(zt - GN_GL) - 1.5, fz(zt) + 2)

wym_poz(fx(0), fx(WT), fz(3 * H), fz(3 * H) + 15)
for m in range(NM):
    wym_poz(fx(m * SZER), fx((m + 1) * SZER), fz(3 * H), fz(3 * H) + 7)
wym_pion(fz(0), fz(3 * H), fx(0), fx(0) - 13)
for s in range(3):
    wym_pion(fz(s * H), fz((s + 1) * H), fx(0), fx(0) - 6)
# głębokość gniazda: skrajne prawe gniazdo przedniego rzędu (krawędź niewidoczna)
xp = 2 * SZER + gniazdo_x(UA[0] - 1, UA[0]) + GN_X / 2
wym_pion(fz(H - GN_GL), fz(H), fx(xp), fx(WT) + 6)
pozycja(fx(WT) + 16, fz(0) - 6, 3, fx(WT - 12), fz(4))

# ---------------------------------------------------------------------------
#  WIDOK Z GÓRY
# ---------------------------------------------------------------------------
for m, (u, otw_l, otw_p) in enumerate(MODULY):
    ox = m * SZER
    linia(zaokr_prost(tx(ox), ty(0), SZER * S, D * S, R_PL * S))
    for s in (1, 2):
        linia([(tx(ox), ty(s * GL)), (tx(ox + SZER), ty(s * GL))])
    for s in range(3):
        cy = (s + 0.5) * GL
        for i in range(u[s]):
            cx = ox + gniazdo_x(i, u[s])
            linia(zaokr_prost(tx(cx - GN_X / 2), ty(cy - GN_Y / 2), GN_X * S, GN_Y * S, GN_R * S))
            if s == 2 and u is UA:      # gniazdo schodkowe: widać też szerszą górną część
                linia(zaokr_prost(tx(cx - EMB_X / 2), ty(cy - EMB_Y / 2), EMB_X * S, EMB_Y * S, GN_R * S))
                tekst(tx(cx - EMB_X / 2) + 2, ty(cy - EMB_Y / 2) - 1.9, "E", fs=FS_MALE * 1.1,
                      ha="center", weight="bold")
            os_pozioma(tx(cx - GN_X / 2) - 2, tx(cx + GN_X / 2) + 2, ty(cy))
            os_pionowa(tx(cx), ty(cy - GN_Y / 2) - 2, ty(cy + GN_Y / 2) + 2)
    # otwory na kołki pionowe (pod płytami - kreskowe)
    for (x, y) in KOLKI_PS + KOLKI_SG:
        ax.add_patch(Circle((tx(ox + x), ty(y)), OTW_D / 2 * S, fill=False, lw=CIENKA * 1.1, ls=KRESKA, zorder=4))
    # otwory boczne
    for y in KOLKI_BOK:
        for jest, xb, xk in ((otw_l, ox, ox + OTW_GL), (otw_p, ox + SZER, ox + SZER - OTW_GL)):
            if jest:
                linia([(tx(xb), ty(y - OTW_D / 2)), (tx(xk), ty(y - OTW_D / 2)), (tx(xk), ty(y + OTW_D / 2)),
                       (tx(xb), ty(y + OTW_D / 2))], CIENKA * 1.1, KRESKA)
    tekst(tx(ox + SZER / 2), ty(0) - 10, ["moduł lewy", "moduł środkowy", "moduł prawy"][m],
          fs=FS_MALE * 1.05, color="0.3")

# płaszczyzny przekrojów (patrzymy w stronę +X)
for xp_, lit in ((XA, "A"), (XB, "B")):
    xx = tx(xp_)
    linia([(xx, ty(0) - 4), (xx, ty(D) + 4)], CIENKA, OSIOWA)
    for ye, zn in ((ty(0) - 4, 1), (ty(D) + 4, -1)):
        linia([(xx, ye), (xx, ye + zn * 4)], GRUBA * 1.4)
        linia([(xx, ye), (xx + 6, ye)], CIENKA)
        grot(xx + 6, ye, (1, 0))
        tekst(xx + 8, ye, lit, fs=FS * 1.2, ha="left", weight="bold")

# wymiary: głębokość i schodki (lewa), oś przedniego rzędu (prawa)
wym_pion(ty(0), ty(D), tx(0), tx(0) - 13)
for s in range(3):
    wym_pion(ty(s * GL), ty((s + 1) * GL), tx(0), tx(0) - 6)
wym_pion(ty(0), ty(0.5 * GL), tx(WT), tx(WT) + 6)
# osie gniazd w module (prawy moduł; pozostałe tak samo): łańcuch co pół podziałki
osie = sorted({gniazdo_x(i, n) for n in set(UA + UB) for i in range(n)})
punkty = [0] + osie
ox = 2 * SZER
y_lan = ty(D) + 12
for a, b in zip(punkty, punkty[1:]):
    wym_poz(tx(ox + a), tx(ox + b), ty(D), y_lan)

# szczegół Z: gniazdo w przednim rzędzie modułu lewego
zx, zy, zr = tx(gniazdo_x(1, UA[0])), ty(0.5 * GL), 13
ax.add_patch(Circle((zx, zy), zr, fill=False, lw=CIENKA, zorder=5))
tekst(zx + zr + 1.5, zy + 6, "Z", fs=FS * 1.2, ha="left", weight="bold")


def opis(xg, yg, x_polki, y_polki, s, w_prawo=True):
    """Linia odniesienia z grotem w (xg, yg) + półka z tekstem."""
    dl = len(s) * 1.95 + 2
    linia([(xg, yg), (x_polki, y_polki)], CIENKA)
    grot(xg, yg, (xg - x_polki, yg - y_polki))
    x2 = x_polki + dl if w_prawo else x_polki - dl
    linia([(x_polki, y_polki), (x2, y_polki)], CIENKA)
    tekst(min(x_polki, x2) + 1, y_polki + 0.7, s, ha="left", va="bottom")


r = OTW_D / 2 * S
k45 = r * math.cos(math.radians(45))
opis(tx(KOLKI_SG[0][0]) + k45, ty(KOLKI_SG[0][1]) + k45, tx(KOLKI_SG[0][0]) + 8, ty(D) + 9,
     f"otwory na kołki Ø{fmt(OTW_D)} gł. {fmt(OTW_GL)}")

# ---------------------------------------------------------------------------
#  SZCZEGÓŁ Z (1:1)
# ---------------------------------------------------------------------------
ZX, ZY = 324, 178             # środek gniazda na arkuszu
ax.add_patch(Circle((ZX, ZY), 31, fill=False, lw=CIENKA, zorder=5))
linia(zaokr_prost(ZX - GN_X / 2, ZY - GN_Y / 2, GN_X, GN_Y, GN_R))
linia(zaokr_prost(ZX - GN_X / 2 - FG, ZY - GN_Y / 2 - FG, GN_X + 2 * FG, GN_Y + 2 * FG, GN_R + FG), CIENKA * 1.4)
os_pozioma(ZX - GN_X / 2 - 1.5, ZX + GN_X / 2 + 4, ZY)
os_pionowa(ZX, ZY - GN_Y / 2 - 4, ZY + GN_Y / 2 + 4)
wym_poz(ZX - GN_X / 2, ZX + GN_X / 2, ZY - GN_Y / 2, ZY - GN_Y / 2 - 9, s=fmt(GN_X))
wym_pion(ZY - GN_Y / 2, ZY + GN_Y / 2, ZX - GN_X / 2, ZX - GN_X / 2 - 5, s=fmt(GN_Y))
rr = GN_R * (1 - math.cos(math.radians(45)))
opis(ZX + GN_X / 2 - rr, ZY + GN_Y / 2 - rr, ZX + GN_X / 2 + 6, ZY + GN_Y / 2 + 9,
     f"R{fmt(GN_R)}, faza {fmt(FG)}×45°, gł. {fmt(GN_GL)}")
tekst(ZX, ZY + 37, "Z (1:1)", fs=FS * 1.15, weight="bold")

# ---------------------------------------------------------------------------
#  PRZEKROJE (płaszczyzna x = const, patrzymy w stronę +X, przód stojaka po PRAWEJ)
# ---------------------------------------------------------------------------
SY = 60                       # przekroje: poziom z = 0


def przekroj(SX, x_glob, etykieta, poz):
    """poz = numery pozycji (podstawa, środek, góra)."""
    m = int(x_glob // SZER)
    u = MODULY[m][0]
    x = x_glob - m * SZER

    def P(y, z):
        return (SX + (D - y) * S, SY + z * S)

    def trafia(cx, w):
        return abs(x - cx) < w / 2

    kolek_ps = any(abs(x - k[0]) < 1e-6 for k in KOLKI_PS)
    kolek_sg = any(abs(x - k[0]) < 1e-6 for k in KOLKI_SG)
    plyty = []
    for s in range(3):                       # płyta s: y od s*GL do D, z od s*H do (s+1)*H
        y0, zb, zt = s * GL, s * H, (s + 1) * H
        gora_w = []                          # wcięcia od góry: (yc, szer, głęb, faza)
        dol_w = []                           # wcięcia od dołu: (yc, szer, głęb)
        for i in range(u[s]):
            if trafia(gniazdo_x(i, u[s]), GN_X):
                gora_w.append(((s + 0.5) * GL, GN_Y, GN_GL, FG))
        if s == 0 and kolek_ps:
            gora_w.append((Y_TYL, OTW_D, OTW_GL, 0))
        if s == 1 and kolek_ps:
            dol_w.append((Y_TYL, OTW_D, OTW_GL))
        if s == 1 and kolek_sg:
            gora_w.append((Y_TYL, OTW_D, OTW_GL, 0))
        if s == 2 and kolek_sg:
            dol_w.append((Y_TYL, OTW_D, OTW_GL))
        pts = [P(D, zb), P(D, zt)]
        for yc, w, d, f in sorted(gora_w, reverse=True):
            pts += [P(yc + w / 2 + f, zt), P(yc + w / 2, zt - f), P(yc + w / 2, zt - d),
                    P(yc - w / 2, zt - d), P(yc - w / 2, zt - f), P(yc - w / 2 - f, zt)]
        pts += [P(y0, zt), P(y0, zb)]
        for yc, w, d in sorted(dol_w):
            pts += [P(yc - w / 2, zb), P(yc - w / 2, zb + d), P(yc + w / 2, zb + d), P(yc + w / 2, zb)]
        plyty.append(pts)
    for pts, kat, odst in zip(plyty, (45, -45, 45), (2.0, 2.0, 1.2)):
        kreskuj(pts, kat, odst)
        linia(pts + [pts[0]])
    # kołek (w przekroju podłużnym bez kreskowania)
    for jest, zg in ((kolek_ps, H), (kolek_sg, 2 * H)):
        if jest:
            z0 = zg - KL / 2
            kol = [P(Y_TYL + KD / 2, z0), P(Y_TYL + KD / 2, z0 + KL), P(Y_TYL - KD / 2, z0 + KL), P(Y_TYL - KD / 2, z0)]
            ax.add_patch(Polygon(kol, closed=True, facecolor="white", edgecolor="k", lw=GRUBA, zorder=4))
            os_pionowa(P(Y_TYL, 0)[0], SY + z0 * S - 2, SY + (z0 + KL) * S + 2)
            pozycja(SX - 9, SY + (zg + 14) * S, 7, P(Y_TYL, 0)[0], SY + (zg + 4) * S)
    for s in range(3):
        for i in range(u[s]):
            if trafia(gniazdo_x(i, u[s]), GN_X):
                os_pionowa(P((s + 0.5) * GL, 0)[0], SY + ((s + 1) * H - GN_GL) * S - 2, SY + (s + 1) * H * S + 3)
    # numery pozycji płyt, po prawej
    xb = P(0, 0)[0] + 9
    for s, nr in enumerate(poz):
        yc = s * GL + (GL * 0.25 if s == 0 else GL * 0.15)
        pozycja(xb, SY + (s * H + 12.5) * S + (s - 1) * 2, nr, P(yc, 0)[0] if s else P(4, 0)[0],
                SY + (s * H + 12.5) * S)
    tekst(SX + D * S / 2, SY + 3 * H * S + 10, f"{etykieta}-{etykieta}", fs=FS * 1.1, weight="bold")
    return P


PA = przekroj(45, XA, "A", (1, 4, 5))
przekroj(140, XB, "B", (2, 4, 6))
wym_poz(PA(D, 0)[0], PA(0, 0)[0], SY, SY - 8)

# ---------------------------------------------------------------------------
#  UWAGI
# ---------------------------------------------------------------------------
uwagi = [
    "UWAGI:",
    f"1. Niewymiarowane fazy krawędzi płyt {fmt(F_PL)}×45°, krawędzie pionowe R{fmt(R_PL)}.",
    f"2. Rzędy gniazd wycentrowane na module, rozstaw {fmt(POD)};",
    f"    rząd 2-gniazdowy przesunięty o {fmt(POD / 2)} (na mijankę).",
    "3. Kołki i otwory boczne leżą w osiach gniazd.",
    f"4. Gniazdo = Zippo {fmt(par('zippo_szer'))}×{fmt(par('zippo_grub'))} + luz "
    f"{fmt(par('luz_x'))} / {fmt(par('luz_y'))} (test_gniazdo OK).",
    f"5. E = gniazdo schodkowe na wypukły wzór: dolne {fmt(EMB_Z)} mm",
    f"    {fmt(GN_X)}×{fmt(GN_Y)}, wyżej {fmt(EMB_X)}×{fmt(EMB_Y)} (wymiar wzoru do pomiaru).",
    "6. Druk bez podpór, płyty spodem do stołu; moduł = stół A1.",
]
for i, s in enumerate(uwagi):
    tekst(294, 145 - i * 4.4, s, fs=FS_MALE * 0.92, ha="left", weight="bold" if i == 0 else "normal")

# ---------------------------------------------------------------------------
#  WIDOK IZOMETRYCZNY
# ---------------------------------------------------------------------------
wstaw_render("pusty18", "0,0,0,55,0,335,0", 406, 226, 112, 52)
zapisz("stojak-18szt-A3")
