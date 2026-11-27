import unittest, sys, os, shutil, uuid
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
from sdd import taxonomy
SPECS = "/home/opc/moovex-latam-v3/01-DOCS/specs"

class TestTaxonomy(unittest.TestCase):
    def setUp(self):
        self.dom = "_test_" + uuid.uuid4().hex[:8]
        self.d = os.path.join(SPECS, self.dom)
        os.makedirs(self.d, exist_ok=True)
        open(os.path.join(self.d, "a.md"), "w").write(
            "# X\n## Proposito\nx\n## Restricciones\n- y\n## Criterios\n- Dado que A, cuando B, entonces C.\n")
        open(os.path.join(self.d, "b.md"), "w").write(
            "# X\n## Proposito\nx TODO\n## Restricciones\n- y\n")
    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)
    def test_listar(self):
        r = taxonomy.run("listar", SPECS, raiz=self.dom)
        self.assertEqual(r["total"], 2)
    def test_clasificar(self):
        r = taxonomy.run("clasificar", SPECS, spec_abs=os.path.join(self.d, "a.md"))
        self.assertEqual(r["item"]["estado"], "valida")
    def test_grafo(self):
        r = taxonomy.run("grafo", SPECS, raiz=self.dom)
        self.assertEqual(len(r["nodos"]), 2)
    def test_validar_arbol(self):
        r = taxonomy.run("validar_arbol", SPECS, raiz=self.dom)
        self.assertEqual(len(r["validas"]), 1)
        self.assertEqual(len(r["incompletas"]), 1)

if __name__ == "__main__":
    unittest.main(verbosity=2)
