#!/usr/bin/env python3
import os, sys, psycopg2
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
import httputil

PG = dict(host=os.environ.get("PGHOST","127.0.0.1"), port=os.environ.get("PGPORT","5432"), dbname=os.environ.get("PGDATABASE","moovex"), user=os.environ.get("PGUSER","moovex"), password=os.environ.get("PG_PASSWORD", os.environ.get("PGPASSWORD","")))
OLLAMA = "http://127.0.0.1:11434/api/generate"
MODEL = "qwen2.5:3b"

def embed(texto):
    r, err = httputil.post_json("http://127.0.0.1:11434/api/embeddings", {"model":"nomic-embed-text","prompt":texto}, timeout=30)
    if err: return None
    return r.get("embedding")

def resumir(texto):
    prompt = "Resume en 1-2 frases esta interaccion (usuario + asistente):" + chr(10) + chr(10) + texto
    payload = {"model": MODEL, "prompt": prompt, "stream": False}
    r, err = httputil.post_json(OLLAMA, payload, timeout=180)
    if err: return None
    return r.get("response","").strip()

def main():
    conn = psycopg2.connect(**PG); cur = conn.cursor()
    cur.execute("SELECT c.job_id, string_agg(c.role || ': ' || left(c.content, 500), chr(10) ORDER BY c.created_at) AS txt, f.rating FROM conversations c JOIN feedback f ON f.job_id = c.job_id WHERE c.created_at > now() - interval '7 days' AND f.rating >= 4 GROUP BY c.job_id, f.rating LIMIT 20")
    filas = cur.fetchall()
    print("candidatos: " + str(len(filas)))
    for job_id, txt, rating in filas:
        resumen = resumir(txt)
        if not resumen: continue
        emb = embed(resumen)
        if not emb: continue
        cur.execute("INSERT INTO knowledge (id, category, key, value, embedding, confidence, source) VALUES (gen_random_uuid(), 'experiencia', %s, %s, %s, %s, 'consolidacion') ON CONFLICT (key) DO UPDATE SET value=EXCLUDED.value, embedding=EXCLUDED.embedding, confidence=EXCLUDED.confidence, updated_at=now()", (str(job_id), resumen, emb, rating/5.0))
        print("consolidado job_id=" + str(job_id) + " rating=" + str(rating))
    conn.commit(); cur.close(); conn.close()
    print("OK")

if __name__ == "__main__":
    main()
