import os
import sqlite3
import shutil
from datetime import datetime

BASE_DIR = "/home/opc/moovex-latam/cerebros/orbis/workspace/db"
os.makedirs(BASE_DIR, exist_ok=True)

def crear_base_datos(nombre_db):
    ruta = os.path.join(BASE_DIR, f"{nombre_db}.sqlite")
    if os.path.exists(ruta):
        return f"⚠️ La base de datos '{nombre_db}' ya existe en: {ruta}"
    try:
        conn = sqlite3.connect(ruta)
        conn.close()
        return f"✅ Base de datos creada: {ruta}"
    except Exception as e:
        return f"❌ Error al crear la BD: {str(e)}"

def crear_tabla(nombre_db, nombre_tabla, columnas):
    ruta = os.path.join(BASE_DIR, f"{nombre_db}.sqlite")
    if not os.path.exists(ruta):
        return f"❌ La base de datos '{nombre_db}' no existe."
    try:
        conn = sqlite3.connect(ruta)
        cursor = conn.cursor()
        cursor.execute(f"CREATE TABLE IF NOT EXISTS {nombre_tabla} ({columnas})")
        conn.commit()
        conn.close()
        return f"✅ Tabla '{nombre_tabla}' creada en '{nombre_db}'."
    except Exception as e:
        return f"❌ Error al crear la tabla: {str(e)}"

def insertar_datos(nombre_db, nombre_tabla, valores):
    ruta = os.path.join(BASE_DIR, f"{nombre_db}.sqlite")
    if not os.path.exists(ruta):
        return f"❌ La base de datos '{nombre_db}' no existe."
    try:
        conn = sqlite3.connect(ruta)
        cursor = conn.cursor()
        # Escapar los valores: si no es NULL ni número, ponerlo entre comillas simples
        valores_escapados = []
        for valor in valores.split(","):
            valor = valor.strip()
            if valor.upper() == "NULL" or valor.isdigit():
                valores_escapados.append(valor)
            else:
                valores_escapados.append(f"'{valor}'")
        valores_sql = ", ".join(valores_escapados)
        cursor.execute(f"INSERT INTO {nombre_tabla} VALUES ({valores_sql})")
        conn.commit()
        conn.close()
        return f"✅ Datos insertados en '{nombre_tabla}'."
    except Exception as e:
        return f"❌ Error al insertar datos: {str(e)}"

def consultar_datos(nombre_db, nombre_tabla, condicion=""):
    ruta = os.path.join(BASE_DIR, f"{nombre_db}.sqlite")
    if not os.path.exists(ruta):
        return f"❌ La base de datos '{nombre_db}' no existe."
    try:
        conn = sqlite3.connect(ruta)
        cursor = conn.cursor()
        query = f"SELECT * FROM {nombre_tabla}"
        if condicion:
            query += f" WHERE {condicion}"
        cursor.execute(query)
        resultados = cursor.fetchall()
        columnas = [desc[0] for desc in cursor.description]
        conn.close()
        if not resultados:
            return f"📊 La tabla '{nombre_tabla}' está vacía."
        salida = f"📊 **Resultados de {nombre_tabla}:**\n\n"
        salida += " | ".join(columnas) + "\n"
        salida += "-" * (len(columnas) * 15) + "\n"
        for fila in resultados:
            salida += " | ".join(str(v) for v in fila) + "\n"
        return salida
    except Exception as e:
        return f"❌ Error al consultar: {str(e)}"

def actualizar_datos(nombre_db, nombre_tabla, set_values, condicion):
    ruta = os.path.join(BASE_DIR, f"{nombre_db}.sqlite")
    if not os.path.exists(ruta):
        return f"❌ La base de datos '{nombre_db}' no existe."
    try:
        conn = sqlite3.connect(ruta)
        cursor = conn.cursor()
        cursor.execute(f"UPDATE {nombre_tabla} SET {set_values} WHERE {condicion}")
        conn.commit()
        conn.close()
        return f"✅ Datos actualizados en '{nombre_tabla}'."
    except Exception as e:
        return f"❌ Error al actualizar: {str(e)}"

def eliminar_datos(nombre_db, nombre_tabla, condicion):
    ruta = os.path.join(BASE_DIR, f"{nombre_db}.sqlite")
    if not os.path.exists(ruta):
        return f"❌ La base de datos '{nombre_db}' no existe."
    try:
        conn = sqlite3.connect(ruta)
        cursor = conn.cursor()
        cursor.execute(f"DELETE FROM {nombre_tabla} WHERE {condicion}")
        conn.commit()
        conn.close()
        return f"✅ Datos eliminados de '{nombre_tabla}'."
    except Exception as e:
        return f"❌ Error al eliminar: {str(e)}"

def backup_base_datos(nombre_db):
    ruta = os.path.join(BASE_DIR, f"{nombre_db}.sqlite")
    if not os.path.exists(ruta):
        return f"❌ La base de datos '{nombre_db}' no existe."
    fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup = os.path.join(BASE_DIR, f"{nombre_db}_backup_{fecha}.sqlite")
    try:
        shutil.copy2(ruta, backup)
        return f"✅ Respaldo creado: {backup}"
    except Exception as e:
        return f"❌ Error al hacer respaldo: {str(e)}"
