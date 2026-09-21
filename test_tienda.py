import unittest
from producto import Producto
from tienda import Tienda
# La clase TestProducto hereda de TestCase (o sea caso de prueba)
class TestTienda(unittest.TestCase):
    
    # def test_constructor(self):
        # No hay mucho para testear aun

    def test_agregar(self):

        
        tienda = Tienda()

        prodEscritorio = Producto("Escritorio gamer", 150000, "Muebles")
        prodProcesador = Producto("Ryzen 7 5700x", 320000, "Procesadores")
        prodGiftcard = Producto("Giftcard Google Play 20USD", 25000, "Giftcards")

        tienda.agregar_producto(prodEscritorio)
        tienda.agregar_producto(prodProcesador)
        tienda.agregar_producto(prodGiftcard)

        self.assertEqual(tienda.buscar_producto("Escritorio gamer"),prodEscritorio)
        self.assertEqual(tienda.buscar_producto("Giftcard Google Play 20USD"),prodGiftcard)
        self.assertFalse(tienda.buscar_producto("Harina OOOOO")) 
        self.assertFalse(tienda.buscar_producto("Harina OOOOO")) 
        
        


