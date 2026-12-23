"""Eksport podestów 1:64 do druku: STL z OpenSCAD -> czyste pliki 3MF (sama geometria, osobne obiekty).

Użycie:  python3 eksport.py
Każdy plik = jeden kolor. Obiekty są osobne, więc nieudany element można w slicerze wyłączyć.
"""
from pathlib import Path
import subprocess
import zipfile

CAD = Path(__file__).resolve().parent
STL = CAD.parent / "stl"
SCAD = CAD / "podest.scad"
STOL = 256


def openscad(czesc, plik):
    cmd = ["openscad", "-o", str(plik), "-D", f'czesc="{czesc}"', str(SCAD)]
    if subprocess.run(["which", "xvfb-run"], capture_output=True).returncode == 0:
        cmd = ["xvfb-run", "-a", *cmd]
    subprocess.run(cmd, check=True, capture_output=True)


def wczytaj_stl(sciezka):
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
    mn = [min(v[i] for v in wierz) for i in range(3)]
    mx = [max(v[i] for v in wierz) for i in range(3)]
    wierz = [(x - mn[0], y - mn[1], z - mn[2]) for x, y, z in wierz]
    return wierz, troj, [mx[i] - mn[i] for i in range(3)]


def zapisz_3mf(wyj, uklad):
    """uklad: lista (plik_stl, nazwa, [(x, y), ...]) - pozycje lewego-przedniego rogu na stole."""
    obiekty, elementy, nr = [], [], 1
    zakres = [STOL, STOL, 0, 0]
    for plik, nazwa, pozycje in uklad:
        wierz, troj, wym = wczytaj_stl(STL / plik)
        vx = "".join(f'<vertex x="{x:.5f}" y="{y:.5f}" z="{z:.5f}"/>' for x, y, z in wierz)
        tx = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in troj)
        siatka = f"<mesh><vertices>{vx}</vertices><triangles>{tx}</triangles></mesh>"
        for k, (px, py) in enumerate(pozycje):
            n = nazwa if len(pozycje) == 1 else f"{nazwa} {k + 1}"
            obiekty.append(f'<object id="{nr}" name="{n}" type="model">{siatka}</object>')
            elementy.append(f'<item objectid="{nr}" transform="1 0 0 0 1 0 0 0 1 {px} {py} 0"/>')
            zakres = [min(zakres[0], px), min(zakres[1], py), max(zakres[2], px + wym[0]), max(zakres[3], py + wym[1])]
            nr += 1
    assert zakres[0] >= 3 and zakres[1] >= 3 and zakres[2] <= STOL - 3 and zakres[3] <= STOL - 3, \
        f"{wyj.name}: układ wychodzi poza stół A1: {zakres}"
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<model unit="millimeter" xml:lang="en-US" '
             'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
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
    wyj.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(wyj, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", typy)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", model)
    print(f"Zapisano: {wyj.relative_to(CAD.parent)}  ({nr - 1} obiektów, zajęte na stole "
          f"{zakres[2] - zakres[0]:.0f} x {zakres[3] - zakres[1]:.0f} mm)")


if __name__ == "__main__":
    STL.mkdir(exist_ok=True)
    openscad("podest", STL / "podest.stl")
    openscad("kluczyk", STL / "kluczyk.stl")
    _, _, (sx, sy, _) = wczytaj_stl(STL / "podest.stl")
    odst = 8
    # paczka: 6 podestów w 2 kolumnach x 3 rzędach + 12 kluczyków w kolumnie z prawej
    x0 = (STOL - (2 * sx + odst + 10 + 2 * 16 + 6)) / 2
    y0 = (STOL - (3 * sy + 2 * odst)) / 2
    podesty = [(x0 + i * (sx + odst), y0 + j * (sy + odst)) for j in range(3) for i in range(2)]
    xk = x0 + 2 * sx + odst + 10
    kluczyki = [(xk + (k % 2) * 22, y0 + (k // 2) * 15) for k in range(12)]
    zapisz_3mf(STL / "DO-DRUKU" / "paczka-6-podestow-12-kluczykow.3mf",
               [("podest.stl", "podest", podesty), ("kluczyk.stl", "kluczyk", kluczyki)])
    # próbka: 1 podest + 2 kluczyki (sprawdzenie wcisku kluczyka i dziurki na wkręt)
    zapisz_3mf(STL / "DO-DRUKU" / "probka-1-podest-2-kluczyki.3mf",
               [("podest.stl", "podest", [((STOL - sx) / 2, (STOL - sy) / 2)]),
                ("kluczyk.stl", "kluczyk", [((STOL + sx) / 2 + 10, STOL / 2 - 12), ((STOL + sx) / 2 + 10, STOL / 2 + 2)])])
