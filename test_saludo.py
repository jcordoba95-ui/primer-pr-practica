import unittest

from saludo import saludar


class TestSaludo(unittest.TestCase):
    def test_saludar_con_nombre(self):
        self.assertEqual(saludar("Ana"), "Hola, Ana!")

    def test_saludar_con_nombre_vacio(self):
        self.assertEqual(saludar(""), "Hola, !")


if __name__ == "__main__":
    unittest.main()
