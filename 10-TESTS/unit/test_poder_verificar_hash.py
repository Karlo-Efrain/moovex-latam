import os, sys, hashlib, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from poderes import powers

BASE = "/home/opc/moovex-latam-v3"

class TestVerificarHash(unittest.TestCase):

    def setUp(self):
        # archivo temporal DENTRO de BASE (para pasar el guard E_FORBIDDEN)
        self.tmpdir = tempfile.mkdtemp(dir=os.path.join(BASE, "02-AGENTES", "orbie"))
        self.path = os.path.join(self.tmpdir, "muestra.bin")
        self.contenido = b"MOOVEX LATAM v3 - verificacion\n" * 100
        with open(self.path, "wb") as f:
            f.write(self.contenido)
        self.sha256 = hashlib.sha256(self.contenido).hexdigest()

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmpdir, ignore_errors=True)

    def _ruta_rel(self):
        return os.path.relpath(self.path, BASE)

    def test_sha256_sin_esperado(self):
        r = powers.poder_verificar_hash({"ruta": self._ruta_rel()})
        self.assertEqual(r["status"], "ok")
        self.assertEqual(r["data"]["sha256"], self.sha256)
        self.assertEqual(r["data"]["algoritmo"], "sha256")
        self.assertIsNone(r["data"]["esperado"])

    def test_sha256_con_esperado_coincide(self):
        r = powers.poder_verificar_hash({"ruta": self._ruta_rel(), "esperado": self.sha256})
        self.assertEqual(r["status"], "ok")
        self.assertTrue(r["data"]["coincide"])

    def test_sha256_con_esperado_no_coincide(self):
        r = powers.poder_verificar_hash({"ruta": self._ruta_rel(), "esperado": "0"*64})
        self.assertEqual(r["status"], "ok")
        self.assertFalse(r["data"]["coincide"])

    def test_algoritmo_md5(self):
        r = powers.poder_verificar_hash({"ruta": self._ruta_rel(), "algoritmo": "md5"})
        self.assertEqual(r["status"], "ok")
        self.assertEqual(r["data"]["md5"], hashlib.md5(self.contenido).hexdigest())

    def test_ruta_fuera_de_base(self):
        r = powers.poder_verificar_hash({"ruta": "/etc/passwd"})
        self.assertEqual(r["status"], "error")
        self.assertEqual(r["error"]["code"], "E_FORBIDDEN")

    def test_archivo_no_existe(self):
        r = powers.poder_verificar_hash({"ruta": "02-AGENTES/orbie/no_existe.bin"})
        self.assertEqual(r["status"], "error")
        self.assertEqual(r["error"]["code"], "E_NOT_FOUND")

    def test_falta_ruta(self):
        r = powers.poder_verificar_hash({})
        self.assertEqual(r["status"], "error")
        self.assertEqual(r["error"]["code"], "E_INVALID")

    def test_algoritmo_no_soportado(self):
        r = powers.poder_verificar_hash({"ruta": self._ruta_rel(), "algoritmo": "sha512"})
        self.assertEqual(r["status"], "error")
        self.assertEqual(r["error"]["code"], "E_INVALID")

if __name__ == "__main__":
    unittest.main(verbosity=2)
