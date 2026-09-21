class Producto: 

    def __init__(self, nombre, precio, categoria):

        if (precio <= 0):
            raise ValueError("El precio no puede ser negativo.")
        
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria