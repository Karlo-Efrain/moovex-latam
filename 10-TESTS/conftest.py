import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent

# ORBIE PRIMERO en sys.path (insert(0) invierte el orden: el último insertado gana)
# Orden del loop: neoh -> sasha -> arieh -> orbie
# Resultado en sys.path: orbie, arieh, sasha, neoh, ...
for agente in ["neoh", "sasha", "arieh", "orbie"]:
    agente_dir = ROOT / "02-AGENTES" / agente
    if agente_dir.exists():
        sys.path.insert(0, str(agente_dir))
