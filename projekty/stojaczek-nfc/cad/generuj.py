"""Stojaczek NFC/QR dla konkretnej firmy: OpenSCAD -> STL -> projekty Bambu Studio.

Użycie:
    python3 generuj.py "Nazwa firmy" "https://link" ["Nagłówek"]

Szablon ustawień (A1, PLA Basic, 0,20 mm) i część kodu pochodzą z projektu podstawka-kaido.
"""
from pathlib import Path
import json
import re
import subprocess
import sys
import unicodedata
import zipfile

from PIL import ImageFont
import segno

CAD = Path(__file__).resolve().parent
STL = CAD.parent / "stl"
SCAD = CAD / "stojaczek.scad"
sys.dont_write_bytecode = True
sys.path.insert(0, str(CAD.parent.parent / "podstawka-kaido" / "cad"))
import bambu_projekt as bambu  # noqa: E402

bambu.CAD, bambu.STL = CAD, STL
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
MAKS_SZER = 63  # mm na napis przy tabliczce 75 mm


def rozmiar(tekst, maks):
    """Największy rozmiar liter (parametr size w OpenSCAD), przy którym napis mieści się w MAKS_SZER."""
    szer_em = ImageFont.truetype(FONT, 1000).getlength(tekst) / 1000
    return round(min(maks, MAKS_SZER / (szer_em * 100 / 72)), 2)


def openscad(czesc, wyj, param):
    cmd = ["xvfb-run", "-a", "openscad", "-o", str(wyj), "-D", f'czesc="{czesc}"']
    for k, v in param.items():
        cmd += ["-D", f"{k}={json.dumps(v, ensure_ascii=False)}"]
    r = subprocess.run([*cmd, str(SCAD)], capture_output=True, text=True)
    log = r.stdout + r.stderr  # xvfb-run przekierowuje błędy OpenSCAD na stdout
    if r.returncode or "ERROR" in log or "WARNING" in log:
        raise SystemExit("OpenSCAD: " + "\n".join(w for w in log.splitlines() if "ERROR" in w or "WARNING" in w))


def projekt_2_kolory(stl_a, stl_b, nazwa, wyj, fil_a, fil_b, zmiany):
    """Jeden obiekt z dwóch brył (tabliczka + relief), każda ze swoim filamentem."""
    bryly = [bambu.wczytaj_stl(stl_a), bambu.wczytaj_stl(stl_b)]
    wszystkie = [v for w, _ in bryly for v in w]
    mn = [min(v[i] for v in wszystkie) for i in range(3)]
    mx = [max(v[i] for v in wszystkie) for i in range(3)]
    sr = [(a + b) / 2 for a, b in zip(mn, mx)]
    h, pol = mx[2] - mn[2], bambu.STOL / 2

    with zipfile.ZipFile(bambu.SZABLON) as z:
        pliki = {n: z.read(n) for n in z.namelist()}

    obj = pliki["3D/Objects/object_1.model"].decode()
    glowa, stopka = obj[:obj.index("<resources>") + 11], obj[obj.index("</resources>"):]
    ciala = ""
    for nr, (w, t) in enumerate(bryly, 1):
        vx = "".join(f'<vertex x="{x - sr[0]:.5f}" y="{y - sr[1]:.5f}" z="{z - sr[2]:.5f}"/>\n' for x, y, z in w)
        tx = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>\n' for a, b, c in t)
        ciala += (f'\n<object id="{nr}" p:UUID="000{nr}0000-81cb-4c03-9d28-80fed5dfa1dc" type="model"><mesh>'
                  f'<vertices>\n{vx}</vertices><triangles>\n{tx}</triangles></mesh></object>\n')
    pliki["3D/Objects/object_1.model"] = (glowa + ciala + stopka).encode()

    g = pliki["3D/3dmodel.model"].decode()
    skl = "".join(f'<component p:path="/3D/Objects/object_1.model" objectid="{i}" '
                  f'p:UUID="000{i}0000-b206-40ff-9872-83e8017abed1" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n' for i in (1, 2))
    g = re.sub(r"<components>.*?</components>", f"<components>\n{skl}</components>", g, flags=re.S)
    g = g.replace('<object id="2"', '<object id="3"').replace('objectid="2" p:UUID="00000002', 'objectid="3" p:UUID="00000002')
    g = re.sub(r'(<item objectid="3"[^>]*transform=")[^"]*"', rf'\g<1>1 0 0 0 1 0 0 0 1 {pol} {pol} {h / 2:.6f}"', g)
    pliki["3D/3dmodel.model"] = g.encode()

    ms = pliki["Metadata/model_settings.config"].decode()
    czesci = "".join(
        f'<part id="{i}" subtype="normal_part"><metadata key="name" value="{n}"/>'
        f'<metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/><metadata key="extruder" value="{f}"/>'
        f'<mesh_stat face_count="{len(b[1])}" edges_fixed="0" degenerate_facets="0" facets_removed="0" '
        f'facets_reversed="0" backwards_edges="0"/></part>\n'
        for i, n, f, b in ((1, "tabliczka", fil_a, bryly[0]), (2, "napisy i QR", fil_b, bryly[1])))
    ms = re.sub(r'<object id="2">.*?</object>',
                f'<object id="3"><metadata key="name" value="{nazwa}"/><metadata key="extruder" value="{fil_a}"/>\n{czesci}</object>',
                ms, flags=re.S)
    ms = ms.replace('key="object_id" value="2"', 'key="object_id" value="3"')
    ms = re.sub(r"<assemble>.*?</assemble>",
                f'<assemble><assemble_item object_id="3" instance_id="0" transform="1 0 0 0 1 0 0 0 1 0 0 {h / 2:.6f}" offset="0 0 0"/></assemble>',
                ms, flags=re.S)
    pliki["Metadata/model_settings.config"] = ms.encode()

    u = json.loads(pliki["Metadata/project_settings.config"])
    for k, v in zmiany.items():
        assert k in u, k
        u[k] = v
    for k in ("filament_colour", "filament_multi_colour"):
        u[k][0] = "#FFFFFF"  # slot 1 w projekcie = biały PLA na tabliczkę
    pliki["Metadata/project_settings.config"] = json.dumps(u, indent=4, ensure_ascii=False).encode()

    pj = json.loads(pliki["Metadata/plate_1.json"])
    bb = [pol - (mx[0] - mn[0]) / 2, pol - (mx[1] - mn[1]) / 2, pol + (mx[0] - mn[0]) / 2, pol + (mx[1] - mn[1]) / 2]
    pj["bbox_all"] = bb
    pj["bbox_objects"][0].update(bbox=bb, name=nazwa)
    pliki["Metadata/plate_1.json"] = json.dumps(pj).encode()
    pliki.update(bambu.miniatury(stl_a))
    with zipfile.ZipFile(wyj, "w", zipfile.ZIP_DEFLATED) as z:
        for n, d in pliki.items():
            z.writestr(n, d)
    print("Zapisano:", wyj.relative_to(CAD.parent))


def generuj(firma, link, naglowek="Zostaw nam opinię"):
    kod = segno.make(link, error="m", micro=False)
    qr = [[1 if m else 0 for m in w] for w in kod.matrix]
    l1, l2 = "Przyłóż telefon", "lub zeskanuj kod"
    param = {"nazwa": firma, "naglowek": naglowek, "linia1": l1, "linia2": l2, "qr": qr,
             "roz_naglowek": rozmiar(naglowek, 6), "roz_linie": min(rozmiar(l1, 4), rozmiar(l2, 4)),
             "roz_nazwa": rozmiar(firma, 4.4)}
    slug = unicodedata.normalize("NFKD", firma.replace("ł", "l").replace("Ł", "L")).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", slug.lower()).strip("-")
    kat = STL / slug
    kat.mkdir(parents=True, exist_ok=True)
    for c in ("tabliczka", "relief", "podporka"):
        openscad(c, kat / f"{c}.stl", param)
    print(f"QR: wersja {kod.version}, korekcja {kod.error}, {len(qr)} modułów po {min(2.0, 54 / len(qr)):.2f} mm")
    projekt_2_kolory(kat / "tabliczka.stl", kat / "relief.stl", f"tabliczka {slug}",
                     kat / "PROJEKT-BAMBU-1-tabliczka.3mf", 1, 4, {"seam_position": "aligned"})
    bambu.zbuduj(kat / "podporka.stl", "podporka", kat / "PROJEKT-BAMBU-2-podporka.3mf",
                 {"seam_position": "aligned", "outer_wall_speed": ["100"]}, filament=4)
    (kat / "parametry.json").write_text(json.dumps({**param, "link": link}, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    generuj(*sys.argv[1:4])
