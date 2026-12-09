import os, sys, unittest, pathlib, shutil, uuid
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from poderes import powers
BASE = "/home/opc/moovex-latam-v3"
SPECS_ROOT = os.path.join(BASE, "01-DOCS", "specs")

class TestSpecTaxonomy(unittest.TestCase):
    def setUp(self):
        # sufijo unico para no chocar con specs reales, pero SIN nivel extra:
        # specs/_test_<uuid>/finanzas/... -> dominio = _test_<uuid>  (lo que el poder ve)
        # Para que el dominio sea "finanzas", creamos specs/finanzas/_test_<uuid>/...
        # Mejor: usamos dominios unicos para no pisar reales.
        os.makedirs(SPECS_ROOT, exist_ok=True)
        self.suf = "_test_" + uuid.uuid4().hex[:8]
        self.dom1 = os.path.join(SPECS_ROOT, self.suf + "_finanzas")
        self.dom2 = os.path.join(SPECS_ROOT, self.suf + "_infra")
        os.makedirs(self.dom1, exist_ok=True); os.makedirs(self.dom2, exist_ok=True)
        pathlib.Path(self.dom2, "db.md").write_text(
            "# DB\n## Proposito\nx\n## Restricciones\n- y\n"
            "## Criterios de aceptacion\n- Dado que A, cuando B, entonces C.\n",
            encoding="utf-8")
        pathlib.Path(self.dom1, "portafolio.md").write_text(
            "# Port\n## Proposito\nx\n## Restricciones\n- y\n"
            "## Criterios de aceptacion\n- Dado que A, cuando B, entonces C.\n"
            "## Depende de\n- " + os.path.basename(self.dom2) + "/db.md\n",
            encoding="utf-8")
        pathlib.Path(self.dom2, "cola.md").write_text(
            "# Cola\n## Proposito\nx TODO\n## Restricciones\n- y\n", encoding="utf-8")

    def tearDown(self):
        for d in (self.dom1, self.dom2):
            shutil.rmtree(d, ignore_errors=True)

    def _spec_rel(self, dom, name):
        return os.path.relpath(os.path.join(dom, name), BASE)

    def test_listar(self):
        r = powers.poder_spec_taxonomy({"accion":"listar"})
        self.assertEqual(r["status"], "ok", r)
        # hay al menos los 3 que creamos
        paths = [s["path"] for s in r["data"]["specs"]]
        self.assertIn(os.path.basename(self.dom1) + "/portafolio.md", paths)
        self.assertIn(os.path.basename(self.dom2) + "/db.md", paths)
        self.assertIn(os.path.basename(self.dom2) + "/cola.md", paths)

    def test_clasificar(self):
        r = powers.poder_spec_taxonomy({
            "accion":"clasificar",
            "spec_path": self._spec_rel(self.dom1, "portafolio.md")})
        self.assertEqual(r["status"], "ok", r)
        self.assertEqual(r["data"]["item"]["dominio"], os.path.basename(self.dom1))
        self.assertEqual(r["data"]["item"]["estado"], "valida")
        self.assertEqual(r["data"]["item"]["depende_de"],
                         [os.path.basename(self.dom2) + "/db.md"])

    def test_grafo(self):
        r = powers.poder_spec_taxonomy({"accion":"grafo"})
        self.assertEqual(r["status"], "ok", r)
        # >= 3 nodos, >= 1 arista (puede haber mas de specs reales)
        self.assertGreaterEqual(len(r["data"]["nodos"]), 3)
        self.assertGreaterEqual(len(r["data"]["aristas"]), 1)

    def test_validar_arbol(self):
        r = powers.poder_spec_taxonomy({"accion":"validar_arbol"})
        self.assertEqual(r["status"], "ok", r)
        self.assertGreaterEqual(len(r["data"]["validas"]), 2)
        self.assertGreaterEqual(len(r["data"]["incompletas"]), 1)

    def test_accion_invalida(self):
        r = powers.poder_spec_taxonomy({"accion":"borrar"})
        self.assertEqual(r["error"]["code"], "E_INVALID")

    def test_fuera_specs(self):
        r = powers.poder_spec_taxonomy({"accion":"clasificar", "spec_path":"/etc/passwd"})
        self.assertEqual(r["error"]["code"], "E_FORBIDDEN")

if __name__ == "__main__":
    unittest.main(verbosity=2)
