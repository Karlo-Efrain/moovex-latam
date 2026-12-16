import unittest, sys
sys.path.insert(0, "/home/opc/moovex-latam-v3/04-COMPARTIDO/lib")
from sdd import ears

class TestEars(unittest.TestCase):
    def test_ubiquitous(self):
        self.assertEqual(ears.validar("The system shall log events")["patron"], "ubiquitous")
    def test_event(self):
        self.assertEqual(ears.validar("When user logs in, the system shall emit token")["patron"], "event")
    def test_state(self):
        self.assertEqual(ears.validar("While battery low, the system shall warn")["patron"], "state")
    def test_optional(self):
        self.assertEqual(ears.validar("Where GPS enabled, the system shall track")["patron"], "optional")
    def test_unwanted(self):
        self.assertEqual(ears.validar("If timeout, then the system shall retry")["patron"], "unwanted")
    def test_invalido(self):
        self.assertFalse(ears.validar("hacer algo")["valido"])
    def test_convertir_ubiquitous(self):
        self.assertEqual(ears.convertir("hacer algo")["patron"], "ubiquitous")
    def test_convertir_no_convertible(self):
        r = ears.convertir("cuando pase algo")
        self.assertFalse(r["convertido"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
