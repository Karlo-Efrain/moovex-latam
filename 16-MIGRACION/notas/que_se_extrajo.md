# Qué se extrajo del sistema viejo

Fecha: 2026-11-12
Fuente: /home/opc/BACKUPS_PRE_DESTRUCCION/2026-11-12/extraido/

## Para el sistema nuevo

| Origen | Destino | Uso |
|---|---|---|
| `backend_orbis.py` | `02-AGENTES/orbie/` (pendiente) | Base de O.R.B.I.E. nuevo |
| `backend/orbis/skills/powers.py` | `04-COMPARTIDO/skills_base/` (pendiente) | Los 21 poderes |
| `backend/orbis/skills/premium_router.py` | `30-INTEGRACIONES/` (pendiente) | Router de modelos |
| `backend/orbis/skills/*.py` (34 archivos) | `04-COMPARTIDO/skills_base/` (pendiente) | Skills reutilizables |
| `.env` viejo | `05-CONFIG/.env` (fusionar) | API keys existentes |
| `cerebros/` | `09-DATA/` (pendiente) | Estructura de memoria |
| `handoffs/` | `10-DOCS/roadmap/` (pendiente) | Handoff maestro |
| `moovex-fenix/engram/` | `01-MOOVNET/` (referencia) | ENGRAM viejo |
| `moovex-fenix/app/` | `17-DOCS_EXTERNOS/` (referencia) | App vieja |

## Descartado

| Origen | Razón |
|---|---|
| `venv/`, `venv312/` | Se regeneran con pip |
| `*.bak`, `*.pyc`, `__pycache__` | Ruido |
| `moovex-demo/` | Demo, no producción |
| `moovex-bus/engram_bus.py` | Reemplazado por Bus MOOVNET |
| Nginx viejo (`:8082`) | Retirado |
| O.R.B.I.S. viejo (`:5000`) | Reemplazado por nuevo |

## Pendiente de migrar

- [ ] Copiar `powers.py` a `04-COMPARTIDO/skills_base/`
- [ ] Copiar `premium_router.py` a `30-INTEGRACIONES/`
- [ ] Fusionar `.env` viejo con `.env` nuevo
- [ ] Copiar `cerebros/` a `09-DATA/`
- [ ] Copiar `handoffs/` a `10-DOCS/roadmap/`
- [ ] Adaptar `backend_orbis.py` a O.R.B.I.E. nuevo
