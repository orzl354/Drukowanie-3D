"""STL z OpenSCAD -> projekty Bambu Studio (szablon i kod z projektu podstawka-kaido).  Użycie: python3 eksport.py"""
from pathlib import Path
import subprocess
import sys

CAD = Path(__file__).resolve().parent
STL = CAD.parent / "stl"
sys.dont_write_bytecode = True
sys.path.insert(0, str(CAD.parent.parent / "podstawka-kaido" / "cad"))
import bambu_projekt as bambu  # noqa: E402

bambu.CAD, bambu.STL = CAD, STL
USTAWIENIA = {"seam_position": "aligned", "outer_wall_speed": ["100"]}

for czesc, plik in (("probka", "0-probka-zlacza"), ("gora", "1-polowka-gorna"), ("dol", "2-polowka-dolna")):
    stl = STL / f"{plik}.stl"
    r = subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(stl), "-D", f'czesc="{czesc}"', str(CAD / "organizer.scad")],
                       capture_output=True, text=True)
    log = r.stdout + r.stderr  # xvfb-run przekierowuje błędy OpenSCAD na stdout
    if r.returncode or "ERROR" in log or "WARNING" in log:
        raise SystemExit(log)
    bambu.zbuduj(stl, plik, STL / f"PROJEKT-BAMBU-{plik}.3mf", USTAWIENIA, filament=4)  # 4 = czarny PLA
