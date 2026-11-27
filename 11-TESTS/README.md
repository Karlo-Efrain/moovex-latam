# 11-TESTS — Tests de integración del holding

## Propósito
Validar que los contratos entre agentes (envelope MOOVNET) se respetan.

## Estructura prevista
- `test_envelope.py` — valida los 5 campos + actores válidos.
- `test_agents_health.py` — pinguea /health de orbie, arieh, sasha.
- `test_scheduler.py` — verifica que el timer dispara.

## Ejecución
```bash
python3 -m pytest 11-TESTS/ -v

### 2.2. `12-OBSERVABILIDAD/README.md`

```bash
tee /home/opc/moovex-latam-v3/12-OBSERVABILIDAD/README.md > /dev/null <<'EOF'
# 12-OBSERVABILIDAD — Salud del holding

## Propósito
Un solo comando que diga si los 4 cerebros + MOOVNET + scheduler + backups están sanos.

## Previsto
- `health_check.sh` — script que verifica systemctl + curl /health + timer + backups.
- `dashboard.md` — tabla de estado actualizada manualmente.

## Estado
- [ ] health_check.sh
- [ ] dashboard.md
