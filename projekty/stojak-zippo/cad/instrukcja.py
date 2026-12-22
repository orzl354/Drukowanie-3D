"""
Instrukcja składania stojaka na 18 zapalniczek (PDF, A4), do dołączenia do prezentu / sprzedaży.

    python3 cad/instrukcja.py

Renderuje widoki z cad/instrukcja_widoki.scad (OpenSCAD) i składa je w PDF.
Wynik: instrukcja/instrukcja-skladania.pdf
"""
import re
import subprocess
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
from PIL import Image

TU = Path(__file__).resolve().parent
WYJ = TU.parent / "instrukcja"
WYJ.mkdir(exist_ok=True)
TMP = WYJ / "_render"
TMP.mkdir(exist_ok=True)

scad = (TU / "stojak.scad").read_text()


def par(n):
    return float(re.search(rf"^{n}\s*=\s*([0-9.]+)\s*;", scad, re.M).group(1))


KAT = par("kat_pochylenia")
KD, KL = par("kolek_d"), par("kolek_l")
ZX, ZY, ZW = par("zippo_szer"), par("zippo_grub"), par("zippo_wys")

# --- rendery widoków ---------------------------------------------------------
WIDOKI = {   # nazwa: (kamera, rozdzielczość)
    "zestaw": ("0,0,0,30,0,0,0", "2400,1900"),
    "srodkowy": ("0,0,0,62,0,25,0", "2000,1800"),
    "lewy": ("0,0,0,62,0,25,0", "2000,1800"),
    "laczenie": ("0,0,0,58,0,20,0", "2600,1400"),
    "gotowy": ("0,0,0,62,0,22,0", "2600,1500"),
    "zapalniczka": ("0,0,0,82,0,90,0", "2400,2400"),
}


def render(nazwa):
    kam, roz = WIDOKI[nazwa]
    png = TMP / f"{nazwa}.png"
    subprocess.run(["xvfb-run", "-a", "openscad", "-D", f'widok="{nazwa}"', "-D", 'czesc="nic"',
                    f"--imgsize={roz}", "--colorscheme=Tomorrow", f"--camera={kam}", "--viewall",
                    "--autocenter", "-o", str(png), str(TU / "instrukcja_widoki.scad")],
                   check=True, capture_output=True)
    a = np.asarray(Image.open(png).convert("RGB")).astype(int)[4:-4, 4:-4]   # bez krawędzi okna renderu
    tlo = a[0, 0]
    ys, xs = np.where(np.abs(a - tlo).sum(axis=2) > 12)
    a = a[max(ys.min() - 20, 0):ys.max() + 20, max(xs.min() - 20, 0):xs.max() + 20]
    a[np.abs(a - tlo).sum(axis=2) <= 24] = 255
    return a.astype(np.uint8)


obrazy = {n: render(n) for n in WIDOKI}

# --- strony ------------------------------------------------------------------
plt.rcParams["font.family"] = "DejaVu Sans"
A4 = (210 / 25.4, 297 / 25.4)
BRAZ = "#7a4a2a"


def nowa_strona():
    fig = plt.figure(figsize=A4)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 210)
    ax.set_ylim(0, 297)
    ax.axis("off")
    return fig, ax


def tekst(ax, x, y, s, fs=10, **kw):
    ax.text(x, y, s, fontsize=fs, va="top", ha=kw.pop("ha", "left"), wrap=False, **kw)


def akapit(ax, x, y, linie, fs=10, odstep=5.2):
    for i, l in enumerate(linie):
        ax.text(x, y - i * odstep, l, fontsize=fs, va="top", ha="left")
    return y - len(linie) * odstep


def obraz(ax, nazwa, x0, y0, w_max, h_max):
    a = obrazy[nazwa]
    h_px, w_px = a.shape[:2]
    w, h = w_max, w_max * h_px / w_px
    if h > h_max:
        h, w = h_max, h_max * w_px / h_px
    x0 = x0 + (w_max - w) / 2
    ax.imshow(a, extent=(x0, x0 + w, y0, y0 + h), interpolation="antialiased")
    return y0


def krok(ax, nr, y, tytul):
    ax.add_patch(plt.Circle((22, y - 3.5), 5, color=BRAZ))
    ax.text(22, y - 3.6, str(nr), color="white", fontsize=13, weight="bold", ha="center", va="center")
    ax.text(31, y, tytul, fontsize=14, weight="bold", va="top", color=BRAZ)


def stopka(ax, n):
    ax.text(105, 10, f"Stojak na 18 zapalniczek · instrukcja składania · strona {n}", fontsize=8,
            ha="center", color="0.45")


with PdfPages(WYJ / "instrukcja-skladania.pdf") as pdf:
    # ---------- strona 1: okładka ----------
    fig, ax = nowa_strona()
    tekst(ax, 105, 278, "Stojak na 18 zapalniczek", fs=24, ha="center", weight="bold", color=BRAZ)
    tekst(ax, 105, 266, "instrukcja składania", fs=15, ha="center", color="0.3")
    obraz(ax, "gotowy", 15, 160, 180, 95)
    y = akapit(ax, 20, 150, [
        "Dziękuję za wybór stojaka! Składa się z 3 modułów, a każdy moduł",
        "z 3 płyt połączonych kołkami. Składanie zajmuje ok. 10 minut",
        "i nie wymaga narzędzi.",
    ], fs=11, odstep=6)
    tekst(ax, 20, y - 6, "W zestawie", fs=13, weight="bold", color=BRAZ)
    akapit(ax, 24, y - 15, [
        "•  9 płyt: po 3 na moduł lewy (L), środkowy (S) i prawy (P)",
        f"•  16 kołków Ø{KD:.0f} × {KL:.0f} mm (+ zapasowe, jeśli są w opakowaniu)",
        "",
        "Pasuje do zapalniczek benzynowych typu Zippo",
        f"(ok. {ZX:.0f} × {ZY:.0f} × {ZW:.0f} mm), mieści 18 sztuk.",
        "",
        "Gniazda są pochylone o 10° do tyłu: zapalniczka opiera się",
        "o oparcie, a z przodu trzyma ją niska warga, więc widać ją prawie całą.",
    ], fs=10.5, odstep=5.8)
    stopka(ax, 1)
    pdf.savefig(fig)
    plt.close(fig)

    # ---------- strona 2: części ----------
    fig, ax = nowa_strona()
    tekst(ax, 20, 280, "Części", fs=18, weight="bold", color=BRAZ)
    obraz(ax, "zestaw", 15, 150, 180, 120)
    akapit(ax, 20, 140, [
        "Oznaczenia: litera = moduł (L lewy, S środkowy, P prawy),",
        "cyfra = piętro (1 najniższe, 2 średnie, 3 najwyższe).",
        "",
        "Jak rozpoznać płyty:",
        "•  L1 i P1: 3 gniazda z przodu. L1 ma otwory w boku tylko po prawej,",
        "    P1 tylko po lewej.",
        "•  S1: tylko 1 gniazdo z przodu, otwory w obu bokach.",
        "•  L2 i P2: węższe, prostokątne, po 2 gniazda (są takie same).",
        "•  S2: szeroka, ze ściętymi przednimi rogami, 2 gniazda.",
        "•  L3 i P3: małe, po 1 gnieździe (są takie same).",
        "•  S3: szeroka, 3 gniazda.",
        "",
        "Wskazówka: płyty da się założyć tylko w jednym położeniu, bo kołki",
        "siedzą z tyłu płyty. Jeśli coś nie pasuje, obróć płytę.",
    ], fs=10.5, odstep=5.8)
    stopka(ax, 2)
    pdf.savefig(fig)
    plt.close(fig)

    # ---------- strona 3: kroki 1-2 ----------
    fig, ax = nowa_strona()
    krok(ax, 1, 282, "Przygotuj kołki")
    akapit(ax, 31, 272, [
        "Weź jeden kołek i sprawdź, czy wchodzi w otwór płyty L1.",
        "Powinien wejść z lekkim oporem, palcami albo delikatnym",
        "dociśnięciem. Nie wbijaj na siłę, zobacz „Gdyby coś nie pasowało”.",
    ], fs=10.5, odstep=5.6)
    krok(ax, 2, 248, "Złóż moduł środkowy (S)")
    obraz(ax, "srodkowy", 40, 135, 130, 92)
    akapit(ax, 31, 128, [
        "a)  Połóż S1 gniazdami do góry. Włóż 2 kołki w otwory z tyłu płyty,",
        "     do połowy (ok. 10 mm wystaje).",
        "b)  Nałóż S2 tak, żeby kołki weszły w otwory od spodu. Dociśnij.",
        "c)  Włóż 2 kołki w 2 otwory na górze S2 (z tyłu płyty).",
        "d)  Nałóż S3 i dociśnij.",
    ], fs=10.5, odstep=5.8)
    stopka(ax, 3)
    pdf.savefig(fig)
    plt.close(fig)

    # ---------- strona 4: kroki 3-4 ----------
    fig, ax = nowa_strona()
    krok(ax, 3, 282, "Złóż moduły lewy (L) i prawy (P)")
    obraz(ax, "lewy", 45, 180, 120, 88)
    akapit(ax, 31, 173, [
        "Tak samo jak moduł środkowy: L1 + 2 kołki → L2 + 2 kołki → L3.",
        "Potem P1 + 2 kołki → P2 + 2 kołki → P3.",
    ], fs=10.5, odstep=5.8)
    krok(ax, 4, 150, "Połącz moduły")
    obraz(ax, "laczenie", 15, 75, 180, 62)
    akapit(ax, 31, 68, [
        "Włóż po 2 kołki w otwory w bokach płyty S1 (z lewej i z prawej).",
        "Dosuń moduł L z lewej strony, a moduł P z prawej, tak żeby kołki",
        "weszły w otwory w bokach L1 i P1.",
        "Kolejność od lewej: L · S · P.",
    ], fs=10.5, odstep=5.8)
    stopka(ax, 4)
    pdf.savefig(fig)
    plt.close(fig)

    # ---------- strona 5: zapalniczki, pielęgnacja, problemy ----------
    fig, ax = nowa_strona()
    krok(ax, 5, 282, "Włóż zapalniczki")
    obraz(ax, "zapalniczka", 20, 175, 75, 95)
    akapit(ax, 102, 268, [
        "Wsuń zapalniczkę spodem do gniazda",
        "i oprzyj o tylną ściankę (oparcie).",
        "Stoi pochylona o 10° do tyłu,",
        "a z przodu trzyma ją niska warga.",
        "",
        "Wyjmowanie: chwyć zapalniczkę,",
        "przechyl lekko do przodu i wyjmij",
        "do góry.",
    ], fs=10.5, odstep=5.8)
    tekst(ax, 20, 162, "Pielęgnacja", fs=13, weight="bold", color=BRAZ)
    akapit(ax, 20, 153, [
        "•  Stojak jest wydrukowany z PLA. Nie zostawiaj go w nagrzanym samochodzie",
        "    ani w pełnym słońcu za szybą, bo PLA mięknie w ok. 60 °C.",
        "•  Czyść suchą albo lekko wilgotną ściereczką, bez rozpuszczalników.",
        "•  Stojak można rozłożyć do przeprowadzki: zdejmij płyty do góry.",
    ], fs=10.5, odstep=5.8)
    tekst(ax, 20, 120, "Gdyby coś nie pasowało", fs=13, weight="bold", color=BRAZ)
    akapit(ax, 20, 111, [
        "•  Kołek wchodzi za ciasno: przetrzyj go drobnym papierem ściernym albo",
        "    delikatnie rozwierć otwór wiertłem 6,5 mm, ręcznie.",
        "•  Kołek lata w otworze: kropla kleju do drewna albo kleju typu CA",
        "    (tylko jeśli nie planujesz rozkładać stojaka).",
        "•  Płyta nie chce wejść na kołki: sprawdź, czy to dobra płyta (strona 2)",
        "    i czy nie jest obrócona tyłem do przodu.",
        "•  Zapalniczka nie wchodzi do gniazda: gniazda mają 40 × 14,4 mm. Bardzo grube",
        "    wzory albo nakładki mogą się nie zmieścić.",
    ], fs=10.5, odstep=5.8)
    stopka(ax, 5)
    pdf.savefig(fig)
    plt.close(fig)

# ---------- wersja na 1 kartkę A4 (do pudełka) ----------
def krok_maly(ax, nr, x, y, tytul):
    ax.add_patch(plt.Circle((x + 3.2, y - 2.6), 3.2, color=BRAZ))
    ax.text(x + 3.2, y - 2.7, str(nr), color="white", fontsize=9, weight="bold", ha="center", va="center")
    ax.text(x + 8.5, y, tytul, fontsize=10, weight="bold", va="top", color=BRAZ)


def linie(ax, x, y, ls, fs=7.6, od=3.6):
    for i, l in enumerate(ls):
        ax.text(x, y - i * od, l, fontsize=fs, va="top", ha="left")
    return y - len(ls) * od


fig, ax = nowa_strona()
# nagłówek
ax.text(105, 288, "Stojak na 18 zapalniczek · instrukcja składania", fontsize=16, weight="bold",
        ha="center", va="top", color=BRAZ)
ax.text(105, 280, f"3 moduły × 3 płyty + 16 kołków Ø{KD:.0f}×{KL:.0f} mm  ·  ok. 10 minut  ·  bez narzędzi  ·  "
        f"pasuje do zapalniczek typu Zippo (ok. {ZX:.0f}×{ZY:.0f}×{ZW:.0f} mm)", fontsize=7.6, ha="center", va="top",
        color="0.3")
ax.plot([12, 198], [275, 275], color=BRAZ, lw=0.8)

# części
ax.text(12, 271, "Części", fontsize=11, weight="bold", va="top", color=BRAZ)
obraz(ax, "zestaw", 10, 212, 112, 56)
linie(ax, 126, 268, [
    "Litera = moduł: L lewy, S środkowy, P prawy.",
    "Cyfra = piętro: 1 najniższe, 2 średnie, 3 najwyższe.",
    "",
    "L1, P1: 3 gniazda; otwory w boku: L1 po prawej,",
    "             P1 po lewej.",
    "S1: 1 gniazdo, otwory w obu bokach.",
    "L2 = P2: węższe, 2 gniazda.",
    "S2: szeroka, ścięte przednie rogi, 2 gniazda.",
    "L3 = P3: małe, 1 gniazdo.   S3: szeroka, 3 gniazda.",
    "",
    "Płyta pasuje tylko w jednym położeniu (kołki są z tyłu).",
], fs=7.4, od=3.5)
ax.plot([12, 198], [208, 208], color="0.8", lw=0.5)

# krok 1-2
krok_maly(ax, 1, 12, 204, "Sprawdź kołek")
linie(ax, 20.5, 197, [
    "Kołek ma wejść w otwór z lekkim oporem,",
    "palcami. Nie wbijaj na siłę (patrz niżej).",
])
krok_maly(ax, 2, 12, 186, "Złóż moduł środkowy (S)")
linie(ax, 20.5, 179, [
    "S1 gniazdami do góry → 2 kołki w otwory",
    "z tyłu, do połowy → nałóż S2 i dociśnij",
    "→ 2 kołki w otwory z tyłu S2 → nałóż S3.",
])
obraz(ax, "srodkowy", 20, 132, 58, 34)
# krok 3-4
krok_maly(ax, 3, 108, 204, "Złóż moduły L i P")
linie(ax, 116.5, 197, [
    "Tak samo: L1 + 2 kołki → L2 + 2 kołki → L3,",
    "potem P1 → P2 → P3.",
])
krok_maly(ax, 4, 108, 186, "Połącz moduły")
linie(ax, 116.5, 179, [
    "Po 2 kołki w boki S1 (z lewej i z prawej).",
    "Dosuń L z lewej i P z prawej. Kolejność L · S · P.",
])
obraz(ax, "laczenie", 108, 132, 92, 34)
ax.plot([12, 198], [128, 128], color="0.8", lw=0.5)

# krok 5
krok_maly(ax, 5, 12, 124, "Włóż zapalniczki")
obraz(ax, "zapalniczka", 12, 66, 42, 46)
linie(ax, 57, 116, [
    "Spodem do gniazda i oprzyj",
    "o tylną ściankę (oparcie).",
    "Stoi pochylona o 10° do tyłu,",
    "z przodu trzyma ją niska warga.",
    "",
    "Wyjmowanie: przechyl lekko",
    "do przodu i wyjmij do góry.",
])
# pielęgnacja + problemy
ax.text(108, 124, "Pielęgnacja", fontsize=10, weight="bold", va="top", color=BRAZ)
y = linie(ax, 108, 117, [
    "•  Stojak jest z PLA, mięknie w ok. 60 °C: nie zostawiaj",
    "    w nagrzanym aucie ani w pełnym słońcu za szybą.",
    "•  Czyść suchą lub lekko wilgotną ściereczką.",
    "•  Do przeprowadzki: zdejmij płyty do góry.",
])
ax.text(108, y - 3, "Gdyby coś nie pasowało", fontsize=10, weight="bold", va="top", color=BRAZ)
linie(ax, 108, y - 10, [
    "•  Kołek za ciasny: przetrzyj drobnym papierem ściernym",
    "    albo rozwierć otwór ręcznie wiertłem 6,5 mm.",
    "•  Kołek luźny: kropla kleju (jeśli nie będziesz rozkładać).",
    "•  Płyta nie wchodzi: sprawdź oznaczenie i czy nie jest",
    "    obrócona tyłem do przodu.",
    "•  Gniazda mają 40 × 14,4 mm: bardzo grube wzory",
    "    lub nakładki mogą się nie zmieścić.",
])
obraz(ax, "gotowy", 12, 14, 186, 44)
fig.savefig(WYJ / "instrukcja-1-strona.pdf")
fig.savefig(WYJ / "instrukcja-1-strona.png", dpi=110)
plt.close(fig)

# podgląd stron jako PNG (do README / aukcji)
subprocess.run(["pdftoppm", "-png", "-r", "110", str(WYJ / "instrukcja-skladania.pdf"), str(WYJ / "podglad-strona")],
               check=False, capture_output=True)
for f in TMP.glob("*.png"):
    f.unlink()
TMP.rmdir()
print("Zapisano:", WYJ / "instrukcja-skladania.pdf")
