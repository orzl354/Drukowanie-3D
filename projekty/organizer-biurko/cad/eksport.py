"""STL z OpenSCAD -> projekt Bambu Studio (szablon i kod z projektu podstawka-kaido).  Użycie: python3 eksport.py"""
from pathlib import Path
import json
import re
import subprocess
import sys
import zipfile

CAD = Path(__file__).resolve().parent
STL = CAD.parent / "stl"
sys.dont_write_bytecode = True
sys.path.insert(0, str(CAD.parent.parent / "podstawka-kaido" / "cad"))
import bambu_projekt as bambu  # noqa: E402

bambu.CAD, bambu.STL = CAD, STL
Y_START = 5  # mm od przodu stołu: przy Y od -0,5 do 1 drukarka kładzie linię testową



def eksport(czesc, nazwa):
    stl, wyj = STL / f"{nazwa}.stl", STL / f"PROJEKT-BAMBU-{nazwa}.3mf"
    r = subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(stl), "-D", f'czesc="{czesc}"', str(CAD / "organizer.scad")],
                       capture_output=True, text=True)
    log = r.stdout + r.stderr  # xvfb-run przekierowuje błędy OpenSCAD na stdout
    if r.returncode or "ERROR" in log or "WARNING" in log:
        raise SystemExit(log)
    # bez brimu: przy 255 mm wyszedłby poza stół, a krawędzie zostają czyste; 4 = czarny PLA
    bambu.zbuduj(stl, nazwa, wyj, {"seam_position": "aligned", "outer_wall_speed": ["100"], "brim_type": "no_brim"}, filament=4)
    return wyj


eksport("telefony", "tacka-2-telefony")
wyj = eksport("druk", "organizer")

# zbuduj() kładzie model na środku stołu, tu przesuwamy go w Y
with zipfile.ZipFile(wyj) as z:
    pliki = {n: z.read(n) for n in z.namelist()}
plyta = json.loads(pliki["Metadata/plate_1.json"])
x0, y0, x1, y1 = plyta["bbox_all"]
glebokosc = y1 - y0
bbox = [x0, Y_START, x1, Y_START + glebokosc]
assert min(bbox) >= 0 and max(bbox) <= bambu.STOL, f"poza stołem: {bbox}"
plyta["bbox_all"] = plyta["bbox_objects"][0]["bbox"] = bbox
pliki["Metadata/plate_1.json"] = json.dumps(plyta).encode()
m, ile = re.subn(r'(<item [^>]*transform="1 0 0 0 1 0 0 0 1 [\d.]+ )[\d.]+', rf"\g<1>{Y_START + glebokosc / 2}",
                 pliki["3D/3dmodel.model"].decode())
assert ile == 1
pliki["3D/3dmodel.model"] = m.encode()
with zipfile.ZipFile(wyj, "w", zipfile.ZIP_DEFLATED) as z:
    for n, d in pliki.items():
        z.writestr(n, d)
print("Na stole:", [round(b, 1) for b in bbox])
