import unittest
from unittest.mock import Mock
from producto import Producto
from tienda import Tienda

class TestTienda(unittest.TestCase):

    def test_agregar_producto(self):
        tienda = Tienda()
        prod1 = Producto("Escritorio gamer", 150000, "Muebles")
        prod2 = Producto("Ryzen 7 5700x", 320000, "Procesadores")
        prod3 = Producto("Giftcard Google Play 20USD", 25000, "Giftcards")

        tienda.agregar_producto(prod1)
        tienda.agregar_producto(prod2)
        tienda.agregar_producto(prod3)

        self.assertEqual(tienda.inventario[0], prod1)
        self.assertEqual(tienda.inventario[1], prod2)
        self.assertEqual(tienda.inventario[2], prod3)
        self.assertEqual(len(tienda.inventario), 3)

    def test_buscar_producto(self):
        tienda = Tienda()
        prod1 = Producto("p1", 111, "c1")
        prod2 = Producto("p2", 222, "c2")
        prod3 = Producto("p3", 333, "c3")

        # Buscar antes de agregar → debe lanzar excepción
        with self.assertRaises(ValueError):
            tienda.buscar_producto("p1")

        tienda.agregar_producto(prod1)
        tienda.agregar_producto(prod2)
        tienda.agregar_producto(prod3)

        # Buscar después de agregar
        self.assertEqual(tienda.buscar_producto("p1"), prod1)
        self.assertEqual(tienda.buscar_producto("p2"), prod2)
        self.assertEqual(tienda.buscar_producto("p3"), prod3)

        # Producto inexistente
        with self.assertRaises(ValueError):
            tienda.buscar_producto("p4")

    def test_eliminar_producto(self):
        tienda = Tienda()
        prod1 = Producto("p1", 111, "c1")
        prod2 = Producto("p2", 222, "c2")
        prod3 = Producto("p3", 333, "c3")

        # Eliminar sin haber agregado → excepción
        with self.assertRaises(ValueError):
            tienda.eliminar_producto("p1")

        tienda.agregar_producto(prod1)
        tienda.agregar_producto(prod2)
        tienda.agregar_producto(prod3)

        # Eliminar producto inexistente
        with self.assertRaises(ValueError):
            tienda.eliminar_producto("p0")

        # Eliminar productos existentes
        self.assertTrue(tienda.eliminar_producto("p1"))
        self.assertTrue(tienda.eliminar_producto("p2"))
        self.assertEqual(len(tienda.inventario), 1)

        self.assertTrue(tienda.eliminar_producto("p3"))
        self.assertEqual(len(tienda.inventario), 0)
# ====================================================================================
# PUNTO 3
# =====================================================================================
    def test_aplicar_descuento(self):

        tienda = Tienda()

        producto_mock = Mock()

        producto_mock.nombre = "Escritorio gamer"
        producto_mock.precio = 150000

        tienda.inventario.append(producto_mock)

        tienda.aplicar_descuento("Escritorio gamer", 20)

        producto_mock.actualizar_precio.assert_called_once_with(120000)

if __name__ == "__main__":
    unittest.main()
