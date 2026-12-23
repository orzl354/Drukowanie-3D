"""Eksport podstawki v2 do druku: STL z OpenSCAD -> czyste pliki 3MF (sama geometria).

Użycie:
    python3 eksport.py                       # podstawka + tabliczka z domyślnym napisem
    python3 eksport.py "SILVIA S15"          # dodatkowo tabliczka z własnym napisem

Każdy plik 3MF = jedna część w jednym kolorze (zero zmian filamentu w trakcie druku).
"""
from pathlib import Path
import re
import subprocess
import sys
import zipfile

CAD = Path(__file__).resolve().parent
STL = CAD.parent / "stl"
SCAD = CAD / "podstawka.scad"
STOL = 256  # A1: 256 x 256 mm


def openscad(czesc, plik, extra=()):
    cmd = ["openscad", "-o", str(plik), "-D", f'czesc="{czesc}"', *extra, str(SCAD)]
    if subprocess.run(["which", "xvfb-run"], capture_output=True).returncode == 0:
        cmd = ["xvfb-run", "-a", *cmd]
    subprocess.run(cmd, check=True, capture_output=True)


def wczytaj_stl(sciezka):
    """ASCII STL -> (wierzchołki bez powtórzeń, trójkąty jako indeksy)."""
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
    return wierz, troj


def zapisz_3mf(stl, nazwa, wyj):
    wierz, troj = wczytaj_stl(stl)
    mn = [min(v[i] for v in wierz) for i in range(3)]
    mx = [max(v[i] for v in wierz) for i in range(3)]
    # część na środku stołu
    px, py = (STOL - (mx[0] - mn[0])) / 2, (STOL - (mx[1] - mn[1])) / 2
    vx = "".join(f'<vertex x="{x - mn[0]:.5f}" y="{y - mn[1]:.5f}" z="{z - mn[2]:.5f}"/>' for x, y, z in wierz)
    tx = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in troj)
    model = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<model unit="millimeter" xml:lang="en-US" '
             'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
             f'<metadata name="Title">{nazwa}</metadata><resources>'
             f'<object id="1" name="{nazwa}" type="model"><mesh><vertices>{vx}</vertices>'
             f'<triangles>{tx}</triangles></mesh></object></resources>'
             f'<build><item objectid="1" transform="1 0 0 0 1 0 0 0 1 {px:.3f} {py:.3f} 0"/></build></model>')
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
    wym = " x ".join(f"{mx[i] - mn[i]:.1f}" for i in range(3))
    print(f"Zapisano: {wyj.relative_to(CAD.parent)}  ({wym} mm)")


def nazwa_pliku(tekst):
    return re.sub(r"[^a-z0-9]+", "-", tekst.lower()).strip("-")


if __name__ == "__main__":
    STL.mkdir(exist_ok=True)
    openscad("podstawka", STL / "podstawka-v2.stl")
    openscad("tabliczka", STL / "tabliczka-v2.stl")
    zapisz_3mf(STL / "podstawka-v2.stl", "podstawka v2", STL / "DO-DRUKU" / "1-podstawka-v2.3mf")
    zapisz_3mf(STL / "tabliczka-v2.stl", "tabliczka", STL / "DO-DRUKU" / "2-tabliczka.3mf")
    for tekst in sys.argv[1:]:
        tmp = STL / f"tabliczka-{nazwa_pliku(tekst)}.stl"
        openscad("tabliczka", tmp, ["-D", f'tab_tekst="{tekst}"'])
        zapisz_3mf(tmp, f"tabliczka {tekst}", STL / "DO-DRUKU" / f"2-tabliczka-{nazwa_pliku(tekst)}.3mf")
        tmp.unlink()
