"""Tests del scheduler de tareas programadas MOOVEX."""
import os
import sys
import sqlite3
import tempfile
import unittest
import uuid
from datetime import datetime, timezone

ROOT = "/home/opc/moovex-latam-v3"
sys.path.insert(0, os.path.join(ROOT, "04-COMPARTIDO", "skills_base"))
sys.path.insert(0, os.path.join(ROOT, "04-COMPARTIDO", "lib"))


class TestScheduler(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(suffix=".sqlite", delete=False)
        self.db = self.tmp.name
        self.tmp.close()
        c = sqlite3.connect(self.db)
        c.execute("""CREATE TABLE tasks (
            id TEXT PRIMARY KEY, title TEXT, description TEXT,
            status TEXT DEFAULT 'pending', priority TEXT, assignee TEXT,
            due_date TEXT, created_at TEXT, updated_at TEXT)""")
        c.commit(); c.close()
        os.environ["MOOVEX_SKILLS_DB"] = self.db
        # importar/reload con el nuevo DB
        import importlib
        if "tiempo.scheduler" in sys.modules:
            self.sched = importlib.reload(sys.modules["tiempo.scheduler"])
        else:
            import tiempo.scheduler as sched
            self.sched = sched
        self.sched.DB_PATH = self.db
        self.sched.LOG = os.path.join(tempfile.gettempdir(), "sched_test.log")

    def tearDown(self):
        try:
            os.unlink(self.db)
        except OSError:
            pass

    def _insert(self, title, due, status="pending"):
        c = sqlite3.connect(self.db)
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        c.execute("INSERT INTO tasks (id,title,status,due_date,created_at,updated_at) "
                  "VALUES (?,?,?,?,?,?)",
                  (str(uuid.uuid4()), title, status, due, now, now))
        c.commit(); c.close()

    def test_vencia_marca_in_progress(self):
        self._insert("vencida", "2020-01-01T00:00:00+00:00")
        r = self.sched.revisar_vencidas()
        self.assertEqual(r["marcadas"], 1)
        c = sqlite3.connect(self.db)
        st = c.execute("SELECT status FROM tasks WHERE title='vencida'").fetchone()[0]
        c.close()
        self.assertEqual(st, "in_progress")

    def test_futura_no_se_toca(self):
        self._insert("futura", "2999-01-01T00:00:00+00:00")
        r = self.sched.revisar_vencidas()
        self.assertEqual(r["marcadas"], 0)

    def test_sin_due_date_no_se_toca(self):
        self._insert("sin fecha", None)
        r = self.sched.revisar_vencidas()
        self.assertEqual(r["marcadas"], 0)

    def test_main_acepta_flags(self):
        # --loop --iteraciones debe existir y no explotar
        self.sched.main(["--loop", "--iteraciones", "1"])


if __name__ == "__main__":
    unittest.main()
