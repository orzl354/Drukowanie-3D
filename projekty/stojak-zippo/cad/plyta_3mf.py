"""
Składa części stojaka w pliki 3MF (jeden plik = jeden stół A1) z kilkoma OSOBNYMI obiektami,
rozłożonymi na stole A1 (256 × 256 mm). Każdy obiekt ma nazwę, więc w Bambu Studio
można mu przypisać inny filament albo przenieść na inną płytę.

    python3 cad/plyta_3mf.py      (najpierw wyeksportuj STL-e z stojak.scad)

Wynik: stl/stojak18-{1,2,3}-modul-*.3mf (wersja koncowa), stl/stojak18-plyty-modul-*.3mf, stl/stojak-9szt-komplet.3mf
"""
from pathlib import Path
import zipfile

TU = Path(__file__).resolve().parent
STL = TU.parent / "stl"

KOLKI_4 = [(25, 30), (25, 55), (25, 80), (25, 105), (25, 130)]           # 4 + 1 zapasowy
KOLKI_8 = KOLKI_4 + [(40, 30), (40, 55), (40, 80), (40, 105)]          # + 4 boczne miedzy modulami

# plik wynikowy -> lista (plik STL, nazwa obiektu w slicerze, [pozycje X, Y na stole])
ZESTAWY = {
    # WERSJA KONCOWA: kazdy modul jednym wydrukiem, kolki tylko boczne (4 + 1 zapasowy)
    "stojak18-1-modul-lewy.3mf": [
        ("modul_lewy.stl", "1 modul lewy", [(50, 80)]),
    ],
    "stojak18-2-modul-srodkowy.3mf": [
        ("modul_srodkowy.stl", "2 modul srodkowy", [(60, 80)]),
        ("kolek.stl", "4 kolek boczny", [(25, 80), (25, 100), (25, 120), (25, 140), (25, 160)]),
    ],
    "stojak18-3-modul-prawy.3mf": [
        ("modul_prawy.stl", "3 modul prawy", [(50, 80)]),
    ],
    # DRUK PO PLYTACH (stl/DO-DRUKU): folder na kazdy modul, w nim 4 pliki - 3 plyty + kolki.
    # Kazda plyta wysrodkowana na stole A1. Plyty z gniazdem E czekaja na pomiar wzoru.
    "DO-DRUKU/modul-1-lewy/1-najnizsza.3mf": [("podstawa_lewa.stl", "modul-1-lewy: najnizsza", [(50, 80)])],
    "DO-DRUKU/modul-1-lewy/2-srednia.3mf": [("srodek_2.stl", "modul-1-lewy: srednia", [(66, 96)])],
    "DO-DRUKU/modul-1-lewy/3-najwyzsza-E-po-pomiarze-wzoru.3mf": [("gora_1_emblemat.stl", "modul-1-lewy: najwyzsza", [(92, 112)])],
    # 4 pionowe + 1 zapasowy
    "DO-DRUKU/modul-1-lewy/4-kolki-5szt.3mf": [("kolek.stl", "kolek 6x20", [(110, 113), (125, 113), (140, 113), (155, 113), (170, 113)])],
    "DO-DRUKU/modul-2-srodkowy/1-najnizsza.3mf": [("podstawa_srodkowa.stl", "modul-2-srodkowy: najnizsza", [(50, 80)])],
    "DO-DRUKU/modul-2-srodkowy/2-srednia.3mf": [("srodek_2_srodkowy.stl", "modul-2-srodkowy: srednia (sciete przednie rogi)", [(50, 96)])],
    "DO-DRUKU/modul-2-srodkowy/3-najwyzsza.3mf": [("gora_3.stl", "modul-2-srodkowy: najwyzsza, 3 gniazda", [(50, 112)])],
    # 4 pionowe + 4 boczne laczace moduly + 1 zapasowy
    "DO-DRUKU/modul-2-srodkowy/4-kolki-9szt.3mf": [("kolek.stl", "kolek 6x20", [(110, 113), (125, 113), (140, 113), (155, 113), (170, 113), (110, 128), (125, 128), (140, 128), (155, 128)])],
    "DO-DRUKU/modul-3-prawy/1-najnizsza.3mf": [("podstawa_prawa.stl", "modul-3-prawy: najnizsza", [(50, 80)])],
    "DO-DRUKU/modul-3-prawy/2-srednia.3mf": [("srodek_2.stl", "modul-3-prawy: srednia", [(66, 96)])],
    "DO-DRUKU/modul-3-prawy/3-najwyzsza-E-po-pomiarze-wzoru.3mf": [("gora_1_emblemat.stl", "modul-3-prawy: najwyzsza", [(92, 112)])],
    # 4 pionowe + 1 zapasowy
    "DO-DRUKU/modul-3-prawy/4-kolki-5szt.3mf": [("kolek.stl", "kolek 6x20", [(110, 113), (125, 113), (140, 113), (155, 113), (170, 113)])],
    # wszystkie kolki do calego stojaka naraz: 12 pionowych + 4 boczne + 2 zapasowe, siatka 6 x 3 na srodku stolu
    "DO-DRUKU/kolki-caly-zestaw-18szt.3mf": [
        ("kolek.stl", "kolek 6x20", [(90 + 15 * i, 105 + 15 * j) for j in range(3) for i in range(6)]),
    ],
    # wersja z plyt (3 plyty na modul + kolki pionowe)
    "stojak-9szt-komplet.3mf": [
        ("podstawa.stl", "1 podstawa", [(60, 8)]),
        ("srodek.stl",   "2 srodek",   [(60, 110)]),
        ("gora.stl",     "3 gora",     [(60, 180)]),
        ("kolek.stl",    "4 kolek",    KOLKI_4),
    ],
    "stojak18-plyty-modul-lewy.3mf": [
        ("podstawa_lewa.stl", "1 podstawa lewa (3 gniazda)", [(60, 8)]),
        ("srodek_2.stl",      "2 srodek (2 gniazda)",        [(60, 110)]),
        ("gora_1_emblemat.stl", "3 gora (1 gniazdo na wzor)", [(60, 180)]),
        ("kolek.stl",         "4 kolek",                     KOLKI_4),
    ],
    "stojak18-plyty-modul-srodkowy.3mf": [
        ("podstawa_srodkowa.stl", "1 podstawa srodkowa (1 gniazdo)", [(70, 8)]),
        ("srodek_2_srodkowy.stl", "2 srodek (2 gniazda)",            [(70, 110)]),
        ("gora_3.stl",            "3 gora (3 gniazda)",              [(70, 180)]),
        ("kolek.stl",             "4 kolek",                         KOLKI_8),
    ],
    "stojak18-plyty-modul-prawy.3mf": [
        ("podstawa_prawa.stl", "1 podstawa prawa (3 gniazda)", [(60, 8)]),
        ("srodek_2.stl",       "2 srodek (2 gniazda)",         [(60, 110)]),
        ("gora_1_emblemat.stl", "3 gora (1 gniazdo na wzor)", [(60, 180)]),
        ("kolek.stl",          "4 kolek",                      KOLKI_4),
    ],
}


def wczytaj_stl(sciezka):
    """ASCII STL -> (lista wierzchołków bez powtórzeń, lista trójkątów jako indeksy)."""
    wierz, indeks, troj, akt = [], {}, [], []
    for linia in sciezka.read_text().splitlines():
        cz = linia.split()
        if cz and cz[0] == "vertex":
            v = tuple(round(float(c), 5) for c in cz[1:4])
            if v not in indeks:
                indeks[v] = len(wierz)
                wierz.append(v)
            akt.append(indeks[v])
            if len(akt) == 3:
                troj.append(tuple(akt))
                akt = []
    if not troj:
        raise SystemExit(f"{sciezka}: brak trójkątów (czy to ASCII STL?)")
    return wierz, troj


def zapisz(plik_wyj, UKLAD):
    obiekty, elementy, nr = [], [], 1
    for plik, nazwa, pozycje in UKLAD:
        wierz, troj = wczytaj_stl(STL / plik)
        minx = min(v[0] for v in wierz)
        miny = min(v[1] for v in wierz)
        minz = min(v[2] for v in wierz)
        # siatka przesunięta tak, żeby jej lewy-przedni-dolny róg był w (0,0,0)
        vx = "".join(f'<vertex x="{x - minx:.5f}" y="{y - miny:.5f}" z="{z - minz:.5f}"/>' for x, y, z in wierz)
        tx = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in troj)
        siatka = f"<mesh><vertices>{vx}</vertices><triangles>{tx}</triangles></mesh>"
        for k, (px, py) in enumerate(pozycje):
            n = nazwa if len(pozycje) == 1 else f"{nazwa} {k + 1}"
            obiekty.append(f'<object id="{nr}" name="{n}" type="model">{siatka}</object>')
            elementy.append(f'<item objectid="{nr}" transform="1 0 0 0 1 0 0 0 1 {px} {py} 0"/>')
            nr += 1

    model = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<model unit="millimeter" xml:lang="en-US" '
             'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
             f'<metadata name="Title">Stojak Zippo - {plik_wyj[:-4]}</metadata>'
             f'<resources>{"".join(obiekty)}</resources><build>{"".join(elementy)}</build></model>')

    typy = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
            '</Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel0" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')

    wyj = STL / plik_wyj
    wyj.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(wyj, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", typy)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", model)
    print("Zapisano:", wyj, f"({nr - 1} obiektów)")


for plik_wyj, uklad in ZESTAWY.items():
    zapisz(plik_wyj, uklad)
