import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from poderes import powers

INTEGRATION = os.getenv("MOOVEX_INTEGRATION", "")

class TestLote1Orbie(unittest.TestCase):

    def test_poder1_salud(self):
        r = powers.poder_salud_cerebros({})
        self.assertEqual(r["status"], "ok")

    @unittest.skipUnless(INTEGRATION, "requires Ollama + mem_orbie")
    def test_poder3_memoria_guardar(self):
        r = powers.poder_memoria({"accion": "guardar", "texto": "test"})
        self.assertEqual(r["status"], "ok")

    @unittest.skipUnless(INTEGRATION, "requires Ollama + mem_orbie")
    def test_poder3_memoria_consultar(self):
        r = powers.poder_memoria({"accion": "consultar", "query": "test", "limite": 3})
        self.assertEqual(r["status"], "ok")

    def test_poder3_memoria_accion_invalida(self):
        r = powers.poder_memoria({"accion": "borrar"})
        self.assertEqual(r["status"], "error")

    def test_poder8_inspeccionar(self):
        r = powers.poder_inspeccionar({"texto": "prueba@example.com"})
        self.assertEqual(r["status"], "ok")
