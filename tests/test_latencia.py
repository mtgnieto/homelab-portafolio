import unittest
from scripts.latencia import cargar, resumen


class Latencia(unittest.TestCase):
    def test_wifi(self):
        self.assertEqual(resumen(cargar()["wifi_ms"]), (10, 6, 8, 24.7, 177))

    def test_ethernet(self):
        self.assertEqual(resumen(cargar()["ethernet_ms"]), (10, 1, 2, 1.9, 3))

    def test_serie_impar(self):
        self.assertEqual(resumen([9, 5, 1]), (3, 1, 5, 5, 9))
