"""Cola de jobs persistente en SQLite."""
import json
import sqlite3
import time
import uuid
from pathlib import Path

DB = Path("/home/opc/moovex-runtime/data/jobs/jobs.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
  id TEXT PRIMARY KEY,
  skill TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'queued',
  input_json TEXT,
  result_json TEXT,
  error_json TEXT,
  progress REAL DEFAULT 0,
  subtasks_total INTEGER DEFAULT 0,
  subtasks_done INTEGER DEFAULT 0,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS subtasks (
  id TEXT PRIMARY KEY,
  job_id TEXT NOT NULL,
  chunk_index INTEGER,
  chunk_desc TEXT,
  status TEXT NOT NULL DEFAULT 'queued',
  result_json TEXT,
  error_json TEXT,
  latency_ms INTEGER,
  model TEXT,
  retries INTEGER DEFAULT 0,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL,
  FOREIGN KEY(job_id) REFERENCES jobs(id)
);
CREATE TABLE IF NOT EXISTS events (
  id TEXT PRIMARY KEY,
  ts TEXT NOT NULL,
  job_id TEXT,
  subtask_id TEXT,
  from_actor TEXT,
  to_actor TEXT,
  type TEXT NOT NULL,
  skill TEXT,
  status TEXT,
  latency_ms INTEGER,
  model TEXT,
  code TEXT,
  detail TEXT
);
CREATE INDEX IF NOT EXISTS idx_jobs_status ON jobs(status);
CREATE INDEX IF NOT EXISTS idx_subtasks_job ON subtasks(job_id);
CREATE INDEX IF NOT EXISTS idx_subtasks_status ON subtasks(status);
CREATE INDEX IF NOT EXISTS idx_events_job ON events(job_id);
CREATE INDEX IF NOT EXISTS idx_events_ts ON events(ts);
"""

def _conn():
    DB.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB, timeout=30)
    c.row_factory = sqlite3.Row
    c.execute("PRAGMA journal_mode=WAL")
    c.execute("PRAGMA foreign_keys=ON")
    return c

def init():
    with _conn() as c:
        c.executescript(SCHEMA)

def now_iso():
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")

def enqueue(skill, payload):
    job_id = str(uuid.uuid4())
    ts = now_iso()
    with _conn() as c:
        c.execute(
            "INSERT INTO jobs (id, skill, status, input_json, created_at, updated_at) "
            "VALUES (?, ?, 'queued', ?, ?, ?)",
            (job_id, skill, json.dumps(payload), ts, ts),
        )
    return job_id

def get_job(job_id):
    with _conn() as c:
        row = c.execute("SELECT * FROM jobs WHERE id=?", (job_id,)).fetchone()
    if not row:
        return None
    j = dict(row)
    j["input"] = json.loads(j.pop("input_json") or "{}")
    j["result"] = json.loads(j.pop("result_json") or "null")
    j["error"] = json.loads(j.pop("error_json") or "null")
    return j

def claim_next_job():
    with _conn() as c:
        row = c.execute(
            "SELECT id FROM jobs WHERE status='queued' ORDER BY created_at LIMIT 1"
        ).fetchone()
        if not row:
            return None
        job_id = row["id"]
        c.execute("UPDATE jobs SET status='running', updated_at=? WHERE id=?",
                  (now_iso(), job_id))
    return get_job(job_id)

def update_job(job_id, **fields):
    sets, vals = [], []
    for k, v in fields.items():
        if k in ("input", "result", "error"):
            k = k + "_json"
            v = json.dumps(v)
        sets.append(f"{k}=?")
        vals.append(v)
    sets.append("updated_at=?")
    vals.append(now_iso())
    vals.append(job_id)
    with _conn() as c:
        c.execute(f"UPDATE jobs SET {', '.join(sets)} WHERE id=?", vals)

def add_subtask(job_id, chunk_index, chunk_desc):
    st_id = str(uuid.uuid4())
    ts = now_iso()
    with _conn() as c:
        c.execute(
            "INSERT INTO subtasks (id, job_id, chunk_index, chunk_desc, status, created_at, updated_at) "
            "VALUES (?, ?, ?, ?, 'queued', ?, ?)",
            (st_id, job_id, chunk_index, chunk_desc, ts, ts),
        )
        c.execute(
            "UPDATE jobs SET subtasks_total = subtasks_total + 1, updated_at=? WHERE id=?",
            (ts, job_id),
        )
    return st_id

def claim_next_subtask(job_id):
    with _conn() as c:
        row = c.execute(
            "SELECT id FROM subtasks WHERE job_id=? AND status='queued' "
            "ORDER BY chunk_index LIMIT 1",
            (job_id,),
        ).fetchone()
        if not row:
            return None
        st_id = row["id"]
        c.execute("UPDATE subtasks SET status='running', updated_at=? WHERE id=?",
                  (now_iso(), st_id))
    with _conn() as c:
        row = c.execute("SELECT * FROM subtasks WHERE id=?", (st_id,)).fetchone()
    return dict(row) if row else None

def complete_subtask(st_id, result, latency_ms, model):
    ts = now_iso()
    with _conn() as c:
        c.execute(
            "UPDATE subtasks SET status='done', result_json=?, latency_ms=?, model=?, updated_at=? "
            "WHERE id=?",
            (json.dumps(result), latency_ms, model, ts, st_id),
        )
        row = c.execute("SELECT job_id FROM subtasks WHERE id=?", (st_id,)).fetchone()
        job_id = row["job_id"]
        c.execute(
            "UPDATE jobs SET subtasks_done = subtasks_done + 1, "
            "progress = CAST(subtasks_done + 1 AS REAL) / subtasks_total, updated_at=? WHERE id=?",
            (ts, job_id),
        )

def fail_subtask(st_id, code, detail, retries):
    with _conn() as c:
        c.execute(
            "UPDATE subtasks SET status='failed', error_json=?, retries=?, updated_at=? WHERE id=?",
            (json.dumps({"code": code, "detail": detail}), retries, now_iso(), st_id),
        )

def log_event(*, type, from_actor="moovnet", to_actor="",
              job_id=None, subtask_id=None, skill=None, status="ok",
              latency_ms=None, model=None, code=None, detail=None):
    with _conn() as c:
        c.execute(
            "INSERT INTO events (id, ts, job_id, subtask_id, from_actor, to_actor, "
            "type, skill, status, latency_ms, model, code, detail) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (str(uuid.uuid4()), now_iso(), job_id, subtask_id, from_actor, to_actor,
             type, skill, status, latency_ms, model, code, detail),
        )

def query_events(job_id=None, status=None, limit=100):
    q = "SELECT * FROM events WHERE 1=1"
    params = []
    if job_id:
        q += " AND job_id=?"
        params.append(job_id)
    if status:
        q += " AND status=?"
        params.append(status)
    q += " ORDER BY ts DESC LIMIT ?"
    params.append(limit)
    with _conn() as c:
        rows = c.execute(q, params).fetchall()
    return [dict(r) for r in rows]

if __name__ == "__main__":
    init()
    print(f"OK: esquema creado en {DB}")

def stats():
    """Conteos por estado de jobs/eventos (para /metrics)."""
    out = {"total": 0, "queued": 0, "running": 0, "done": 0, "failed": 0}
    try:
        with _conn() as c:
            rows = c.execute(
                "SELECT status, COUNT(*) AS n FROM jobs GROUP BY status"
            ).fetchall()
            for r in rows:
                st = r["status"] or "unknown"
                out[st] = r["n"]
                out["total"] += r["n"]
            out["eventos"] = c.execute(
                "SELECT COUNT(*) AS n FROM events").fetchone()["n"]
    except Exception:
        pass
    return out
