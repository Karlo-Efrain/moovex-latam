import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent

# Agregar el directorio de cada agente (padre de poderes/) al sys.path
# para que `from poderes import powers` funcione
for agente in ["orbie", "arieh", "sasha", "neoh"]:
    agente_dir = ROOT / "02-AGENTES" / agente
    if agente_dir.exists():
        sys.path.insert(0, str(agente_dir))
