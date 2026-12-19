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

MODULY = [  # (układ gniazd [przód, środek, tył], otwór boczny z lewej, z prawej)
    (UA, False, True),
    (UB, True, True),
    (UA, True, False),
]
NM = len(MODULY)
D = 3 * GL                    # głębokość stojaka
WT = NM * SZER                # szerokość całości

fig, ax = W.nowy_arkusz()
ramka_i_tabliczka("NA 18 SZT. (3 MODUŁY) — ZŁOŻENIE", "1:2", "D3D-SZ-02 R10", "2026-12-19", [
    ("1", "Podstawa lewa", "1", "PLA", "podstawa_lewa.stl"),
    ("2", "Podstawa środkowa, 1 gn.", "1", "PLA", "podstawa_srodkowa.stl"),
    ("3", "Podstawa prawa", "1", "PLA", "podstawa_prawa.stl"),
    ("4", "Płyta średnia boczna", "2", "PLA", "srodek_2.stl"),
    ("5", "Płyta górna, 1 gn. E", "2", "PLA", "gora_1_emblemat.stl"),
    ("6", "Płyta górna, 3 gn.", "1", "PLA", "gora_3.stl"),
    ("7", f"Kołek Ø{fmt(KD)}×{fmt(KL)}", "16", "PLA / buk", "kolek.stl / meblowy przycięty"),
    ("8", "Płyta średnia środkowa", "1", "PLA", "srodek_2_srodkowy.stl"),
])

# ---------------------------------------------------------------------------
#  UKŁAD ARKUSZA (metoda E): widok z przodu u góry, widok z góry pod nim.
#  Przekroje A-A i B-B (opisane, więc mogą leżeć gdziekolwiek) na dole po lewej,
#  szczegół Z, uwagi i widok izometryczny w prawej kolumnie.
# ---------------------------------------------------------------------------
FX, FY = 48, 222              # widok z przodu: punkt x=0, z=0 stojaka
TX, TY = FX, 150              # widok z góry:   punkt x=0, y=0 (przód na dole)
XA = 0.5 * SZER               # płaszczyzna A-A: oś modułu lewego (gniazda dolne i górne E)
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
        xa_, xb_ = ox + x0_mod(u, s), ox + x0_mod(u, s) + szer_mod(u, s)
        linia([(fx(xa_), fz(s * H)), (fx(xb_), fz(s * H)), (fx(xb_), fz((s + 1) * H)),
               (fx(xa_), fz((s + 1) * H)), (fx(xa_), fz(s * H))])
        zt = (s + 1) * H
        for i in range(u[s]):
            cx = ox + gniazdo_x(i, u[s])
            x1, x2 = fx(cx - GN_X / 2), fx(cx + GN_X / 2)
            linia([(x1, fz(zt)), (x1, fz(zt - GN_GL_MAX)), (x2, fz(zt - GN_GL_MAX)), (x2, fz(zt))],
                  CIENKA * 1.1, KRESKA)
            linia([(x1, fz(zt - GN_GL)), (x2, fz(zt - GN_GL))], CIENKA * 1.1, KRESKA)
            os_pionowa(fx(cx), fz(zt - GN_GL_MAX) - 1.5, fz(zt) + 2)
            # oparcie wystające ponad płytę (stoi przed następnym schodkiem, więc widoczne)
            ox1, ox2 = fx(cx - OP_SZ / 2), fx(cx + OP_SZ / 2)
            ax.add_patch(Polygon([(ox1, fz(zt)), (ox1, fz(zt + OP_H)), (ox2, fz(zt + OP_H)), (ox2, fz(zt))],
                                 closed=True, facecolor="white", edgecolor="k", lw=GRUBA, zorder=3.5))

wym_poz(fx(0), fx(WT), fz(3 * H), fz(3 * H) + 15)
for m in range(NM):
    wym_poz(fx(m * SZER), fx((m + 1) * SZER), fz(3 * H), fz(3 * H) + 7)
wym_pion(fz(0), fz(3 * H), fx(0), fx(0) - 13)
wym_pion(fz(0), fz(H), fx(0), fx(0) - 6, s=f"3×{fmt(H)}")
# wysokość całkowita z oparciem najwyższego schodka (po prawej)
xo_ = 2 * SZER + gniazdo_x(0, UA[2]) + OP_SZ / 2
wym_pion(fz(0), fz(3 * H + OP_H), fx(xo_), fx(WT) + 6, x_obj2=fx(xo_))
pozycja(fx(WT) + 16, fz(0) - 6, 3, fx(WT - 12), fz(4))

# ---------------------------------------------------------------------------
#  WIDOK Z GÓRY
# ---------------------------------------------------------------------------
for m, (u, otw_l, otw_p) in enumerate(MODULY):
    ox = m * SZER
    for s in range(3):                  # obrys każdej płyty
        if s == 1:                      # płyta średnia: ścięte, zaokrąglone rogi
            ks = ksztalt_sredniej(u)
            linia([(tx(ox + x), ty(GL + y)) for x, y in ks.exterior.coords])
        else:
            linia(zaokr_prost(tx(ox + x0_mod(u, s)), ty(s * GL), szer_mod(u, s) * S, (D - s * GL) * S, R_PL * S))
    for s in range(3):
        for i in range(u[s]):
            cx = ox + gniazdo_x(i, u[s])
            emb = s == 2 and u is UA          # gniazdo schodkowe E
            gw, gx = (EMB_Y, EMB_X) if emb else (GN_Y, GN_X)
            y_prz, y_tyl = s * GL + sciana_y(-gw / 2, 0), s * GL + sciana_y(gw / 2, 0)
            linia(zaokr_prost(tx(cx - gx / 2), ty(y_prz), gx * S, (y_tyl - y_prz) * S, GN_R * S))
            # tylna krawędź dna - widoczna, bo oparcie pochyla się do tyłu
            y_dno = s * GL + GN_Y0 + GN_Y / 2 * math.cos(KAT)
            linia([(tx(cx - GN_X / 2 + GN_R), ty(y_dno)), (tx(cx + GN_X / 2 - GN_R), ty(y_dno))], CIENKA * 1.2)
            # oparcie: widoczna przednia (pochyła) ściana i górna powierzchnia
            yo0 = s * GL + sciana_y(gw / 2, 0)
            yo1 = s * GL + sciana_y(gw / 2, OP_H)
            yo2 = s * GL + sciana_y(gw / 2 + OP_GR, OP_H)
            linia([(tx(cx - OP_SZ / 2), ty(yo0)), (tx(cx - OP_SZ / 2), ty(yo2)), (tx(cx + OP_SZ / 2), ty(yo2)),
                   (tx(cx + OP_SZ / 2), ty(yo0))], CIENKA * 1.6)
            linia([(tx(cx - OP_SZ / 2), ty(yo1)), (tx(cx + OP_SZ / 2), ty(yo1))], CIENKA * 1.2)
            if emb:
                tekst(tx(cx - gx / 2) + 2, ty(y_prz) - 1.9, "E", fs=FS_MALE * 1.1, ha="center", weight="bold")
            yc = (y_prz + y_tyl) / 2
            os_pozioma(tx(cx - gx / 2) - 2, tx(cx + gx / 2) + 2, ty(yc))
            os_pionowa(tx(cx), ty(y_prz) - 2, ty(y_tyl) + 2)
    # otwory na kołki pionowe (pod płytami - kreskowe)
    for (x, y) in kps(u) + KOLKI_SG:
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
# osie gniazd w module (prawy moduł; pozostałe tak samo): łańcuch co pół podziałki
osie = sorted({gniazdo_x(i, n) for n in set(UA + UB) for i in range(n)})
punkty = [0] + osie
ox = 2 * SZER
y_lan = ty(D) + 12
for a, b in zip(punkty, punkty[1:]):
    wym_poz(tx(ox + a), tx(ox + b), ty(D), y_lan)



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
#  SZCZEGÓŁ Z (2:1): przekrój pochylonego gniazda (z przekroju A-A, przód po PRAWEJ)
# ---------------------------------------------------------------------------
ZS = 2.0                      # skala szczegółu
ZX, ZY = 340, 182             # środek koła szczegółu
ax.add_patch(Circle((ZX, ZY), 37, fill=False, lw=CIENKA, zorder=5))
O = (ZX + 26, ZY - 2)         # punkt: przód schodka (y=0), góra płyty (z=0)
sk, ck = math.sin(KAT), math.cos(KAT)


def Zp(y, z):
    return (O[0] - y * ZS, O[1] + z * ZS)


def Zl(yp, zp):               # punkt w układzie zapalniczki (y' w poprzek, z' wzdłuż) -> arkusz
    return Zp(GN_Y0 + yp * ck + zp * sk, GN_Z0 - yp * sk + zp * ck)


ZD, YT = 9.5, 27.6            # pokazana (urwana) część płyty: w głąb i do tyłu
kie = kieszen_yz(oparcie=True)
pl = [Zp(YT, 0)] + [Zp(y, z) for y, z in kie] + [Zp(0, 0), Zp(0, -ZD), Zp(YT, -ZD)]
kreskuj(pl, 45, 2.2)
linia([Zp(YT, 0)] + [Zp(y, z) for y, z in kie] + [Zp(0, 0), Zp(0, -ZD)])
# linie urwania (cienkie, falowane)
linia([Zp(k * YT / 40, -ZD + 0.5 * math.sin(k / 40 * 3 * math.pi)) for k in range(41)], CIENKA)
linia([Zp(YT + 0.5 * math.sin(k / 30 * 2 * math.pi), -ZD * (1 - k / 30)) for k in range(31)], CIENKA)
# zarys zapalniczki dosuniętej do oparcia (linia dwupunktowa, cienka)
yb_ = GN_Y / 2
zgr = par("zippo_grub")
linia([Zl(yb_ - zgr, 26), Zl(yb_ - zgr, 0), Zl(yb_, 0), Zl(yb_, 26)], CIENKA,
      (0, (8 * MM, 1.2 * MM, 1 * MM, 1.2 * MM, 1 * MM, 1.2 * MM)))
linia([Zl(0, -1.5), Zl(0, 24)], CIENKA, OSIOWA)              # oś gniazda
# warga 6: od góry płyty do przedniego dolnego rogu kieszeni
yfb, zfb = kie[4]
wym_pion(Zp(0, zfb)[1], Zp(0, 0)[1], Zp(yfb, 0)[0], Zp(0, 0)[0] + 6, s=fmt(-zfb), x_obj2=Zp(0, 0)[0])
# ścianka przed gniazdem (do przedniego dolnego rogu)
wym_poz(Zp(yfb, 0)[0], Zp(0, 0)[0], Zp(yfb, zfb)[1], Zp(0, 0)[1] + 7, s=fmt(yfb), y_obj2=Zp(0, 0)[1])
# szerokość 14,4 prostopadle do osi: wymiar wewnątrz gniazda, równoległy do dna
d_ = 5.0                                                     # odsunięcie od dna wzdłuż osi
q1, q2 = Zl(-GN_Y / 2, d_), Zl(GN_Y / 2, d_)
ux, uy = (q2[0] - q1[0]), (q2[1] - q1[1])
L_ = math.hypot(ux, uy); ux, uy = ux / L_, uy / L_
linia([q1, q2], CIENKA)
grot(q1[0], q1[1], (-ux, -uy)); grot(q2[0], q2[1], (ux, uy))
srod = Zl(0, d_ + 2.2)
ax.text(srod[0], srod[1], fmt(GN_Y), fontsize=FS * 0.95, ha="center", va="center",
        rotation=math.degrees(math.atan2(uy, ux)) + 180, zorder=7)
# kąt pochylenia: od pionu do oparcia, w tylnym dolnym rogu
tb = Zl(yb_, 0)
R_ = 17
linia([tb, (tb[0], tb[1] + R_ + 5)], CIENKA)
th = [math.pi / 2 + KAT * t / 16 for t in range(17)]
linia([(tb[0] + R_ * math.cos(t), tb[1] + R_ * math.sin(t)) for t in th], CIENKA)
tm = math.pi / 2 + KAT / 2
tekst(tb[0] + 1.2, tb[1] + R_ + 3.5, f"{fmt(par('kat_pochylenia'))}°", fs=FS * 0.95, ha="left")
# wysokość oparcia nad płytą i jego grubość
yo_t = sciana_y(GN_Y / 2 + OP_GR, OP_H)
wym_pion(Zp(0, 0)[1], Zp(0, OP_H)[1], Zp(YT, 0)[0], Zp(YT, 0)[0] - 4, s=fmt(OP_H),
         x_obj2=Zp(yo_t, OP_H)[0])
tekst(ZX, ZY + 41, "Z (2:1)", fs=FS * 1.15, weight="bold")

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

    kolek_ps = any(abs(x - k[0]) < 1e-6 for k in kps(u))
    kolek_sg = any(abs(x - k[0]) < 1e-6 for k in KOLKI_SG)
    jest_plyta = [x0_mod(u, s) < x < x0_mod(u, s) + szer_mod(u, s) for s in range(3)]
    plyty = []
    for s in range(3):                       # płyta s: y od s*GL do D, z od s*H do (s+1)*H
        if not jest_plyta[s]:
            plyty.append(None)
            continue
        y0, zb, zt = s * GL, s * H, (s + 1) * H
        gora_w = []                          # wcięcia od góry: (y do sortowania, punkty (y, z) malejąco w y)
        dol_w = []                           # wcięcia od dołu: (yc, szer, głęb)

        def otwor(yc):
            w, d = OTW_D, OTW_GL
            return (yc, [(yc + w / 2, zt), (yc + w / 2, zt - d), (yc - w / 2, zt - d), (yc - w / 2, zt)])

        for i in range(u[s]):
            if trafia(gniazdo_x(i, u[s]), GN_X):
                op = trafia(gniazdo_x(i, u[s]), OP_SZ)
                emb = s == 2 and u is UA
                kie = kieszen_yz_E(oparcie=op) if emb else kieszen_yz(oparcie=op)
                gora_w.append((s * GL + GN_Y0, [(s * GL + y, zt + z) for y, z in kie]))
        if s == 0 and kolek_ps:
            gora_w.append(otwor(Y_TYL))
        if s == 1 and kolek_ps:
            dol_w.append((Y_TYL, OTW_D, OTW_GL))
        if s == 1 and kolek_sg:
            gora_w.append(otwor(Y_TYL))
        if s == 2 and kolek_sg:
            dol_w.append((Y_TYL, OTW_D, OTW_GL))
        pts = [P(D, zb), P(D, zt)]
        for _, pkt in sorted(gora_w, key=lambda t: -t[0]):
            pts += [P(y, z) for y, z in pkt]
        pts += [P(y0, zt), P(y0, zb)]
        for yc, w, d in sorted(dol_w):
            pts += [P(yc - w / 2, zb), P(yc - w / 2, zb + d), P(yc + w / 2, zb + d), P(yc + w / 2, zb)]
        plyty.append(pts)
    for pts, kat, odst in zip(plyty, (45, -45, 45), (2.0, 2.0, 1.2)):
        if pts is None:
            continue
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
            if trafia(gniazdo_x(i, u[s]), GN_X):       # oś pochylonego gniazda
                zt = (s + 1) * H
                a1 = P(s * GL + GN_Y0 - 1.5 * math.sin(KAT), zt + GN_Z0 - 1.5 * math.cos(KAT))
                a2 = P(s * GL + GN_Y0 + 13 * math.sin(KAT), zt + GN_Z0 + 13 * math.cos(KAT))
                linia([a1, a2], CIENKA, OSIOWA)
                if etykieta == "A" and s == 0:          # oznaczenie szczegółu Z
                    zc = P(GN_Y0, H - 5)
                    ax.add_patch(Circle(zc, 9, fill=False, lw=CIENKA, zorder=5))
                    tekst(zc[0] + 11, zc[1] - 6, "Z", fs=FS * 1.1, weight="bold")
    # numery pozycji płyt, po prawej
    xb = P(0, 0)[0] + 9
    for s, nr in enumerate(poz):
        if not jest_plyta[s]:
            continue
        yc = s * GL + (GL * 0.25 if s == 0 else GL * 0.15)
        pozycja(xb, SY + (s * H + 12.5) * S + (s - 1) * 2, nr, P(yc, 0)[0] if s else P(4, 0)[0],
                SY + (s * H + 12.5) * S)
    tekst(SX + D * S / 2, SY + 3 * H * S + 10, f"{etykieta}-{etykieta}", fs=FS * 1.1, weight="bold")
    return P


PA = przekroj(45, XA, "A", (1, 4, 5))
przekroj(140, XB, "B", (2, 8, 6))
wym_poz(PA(D, 0)[0], PA(0, 0)[0], SY, SY - 8)

# ---------------------------------------------------------------------------
#  UWAGI
# ---------------------------------------------------------------------------
uwagi = [
    "UWAGI:",
    f"1. Niewymiarowane fazy krawędzi płyt {fmt(F_PL)}×45°, krawędzie pionowe R{fmt(R_PL)}.",
    f"2. Płyty: dolna i średnia {fmt(SZER)} (średnia ze ściętymi rogami R{fmt(SC_R)}), górna {fmt(szer_plyty(1))} / {fmt(SZER)};",
    f"    gniazda co {fmt(POD)}, rząd 2-gniazdowy przesunięty o {fmt(POD / 2)} (na mijankę).",
    f"3. Gniazdo {fmt(GN_X)}×{fmt(GN_Y)}, R{fmt(GN_R)}, faza {fmt(FG)}×45°, pochylone {fmt(par('kat_pochylenia'))}°;",
    f"    oparcie {fmt(OP_SZ)}×{fmt(OP_GR)}, {fmt(OP_H)} nad płytą (szczegół Z).",
    f"4. Kołki: x = {fmt(KOLKI_PS_PIR[0][0])}, y = {fmt(KOLKI_PS_PIR[0][1])} (boczne) / y = {fmt(Y_TYL)}; otwory boczne y = {fmt(KOLKI_BOK[0])} i {fmt(KOLKI_BOK[1])}.",
    f"5. E = gniazdo schodkowe na wypukły wzór: dolne {fmt(EMB_Z)} mm {fmt(GN_X)}×{fmt(GN_Y)},",
    f"    wyżej {fmt(EMB_X)}×{fmt(EMB_Y)} (wymiar wzoru do pomiaru).",
    "6. Każda płyta osobnym wydrukiem, bez podpór, spodem do stołu.",
]
for i, s in enumerate(uwagi):
    tekst(294, 143 - i * 3.6, s, fs=FS_MALE * 0.86, ha="left", weight="bold" if i == 0 else "normal")

# ---------------------------------------------------------------------------
#  WIDOK IZOMETRYCZNY
# ---------------------------------------------------------------------------
wstaw_render("pusty18", "0,0,0,55,0,335,0", 406, 230, 112, 48)
zapisz("stojak-18szt-A3")
