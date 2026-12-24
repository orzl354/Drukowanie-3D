"""Buduje pliki PROJEKTU Bambu Studio (z ustawieniami druku) dla podstawki v2 i tabliczki.

Szablon: plik projektu v1 Tomka (A1, Bambu PLA Basic, 0,20 mm Standard, Textured PEI).
Z szablonu zostają wszystkie ustawienia, podmieniana jest geometria i kilka parametrów:
  - podstawka: szew „Z tyłu” (spód podstawki leży od tyłu stołu, więc szew trafia na spód),
               filament 4 (czarny PLA, jak w v1),
  - tabliczka: warstwa 0,16 mm (ostrzejsze litery), filament 2 (żółty PLA).

Użycie: python3 bambu_projekt.py   (najpierw eksport.py, który robi STL-e)
"""
from pathlib import Path
import datetime
import io
import json
import re
import subprocess
import zipfile

from PIL import Image

CAD = Path(__file__).resolve().parent
STL = CAD.parent / "stl"
SZABLON = STL / "podstawka_skyline_2_poprawiona-v1.3mf"
STOL = 256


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
    return wierz, troj


def miniatury(stl):
    """Rendery do miniatur projektu (Bambu i tak odświeża je przy zapisie)."""
    obrazy = {}
    for nazwa, kamera in (("iso", "0,0,0,55,0,25,0"), ("gora", "0,0,0,0,0,0,0")):
        png = STL / f"_mini_{nazwa}.png"
        scad = STL / "_mini.scad"
        scad.write_text(f'color("#3a3a3a") import("{stl}");')
        cmd = ["openscad", "-o", str(png), "--imgsize=512,512", "--viewall", "--autocenter",
               "--colorscheme=Tomorrow", f"--camera={kamera}", str(scad)]
        if subprocess.run(["which", "xvfb-run"], capture_output=True).returncode == 0:
            cmd = ["xvfb-run", "-a", *cmd]
        subprocess.run(cmd, check=True, capture_output=True)
        obrazy[nazwa] = png.read_bytes()
        png.unlink()
        scad.unlink()
    male = io.BytesIO()
    Image.open(io.BytesIO(obrazy["iso"])).resize((128, 128)).save(male, "PNG")
    return {"Metadata/plate_1.png": obrazy["iso"], "Metadata/plate_no_light_1.png": obrazy["iso"],
            "Metadata/plate_1_small.png": male.getvalue(), "Metadata/top_1.png": obrazy["gora"],
            "Metadata/pick_1.png": obrazy["gora"]}


def szew_na_scianach(wierz, troj, warunek):
    """Zwraca zbiór trójkątów, na których „malujemy” szew (wymuszenie, jak pędzlem w Bambu)."""
    wynik = set()
    for i, (a, b, c) in enumerate(troj):
        A, B, C = wierz[a], wierz[b], wierz[c]
        u = [B[k] - A[k] for k in range(3)]
        v = [C[k] - A[k] for k in range(3)]
        n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
        dl = sum(x * x for x in n) ** 0.5 or 1
        srodek = [(A[k] + B[k] + C[k]) / 3 for k in range(3)]
        if warunek([x / dl for x in n], srodek):
            wynik.add(i)
    return wynik


def zbuduj(stl, nazwa, wyj, zmiany, filament, szew=None):
    wierz, troj = wczytaj_stl(stl)
    malowane = szew_na_scianach(wierz, troj, szew) if szew else set()
    mn = [min(v[i] for v in wierz) for i in range(3)]
    mx = [max(v[i] for v in wierz) for i in range(3)]
    sr = [(mn[i] + mx[i]) / 2 for i in range(3)]
    wym = [mx[i] - mn[i] for i in range(3)]
    # Bambu trzyma siatkę wyśrodkowaną w (0,0,0), a położenie na stole w transformacji
    vx = "\n".join(f'     <vertex x="{x - sr[0]:.5f}" y="{y - sr[1]:.5f}" z="{z - sr[2]:.5f}"/>' for x, y, z in wierz)
    # paint_seam="4" = cały trójkąt z wymuszonym szwem (to samo zapisuje pędzel „Malowanie szwu”)
    tx = "\n".join(f'     <triangle v1="{a}" v2="{b}" v3="{c}"' + (' paint_seam="4"' if i in malowane else '') + '/>'
                    for i, (a, b, c) in enumerate(troj))
    dzis = datetime.date.today().isoformat()

    zin = zipfile.ZipFile(SZABLON)
    pliki = {n: zin.read(n) for n in zin.namelist()}

    obj = pliki["3D/Objects/object_1.model"].decode()
    obj = re.sub(r"<vertices>.*?</vertices>", f"<vertices>\n{vx}\n    </vertices>", obj, flags=re.S)
    obj = re.sub(r"<triangles>.*?</triangles>", f"<triangles>\n{tx}\n    </triangles>", obj, flags=re.S)
    pliki["3D/Objects/object_1.model"] = obj.encode()

    glowny = pliki["3D/3dmodel.model"].decode()
    glowny = re.sub(r'(<item objectid="2"[^>]*transform=")[^"]*"',
                    rf'\g<1>1 0 0 0 1 0 0 0 1 {STOL / 2} {STOL / 2} {wym[2] / 2:.6f}"', glowny)
    glowny = re.sub(r'(name="(?:CreationDate|ModificationDate)">)[^<]*', rf"\g<1>{dzis}", glowny)
    glowny = re.sub(r'(name="Title">)[^<]*', rf"\g<1>{nazwa}", glowny)
    pliki["3D/3dmodel.model"] = glowny.encode()

    ms = pliki["Metadata/model_settings.config"].decode()
    ms = ms.replace("podstawka skyline 2.stl", f"{nazwa}.stl")
    ms = re.sub(r'(<metadata key="extruder" value=")\d+', rf"\g<1>{filament}", ms)
    ms = re.sub(r'face_count="\d+"', f'face_count="{len(troj)}"', ms)
    for os_ in "xyz":
        ms = re.sub(rf'(key="source_offset_{os_}" value=")[^"]*', r"\g<1>0", ms)
    ms = re.sub(r'(<assemble_item object_id="2" instance_id="0" transform="1 0 0 0 )[^"]*"',
                rf'\g<1>1 0 0 0 1 0 0 {wym[2] / 2:.6f}"', ms)
    pliki["Metadata/model_settings.config"] = ms.encode()

    ust = json.loads(pliki["Metadata/project_settings.config"])
    for k, v in zmiany.items():
        assert k in ust, f"brak klucza {k} w ustawieniach szablonu"
        ust[k] = v
    pliki["Metadata/project_settings.config"] = json.dumps(ust, indent=4, ensure_ascii=False).encode()

    plyta = json.loads(pliki["Metadata/plate_1.json"])
    bbox = [STOL / 2 - wym[0] / 2, STOL / 2 - wym[1] / 2, STOL / 2 + wym[0] / 2, STOL / 2 + wym[1] / 2]
    plyta["bbox_all"] = bbox
    plyta["bbox_objects"][0].update(bbox=bbox, name=f"{nazwa}.stl", layer_height=float(ust["layer_height"]))
    pliki["Metadata/plate_1.json"] = json.dumps(plyta).encode()

    pliki.update(miniatury(stl))
    wyj.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(wyj, "w", zipfile.ZIP_DEFLATED) as z:
        for n, d in pliki.items():
            z.writestr(n, d)
    print(f"Zapisano: {wyj.relative_to(CAD.parent)}  ({wym[0]:.1f} x {wym[1]:.1f} x {wym[2]:.1f} mm, "
          f"filament {filament}, zmiany: {zmiany}, trójkąty z szwem: {len(malowane)})")


if __name__ == "__main__":
    zbuduj(STL / "podstawka-v2.stl", "podstawka kaido v2.3",
           STL / "DO-DRUKU" / "PROJEKT-BAMBU-1-podstawka-v2.3-SZEW-W-ROWKU.3mf",
           # szew „Wyrównany” + wymuszenie tylko w rowkach V; ściana zewnętrzna wolniej (lepsza powierzchnia i szew)
           {"seam_position": "aligned", "outer_wall_speed": ["100"]}, filament=4,
           # STL ma Y od -65,4 (przód stołu) do 0 (tył stołu = spód podstawki).
           # Rowek na spodzie: skośne ścianki (|nx| ~ 0,71) z normalną w stronę +Y, przy y ~ 0.
           # Rowek w dnie komory: skośne ścianki z normalną w stronę -Y, przy y ~ -1,6.
           # |x| < 50 odcina zaokrąglone krawędzie spodu przy bokach (mają podobne normalne).
           szew=lambda n, c: abs(n[0]) > 0.6 and abs(c[0]) < 50 and ((n[1] > 0.6 and c[1] > -1.0) or (n[1] < -0.6 and -3.0 < c[1] < -0.5)))
    zbuduj(STL / "tabliczka-v2.stl", "tabliczka",
           STL / "DO-DRUKU" / "PROJEKT-BAMBU-2-tabliczka.3mf",
           {"seam_position": "back", "layer_height": "0.16"}, filament=2)
