"""STL z OpenSCAD -> projekt Bambu Studio z ustawieniami (szablon i kod z projektu podstawka-kaido).

Użycie: python3 eksport.py
"""
from pathlib import Path
import subprocess
import sys

CAD = Path(__file__).resolve().parent
STL = CAD.parent / "stl"
sys.path.insert(0, str(CAD.parent.parent / "podstawka-kaido" / "cad"))
sys.dont_write_bytecode = True
import bambu_projekt as bambu  # noqa: E402

bambu.CAD, bambu.STL = CAD, STL  # miniatury i ścieżki w tym projekcie; szablon zostaje z kaido

stl = STL / "podkladka-82mm.stl"
subprocess.run(["xvfb-run", "-a", "openscad", "-o", str(stl), str(CAD / "podkladka.scad")], check=True, capture_output=True)
bambu.zbuduj(stl, "podkladka 82 mm", STL / "PROJEKT-BAMBU-podkladka-82mm.3mf",
             # okrąg nie ma narożnika na szew, więc szew skośny (scarf) na ścianie zewnętrznej i wolniejsza ściana
             {"seam_position": "aligned", "seam_slope_type": "external",
              "override_filament_scarf_seam_setting": "1", "outer_wall_speed": ["100"]},
             filament=3)  # 3 = czarny PETG Basic
