import unittest
from producto import Producto
from tienda import Tienda
# La clase TestProducto hereda de TestCase (o sea caso de prueba)
class TestTienda(unittest.TestCase):
    
    # def test_constructor(self):
        # No hay mucho para testear aun

    def test_agregar(self):

        tienda = Tienda()

        prod1 = Producto("Escritorio gamer", 150000, "Muebles")
        prod2 = Producto("Ryzen 7 5700x", 320000, "Procesadores")
        prod3 = Producto("Giftcard Google Play 20USD", 25000, "Giftcards")

        tienda.agregar_producto(prod1)
        tienda.agregar_producto(prod2)
        tienda.agregar_producto(prod3)

        # Me fijo que esten los tres productos insertados en ese orden
        self.assertEqual(tienda.inventario[0],prod1)
        self.assertEqual(tienda.inventario[1],prod2)
        self.assertEqual(tienda.inventario[2],prod3)

        # Me fijo que no hayan mas productos
        self.assertEqual(len(tienda.inventario), 3)

    def test_buscar(self):
        tienda = Tienda()
        
        prod1 = Producto("p1", 111, "c1")
        prod2 = Producto("p2", 222, "c2")
        prod3 = Producto("p3", 333, "c3")

        # Busco antes de agregar
        self.assertEqual(tienda.buscar_producto("p1"), None)
        self.assertEqual(tienda.buscar_producto("p2"), None)
        self.assertEqual(tienda.buscar_producto("p3"), None)

        tienda.agregar_producto(prod1)
        tienda.agregar_producto(prod2)
        tienda.agregar_producto(prod3)

        # Busco despues de haber agregado
        self.assertEqual(tienda.buscar_producto("p1"),prod1)
        self.assertEqual(tienda.buscar_producto("p2"),prod2)
        self.assertEqual(tienda.buscar_producto("p3"),prod3)
        self.assertEqual(tienda.buscar_producto("p4"),None)

def test_eliminar(self):
        tienda = Tienda()
        
        prod1 = Producto("p1", 111, "c1")
        prod2 = Producto("p2", 222, "c2")
        prod3 = Producto("p3", 333, "c3")

        # Elimino sin haber agregado
        with self.assertRaise(ValueError):
            tienda.eliminar_producto("p1")

        tienda.agregar_producto(prod1)
        tienda.agregar_producto(prod2)
        tienda.agregar_producto(prod3)


        # Elimino un producto inexistente, y luego dos existentes
            #self.assertFalse(tienda.eliminar_producto("p0"))    
        with self.assertRaise(ValueError):
            tienda.eliminar_producto("p0")
        
        self.assertTrue(tienda.eliminar_producto("p1"))
        self.assertTrue(tienda.eliminar_producto("p2"))

        # Queda solo el p3
        self.assertEqual(len(tienda.inventario),1)

        # Quito el 3
        self.assertTrue(tienda.eliminar_producto("p3"))

        # Queda vacio
        self.assertEqual(len(tienda.inventario),0)



