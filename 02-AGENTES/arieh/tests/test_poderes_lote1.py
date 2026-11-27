import os, sys, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from poderes import powers

class TestLote1Arieh(unittest.TestCase):
    def test_poder3_guardar(self):
        r = powers.poder_memoria({"accion":"guardar","texto":"test lote1 arieh"})
        self.assertEqual(r["status"], "ok")
        self.assertIn("id", r["data"]); self.assertIn("chunk_id", r["data"])
    def test_poder3_consultar(self):
        r = powers.poder_memoria({"accion":"consultar","query":"lote1","limite":3})
        self.assertEqual(r["status"], "ok")
        self.assertIsInstance(r["data"]["resultados"], list)
    def test_poder3_accion_invalida(self):
        r = powers.poder_memoria({"accion":"borrar"})
        self.assertEqual(r["status"], "error")
        self.assertEqual(r["error"]["code"], "E_BAD_REQUEST")
    def test_poder8_inspeccionar(self):
        r = powers.poder_inspeccionar({"texto":"Contacto: prueba@example.com, API: sk-abc123def456ghi789jkl"})
        self.assertEqual(r["status"], "ok")
        self.assertTrue(r["data"]["local_only"])
        self.assertGreaterEqual(len(r["data"]["pii"]), 1)
        self.assertGreaterEqual(len(r["data"]["api_keys"]), 1)

if __name__ == "__main__": unittest.main(verbosity=2)
