import unittest
from unittest.mock import Mock
from producto import Producto
from tienda import Tienda

class TestTienda(unittest.TestCase):
    
    # =========================================================
    # PUNTO 4 
    # =========================================================

    def setUp(self):
        self.tienda = Tienda()
        
        self.prod1 = Producto(
            "Escritorio gamer", 150000, "Muebles"
        )

        self.prod2 = Producto(
            "Ryzen 7 5700x", 320000, "Procesadores"
        )

        self.prod3 = Producto(
            "Giftcard Google Play 20USD",
            25000,
            "Giftcards"
        )

        self.tienda.agregar_producto(self.prod1)
        self.tienda.agregar_producto(self.prod2)
        self.tienda.agregar_producto(self.prod3)
    # ========================================================
    # PUNTO 1
    # ========================================================
    def test_agregar_producto(self):
        tienda = Tienda()
        nuevo = Producto(
            "Monitor", 200000, "Perifericos"
        )

        self.tienda.agregar_producto(nuevo)

        self.assertIn(nuevo, self.tienda.inventario)
        self.assertEqual(len(self.tienda.inventario), 4)
        
    # ==========================================
    # PUNTO 1 Y 2 
    # ==========================================

    def test_buscar_producto_existente(self):
        self.assertEqual(
            self.tienda.buscar_producto("Escritorio gamer"),
            self.prod1
        )

        self.assertEqual(
            self.tienda.buscar_producto("Ryzen 7 5700x"),
            self.prod2
        )

        self.assertEqual(
            self.tienda.buscar_producto(
                "Giftcard Google Play 20USD"
            ),
            self.prod3
        )

    def test_buscar_producto_inexistente(self):
        with self.assertRaises(ValueError):
            self.tienda.buscar_producto("Producto inexistente")

    def test_eliminar_producto(self):
        resultado = self.tienda.eliminar_producto(
            "Escritorio gamer"
        )

        self.assertTrue(resultado)
        self.assertNotIn(self.prod1, self.tienda.inventario)
        self.assertEqual(len(self.tienda.inventario), 2)

    def test_eliminar_producto_inexistente(self):
        with self.assertRaises(ValueError):
            self.tienda.eliminar_producto("Producto inexistente")
    # ==========================================
    # PUNTO 3 
    # ==========================================
    def test_aplicar_descuento(self):
        producto_mock = Mock()
        producto_mock.nombre = "Otro producto"
        producto_mock.precio = 100000

        self.tienda.agregar_producto(producto_mock)

        self.tienda.aplicar_descuento("Otro producto", 20)

        producto_mock.actualizar_precio.assert_called_once_with(80000)
    
    # ===========================================
    # PUNTO 5
    # ===========================================
    def test_calcular_total_carrito(self):
        carrito = [
            "Escritorio gamer",
            "Ryzen 7 5700x",
            "Giftcard Google Play 20USD"
        ]

        total = self.tienda.calcular_total_carrito(carrito)

        self.assertEqual(total, 495000)


    def test_integracion_descuento_y_total_carrito(self):
        carrito = [
            "Escritorio gamer",
            "Ryzen 7 5700x",
            "Giftcard Google Play 20USD"
        ]

        self.tienda.aplicar_descuento("Escritorio gamer", 20)

        total = self.tienda.calcular_total_carrito(carrito)

        self.assertEqual(total, 465000)
        
if __name__ == "__main__":
    unittest.main()
