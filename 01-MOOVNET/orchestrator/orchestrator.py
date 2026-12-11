"""MOOVNET Orchestrator — worker que procesa jobs reales.

Fase 1.8:
  1. Lee el archivo (extractors.extract)
  2. Trocea (chunking.chunk)
  3. Guarda chunks en PostgreSQL (chunks)
  4. "Analiza" cada chunk (stub: sin O.R.B.I.E. aún)
  5. Consolida y guarda reporte en 09-DATA/reports/
"""
import json
import os
import sys
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = "/home/opc/moovex-latam-v3"
sys.path.insert(0, f"{ROOT}/04-COMPARTIDO/lib")
sys.path.insert(0, f"{ROOT}/01-MOOVNET/queue")
sys.path.insert(0, f"{ROOT}/01-MOOVNET")
import logutil
import yamlutil
import jobqueue as q
import psycopg2
from extractors import extract
from chunking import chunk

LOG = logutil.get_logger("moovnet")
ROUTES = yamlutil.load(f"{ROOT}/05-CONFIG/routes.yaml").get("routes", {})

PG = {
    "host": os.environ.get("PG_HOST", "127.0.0.1"),
    "port": int(os.environ.get("PG_PORT", "5432")),
    "user": os.environ.get("PG_USER", "moovex"),
    "password": os.environ.get("PG_PASSWORD", ""),
    "dbname": os.environ.get("PG_DATABASE", "moovex"),
}

REPORTS_DIR = f"{ROOT}/../moovex-runtime/data/reports"


def pg_conn():
    return psycopg2.connect(**PG)


def process_subtask(chunk_data, difficulty=None):
    """Procesa un chunk llamando a O.R.B.I.E. por HTTP."""
    import sys
    sys.path.insert(0, f"{ROOT}/04-COMPARTIDO/lib")
    import envelope, httputil

    t0 = time.time()
    payload = {
        "skill": "verify_book",
        "chunk": chunk_data["content"],
    }
    if difficulty:
        payload["difficulty"] = difficulty
    req = envelope.make("moovnet", "orbie", "task.request", payload)
    r, err = httputil.post_json("http://127.0.0.1:5101/task", req, timeout=120)
    latency = int((time.time() - t0) * 1000)

    if err:
        raise RuntimeError(f"O.R.B.I.E. falló: {err}")
    if r.get("type") != "task.result":
        raise RuntimeError(f"respuesta inesperada: {r.get('type')}")

    payload = r.get("payload") or {}
    return {
        "index": chunk_data["index"],
        "desc": chunk_data["desc"],
        "issues": payload.get("issues", []),
        "summary": payload.get("summary", ""),
        "quality_score": payload.get("quality_score", 0.5),
    }, latency


def process_job(job):
    skill = job["skill"]
    route = ROUTES.get(skill, {})
    if route.get("type") != "async":
        LOG.warning(f"job {job['id']} skill={skill} no es async")
        q.update_job(job["id"], status="failed",
                     error={"code": "E_BAD_REQUEST", "detail": "not async"})
        return
    # Despacho genérico de poderes async (Fase 4 Poder 18 Opción C)
    if skill != "verify_book":
        import sys as _sys
        _sys.path.insert(0, f"{ROOT}/04-COMPARTIDO/lib")
        import envelope as _env, httputil as _http
        _agent = route.get("agent"); _port = route.get("port")
        _payload = (job.get("input") or {}).get("params") or (job.get("input") or {})
        _req = {"skill": skill, "params": _payload}
        _r, _err = _http.post_json(f"http://127.0.0.1:{_port}/task", _req, timeout=route.get("timeout_s", 60))
        if _err:
            q.update_job(job["id"], status="failed", error={"code": "E_AGENT_DOWN", "detail": str(_err)})
            return
        _res = _r.get("data") or _r.get("result") or _r.get("payload") or _r
        q.update_job(job["id"], status="done", progress=1.0, result=_res)
        return

    LOG.info(f"procesando job {job['id']} skill={skill}")
    input_data = job.get("input") or {}
    file_id = input_data.get("file_id")
    if not file_id:
        q.update_job(job["id"], status="failed",
                     error={"code": "E_BAD_REQUEST", "detail": "falta file_id"})
        return

    # 1. Buscar el archivo y el document_id en PostgreSQL
    with pg_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, filename FROM documents WHERE file_id=%s",
                (file_id,),
            )
            row = cur.fetchone()
    if not row:
        q.update_job(job["id"], status="failed",
                     error={"code": "E_BAD_REQUEST", "detail": f"documento no encontrado: {file_id}"})
        return
    document_id, filename = row
    file_path = f"{ROOT}/../moovex-runtime/data/uploads/{file_id}/{filename}"
    LOG.info(f"job {job['id']}: archivo={file_path} document_id={document_id}")

    # 2. Extraer texto
    extracted = extract(file_path)
    text = extracted["text"]
    LOG.info(f"job {job['id']}: extraído {len(text)} chars ({extracted['metadata']})")

    # 3. Trocear
    strategy = route.get("chunking", "by_pages")
    if strategy == "by_pages":
        chunks_data = chunk(text, "by_pages", pages_per_chunk=route.get("chunk_size_pages", 50))
    elif strategy == "by_tokens":
        chunks_data = chunk(text, "by_tokens", tokens_per_chunk=route.get("chunk_size_tokens", 50000))
    elif strategy == "by_chapter":
        chunks_data = chunk(text, "by_chapter")
    else:
        chunks_data = chunk(text, "by_pages", pages_per_chunk=50)
    LOG.info(f"job {job['id']}: {len(chunks_data)} chunks")

    # 4. Guardar chunks en PostgreSQL
    chunk_ids = []
    with pg_conn() as conn:
        with conn.cursor() as cur:
            for c in chunks_data:
                chunk_id = str(uuid.uuid4())
                cur.execute(
                    "INSERT INTO chunks (id, document_id, chunk_index, content, pages, token_count) "
                    "VALUES (%s, %s, %s, %s, %s, %s)",
                    (chunk_id, document_id, c["index"], c["content"], c["desc"], c["tokens"]),
                )
                chunk_ids.append(chunk_id)
    LOG.info(f"job {job['id']}: {len(chunk_ids)} chunks guardados en PostgreSQL")

    # 5. Registrar subtareas en SQLite
    for c in chunks_data:
        q.add_subtask(job["id"], c["index"], c["desc"])

    # 6. Procesar chunks en paralelo (stub)
    max_parallel = route.get("max_parallel_chunks", 4)
    model = route.get("model", "unknown")
    results = []
    job_input = job.get("input") or {}
    with ThreadPoolExecutor(max_workers=max_parallel) as executor:
        futures = {executor.submit(process_subtask, c, job_input.get("difficulty")): c for c in chunks_data}
        for fut in as_completed(futures):
            c = futures[fut]
            try:
                result, latency = fut.result()
                st = q.claim_next_subtask(job["id"])
                if st:
                    q.complete_subtask(st["id"], result, latency, model)
                    q.log_event(type="subtask.done", job_id=job["id"], subtask_id=st["id"],
                                skill=skill, status="ok", latency_ms=latency, model=model)
                results.append(result)
                LOG.info(f"chunk {c['index']} done in {latency}ms")
            except Exception as e:
                LOG.exception(f"chunk {c['index']} failed: {e}")

    # 7. Consolidar
    report_md = (
        f"# Reporte de verificación\n\n"
        f"- **Archivo**: {filename}\n"
        f"- **Documento**: {document_id}\n"
        f"- **Chunks**: {len(chunks_data)}\n"
        f"- **Modelo**: {model}\n"
        f"- **Estrategia**: {strategy}\n\n"
        f"## Chunks procesados\n\n"
    )
    for r in sorted(results, key=lambda x: x["index"]):
        report_md += f"- {r['desc']}: {r['summary']}\n"

    os.makedirs(REPORTS_DIR, exist_ok=True)
    report_path = f"{REPORTS_DIR}/{job['id']}.md"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_md)
    LOG.info(f"job {job['id']}: reporte en {report_path}")

    # 8. Marcar job como done
    q.update_job(job["id"], status="done", progress=1.0, result={
        "chunks": len(chunks_data),
        "document_id": document_id,
        "report_path": report_path,
        "total_issues": sum(len(r["issues"]) for r in results),
    })
    q.log_event(type="job.done", job_id=job["id"], skill=skill, status="ok")
    LOG.info(f"job {job['id']} done")


def worker_loop(poll_interval=5):
    LOG.info("orchestrator worker arrancando (real)")
    while True:
        open("/tmp/moovex-orchestrator-alive", "w").write(str(time.time()))
        job = q.claim_next_job()
        if not job:
            time.sleep(poll_interval)
            continue
        try:
            process_job(job)
        except Exception as e:
            LOG.exception(f"job {job['id']} falló: {e}")
            q.update_job(job["id"], status="failed",
                         error={"code": "E_INTERNAL", "detail": str(e)})
            q.log_event(type="job.failed", job_id=job["id"], status="error",
                        code="E_INTERNAL", detail=str(e))


if __name__ == "__main__":
    q.init()
    worker_loop()
