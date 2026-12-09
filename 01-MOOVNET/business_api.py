"""API de Negocio: Clientes y Usuarios."""
import json, os, psycopg2
from http.server import BaseHTTPRequestHandler

def get_db():
    return psycopg2.connect(
        host=os.environ.get("PG_HOST", os.environ.get("PGHOST", "127.0.0.1")),
        port=os.environ.get("PG_PORT", os.environ.get("PGPORT", "5432")),
        dbname=os.environ.get("PG_DATABASE", os.environ.get("PGDATABASE", "moovex")),
        user=os.environ.get("PG_USER", os.environ.get("PGUSER", "moovex")),
        password=os.environ.get("PG_PASSWORD", os.environ.get("PGPASSWORD", "")),
    )

def crear_cliente(tenant_id, data):
    try:
        conn = get_db(); cur = conn.cursor()
        cur.execute("INSERT INTO clientes (tenant_id, nombre, email, telefono) VALUES (%s, %s, %s, %s) RETURNING id", (tenant_id, data.get("nombre"), data.get("email"), data.get("telefono")))
        nuevo_id = cur.fetchone()[0]
        conn.commit(); cur.close(); conn.close()
        return {"status": "ok", "id": str(nuevo_id)}
    except Exception as e:
        return {"status": "error", "detail": str(e)}

def listar_clientes(tenant_id):
    try:
        conn = get_db(); cur = conn.cursor()
        cur.execute("SELECT id, nombre, email, telefono, estado FROM clientes WHERE tenant_id = %s ORDER BY created_at DESC", (tenant_id,))
        filas = cur.fetchall()
        cur.close(); conn.close()
        return {"status": "ok", "clientes": [{"id": str(f[0]), "nombre": f[1], "email": f[2], "telefono": f[3], "estado": f[4]} for f in filas]}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
