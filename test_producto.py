import unittest
from producto import Producto

# La clase TestProducto hereda de TestCase (o sea caso de prueba)
class TestProducto(unittest.TestCase):
    
    def test_constructor(self):

        # Se fija que el constructor asigne bien los valores
        prod = Producto("Play Station 5", 850000, "Entretenimiento")
        self.assertEqual(prod.nombre, "Play Station 5")
        self.assertEqual(prod.precio, 850000)
        self.assertEqual(prod.categoria,"Entretenimiento")

    
    def test_constructor_nombre_vacio(self):
        # Se fija que el nombre no sea ni nulo ni vacio
        with self.assertRaises(ValueError):
            Producto("",2500,"Categoria")

        with self.assertRaises(ValueError):
            Producto(" ",2500,"Categoria")

        with self.assertRaises(ValueError):
            Producto(None, 2500,"Categoria")


    def test_constructor_precio_invalido(self):

        # Se fija que el precio no sea invalido
        
        # Negativo
        with self.assertRaises(ValueError):
            Producto("Wolverine PS5", -100, "Videojuegos")

        # Nulo
        with self.assertRaises(ValueError):
            Producto("Fur Fun", None, "Videojuegos")

        # Cero (puede cambiarse dependiendo del modelo)
        # with self.assertRaises(ValueError):
        #     Producto("Concord",0,"Videojuegos")


    def test_constructor_categoria_vacia(self):
        # Se fija que la descripcion no sea ni nula ni vacia
        with self.assertRaises(ValueError):
            Producto("Golum", 2500, "")

        with self.assertRaises(ValueError):
            Producto("ET (Atari)", 2500," ")

        with self.assertRaises(ValueError):
            Producto("The Day Before", 2500, None)
        

    def test_actualizar_precio(self):

        prod = Producto("prod", 50, "Cate")

        self.assertTrue(prod.actualizar_precio(150))
        self.assertRaises(ValueError, prod.actualizar_precio(-150))
        #self.assertRaises(ValueError, prod.actualizar_precio(0))
        


    