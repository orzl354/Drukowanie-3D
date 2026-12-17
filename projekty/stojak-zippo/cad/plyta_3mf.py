"""
Składa części stojaka na 9 zapalniczek w jeden plik 3MF z kilkoma OSOBNYMI obiektami,
rozłożonymi na stole A1 (256 × 256 mm). Każdy obiekt ma nazwę, więc w Bambu Studio
można mu przypisać inny filament albo przenieść na inną płytę.

    python3 cad/plyta_3mf.py      (najpierw wyeksportuj STL-e z stojak.scad)

Wynik: stl/stojak-9szt-komplet.3mf
"""
from pathlib import Path
import zipfile

TU = Path(__file__).resolve().parent
STL = TU.parent / "stl"

# (plik STL, nazwa obiektu w slicerze, [przesunięcia X, Y na stole])
UKLAD = [
    ("podstawa.stl", "1 podstawa", [(60, 8)]),
    ("srodek.stl",   "2 srodek",   [(60, 110)]),
    ("gora.stl",     "3 gora",     [(60, 180)]),
    # 4 kołki + 1 zapasowy; stoją pionowo (okrągłe, bez spłaszczenia od stołu)
    ("kolek.stl",    "4 kolek",    [(25, 30), (25, 55), (25, 80), (25, 105), (25, 130)]),
]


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
         '<metadata name="Title">Stojak na zapalniczki Zippo - 9 szt.</metadata>'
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

wyj = STL / "stojak-9szt-komplet.3mf"
with zipfile.ZipFile(wyj, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", typy)
    z.writestr("_rels/.rels", rels)
    z.writestr("3D/3dmodel.model", model)
print("Zapisano:", wyj, f"({nr - 1} obiektów)")
