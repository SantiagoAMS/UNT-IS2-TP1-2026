import unittest
from producto import Producto

class TestProducto(unittest.TestCase):
    def test_constructor(self):
        prod = Producto("Play Station 5", 850000, "Entretenimiento")
        self.assertEqual(prod.nombre, "Play Station 5")
        self.assertEqual(prod.precio, 850000)
        self.assertEqual(prod.categoria,"Entretenimiento")

    def test_constructor_precio(self):

        prod = Producto("Play Station 6", -2500, "Entretenimiento")
        self.assertRaises(ValueError, prod)