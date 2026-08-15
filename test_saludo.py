import unittest

from saludo import saludar


class TestSaludo(unittest.TestCase):
    def test_saludar_con_nombre(self):
        self.assertEqual(saludar("Ana"), "Hola, Ana!")


if __name__ == "__main__":
    unittest.main()
