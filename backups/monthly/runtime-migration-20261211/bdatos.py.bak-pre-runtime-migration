import sqlite3
import os

def analizar(*args, **kwargs) -> dict:
    raw = args[0] if args else kwargs
    params = raw.get("params") if isinstance(raw, dict) and "params" in raw else raw
    accion = params.get("accion", "query")
    db_path = params.get("db_path", "/home/opc/moovex-latam-v3/09-DATA/arieh_bdatos.db")
    sql = params.get("sql", "")

    os.makedirs(os.path.dirname(db_path), exist_ok=True)

    if not sql:
        return {"status": "error", "detail": "falta sql"}

    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute(sql)

        if accion == "query" or sql.strip().upper().startswith("SELECT"):
            filas = cur.fetchall()
            columnas = [d[0] for d in cur.description] if cur.description else []
            conn.close()
            return {"status": "ok", "data": {"columnas": columnas, "filas": filas, "total": len(filas)}}
        else:
            conn.commit()
            conn.close()
            return {"status": "ok", "data": {"mensaje": "SQL ejecutado", "filas_afectadas": cur.rowcount}}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
