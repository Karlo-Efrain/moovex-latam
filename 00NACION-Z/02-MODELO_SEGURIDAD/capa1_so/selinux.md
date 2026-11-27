# SELINUX — Capa 1

## Estado verificado (2026-11-12)

| Elemento | Valor |
|---|---|
| Modo actual | enforcing |
| Modo en config | enforcing |
| Politica | targeted |
| MLS status | enabled |
| deny_unknown | allowed |
| Memory protection | actual (secure) |
| Max kernel policy | 33 |

## Fix aplicado: bin_t para scripts en /home

### Problema

SELinux bloqueaba la ejecucion de `moovex-backup-v5.sh` porque tenia el contexto `user_home_t` (archivos de usuario). Systemd corre en `init_t` y no puede ejecutar archivos con ese contexto.

### Solucion permanente

```bash
sudo semanage fcontext -a -t bin_t "/home/opc/moovex-backup-v5.sh"
sudo restorecon -v /home/opc/moovex-backup-v5.sh
```

### Verificacion

```bash
ls -lZ /home/opc/moovex-backup-v5.sh
# Debe mostrar: system_u:object_r:bin_t:s0
```

## Regla para futuros scripts

Cualquier script en `/home/opc/` que deba ser ejecutado por systemd necesita:

1. Contexto `bin_t`
2. Regla permanente con `semanage fcontext`
3. `restorecon` para aplicar

## Comandos utiles

- `getenforce` — ver modo actual
- `sestatus` — ver estado completo
- `semanage fcontext -l` — listar reglas permanentes
- `restorecon -v <archivo>` — aplicar contexto
- `ausearch -m avc -ts recent` — ver bloqueos recientes
