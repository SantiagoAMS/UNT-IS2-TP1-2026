from producto import Producto 

class Tienda: 
    def __init__(self): 
        self.inventario = [] 

    def agregar_producto(self, producto): 
        self.inventario.append(producto) 

    def buscar_producto(self, nombre):
        for producto in self.inventario:
            if producto.nombre == nombre: 
                return producto 
        raise ValueError(f"Producto \"{nombre}\" no encontrado.")
    
    def eliminar_producto(self, nombre): 
        for producto in self.inventario: 
            if producto.nombre == nombre: 
                self.inventario.remove(producto) 
                return True 
        raise ValueError(f"Producto \"{nombre}\" no encontrado.")
# ==================================================================
# PUNTO 3
# ==================================================================
    def aplicar_descuento(self, nombre, porcentaje):
        producto = self.buscar_producto(nombre)

        nuevo_precio = producto.precio * (1 - porcentaje / 100)

        producto.actualizar_precio(nuevo_precio)
# ==================================================================
# PUNTO 5
# ==================================================================
    def calcular_total_carrito(self, lista_nombres):
        total = 0

        for nombre in lista_nombres:
            producto = self.buscar_producto(nombre)
            total += producto.precio

        return total
