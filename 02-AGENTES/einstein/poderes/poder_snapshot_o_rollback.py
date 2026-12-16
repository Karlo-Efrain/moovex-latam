"""
poder_snapshot_o_rollback — snapshots con descripcion y rollback desde el ultimo.

Modos:
  snapshot  — copia un archivo o directorio de Einstein a snapshots/snap-<ts>-<desc>/
  rollback  — restaura desde el ultimo snapshot (o uno especifico) al origen
  listar    — lista los snapshots disponibles con su metadata

Solo opera dentro de 02-AGENTES/einstein/ (guard 2).
Rollback hace snapshot de seguridad del estado actual antes de restaurar.
No borra nada. No usa shell=True. Imports relativos.
"""
import json
import os
import re
import shutil
from datetime import datetime, timezone






BASE = "/home/opc/moovex-latam-v3"
TMP = "/tmp"


def _ok(data):
    return {"status": "ok", "data": data}


def _error(code, detail):
    return {"status": "error", "error": {"code": code, "detail": detail}}


def ruta_permitida(ruta_abs):
    for base in (BASE, TMP):
        if ruta_abs == base or ruta_abs.startswith(base + os.sep):
            return True
    return False

RAIZ_EINSTEIN = os.path.join(BASE, "02-AGENTES", "einstein")
SNAPSHOTS_DIR = os.path.join(RAIZ_EINSTEIN, "snapshots")

RE_DESC = re.compile(r"^[a-zA-Z0-9_-]{1,40}$")


def _dentro_de_einstein(ruta_abs):
    """True si ruta_abs esta dentro de 02-AGENTES/einstein/."""
    n_raiz = os.path.normpath(os.path.realpath(ruta_abs))
    n_ein = os.path.normpath(os.path.realpath(RAIZ_EINSTEIN))
    return n_raiz == n_ein or n_raiz.startswith(n_ein + os.sep)


def _ts():
    return datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")


def _snapshot_de_seguridad(ruta):
    """Snapshot de seguridad minimo (sin desc, con prefijo _seg)."""
    os.makedirs(SNAPSHOTS_DIR, exist_ok=True)
    ts = _ts()
    base = os.path.basename(ruta)
    destino_dir = os.path.join(SNAPSHOTS_DIR, "snap-" + ts + "-_seg")
    if os.path.exists(destino_dir):
        i = 1
        while os.path.exists(destino_dir + "." + str(i)):
            i += 1
        destino_dir = destino_dir + "." + str(i)
    os.makedirs(destino_dir)
    if os.path.isfile(ruta):
        shutil.copy2(ruta, os.path.join(destino_dir, base))
        tipo = "archivo"
        archivos = [base]
    else:
        shutil.copytree(ruta, os.path.join(destino_dir, base))
        tipo = "directorio"
        archivos = []
        for dp, dn, fn in os.walk(ruta):
            for f in fn:
                archivos.append(os.path.relpath(os.path.join(dp, f), ruta))
    meta = {
        "origen": ruta,
        "tipo": tipo,
        "descripcion": "_seg",
        "ts": ts,
        "archivos": archivos,
    }
    with open(os.path.join(destino_dir, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    return destino_dir


def poder_snapshot_o_rollback(params):
    """
    Snapshots con descripcion y rollback.

    params:
      modo        (str, req) — snapshot|rollback|listar
      ruta        (str, req si modo=snapshot) — ruta relativa a BASE (dentro de einstein)
      descripcion (str, opt si modo=snapshot) — descripcion (a-zA-Z0-9_-, max 40)
      snapshot_id (str, opt si modo=rollback) — nombre del snapshot a restaurar
                                                (default: el ultimo que coincida con ruta)
    """
    if not isinstance(params, dict):
        return _error("E_INVALID", "params debe ser dict")

    modo = params.get("modo")
    if modo not in ("snapshot", "rollback", "listar"):
        return _error("E_INVALID", "modo invalido: " + str(modo) + " (snapshot|rollback|listar)")

    # --- listar ---
    if modo == "listar":
        if not os.path.isdir(SNAPSHOTS_DIR):
            return _ok({"total": 0, "snapshots": []})
        snaps = []
        for d in sorted(os.listdir(SNAPSHOTS_DIR), reverse=True):
            if not d.startswith("snap-"):
                continue
            meta_path = os.path.join(SNAPSHOTS_DIR, d, "meta.json")
            if not os.path.isfile(meta_path):
                continue
            try:
                with open(meta_path, "r", encoding="utf-8") as f:
                    meta = json.load(f)
            except Exception:
                continue
            snaps.append({
                "id": d,
                "ts": meta.get("ts"),
                "origen": meta.get("origen"),
                "tipo": meta.get("tipo"),
                "descripcion": meta.get("descripcion"),
                "archivos": len(meta.get("archivos", [])),
            })
        return _ok({"total": len(snaps), "snapshots": snaps})

    # --- snapshot ---
    if modo == "snapshot":
        ruta_rel = params.get("ruta")
        if not ruta_rel or not isinstance(ruta_rel, str):
            return _error("E_INVALID", "ruta (str) es requerida para snapshot")
        ruta = os.path.join(BASE, ruta_rel)
        if not ruta_permitida(ruta):
            return _error("E_FORBIDDEN", "ruta no permitida: " + ruta)
        if not _dentro_de_einstein(ruta):
            return _error("E_FORBIDDEN",
                          "poder_snapshot_o_rollback solo opera dentro de 02-AGENTES/einstein/ "
                          "(recibido: " + ruta_rel + ")")
        if not os.path.exists(ruta):
            return _error("E_NOT_FOUND", "ruta no existe: " + ruta)

        desc = params.get("descripcion") or "snap"
        if not isinstance(desc, str) or not RE_DESC.match(desc):
            return _error("E_INVALID", "descripcion invalida (a-zA-Z0-9_-, max 40)")

        os.makedirs(SNAPSHOTS_DIR, exist_ok=True)
        ts = _ts()
        base = os.path.basename(ruta)
        destino_dir = os.path.join(SNAPSHOTS_DIR, "snap-" + ts + "-" + desc)
        if os.path.exists(destino_dir):
            i = 1
            while os.path.exists(destino_dir + "." + str(i)):
                i += 1
            destino_dir = destino_dir + "." + str(i)
        os.makedirs(destino_dir)

        if os.path.isfile(ruta):
            shutil.copy2(ruta, os.path.join(destino_dir, base))
            tipo = "archivo"
            archivos = [base]
        else:
            shutil.copytree(ruta, os.path.join(destino_dir, base))
            tipo = "directorio"
            archivos = []
            for dp, dn, fn in os.walk(ruta):
                for f in fn:
                    archivos.append(os.path.relpath(os.path.join(dp, f), ruta))

        meta = {
            "origen": ruta,
            "tipo": tipo,
            "descripcion": desc,
            "ts": ts,
            "archivos": archivos,
        }
        with open(os.path.join(destino_dir, "meta.json"), "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)

        return _ok({
            "snapshot_id": os.path.basename(destino_dir),
            "snapshot_dir": destino_dir,
            "origen": ruta,
            "tipo": tipo,
            "descripcion": desc,
            "archivos_copiados": len(archivos),
        })

    # --- rollback ---
    ruta_rel = params.get("ruta")
    snapshot_id = params.get("snapshot_id")
    if not ruta_rel and not snapshot_id:
        return _error("E_INVALID", "ruta o snapshot_id es requerido para rollback")

    # Localizar snapshot
    if snapshot_id:
        snap_dir = os.path.join(SNAPSHOTS_DIR, snapshot_id)
        if not os.path.isdir(snap_dir):
            return _error("E_NOT_FOUND", "snapshot no existe: " + str(snapshot_id))
        meta_path = os.path.join(snap_dir, "meta.json")
        if not os.path.isfile(meta_path):
            return _error("E_NOT_FOUND", "snapshot sin meta.json: " + str(snapshot_id))
        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)
    else:
        # Buscar el ultimo snapshot que coincida con ruta
        ruta = os.path.join(BASE, ruta_rel)
        if not ruta_permitida(ruta):
            return _error("E_FORBIDDEN", "ruta no permitida: " + ruta)
        if not _dentro_de_einstein(ruta):
            return _error("E_FORBIDDEN",
                          "poder_snapshot_o_rollback solo opera dentro de 02-AGENTES/einstein/ "
                          "(recibido: " + ruta_rel + ")")
        candidatos = []
        if os.path.isdir(SNAPSHOTS_DIR):
            for d in os.listdir(SNAPSHOTS_DIR):
                if not d.startswith("snap-"):
                    continue
                mp = os.path.join(SNAPSHOTS_DIR, d, "meta.json")
                if not os.path.isfile(mp):
                    continue
                try:
                    with open(mp, "r", encoding="utf-8") as f:
                        m = json.load(f)
                except Exception:
                    continue
                if os.path.normpath(m.get("origen", "")) == os.path.normpath(ruta):
                    candidatos.append((m.get("ts", ""), d, m))
        if not candidatos:
            return _error("E_NOT_FOUND", "no hay snapshots para: " + ruta_rel)
        candidatos.sort(reverse=True)
        _, d, meta = candidatos[0]
        snap_dir = os.path.join(SNAPSHOTS_DIR, d)

    origen = meta["origen"]
    if not _dentro_de_einstein(origen):
        return _error("E_FORBIDDEN", "snapshot origen fuera de einstein: " + origen)

    # Snapshot de seguridad del estado actual (si existe el origen)
    seg = None
    if os.path.exists(origen):
        try:
            seg = _snapshot_de_seguridad(origen)
        except Exception as e:
            return _error("E_IO", "no se pudo crear snapshot de seguridad: " + str(e))

    # Restaurar
    base = os.path.basename(origen)
    snap_origen = os.path.join(snap_dir, base)
    try:
        if meta["tipo"] == "archivo":
            if not os.path.isfile(snap_origen):
                return _error("E_NOT_FOUND", "archivo del snapshot no existe: " + snap_origen)
            os.makedirs(os.path.dirname(origen), exist_ok=True)
            shutil.copy2(snap_origen, origen)
        else:
            if not os.path.isdir(snap_origen):
                return _error("E_NOT_FOUND", "dir del snapshot no existe: " + snap_origen)
            if os.path.exists(origen):
                # No borramos: sobrescribimos archivo por archivo
                for dp, dn, fn in os.walk(snap_origen):
                    for f in fn:
                        src = os.path.join(dp, f)
                        rel = os.path.relpath(src, snap_origen)
                        dst = os.path.join(origen, rel)
                        os.makedirs(os.path.dirname(dst), exist_ok=True)
                        shutil.copy2(src, dst)
            else:
                shutil.copytree(snap_origen, origen)
    except Exception as e:
        return _error("E_IO", "no se pudo restaurar: " + str(e) + " (seguridad en " + str(seg) + ")")

    return _ok({
        "restaurado": origen,
        "desde_snapshot": snap_dir,
        "snapshot_seguridad": seg,
        "tipo": meta["tipo"],
        "descripcion": meta.get("descripcion"),
    })
