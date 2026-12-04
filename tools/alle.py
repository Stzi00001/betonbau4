"""Alle Inhalte (Torsion, Flachdecken) neu erzeugen (Reihenfolge wichtig), danach die App bauen.

Aufruf: python tools/alle.py
Bearbeitungen aus der App (content/*.edits.json) bleiben unberührt.
"""
import runpy
import subprocess
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
for skript in ["quiz_torsion.py", "teil1_torsion.py", "teil2bis4_torsion.py", "teil5_torsion.py", "rechner_torsion.py", "buch_torsion.py", "einheiten_torsion.py", "flachdecken_teil1.py", "flachdecken_teil2.py", "buch_flachdecke.py", "durchstanzen_teil1.py", "durchstanzen_teil2.py", "durchstanzen_teil34.py", "durchstanzen_teil5bis8.py", "buch_durchstanzen.py", "buch_durchstanzen2.py", "buch_uebungen.py", "buch_flachdecke3.py", "spiele_inhalte.py"]:
    print(f"--- {skript}")
    runpy.run_path(str(TOOLS / skript), run_name="__main__")
print("--- build.py")
sys.exit(subprocess.call([sys.executable, str(TOOLS.parent / "build.py")]))
