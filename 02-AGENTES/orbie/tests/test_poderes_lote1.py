import pytest
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from poderes import powers


class TestLote1Orbie(unittest.TestCase):

    def test_poder1_salud(self):
        r = powers.poder_salud_cerebros({})
        self.assertEqual(r["status"], "ok")
        self.assertIn("servicios", r["data"])
        self.assertIn("total", r["data"])
        self.assertGreaterEqual(r["data"]["vivos"], 0)

    @pytest.mark.skipif(not os.getenv("MOOVEX_MEMORY_DB_URL"), reason="Requiere MOOVEX_MEMORY_DB_URL (pytest no hereda EnvironmentFile= de systemd)")
    def test_poder3_memoria_guardar(self):
        r = powers.poder_memoria({
            "accion": "guardar",
            "texto": "test lote1 orbie"
        })
        self.assertEqual(r["status"], "ok")
        self.assertIn("id", r["data"])
        self.assertIn("chunk_id", r["data"])

    @pytest.mark.skipif(not os.getenv("MOOVEX_MEMORY_DB_URL"), reason="Requiere MOOVEX_MEMORY_DB_URL (pytest no hereda EnvironmentFile= de systemd)")
    def test_poder3_memoria_consultar(self):
        r = powers.poder_memoria({
            "accion": "consultar",
            "query": "lote1",
            "limite": 3
        })
        self.assertEqual(r["status"], "ok")
        self.assertIsInstance(r["data"]["resultados"], list)

    def test_poder3_memoria_accion_invalida(self):
        r = powers.poder_memoria({"accion": "borrar"})
        self.assertEqual(r["status"], "error")
        self.assertEqual(r["error"]["code"], "E_BAD_REQUEST")

    def test_poder8_inspeccionar(self):
        r = powers.poder_inspeccionar({
            "texto": "Contacto: prueba@example.com, API: sk-abc123def456ghi789jkl"
        })
        self.assertEqual(r["status"], "ok")
        self.assertTrue(r["data"]["local_only"])
        self.assertGreaterEqual(len(r["data"]["pii"]), 1)
        self.assertGreaterEqual(len(r["data"]["api_keys"]), 1)

    def test_poder8_sin_texto(self):
        r = powers.poder_inspeccionar({})
        self.assertEqual(r["status"], "error")
        self.assertEqual(r["error"]["code"], "E_BAD_REQUEST")


if __name__ == "__main__":
    unittest.main(verbosity=2)
