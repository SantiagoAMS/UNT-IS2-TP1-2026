class Producto: 

    def __init__(self, nombre, precio, categoria):

        if (precio is None):
            raise ValueError("El precio no puede ser nulo")

        #if (precio == 0):
        #    raise ValueError("El precio no puede ser cero.")
        
        if (precio < 0):
            raise ValueError("El precio no puede ser negativo.")
        
        if ((nombre is None) or (nombre == "") or (nombre == " ")):
            raise ValueError("El nombre del producto no puede estar vacio.")

        if ((categoria is None) or (categoria == "") or (categoria == " ")):
            raise ValueError("La categoria del producto no puede estar vacia.")
        

        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def actualizar_precio(self, nuevoPrecio):
        #if (nuevoPrecio is None):
        #    raise ValueError("El precio no puede ser nulo")
        #
        #if (nuevoPrecio == 0):
        #    raise ValueError("El precio no puede ser cero.")
        #
        if (nuevoPrecio < 0):
            raise ValueError("El precio no puede ser negativo.")

        self.precio = nuevoPrecio        
