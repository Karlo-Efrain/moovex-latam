import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent

# Agregar los poderes/ de cada agente al sys.path
for agente in ["orbie", "arieh", "sasha", "neoh"]:
    poderes_dir = ROOT / "02-AGENTES" / agente / "poderes"
    if poderes_dir.exists():
        sys.path.insert(0, str(poderes_dir))
