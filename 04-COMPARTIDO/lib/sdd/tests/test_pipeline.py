import unittest, sys, os, shutil, uuid
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
from sdd import pipeline
SPECS = "/home/opc/moovex-latam-v3/01-DOCS/specs"

class TestPipeline(unittest.TestCase):
    def setUp(self):
        self.dom = "_test_" + uuid.uuid4().hex[:8]
        os.makedirs(os.path.join(SPECS, self.dom), exist_ok=True)
    def tearDown(self):
        shutil.rmtree(os.path.join(SPECS, self.dom), ignore_errors=True)
    def test_ok(self):
        r = pipeline.run({"intencion":"calcular retorno","dominio":self.dom,"nombre_spec":"r"})
        self.assertEqual(r["status"], "ok", r)
        self.assertTrue(r["data"]["valido"])
        self.assertTrue(os.path.isfile(os.path.join(SPECS, self.dom, "r.md")))
    def test_falta_intencion(self):
        r = pipeline.run({"dominio":self.dom})
        self.assertEqual(r["error"]["code"], "E_INVALID")
    def test_dominio_invalido(self):
        r = pipeline.run({"intencion":"x","dominio":"../etc"})
        self.assertEqual(r["error"]["code"], "E_INVALID")
    def test_con_dependencias(self):
        r = pipeline.run({"intencion":"x","dominio":self.dom,"nombre_spec":"z",
                          "depende_de":["infra/db.md"]})
        self.assertEqual(r["data"]["depende_de"], ["infra/db.md"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
