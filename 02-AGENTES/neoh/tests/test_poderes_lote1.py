import os, sys, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from poderes import powers

class TestLote1Neoh(unittest.TestCase):
    def test_poder1_salud(self):
        r = powers.poder_salud_cerebros({})
        self.assertEqual(r["status"], "ok")
        self.assertIn("servicios", r["data"]); self.assertIn("total", r["data"])
    def test_poder3_guardar(self):
        r = powers.poder_memoria({"accion":"guardar","texto":"test lote1 neoh"})
        self.assertEqual(r["status"], "ok")
        self.assertIn("id", r["data"])
    def test_poder3_consultar(self):
        r = powers.poder_memoria({"accion":"consultar","query":"lote1","limite":3})
        self.assertEqual(r["status"], "ok")

if __name__ == "__main__": unittest.main(verbosity=2)
