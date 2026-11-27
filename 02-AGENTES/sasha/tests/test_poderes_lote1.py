import os, sys, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from poderes import powers

class TestLote1Sasha(unittest.TestCase):
    def test_poder3_guardar(self):
        r = powers.poder_memoria({"accion":"guardar","texto":"test lote1 sasha"})
        self.assertEqual(r["status"], "ok")
        self.assertIn("id", r["data"])
    def test_poder3_consultar(self):
        r = powers.poder_memoria({"accion":"consultar","query":"lote1","limite":3})
        self.assertEqual(r["status"], "ok")
        self.assertIsInstance(r["data"]["resultados"], list)
    def test_poder10_buscar(self):
        r = powers.poder_buscar({"patron":"PODERES_ASIGNADOS"})
        self.assertEqual(r["status"], "ok")
        self.assertIn("resultados", r["data"])

if __name__ == "__main__": unittest.main(verbosity=2)
