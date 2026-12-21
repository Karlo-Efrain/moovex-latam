"""Tests unitarios de MOOVNET (bus, queue, pipeline, modulos)."""
import os
import sys
import unittest
import tempfile
import importlib

ROOT = "/home/opc/moovex-latam-v3"
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
MOOVNET = os.path.join(ROOT, "01-MOOVNET")
if MOOVNET not in sys.path:
    sys.path.insert(0, MOOVNET)
QUEUE = os.path.join(MOOVNET, "queue")
if QUEUE not in sys.path:
    sys.path.insert(0, QUEUE)
COMPARTIDO = os.path.join(ROOT, "04-COMPARTIDO", "lib")
if COMPARTIDO not in sys.path:
    sys.path.insert(0, COMPARTIDO)


class TestMoovnetModulos(unittest.TestCase):
    """Los 5 modulos del pipeline (quality_gate, consolidators, ...)."""

    def test_quality_gate_ok(self):
        from quality_gate import validar_salida
        r = validar_salida({"status": "ok", "resultado": "hola"})
        self.assertTrue(r["ok"], r)

    def test_quality_gate_error(self):
        from quality_gate import validar_salida
        r = validar_salida({"status": "error", "error": "boom"})
        self.assertFalse(r["ok"])
        self.assertTrue(any("error" in m for m in r["motivos"]))

    def test_quality_gate_vacio(self):
        from quality_gate import pasa
        self.assertFalse(pasa(""))
        self.assertTrue(pasa("texto"))

    def test_consolidators(self):
        from consolidators import consolidar_resultados
        r = consolidar_resultados(
            [{"resultado": "a"}, "a", {"resultado": "b"}], "T")
        self.assertEqual(r["partes"], 2)
        self.assertEqual(r["descartadas"], 1)
        self.assertEqual(r["texto"], "a\n\nb")

    def test_failure_handler(self):
        from failure_handler import registrar, debe_reintentar
        self.assertTrue(debe_reintentar({"code": "timeout"}, 1))
        self.assertFalse(debe_reintentar({"code": "auth"}, 1))
        rec = registrar("test_etapa", {"code": "timeout"})
        self.assertEqual(rec["etapa"], "test_etapa")
        self.assertTrue(rec["reintentable"])

    def test_audit_log(self):
        from audit_log import registrar, leer
        rec = registrar("test_evento", {"x": 1})
        self.assertEqual(rec["evento"], "test_evento")
        self.assertTrue(isinstance(leer(), list))

    def test_pipeline_chunking(self):
        from pipeline import trocear
        chunks = trocear("hola " * 500)
        self.assertIsInstance(chunks, list)
        self.assertTrue(len(chunks) >= 1)


class TestMoovnetQueue(unittest.TestCase):
    """Queue: esquema y operaciones basicas sobre sqlite."""

    def test_esquema_existe(self):
        import jobqueue as q
        q.init()
        st = q.stats()
        for k in ("total", "queued", "running", "done", "failed"):
            self.assertIn(k, st)

    def test_enqueue_y_claim(self):
        import jobqueue as q
        q.init()
        jid = q.enqueue("skill_test", {"x": 1})
        self.assertTrue(jid)
        job = q.get_job(jid)
        self.assertEqual(job["status"], "queued")


class TestMoovnetRoutes(unittest.TestCase):
    """routes.yaml: schema minimo."""

    def test_routes_validas(self):
        import yaml
        with open(os.path.join(ROOT, "05-CONFIG", "routes.yaml")) as f:
            d = yaml.safe_load(f)
        self.assertIn("routes", d)
        for name, r in d["routes"].items():
            for k in ("agent", "port", "timeout_s"):
                self.assertIn(k, r, f"ruta {name}: falta {k}")


class TestMoovnetModelRegistry(unittest.TestCase):
    """model_registry: no debe tener modelos obsoletos de pago."""

    def test_sin_modelos_obsoletos(self):
        import yaml
        with open(os.path.join(MOOVNET, "router", "model_registry.yaml")) as f:
            d = yaml.safe_load(f)
        txt = str(d)
        self.assertNotIn("gpt-4o-mini", txt)
        self.assertIn("fallback_order", d)


if __name__ == "__main__":
    unittest.main()
