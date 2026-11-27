import unittest, sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
from sdd import spec

class TestSpec(unittest.TestCase):
    def test_generar_valida(self):
        c, sha = spec.generar("x", "The system shall do X.", "fin", "demo")
        v = spec.validar(c)
        self.assertTrue(v["valido"])
        # El spec generado incluye Requisito EARS + Criterio Gherkin: 2 criterios
        self.assertGreaterEqual(v["criterios_count"], 1)
        self.assertEqual(len(sha), 64)

    def test_incompleta_sin_criterios(self):
        c = "# X\n## Proposito\nx\n## Restricciones\n- y\n"
        self.assertFalse(spec.validar(c)["valido"])

    def test_ambiguedad(self):
        c = ("# X\n## Proposito\nx TODO\n## Restricciones\n- y\n"
             "## Criterios\n- Dado que A, cuando B, entonces C.\n")
        self.assertTrue(spec.validar(c)["ambiguedades"])

    def test_tiene_requisito_ears(self):
        c, _ = spec.generar("x", "The system shall do X.", "fin", "demo")
        self.assertIn("## Requisito EARS", c)
        self.assertIn("The system shall do X.", c)

    def test_tiene_gherkin(self):
        c, _ = spec.generar("x", "The system shall do X.", "fin", "demo")
        self.assertIn("Dado que", c)
        self.assertIn("entonces", c)

if __name__ == "__main__":
    unittest.main(verbosity=2)
